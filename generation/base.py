"""
Abstract base class for all counterfactual generation methods.

Any new generation strategy only needs to:
1. Subclass ``CFGenerator``.
2. Implement the ``generate()`` method.
3. Call ``self._validate_batch()`` inside the generation loop to integrate
   optional ontology validation (validated CFs become parents for the next
   generation round).
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from contextlib import contextmanager
from typing import Dict, Iterator, List, Optional

import numpy as np

from core.counterfactual import Counterfactual, CounterfactualSet
from core.problem import ProblemConfig


class CFGenerator(ABC):
    """
    Abstract interface for counterfactual generation algorithms.

    Parameters
    ----------
    model : callable
        Predictive model that accepts batches of shape ``(N, T, F)``.
    problem_config : ProblemConfig
        Task type, direction, and decision threshold.
    total_cfs : int
        Target number of counterfactuals to return.
    permitted_features : list[int], optional
        Flat feature indices that may be modified.  Empty means all features
        are permitted.
    correlated_features : list[list[int]], optional
        Groups of feature indices that must change together.
    validator : OntologyValidator | None, optional
        When provided, each batch of candidates is injected into the ontology
        and only the ontology-selected subset is kept.  Those selected CFs also
        seed the next generation iteration.
    """

    def __init__(
        self,
        model,
        problem_config: ProblemConfig,
        total_cfs: int,
        permitted_features: Optional[List[int]] = None,
        correlated_features: Optional[List[List[int]]] = None,
        validator=None,
        value_bounds: Optional["tuple[float, float]"] = (0.0, 1.0),
        feature_bounds: Optional[Dict[int, "tuple[float, float]"]] = None,
    ):
        self.model = model
        self.problem_config = problem_config
        self.total_cfs = total_cfs
        self.permitted_features: List[int] = permitted_features or []
        self.correlated_features: List[List[int]] = correlated_features or []
        self.validator = validator  # OntologyValidator | None
        # Default (0, 1) matches min-max normalised use cases. Pass None to
        # disable global clipping (e.g. xquality, which uses z-score).
        self.value_bounds = value_bounds
        # Hard, always-applied per-feature clamps (e.g. "RMS feature i in
        # normalised space must be >= (0 - mean_i)/std_i because RMS is
        # physically non-negative"). Caller sets at construction.
        self._fixed_feature_bounds: Optional[Dict[int, "tuple[float, float]"]] = (
            dict(feature_bounds) if feature_bounds else None
        )
        # Set transiently by `_apply_hints()` during one generate() call.
        # Read by `_enforce_permitted_features` when its own argument is None,
        # then merged with `_fixed_feature_bounds` (active wins per key).
        self._active_feature_bounds: Optional[Dict[int, "tuple[float, float]"]] = None

    # ------------------------------------------------------------------
    # Abstract entry point
    # ------------------------------------------------------------------

    @abstractmethod
    def generate(
        self,
        query_instance: np.ndarray,
        initial_population: Optional[np.ndarray] = None,
        **kwargs,
    ) -> CounterfactualSet:
        """
        Generate counterfactuals for *query_instance*.

        Parameters
        ----------
        query_instance : np.ndarray
            Normalised input to explain (shape ``(T, F)`` or ``(1, F)``).
        initial_population : np.ndarray, optional
            Seed candidates (shape ``(N, T, F)``).  When ``None``, the
            subclass is responsible for initialising the population.
        **kwargs
            Method-specific hyper-parameters.

        Returns
        -------
        CounterfactualSet
            Contains all discovered CFs, including invalid ones so that the
            caller can inspect the full search history if needed.
        """
        ...

    # ------------------------------------------------------------------
    # Shared utilities available to all subclasses
    # ------------------------------------------------------------------

    def _validate_batch(
        self,
        candidates: List[Counterfactual],
        query_instance: np.ndarray,
    ) -> List[Counterfactual]:
        """
        Filter a batch of candidates through the ontology (if configured).

        If no validator is attached, all candidates with finite fitness are
        returned.  Selected CFs are intended to be used *both* as the accepted
        output *and* as seed parents for the next iteration.

        Parameters
        ----------
        candidates : list[Counterfactual]
            Raw batch from the current generation step.
        query_instance : np.ndarray
            The original instance (passed to the validator for context).

        Returns
        -------
        list[Counterfactual]
            Ontology-selected CFs, or simply the valid CFs when no validator.
        """
        if self.validator is not None:
            return self.validator.validate(candidates, query_instance)
        return [c for c in candidates if c.is_valid()]
    #inspected
    def _enforce_permitted_features(
        self,
        candidate_data: np.ndarray,
        query_instance: np.ndarray,
        feature_bounds: Optional[Dict[int, "tuple[float, float]"]] = None,
    ) -> np.ndarray:
        """
        Reset non-permitted features back to their original values, and
        optionally clamp permitted features to ``feature_bounds[f] = (lo, hi)``.

        Parameters
        ----------
        candidate_data : np.ndarray
            Shape ``(T, F)`` — the candidate after generation / mutation.
        query_instance : np.ndarray
            Shape ``(T, F)`` — the original instance.
        feature_bounds : dict[int, (float, float)], optional
            Hard per-feature clamps (normalised space). Flows in from
            ontology constraint hints — a Family-B datasheet violation
            can pin a feature into a safe sub-range.

        Returns
        -------
        np.ndarray
            Modified candidate with forbidden features restored and bounds
            (if provided) applied.
        """
        # Merge sources of bounds: explicit arg > ontology hints > fixed.
        # Per-key precedence: hints override fixed; explicit arg overrides both.
        if feature_bounds is None:
            merged: Dict[int, "tuple[float, float]"] = {}
            if self._fixed_feature_bounds:
                merged.update(self._fixed_feature_bounds)
            if self._active_feature_bounds:
                merged.update(self._active_feature_bounds)
            feature_bounds = merged or None
        if not self.permitted_features and not feature_bounds:
            return candidate_data
        result = candidate_data.copy()
        n_features = candidate_data.shape[-1]
        if self.permitted_features:
            for f_idx in range(n_features):
                if f_idx not in self.permitted_features:
                    result[..., f_idx] = query_instance[..., f_idx]
        if feature_bounds:
            for f_idx, (lo, hi) in feature_bounds.items():
                if 0 <= f_idx < n_features:
                    result[..., f_idx] = np.clip(result[..., f_idx], lo, hi)
        return result

    def _apply_value_bounds(self, data: np.ndarray) -> np.ndarray:
        """Clip *data* to ``self.value_bounds`` if set, else return as-is.

        Use this instead of a hardcoded ``np.clip(x, 0.0, 1.0)`` so the same
        generator works for min-max ([0, 1]) and z-score (unbounded) data.
        """
        if self.value_bounds is None:
            return data
        lo, hi = self.value_bounds
        return np.clip(data, lo, hi)

    def _apply_query_deviation_clip(
        self,
        candidate_data: np.ndarray,
        query_instance: np.ndarray,
        deviation: Optional[float],
    ) -> np.ndarray:
        """
        Clamp candidate values to a symmetric tube around the query instance.

        Parameters
        ----------
        candidate_data : np.ndarray
            Candidate array in normalised space (shape (T, F)).
        query_instance : np.ndarray
            Original instance (shape (T, F)).
        deviation : float, optional
            Maximum absolute deviation allowed per element. Values <= 0
            disable the clamp.

        Returns
        -------
        np.ndarray
            Clamped candidate data.
        """
        if deviation is None or deviation <= 0:
            return candidate_data
        delta = candidate_data - query_instance
        return query_instance + deviation * np.tanh(delta / deviation)

    @contextmanager
    def _apply_hints(self, hints) -> "Iterator[None]":
        """Temporarily override generator knobs from a ``ConstraintHints``.

        Multiplies each attribute listed in ``_HINT_KNOB_MAP`` (subclass-
        defined) by the matching multiplier on *hints*, clamps to a safe
        minimum (``1e-6``), exposes ``feature_bounds`` via
        ``self._active_feature_bounds``, and restores everything on exit.

        Subclasses set ``_HINT_KNOB_MAP = {attr_name: hint_mult_attr}`` in
        ``__init__`` (or as a class attribute) to opt in. Empty map = no-op.
        """
        if hints is None:
            yield
            return

        knob_map: Dict[str, str] = getattr(self, "_HINT_KNOB_MAP", {})
        saved: Dict[str, float] = {}
        for attr, mult_attr in knob_map.items():
            if hasattr(self, attr) and hasattr(hints, mult_attr):
                saved[attr] = getattr(self, attr)
                new_val = max(1e-6, float(saved[attr]) * float(getattr(hints, mult_attr)))
                setattr(self, attr, new_val)

        saved_bounds = self._active_feature_bounds
        fb = getattr(hints, "feature_bounds", None)
        if fb:
            self._active_feature_bounds = dict(fb)

        try:
            yield
        finally:
            for attr, val in saved.items():
                setattr(self, attr, val)
            self._active_feature_bounds = saved_bounds

    # Boolean (T,) mask of time steps that must keep the query's values (the
    # zero padding of variable-length windows). Set by the caller; None = none.
    frozen_steps: Optional[np.ndarray] = None

    def _freeze_padding(self, data: np.ndarray, query_instance: np.ndarray) -> np.ndarray:
        """Reset the frozen (padded) time steps of *data* to the query's values."""
        fz = self.frozen_steps
        if fz is None or data.ndim < 2 or data.shape[-2] != len(fz) or not fz.any():
            return data
        out = np.array(data, copy=True)
        out[..., fz, :] = query_instance[fz, :]
        return out

    def _wrap_counterfactual(
        self,
        data: np.ndarray,
        query_instance: np.ndarray,
        population: List[Counterfactual],
    ) -> Counterfactual:
        """Convenience wrapper to construct a :class:`Counterfactual`."""
        data = self._freeze_padding(data, query_instance)
        return Counterfactual(
            data=data,
            query_instance=query_instance,
            model=self.model,
            problem_config=self.problem_config,
            population=population,
        )
