"""
Core data structures for counterfactual explanations.

``Counterfactual``     — a single CF candidate with all associated metrics.
``CounterfactualSet``  — an ordered collection of Counterfactual objects with
                         aggregation and export helpers.
"""

from __future__ import annotations

import numpy as np
import pandas as pd
from typing import Callable, Iterator, List, Optional

from .problem import ProblemConfig

# Fitness weights (w1: validity-proximity term, w2: sparsity-diversity term).
# (1, 1) is the setting of every reported experiment; the weight-sensitivity
# study overrides it through run_revision --fitness-weights.
FITNESS_WEIGHTS = [1.0, 1.0]


class Counterfactual:
    """
    Represents a single counterfactual explanation candidate.

    Works for both time-series inputs (shape ``(T, F)``) and tabular inputs
    (shape ``(1, F)``).  All metrics are computed lazily on first access and
    recomputed whenever ``compute_metrics`` is called explicitly.

    Parameters
    ----------
    data : np.ndarray
        The modified input (counterfactual instance).
    query_instance : np.ndarray
        The original input being explained.
    model : callable
        The predictive model; must accept a batch with shape
        ``(1, T, F)`` and return a numpy-compatible array.
    problem_config : ProblemConfig
        Task description (type, direction, threshold).
    population : list[Counterfactual]
        Current population used to compute diversity.
        Pass an empty list when initialising the very first population.
    """

    def __init__(
        self,
        data: np.ndarray,
        query_instance: np.ndarray,
        model,
        problem_config: ProblemConfig,
        population: list,
    ):
        self.data = data.astype(np.float32)
        self.query_instance = query_instance.astype(np.float32)
        self.model = model
        self.problem_config = problem_config

        # Compute prediction
        self.prediction: np.ndarray = self._predict(self.data)

        # Metrics — computed on construction
        self.proximity: float = 0.0
        self.validity: float = 0.0
        self.diversity: float = 0.0
        self.sparsity: int = 0
        self.fitness: float = np.inf
        # Shape score ∈ [0, 1] — set by the generator after construction.
        # 1.0 = perfect shape match / tabular (no temporal structure).
        self.shape_score: float = 1.0
        # Set by OntologyValidator.filter_realistic after Pellet classifies
        # this CF. Defaults to True so non-ontology runs are unaffected.
        self.realistic: bool = True
        # Family D causal mechanism summary, populated by the ontology
        # validator. Each entry: {relation, relation_label, cause, effect,
        # phenomena, models, laws}.
        self.causal_summary: list = []

        self.compute_metrics(population)

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _predict(self, data: np.ndarray) -> np.ndarray:
        batch = np.expand_dims(data, axis=0)
        return np.squeeze(self.model(batch))

    def _compute_proximity(self) -> float:
        diff = self.query_instance - self.data
        size = self.data.shape[0] * self.data.shape[1] if self.data.ndim > 1 else self.data.shape[0]
        return float(np.linalg.norm(diff) / np.sqrt(size))

    def _compute_diversity(self, population: list) -> float:
        if not population:
            return 3.0  # default when no peers exist
        dists = [
            np.linalg.norm(self.data - other.data)/np.sqrt(self.data.shape[0] * self.data.shape[1] if self.data.ndim > 1 else self.data.shape[0])
            for other in population
            if other is not self
        ]
        if not dists:
            return 3.0
        return float(max(min(dists), 1e-9))

    def _compute_sparsity(self) -> int:
        """Count of features whose per-feature distance exceeds a small
        tolerance.

        For time-series inputs of shape ``(T, F)``, the per-feature distance
        is the maximum absolute deviation across the T timesteps, giving one
        scalar per feature. A feature is counted as "changed" when that
        scalar exceeds ``1e-3`` (same tolerance used by
        :meth:`CounterfactualSet.to_dataframe` for display). For tabular
        inputs (1-D) the per-feature distance is just ``|q - c|`` elementwise.

        Returns an integer in ``[0, F]``.
        """
        diff = np.abs(self.query_instance - self.data)
        if diff.ndim > 1:
            per_feature_dist = np.max(diff, axis=0)  # (F,)
        else:
            per_feature_dist = diff                   # (F,)
        return int(np.sum(per_feature_dist > 1e-3))

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def compute_metrics(self, population: list) -> None:
        """
        (Re-)compute all metrics given the current *population*.

        Call this whenever the population changes so that diversity scores
        remain up to date.
        """
        orig_pred = self._predict(self.query_instance)

        self.proximity = self._compute_proximity()
        self.validity = self.problem_config.compute_validity(orig_pred, self.prediction)
        self.diversity = self._compute_diversity(population)
        self.sparsity = self._compute_sparsity()

        if self.validity > 0:
            self.fitness = self._weighted_fitness()
        else:
            self.fitness = np.inf

    def _weighted_fitness(self) -> float:
        """w1 * proximity / validity + w2 * sparsity / diversity (Eq. fitness)."""
        w1, w2 = FITNESS_WEIGHTS
        diversity_safe = max(float(self.diversity), 1e-9)
        return w1 * (self.proximity / self.validity) + w2 * (self.sparsity / diversity_safe)

    def update_diversity(self, population: list) -> None:
        """Recompute only the diversity metric (cheap operation)."""
        self.diversity = self._compute_diversity(population)
        if self.validity > 0:
            self.fitness = self._weighted_fitness()

    def is_valid(self) -> bool:
        """True when the CF has finite fitness (validity > 0)."""
        return np.isfinite(self.fitness)

    def to_dict(self) -> dict:
        """Serialise to a plain dictionary (useful for ontology injection and UI)."""
        return {
            "data": self.data,
            "prediction": self.prediction,
            "proximity": self.proximity,
            "validity": self.validity,
            "diversity": self.diversity,
            "sparsity": self.sparsity,
            "fitness": self.fitness,
            "shape_score": self.shape_score,
        }

    # ------------------------------------------------------------------
    # Dunder methods
    # ------------------------------------------------------------------

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Counterfactual):
            return NotImplemented
        return bool(np.allclose(self.data, other.data, atol=1e-6))

    def __repr__(self) -> str:
        return (
            f"Counterfactual(fitness={self.fitness:.4f}, "
            f"prox={self.proximity:.4f}, validity={self.validity:.4f}, "
            f"sparsity={self.sparsity}),"
            f"diversity={self.diversity:.4f}, shape_score={self.shape_score:.4f}, "
        )


# ---------------------------------------------------------------------------


class CounterfactualSet:
    """
    An ordered collection of :class:`Counterfactual` objects.

    Parameters
    ----------
    counterfactuals : list[Counterfactual]
        The CF candidates (may include invalid ones).
    query_instance : np.ndarray
        The original instance that was explained.
    model : callable
        The predictive model.
    """

    def __init__(
        self,
        counterfactuals: List[Counterfactual],
        query_instance: np.ndarray,
        model,
    ):
        self.counterfactuals = list(counterfactuals)
        self.query_instance = query_instance
        self.model = model

    # ------------------------------------------------------------------
    # Filtering & selection
    # ------------------------------------------------------------------

    def filter_valid(self) -> "CounterfactualSet":
        """Return a new set containing only CFs with finite fitness."""
        return CounterfactualSet(
            [cf for cf in self.counterfactuals if cf.is_valid()],
            self.query_instance,
            self.model,
        )

    def get_best(self, n: int = 5) -> "CounterfactualSet":
        """Return the *n* CFs with lowest fitness (best quality)."""
        sorted_cfs = sorted(
            [cf for cf in self.counterfactuals if cf.is_valid()],
            key=lambda c: c.fitness,
        )
        return CounterfactualSet(sorted_cfs[:n], self.query_instance, self.model)

    # ------------------------------------------------------------------
    # Export
    # ------------------------------------------------------------------

    def to_dataframe(
        self,
        feature_names: Optional[List[str]] = None,
        denorm_fn: Optional[Callable] = None,
        change_threshold: float = 1e-3,
        show_all: bool = False,
    ) -> pd.DataFrame:
        """
        Build a comparison table.

        * **Row 0** — query instance: all feature values + model prediction.
        * **Rows 1…** — each valid CF: only values that *changed* from the
          query instance are shown; unchanged features are ``"-"`` unless
          ``show_all=True``.

        Comparison is performed in **normalised space** (on the raw data
        arrays, before any denormalisation) so that the threshold is uniform
        and scale-independent.  Display values are in original scale when
        ``denorm_fn`` is provided.

        Parameters
        ----------
        feature_names : list[str], optional
            Column labels.  Defaults to ``f0, f1, …``.
        denorm_fn : callable, optional
            Maps a normalised ``np.ndarray`` back to original scale.
            Applied only for display, not for change detection.
        change_threshold : float
            Minimum absolute difference in normalised space for a feature
            to be considered changed (default ``1e-3``).
        show_all : bool
            When True, CF rows show all feature values (not just changed
            ones).  Useful for full comparison tables (default ``False``).
        """
        def _flatten(arr: np.ndarray) -> np.ndarray:
            return arr.flatten() if arr.ndim > 1 else arr

        # Flat normalised arrays (used for change detection)
        qi_norm = _flatten(self.query_instance.copy())

        # Flat display arrays (original scale if denorm_fn provided)
        if denorm_fn is not None:
            qi_display = _flatten(denorm_fn(self.query_instance.copy()))
        else:
            qi_display = qi_norm.copy()

        n_features = qi_norm.shape[0]
        if feature_names is None:
            feature_names = [f"f{i}" for i in range(n_features)]

        # Model prediction for the query instance
        qi_pred = float(np.squeeze(
            self.model(np.expand_dims(self.query_instance, 0))
        ))

        rows = []

        # ── Query instance row (all values shown) ────────────────────────
        qi_row = {
            name: round(float(v), 4)
            for name, v in zip(feature_names, qi_display)
        }
        qi_row["prediction"] = round(qi_pred, 4)
        rows.append(qi_row)

        # ── CF rows (only changed features shown) ────────────────────────
        seen: set = set()
        for cf in self.counterfactuals:
            if not cf.is_valid():
                continue

            cf_norm = _flatten(cf.data)
            # Deduplication in normalised space
            key = tuple(np.round(cf_norm, 4))
            if key in seen:
                continue
            seen.add(key)

            if denorm_fn is not None:
                cf_display = _flatten(denorm_fn(cf.data))
            else:
                cf_display = cf_norm.copy()

            row: dict = {}
            for name, qi_n, cf_n, cf_d in zip(
                feature_names, qi_norm, cf_norm, cf_display
            ):
                if not show_all and abs(float(qi_n) - float(cf_n)) < change_threshold:
                    row[name] = "-"
                else:
                    row[name] = round(float(cf_d), 4)

            row["prediction"] = round(float(np.squeeze(cf.prediction)), 4)
            rows.append(row)

        return pd.DataFrame(rows)

    # ------------------------------------------------------------------
    # Collection protocol
    # ------------------------------------------------------------------

    def __len__(self) -> int:
        return len(self.counterfactuals)

    def __iter__(self) -> Iterator[Counterfactual]:
        return iter(self.counterfactuals)

    def __getitem__(self, idx: int) -> Counterfactual:
        return self.counterfactuals[idx]

    def __repr__(self) -> str:
        valid = sum(1 for cf in self.counterfactuals if cf.is_valid())
        return f"CounterfactualSet(total={len(self)}, valid={valid})"
