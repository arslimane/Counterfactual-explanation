"""
AB-CF — Attention-Based Counterfactual for time-series (extracted from
``competitors/Testing_Ab.ipynb``).

Combines:
* **Attention-style segment ranking** — sliding-window subsequences are scored
  by the entropy of the model's prediction on each padded segment; low-entropy
  segments are treated as the most prediction-discriminative.
* **Native Unaltered Neighbour (NUN) retrieval** — k-NN with DTW in the
  ``target_label`` subset of the training set (the NUN-retrieval idea that
  Native Guide [Delaney et al. 2021] uses as its core).
* **Iterative segment replacement** — the top-K low-entropy segments of the
  query are swapped one-by-one with the NUN's content until the model's
  prediction crosses into the desired direction.

Shape-aware adaptation
----------------------
The original notebook hard-coded ``window_size=20`` and ``tslearn`` DTW for
``(100, 3)`` SOC inputs. For long sequences DTW is O(N*T^2) which is
impractical (e.g. T=37500 takes minutes per NUN lookup), so:

* ``window_size = max(2, int(T * 0.2))``
* ``distance`` auto-falls back to ``"euclidean"`` when ``T > 500``.

API
---
``generate(query, X_train, model, direction, total_cf, ...) -> list[np.ndarray]``
"""

from __future__ import annotations

from typing import Callable, List, Optional

import numpy as np


def _entropy(p: np.ndarray) -> float:
    p = np.asarray(p, dtype=np.float64).flatten()
    p = p[p > 0]
    if p.size == 0:
        return 0.0
    return float(-np.sum(p * np.log2(p)))


def _direction_passes(direction: str, cf_pred: np.ndarray, ref_pred: np.ndarray) -> bool:
    """True when every component of ``cf_pred`` moved past ``ref_pred`` in the desired direction."""
    cf = np.atleast_1d(np.squeeze(cf_pred)).astype(float)
    ref = np.atleast_1d(np.squeeze(ref_pred)).astype(float)
    if direction == "greater":
        return bool(np.all(cf > ref))
    return bool(np.all(cf < ref))


def _native_guide_retrieval(
    query: np.ndarray,
    target_label: np.ndarray,
    direction: str,
    n_neighbors: int,
    X_train: np.ndarray,
    y_train: np.ndarray,
    distance: str = "euclidean",
):
    """
    Find the nearest training instance whose model prediction passes the
    desired-direction threshold relative to ``target_label``.

    Returns
    -------
    (cf, X_train_filtered, y_train_filtered) — pool with the picked NUN removed.
    """
    # Candidate pool: predictions that strictly beat target_label in `direction`.
    target_flat = np.atleast_1d(np.squeeze(target_label)).astype(float)

    eligible: List[int] = []
    for i in range(len(y_train)):
        yi = np.atleast_1d(np.squeeze(y_train[i])).astype(float)
        if yi.shape != target_flat.shape:
            continue
        if direction == "greater":
            if np.all(yi > target_flat):
                eligible.append(i)
        else:
            if np.all(yi < target_flat):
                eligible.append(i)

    if not eligible:
        return None, X_train, y_train

    pool_X = X_train[eligible]
    if distance == "dtw":
        try:
            from tslearn.neighbors import KNeighborsTimeSeries
            knn = KNeighborsTimeSeries(n_neighbors=min(n_neighbors, len(pool_X)), metric="dtw")
            knn.fit(pool_X)
            T, F = query.shape
            _, ind = knn.kneighbors(query.reshape(1, T, F), return_distance=True)
            chosen_local = int(ind[0][0])
        except Exception:
            # Fallback to euclidean if tslearn unavailable / errors.
            diffs = pool_X.reshape(len(pool_X), -1) - query.reshape(1, -1)
            chosen_local = int(np.argmin(np.linalg.norm(diffs, axis=1)))
    else:
        diffs = pool_X.reshape(len(pool_X), -1) - query.reshape(1, -1)
        chosen_local = int(np.argmin(np.linalg.norm(diffs, axis=1)))

    cf = pool_X[chosen_local].copy()

    # Remove from pool (and any duplicates) so subsequent calls explore new NUNs.
    keep_mask = np.ones(len(X_train), dtype=bool)
    chosen_global = eligible[chosen_local]
    keep_mask[chosen_global] = False
    # Also drop any other training rows that exactly equal the picked CF.
    for i in eligible:
        if i != chosen_global and np.allclose(X_train[i], cf):
            keep_mask[i] = False
    return cf, X_train[keep_mask], y_train[keep_mask]


def _sliding_subsequences(arr: np.ndarray, window_size: int, stride: int) -> np.ndarray:
    """Return (n_windows, window_size, F) sub-sequences extracted from ``arr`` (T, F)."""
    T, F = arr.shape
    if window_size > T:
        window_size = T
    if stride < 1:
        stride = 1
    n_windows = ((T - window_size) // stride) + 1
    out = np.zeros((n_windows, window_size, F), dtype=arr.dtype)
    for j in range(n_windows):
        s = j * stride
        out[j] = arr[s : s + window_size]
    return out


def _pad_subseq_to_full(subseq: np.ndarray, position: int, total_T: int) -> np.ndarray:
    """Place ``subseq`` (w, F) into a zero-padded (total_T, F) array starting at ``position``."""
    F = subseq.shape[1]
    w = subseq.shape[0]
    padded = np.zeros((total_T, F), dtype=subseq.dtype)
    end = min(position + w, total_T)
    padded[position:end] = subseq[: end - position]
    return padded


def generate(
    query_instance: np.ndarray,
    X_train: np.ndarray,
    y_train: np.ndarray,
    model: Callable,
    direction: str = "greater",
    total_cf: int = 10,
    distance: Optional[str] = None,
    max_outer: int = 100,
    n_neighbors: int = 1,
    target: Optional[float] = None,
) -> List[np.ndarray]:
    """
    Generate up to ``total_cf`` counterfactuals via Native Guide retrieval.

    Parameters
    ----------
    query_instance : np.ndarray, shape (T, F)
        Normalised query instance.
    X_train : np.ndarray, shape (N, T, F)
        Pool of training instances to draw NUNs from.
    y_train : np.ndarray, shape (N, ...)
        Predictions for ``X_train`` (computed once by caller).
    model : callable
        Maps batches of shape (B, T, F) -> (B, output_dim) numpy.
    direction : {"greater", "less"}
        CF prediction must exceed (or fall below) the query prediction.
    total_cf : int
        Stop once this many CFs have been collected.
    distance : {"dtw", "euclidean"} or None
        ``None`` => auto-select (dtw for T<=500, euclidean otherwise).
    max_outer : int
        Hard cap on outer iterations (each picks one NUN).
    n_neighbors : int
        Nearest-neighbours considered per NUN lookup (we always take the first).

    Returns
    -------
    list[np.ndarray]
        Each entry has shape (T, F). Length <= ``total_cf``; may be shorter
        when the pool is exhausted or no NUN passes the direction check.
    """
    query = np.asarray(query_instance, dtype=np.float32)
    T, F = query.shape
    X_train = np.asarray(X_train, dtype=np.float32).copy()
    y_train = np.asarray(y_train).copy()

    if distance is None:
        distance = "dtw" if T <= 500 else "euclidean"

    window_size = max(2, int(T * 0.2))
    stride = max(1, window_size // 2)

    X_query = query[np.newaxis]
    y_query = np.asarray(model(X_query))
    y_query_flat = np.atleast_1d(np.squeeze(y_query)).astype(float)

    # Reference the CF must reach. When a ``target`` is supplied (e.g. the
    # validity bar orig ± min_change), require the NUN *and* the grafted CF to
    # cross it, not merely move past the query. Otherwise the greedy graft stops
    # at the first sub-threshold nudge and the CF is invalid under min_change.
    if target is not None:
        accept_ref = np.full_like(y_query_flat, float(target))
    else:
        accept_ref = y_query_flat

    cfs: List[np.ndarray] = []
    iters = 0
    while len(cfs) < total_cf and iters < max_outer:
        iters += 1
        # Sliding-window entropy ranking — segments most likely to flip the prediction.
        subsequences = _sliding_subsequences(query, window_size, stride)
        if subsequences.shape[0] == 0:
            break

        padded_batch = np.stack(
            [_pad_subseq_to_full(subsequences[k], k * stride, T) for k in range(subsequences.shape[0])]
        ).astype(np.float32)
        proba = np.asarray(model(padded_batch))

        entropies = np.array([_entropy(proba[k]) for k in range(proba.shape[0])])
        seg_order = np.argsort(entropies)

        # Target for NUN retrieval: use the query's own prediction. Earlier
        # we tried to "stretch" the target using the most-confident padded
        # segment's prediction, but on near-saturation queries that segment
        # can be ~0 or ~1 (entropy collapses at the bounds), making the
        # `pred < target` filter ask for samples beyond saturation —
        # impossible — and the NUN retrieval returned None. Using
        # accept_ref is the Native-Guide formulation ("find training samples on
        # the other side"), with the threshold pushed out to the validity bar
        # when a ``target`` is supplied so the picked NUN can actually carry the
        # CF across min_change.
        target_label = accept_ref

        if len(X_train) == 0:
            break

        nun, X_train, y_train = _native_guide_retrieval(
            query=query,
            target_label=target_label,
            direction=direction,
            n_neighbors=n_neighbors,
            X_train=X_train,
            y_train=y_train,
            distance=distance,
        )
        if nun is None:
            break

        # Greedy segment-by-segment replacement: take the top-K low-entropy
        # segments and swap them in until the resulting CF passes the direction check.
        cf = query.copy()
        for idx in seg_order:
            s = idx * stride
            e = s + window_size
            cf[s:e, :] = nun[s:e, :]
            cf_pred = np.asarray(model(cf[np.newaxis]))
            if _direction_passes(direction, cf_pred, accept_ref):
                cfs.append(cf.copy())
                break
        # If no graft order crosses the target, drop the NUN and try the next one.

    return cfs
