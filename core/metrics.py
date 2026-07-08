"""
Evaluation metrics for counterfactual explanation quality.

``CFMetrics``   — static helpers that compute individual metric values.
``CFEvaluator`` — aggregates metrics over an entire CounterfactualSet and
                  provides stability analysis across different query instances.
"""

from __future__ import annotations

import numpy as np
from typing import List, Optional

from .counterfactual import Counterfactual, CounterfactualSet
from .problem import ProblemConfig


class CFMetrics:
    """
    Stateless helpers for computing per-CF quality metrics.

    All methods operate on already-constructed :class:`Counterfactual` objects,
    so the values stored on each instance are reused rather than recomputed.
    """

    @staticmethod
    def proximity(cf: Counterfactual) -> float:
        """Normalised L2 distance between CF and query instance."""
        return cf.proximity

    @staticmethod
    def validity(cf: Counterfactual) -> float:
        """Prediction-change magnitude in the desired direction."""
        return cf.validity

    @staticmethod
    def diversity(cf: Counterfactual) -> float:
        """Minimum L2 distance to any other candidate in the population."""
        return cf.diversity

    @staticmethod
    def sparsity(cf: Counterfactual) -> int:
        """Number of features that differ from the query instance by > 1e-6."""
        return cf.sparsity

    @staticmethod
    def fitness(cf: Counterfactual) -> float:
        """Combined optimisation objective: proximity / validity."""
        return cf.fitness

    @staticmethod
    def actionability(
        cf: Counterfactual, permitted_features: List[int]
    ) -> bool:
        """
        True when every change is confined to the permitted feature indices.

        ``permitted_features`` is a list of FEATURE indices (last axis of the
        input), not flat indices. For a (T, F) time-series flattened in C
        order, the feature for flat position ``i`` is ``i % F`` — earlier
        versions of this method iterated flat indices directly, so any change
        at timestep ≥ 1 automatically failed the check and the metric
        collapsed to 0 for every time-series CF.

        A feature is considered changed when its absolute deviation from the
        query instance exceeds 1e-6.
        """
        if not permitted_features:
            return True
        data = np.asarray(cf.data)
        query = np.asarray(cf.query_instance)
        n_features = data.shape[-1] if data.ndim >= 1 else 1
        qi_flat = query.flatten()
        cf_flat = data.flatten()
        permitted = set(int(p) for p in permitted_features)
        for i, (q, c) in enumerate(zip(qi_flat, cf_flat)):
            feature_idx = i % n_features if n_features > 0 else i
            if abs(q - c) > 1e-6 and feature_idx not in permitted:
                return False
        return True


class CFEvaluator:
    """
    Aggregates quality metrics over a :class:`CounterfactualSet`.

    Parameters
    ----------
    query_instance : np.ndarray
        The original instance being explained.
    population : list[Counterfactual]
        Full candidate population (used for diversity context).
    permitted_features : list[int]
        Flat indices of features the user allows to change.
    """

    def __init__(
        self,
        query_instance: np.ndarray,
        population: List[Counterfactual],
        permitted_features: Optional[List[int]] = None,
        step_mask: Optional[np.ndarray] = None,
    ):
        self.query_instance = query_instance
        self.population = population
        self.permitted_features = permitted_features or []
        # Optional boolean mask over timesteps (T,) selecting the REAL
        # measurements. When set (e.g. SOH zero-padded windows), all distance
        # metrics are computed on the real steps only, so the fake values a
        # generator may write into the padding region don't inflate them.
        self.step_mask = (
            np.asarray(step_mask, dtype=bool) if step_mask is not None else None
        )

    def _real(self, arr: np.ndarray) -> np.ndarray:
        """Restrict a (T, F) array to its real (non-padded) timesteps."""
        if self.step_mask is None:
            return np.asarray(arr)
        a = np.asarray(arr)
        if a.ndim >= 1 and a.shape[0] == self.step_mask.shape[0]:
            return a[self.step_mask]
        return a

    def _rms(self, a: np.ndarray, b: np.ndarray) -> float:
        """Per-element RMS distance between two (T, F) arrays, real steps only."""
        da = self._real(a) - self._real(b)
        size = float(da.size) if da.size else 1.0
        return float(np.linalg.norm(da) / np.sqrt(size))

    # ------------------------------------------------------------------

    def get_metrics(self, cf_set: CounterfactualSet) -> dict:
        """
        Compute aggregate metrics over a set of counterfactuals.

        Returns
        -------
        dict with keys:
            ``distance``       — mean proximity across all valid CFs
            ``implausibility`` — mean nearest distance from each valid CF to
                                 the reference real-data population
            ``actionability``  — number of CFs that only change permitted features
        """
        valid_cfs = [cf for cf in cf_set if cf.is_valid()]
        if not valid_cfs:
            return {"distance": np.inf, "implausibility": np.inf, "actionability": 0}

        if self.step_mask is not None:
            distance = float(np.mean(
                [self._rms(cf.data, self.query_instance) for cf in valid_cfs]
            ))
        else:
            distance = float(np.mean([CFMetrics.proximity(cf) for cf in valid_cfs]))

        if not self.population:
            implausibility = np.inf
        else:
            min_cf_distances = []
            for cf in valid_cfs:
                cf_data = np.asarray(cf.data)

                distances = []
                for other in self.population:
                    other_data = np.asarray(other.data if hasattr(other, "data") else other)
                    if other_data.shape != cf_data.shape:
                        continue
                    distances.append(self._rms(cf_data, other_data))

                if distances:
                    min_cf_distances.append(min(distances))

            implausibility = (
                float(np.mean(min_cf_distances)) if min_cf_distances else np.inf
            )
        actionability = sum(
            1 for cf in valid_cfs
            if CFMetrics.actionability(cf, self.permitted_features)
        )
        return {
            "distance": distance,
            "implausibility": implausibility,
            "actionability": actionability,
        }

    def instability(
        self,
        query_instance_2: np.ndarray,
        cf_set_1: CounterfactualSet,
        cf_set_2: CounterfactualSet,
    ) -> float:
        """
        Measure how stable CF generation is across two similar query instances.

        A score close to 0 means the method produces very similar CFs for
        similar queries (high stability).

        Parameters
        ----------
        query_instance_2 : np.ndarray
            A second (similar) query instance.
        cf_set_1 : CounterfactualSet
            CFs generated for ``self.query_instance``.
        cf_set_2 : CounterfactualSet
            CFs generated for ``query_instance_2``.
        """
        valid1 = [cf for cf in cf_set_1 if cf.is_valid()]
        valid2 = [cf for cf in cf_set_2 if cf.is_valid()]
        if not valid1 or not valid2:
            return np.inf

        # Per-element RMS (via _rms) so this scale matches dissimilarity /
        # implausibility, and so the real-steps mask (when set) excludes the
        # zero-padded region from the distances.
        #
        # Chamfer-style symmetric pairing: each cf in set1 to its nearest cf
        # in set2 and vice versa, then average both. Replaces the previous
        # index-based pairing (valid1[i] ↔ valid2[i]), which was arbitrary
        # because the two CF sets are independently generated.
        d1 = np.array([[self._rms(c1.data, c2.data)
                        for c2 in valid2] for c1 in valid1])
        chamfer_12 = float(d1.min(axis=1).mean()) if d1.size else 0.0
        chamfer_21 = float(d1.min(axis=0).mean()) if d1.size else 0.0
        avg_cf_dist = 0.5 * (chamfer_12 + chamfer_21)

        query_dist = self._rms(self.query_instance, query_instance_2) + 1e-9
        return avg_cf_dist / (1.0 + query_dist)
