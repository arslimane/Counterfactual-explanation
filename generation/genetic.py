"""
Genetic algorithm-based counterfactual generation — shape-aware enhanced version.

Selection strategies
--------------------
* ``"GENO-TOPSIS"`` — TOPSIS multi-criteria ranking on 5 objectives
  (validity, proximity, diversity, sparsity, **shape score**).
* ``"NSGA-II"``     — Pareto-front selection on the same 5 objectives.

Shape-aware enhancements
------------------------
* **Smooth crossover** — Hann-window cosine blending at swap boundaries
  eliminates C0 discontinuities  [smooth Heaviside approximation].
* **Frequency-domain mutation** — noise added only to low-frequency FFT
  components so mutations follow the signal's spectral envelope.
* **L1 soft-threshold on mutation delta** — structural sparsity; only
  meaningful amplitude changes survive  [Tibshirani 1996 proximal op].
* **Shape score in TOPSIS / NSGA-II** — shape preservation enters the
  multi-objective optimisation directly.

All enhancements use backward-compatible defaults. Tabular data (T=1)
automatically falls back to the original behaviour for every operation.
"""

from __future__ import annotations

import random
from typing import Dict, List, Optional, Tuple

import numpy as np

from core.counterfactual import Counterfactual, CounterfactualSet
from core.problem import ProblemConfig
from .base import CFGenerator
from .shape_utils import (
    cosine_blend,
    soft_threshold,
    shape_preservation_score,
    smooth_delta_gaussian,
)

# Default LASSO lambda used inside frequency mutation (module constant)
_MUTATION_SPARSITY_LAMBDA = 0.05

#inspected
class GeneticCFGenerator(CFGenerator):
    """
    Counterfactual generation via shape-aware genetic algorithms.

    Parameters
    ----------
    model : callable
        Predictive model (batch shape ``(N, T, F)``).
    problem_config : ProblemConfig
    total_cfs : int
    permitted_features : list[int], optional
    correlated_features : list[list[int]], optional
    validator : OntologyValidator | None, optional
    selection_method : str
        ``"GENO-TOPSIS"`` or ``"NSGA-II"``.
    weights : list[float]
        TOPSIS criterion weights ``[validity, proximity, diversity, sparsity, shape]``.
        Defaults to ``[0.5, 0.5, 0.1, 0.5, 0.3]``.
    max_iterations : int
    crossover_prob : float
    mutation_prob : float
    convergence_window : int
    convergence_tol : float
    use_smooth_crossover : bool
        Apply cosine blending at crossover boundaries (default True,
        auto-disabled for T=1).
    use_frequency_mutation : bool
        Mutate in FFT domain — noise only in low-freq components (default True,
        auto-disabled for T=1).
    freq_cutoff : float
        Fraction of Nyquist kept for frequency mutation (default 0.15).
    query_deviation_clip : float
        Max per-element deviation from the query (normalised space). 0 disables.
    min_shape_score : float
        Minimum shape-preservation score to keep a candidate (0 disables).
    """

    def __init__(
        self,
        model,
        problem_config: ProblemConfig,
        total_cfs: int = 5,
        permitted_features: Optional[List[int]] = None,
        correlated_features: Optional[List[List[int]]] = None,
        validator=None,
        selection_method: str = "GENO-TOPSIS",
        weights: Optional[List[float]] = None,
        max_iterations: int = 5000,
        crossover_prob: float = 0.8,
        mutation_prob: float = 0.2,
        convergence_window: int = 50,
        convergence_tol: float = 1e-6,
        # ── Shape-aware enhancements ──────────────────────────────────
        use_smooth_crossover: bool = True,
        use_frequency_mutation: bool = True,
        freq_cutoff: float = 0.15,
        smooth_output: bool = True,
        smooth_sigma: Optional[float] = None,
        query_deviation_clip: float = 0.0,
        min_shape_score: float = 0.2,
        value_bounds: Optional["tuple[float, float]"] = (0.0, 1.0),
        feature_bounds: Optional[Dict[int, "tuple[float, float]"]] = None,
    ):
        super().__init__(
            model=model,
            problem_config=problem_config,
            total_cfs=total_cfs,
            permitted_features=permitted_features,
            correlated_features=correlated_features,
            validator=validator,
            value_bounds=value_bounds,
            feature_bounds=feature_bounds,
        )
        if selection_method not in ("GENO-TOPSIS", "NSGA-II"):
            raise ValueError("selection_method must be 'GENO-TOPSIS' or 'NSGA-II'")
        self.selection_method = selection_method
        # 5-element weights: [validity, proximity, diversity, sparsity, shape]
        self.weights = weights or [0.5, 0.5, 0.1, 0.5, 0.3]
        self.max_iterations = max_iterations
        self.crossover_prob = crossover_prob
        self.mutation_prob = mutation_prob
        self.convergence_window = convergence_window
        self.convergence_tol = convergence_tol
        self.use_smooth_crossover = use_smooth_crossover
        self.use_frequency_mutation = use_frequency_mutation
        self.freq_cutoff = freq_cutoff
        self.smooth_output = smooth_output
        self.smooth_sigma = smooth_sigma
        self.query_deviation_clip = query_deviation_clip
        self.min_shape_score = min_shape_score

        # Map runtime knobs to ConstraintHints multiplier field names so
        # `_apply_hints()` can rescale them for one generate() call.
        # mutation_prob is clamped to [0, 1] by downstream random draws; we
        # only need to avoid negative/over-unity values after multiplication.
        self._HINT_KNOB_MAP = {
            "mutation_prob": "mutation_prob_mult",
            "freq_cutoff":   "freq_cutoff_mult",
        }

    # ------------------------------------------------------------------
    # Public entry point
    # ------------------------------------------------------------------
    def _apply_candidate_constraints(
        self,
        data: np.ndarray,
        query_instance: np.ndarray,
    ) -> np.ndarray:
        data = self._enforce_permitted_features(data, query_instance)
        data = self._apply_value_bounds(data)
        data = self._apply_query_deviation_clip(
            data, query_instance, self.query_deviation_clip
        )
        return self._freeze_padding(data, query_instance)

    def _ensure_shape_scores(
        self,
        population: List[Counterfactual],
        query_instance: np.ndarray,
    ) -> None:
        if query_instance.shape[0] <= 1:
            return
        for cf in population:
            if cf.shape_score == 1.0:
                cf.shape_score = shape_preservation_score(
                    query_instance, cf.data
                )

    def _filter_invalid_with_shape(
        self,
        population: List[Counterfactual],
        query_instance: np.ndarray,
    ) -> List[Counterfactual]:
        valid = [cf for cf in population if cf.is_valid()]
        if not valid:
            return []
        if self.min_shape_score <= 0 or query_instance.shape[0] <= 1:
            return valid
        self._ensure_shape_scores(valid, query_instance)
        filtered = [cf for cf in valid if cf.shape_score >= self.min_shape_score]
        return filtered if filtered else valid

   #inspected
    def generate(
        self,
        query_instance: np.ndarray,
        initial_population: Optional[np.ndarray] = None,
        constraint_hints=None,
        **kwargs,
    ) -> CounterfactualSet:
        """Run the genetic algorithm and return a :class:`CounterfactualSet`.

        Parameters
        ----------
        constraint_hints : ConstraintHints, optional
            Teaching signal from the ontology. When provided, rescales
            ``mutation_prob`` / ``freq_cutoff`` for this call only and
            applies ``feature_bounds`` via ``_enforce_permitted_features``.
        """
        with self._apply_hints(constraint_hints):
            pop_data = (
                initial_population
                if initial_population is not None
                else self._random_population(
                    query_instance, size=max(50, self.total_cfs * 5)
                )
            )
            # create a population of Counterfactual objects that respect permited features and bounds (if any)
            population = [
                self._wrap_counterfactual(
                    self._apply_candidate_constraints(d, query_instance),
                    query_instance,
                    [],
                )
                for d in pop_data
            ]
            self._ensure_shape_scores(population, query_instance)
            for cf in population:
                cf.update_diversity(population)

            if self.selection_method == "NSGA-II":
                final_pop, _ = self._nsga2(population, query_instance)
            else:
                final_pop, _ = self._geno_topsis(population, query_instance)

            if self.smooth_output:
                final_pop = self._smooth_population(final_pop, query_instance)

            return CounterfactualSet(final_pop, query_instance, self.model)

    # ------------------------------------------------------------------
    # GENO-TOPSIS loop
    # ------------------------------------------------------------------
    #inspected
    def _geno_topsis(
        self,
        population: List[Counterfactual],
        query_instance: np.ndarray,
    ) -> Tuple[List[Counterfactual], List[float]]:
        loss_history: List[float] = []
        confirmed_pool: List[Counterfactual] = []

        from core.progress import track
        try:
            for _ in track(range(self.max_iterations), label="genetic GENO-TOPSIS"):
                self._ensure_shape_scores(population, query_instance)
                selected = self._selection_topsis(population, query_instance)
                validated = self._validate_batch(selected, query_instance)
                for cf in validated:
                    if cf not in confirmed_pool:
                        confirmed_pool.append(cf)

                if len(confirmed_pool) >= self.total_cfs:
                    break

                parents = validated if validated else selected
                children = self._crossover(parents, query_instance)
                mutants = self._mutation(population, query_instance)

                population = self._filter_invalid_with_shape(
                    selected + children + mutants, query_instance
                )
                if not population:
                    break

                for cf in population:
                    cf.update_diversity(population)

                best_fitness = min(cf.fitness for cf in population)
                loss_history.append(best_fitness)

                if self._is_convergent(loss_history):
                    break

        except KeyboardInterrupt:
            pass

        result = confirmed_pool or self._filter_invalid_with_shape(
            population, query_instance
        )
        if result and self.min_shape_score > 0:
            result = self._filter_invalid_with_shape(result, query_instance)
        result.sort(key=lambda c: c.fitness - 0.2 * c.shape_score)
        return result[: self.total_cfs], loss_history

    # ------------------------------------------------------------------
    # NSGA-II loop
    # ------------------------------------------------------------------

    def _nsga2(
        self,
        population: List[Counterfactual],
        query_instance: np.ndarray,
    ) -> Tuple[List[Counterfactual], List[float]]:
        loss_history: List[float] = []
        confirmed_pool: List[Counterfactual] = []

        from core.progress import track
        try:
            for _ in track(range(self.max_iterations), label="nsga-ii"):
                self._ensure_shape_scores(population, query_instance)
                selected = self._custom_select_nsga2(
                    population, self.total_cfs * 2
                )
                validated = self._validate_batch(selected, query_instance)
                for cf in validated:
                    if cf not in confirmed_pool:
                        confirmed_pool.append(cf)

                if len(confirmed_pool) >= self.total_cfs:
                    break

                parents = validated if validated else selected
                children = self._crossover(parents, query_instance)
                mutants = self._mutation(population, query_instance)

                population = self._filter_invalid_with_shape(
                    selected + children + mutants, query_instance
                )
                if not population:
                    break

                for cf in population:
                    cf.update_diversity(population)

                best_fitness = min(cf.fitness for cf in population)
                loss_history.append(best_fitness)

                if self._is_convergent(loss_history):
                    break

        except KeyboardInterrupt:
            pass

        result = confirmed_pool or self._filter_invalid_with_shape(
            population, query_instance
        )
        if result and self.min_shape_score > 0:
            result = self._filter_invalid_with_shape(result, query_instance)
        result.sort(key=lambda c: c.fitness - 0.2 * c.shape_score)
        return result[: self.total_cfs], loss_history

    # ------------------------------------------------------------------
    # Selection — TOPSIS with shape as 5th criterion
    # ------------------------------------------------------------------
    #inspected
    def _selection_topsis(
        self,
        population: List[Counterfactual],
        query_instance: np.ndarray,
    ) -> List[Counterfactual]:
        """
        Rank candidates by TOPSIS on five objectives:
        validity (↑), proximity (↓), diversity (↑), sparsity (↓), shape (↑).
        """
        valid = [cf for cf in population if cf.is_valid()]
        if not valid:
            return population[: self.total_cfs*2]

        # Compute shape score for any candidate that doesn't have one yet
        self._ensure_shape_scores(valid, query_instance)
        if self.min_shape_score > 0 and query_instance.shape[0] > 1:
            filtered = [cf for cf in valid if cf.shape_score >= self.min_shape_score]
            if filtered:
                valid = filtered

        try:
            from topsispy import topsis  # type: ignore

            matrix = np.array(
                [
                    [
                        cf.validity,
                        cf.proximity,
                        cf.diversity,
                        cf.sparsity,
                        cf.shape_score,
                    ]
                    for cf in valid
                ]
            )
            # +1 = maximise, -1 = minimise
            signs = np.array([1, -1, 1, -1, 1])
            # Pad / trim weights to exactly 5 elements
            w = list(self.weights) + [0.3] * max(0, 5 - len(self.weights))
            weights = np.array(w[:5], dtype=float)
            weights /= weights.sum()

            ranked_indices = topsis(matrix, weights, signs)
            top_k = min(self.total_cfs, len(ranked_indices))
            return [valid[i] for i in ranked_indices[:top_k]]

        except Exception:
            valid.sort(key=lambda c: c.fitness - 0.2 * c.shape_score)
            return valid[: self.total_cfs]

    def _custom_select_nsga2(
        self,
        population: List[Counterfactual],
        k: int,
    ) -> List[Counterfactual]:
        """Select *k* individuals using non-dominated sorting."""
        fronts = self._sort_nondominated(population)
        result: List[Counterfactual] = []
        for front in fronts:
            if len(result) + len(front) <= k:
                result.extend(front)
            else:
                remaining = k - len(result)
                front.sort(key=lambda c: c.fitness - 0.2 * c.shape_score)
                result.extend(front[:remaining])
                break
        return result

    # ------------------------------------------------------------------
    # Pareto ranking — 5 objectives including shape
    # ------------------------------------------------------------------
    #inspected
    def _dominates(self, d1: Counterfactual, d2: Counterfactual) -> bool:
        """
        Return True when *d1* Pareto-dominates *d2* on five objectives.

        Objectives (all expressed as "lower is better" after sign flip):
          proximity (min), -validity (max→min), -diversity (max→min),
          sparsity (min), -shape_score (max→min).
        """
        o1 = (
            d1.proximity,
            -d1.validity,
            -d1.diversity,
            d1.sparsity,
            -d1.shape_score,
        )
        o2 = (
            d2.proximity,
            -d2.validity,
            -d2.diversity,
            d2.sparsity,
            -d2.shape_score,
        )
        return all(a <= b for a, b in zip(o1, o2)) and any(
            a < b for a, b in zip(o1, o2)
        )
#inspected
    def _sort_nondominated(
        self,
        individuals: List[Counterfactual],
    ) -> List[List[Counterfactual]]:
        """Fast non-dominated sorting (Deb et al. 2002)."""
        n = len(individuals)
        domination_count = [0] * n
        dominated_by: List[List[int]] = [[] for _ in range(n)]
        fronts: List[List[Counterfactual]] = [[]]

        for i in range(n):
            for j in range(n):
                if i == j:
                    continue
                if self._dominates(individuals[i], individuals[j]):
                    dominated_by[i].append(j) #j is dominated by i
                elif self._dominates(individuals[j], individuals[i]):
                    domination_count[i] += 1
            if domination_count[i] == 0:
                fronts[0].append(individuals[i])

        current_front_idx = 0
        while fronts[current_front_idx]:
            next_front: List[Counterfactual] = []
            for cf in fronts[current_front_idx]:
                idx = individuals.index(cf)
                for j in dominated_by[idx]:
                    domination_count[j] -= 1
                    if domination_count[j] == 0:
                        next_front.append(individuals[j])
            current_front_idx += 1
            fronts.append(next_front)

        return [f for f in fronts if f]

    # ------------------------------------------------------------------
    # Crossover — cosine-blended boundaries
    # ------------------------------------------------------------------

    def _crossover(
        self,
        population: List[Counterfactual],
        query_instance: np.ndarray,
    ) -> List[Counterfactual]:
        """
        Temporal crossover with optional Hann-window boundary blending.

        For time-series (T>1):
        1. Perform the standard hard contiguous-window swap (20% of T).
        2. If ``use_smooth_crossover``: apply ``cosine_blend()`` on an
           ``overlap = max(2, window//4)`` region at each boundary so the
           transition is C¹-continuous instead of a sharp cut.

        For tabular (T=1): standard feature-subset swap, unchanged.
        """
        if len(population) < 2:
            return []

        children: List[Counterfactual] = []

        for _ in range(len(population)):
            if random.random() >= self.crossover_prob:
                continue

            p1, p2 = random.sample(population, 2)
            d1 = p1.data.copy()
            d2 = p2.data.copy()

            T = d1.shape[0]
            F = d1.shape[-1]

            if T > 1:
                window = max(1, int(T * 0.2))
                t_start = random.randint(0, T - window)
                features_to_swap = self._pick_features(F)

                # Hard swap
                for f in features_to_swap:
                    d1[t_start : t_start + window, f], d2[t_start : t_start + window, f] = (
                        d2[t_start : t_start + window, f].copy(),
                        d1[t_start : t_start + window, f].copy(),
                    )

                # Cosine blending at boundaries
                if self.use_smooth_crossover:
                    overlap = max(2, window // 4)
                    for f in features_to_swap:
                        d1[:, f] = cosine_blend(
                            d1[:, f], p2.data[:, f], t_start, window, overlap
                        )
                        d2[:, f] = cosine_blend(
                            d2[:, f], p1.data[:, f], t_start, window, overlap
                        )
            else:
                # Tabular: swap random feature subset
                features_to_swap = self._pick_features(F)
                for f in features_to_swap:
                    d1[0, f], d2[0, f] = float(d2[0, f]), float(d1[0, f])

            for d in (d1, d2):
                d = self._apply_candidate_constraints(d, query_instance)
                cf = self._wrap_counterfactual(d, query_instance, population)
                # Assign shape score immediately
                cf.shape_score = shape_preservation_score(
                    query_instance, cf.data
                )
                children.append(cf)

        return children

    def _pick_features(self, n_features: int) -> List[int]:
        """Choose feature(s) to modify, respecting permitted and correlated sets."""
        pool = self.permitted_features if self.permitted_features else list(range(n_features))
        if not pool:
            return []
        f = random.choice(pool)
        for group in self.correlated_features:
            if f in group:
                return [g for g in group if g < n_features]
        return [f]

    # ------------------------------------------------------------------
    # Mutation — frequency-domain for time series
    # ------------------------------------------------------------------
    #inspected
    def _mutation(
        self,
        population: List[Counterfactual],
        query_instance: np.ndarray,
        n_mutants: int = 5,
    ) -> List[Counterfactual]:
        """
        Mutate candidates with shape-aware frequency-domain noise injection.

        **Time series (T > 1, use_frequency_mutation=True)**:
        1. Compute rfft of the chosen feature column.
        2. Add complex Gaussian noise only to the lowest ``floor(T*freq_cutoff)``
           frequency bins — ensuring mutations are smooth and follow the
           signal's dominant spectral components.
        3. irfft back to get the mutated feature.
        4. Apply L1 soft-threshold on the delta so only meaningful-amplitude
           changes survive (structural sparsity).

        **Tabular (T=1) or fallback**:
        Uniform noise on the feature value + soft-threshold.
        """
        if random.random() >= self.mutation_prob or not population:
            return []

        T = query_instance.shape[0]
        is_ts = T > 1
        use_freq = self.use_frequency_mutation and is_ts

        mutants: List[Counterfactual] = []
        sample = random.choices(population, k=min(n_mutants, len(population)))

        for cf in sample:
            d = cf.data.copy()
            F = d.shape[-1]
            pool = (
                self.permitted_features if self.permitted_features else list(range(F))
            )
            if not pool:
                continue

            f_idx = random.choice(pool)

            if use_freq:
                # Frequency-domain mutation — single chosen feature.
                col = d[:, f_idx].astype(np.float64)
                G = np.fft.rfft(col)  # convert to frequency domain
                n_low = max(1, int(len(G) * self.freq_cutoff))  # apply noise only to low-freq components
                # Add structured complex Gaussian noise to low-freq bins
                noise_real = np.random.randn(n_low) * 0.1
                noise_imag = np.random.randn(n_low) * 0.1
                G[:n_low] += noise_real + 1j * noise_imag
                mutated = np.fft.irfft(G, n=T).astype(np.float32)
                delta = mutated - d[:, f_idx]
                # L1 sparsity on the delta
                delta = soft_threshold(delta, _MUTATION_SPARSITY_LAMBDA).astype(np.float32)
                # Soft-threshold leaves sharp cliffs at every crossing of
                # +/-lambda in the otherwise-smooth IRFFT delta. One Gaussian
                # pass rounds those edges back to a spectrally-coherent
                # perturbation while preserving the sparsity intent (most
                # cells stay near zero).
                sigma_mut = max(2.0, T / 50.0)
                delta = smooth_delta_gaussian(delta, sigma=sigma_mut).astype(np.float32)
                d[:, f_idx] = self._apply_value_bounds(d[:, f_idx] + delta)
            else:
                # Tabular / fallback: uniform noise + soft-threshold
                noise = np.random.uniform(-0.2, 0.2, size=d[..., f_idx].shape)
                delta = soft_threshold(noise, _MUTATION_SPARSITY_LAMBDA)
                d[..., f_idx] = self._apply_value_bounds(d[..., f_idx] + delta)

            d = self._apply_candidate_constraints(d, query_instance)
            new_cf = self._wrap_counterfactual(d, query_instance, population)
            new_cf.shape_score = shape_preservation_score(
                query_instance, new_cf.data
            )
            mutants.append(new_cf)

        return mutants

    # ------------------------------------------------------------------
    # Filtering & convergence
    # ------------------------------------------------------------------

    def _filter_invalid(
        self, population: List[Counterfactual]
    ) -> List[Counterfactual]:
        return [cf for cf in population if cf.is_valid()]

    def _is_convergent(
        self,
        loss_history: List[float],
        tolerance: Optional[float] = None,
    ) -> bool:
        tol = tolerance if tolerance is not None else self.convergence_tol
        w = self.convergence_window
        if len(loss_history) < w:
            return False
        window = loss_history[-w:]
        return (max(window) - min(window)) < tol and all(v > 0.5 for v in window)

    # ------------------------------------------------------------------
    # Output smoothing — Gaussian filter on delta (q → cf)
    # ------------------------------------------------------------------

    def _smooth_population(
        self,
        population: List[Counterfactual],
        query_instance: np.ndarray,
    ) -> List[Counterfactual]:
        """Smooth each CF's delta from the query so the CF follows the query's
        shape. The smoothed CF replaces the raw one only when it stays valid;
        otherwise the original is kept.
        """
        T = query_instance.shape[0]
        if T <= 2 or not population:
            return population

        sigma = self.smooth_sigma if self.smooth_sigma is not None else max(2.0, T / 50.0)

        smoothed: List[Counterfactual] = []
        for cf in population:
            delta = cf.data - query_instance
            sm_delta = smooth_delta_gaussian(delta, sigma=sigma)
            new_data = (query_instance + sm_delta).astype(np.float32)
            new_data = self._apply_candidate_constraints(new_data, query_instance)

            new_cf = self._wrap_counterfactual(new_data, query_instance, population)
            new_cf.shape_score = shape_preservation_score(query_instance, new_cf.data)

            if new_cf.is_valid():
                smoothed.append(new_cf)
            else:
                smoothed.append(cf)
        return smoothed

    # ------------------------------------------------------------------
    # Population initialisation
    # ------------------------------------------------------------------
    #inspected
    def _random_population(
        self,
        query_instance: np.ndarray,
        size: int,
    ) -> np.ndarray:
        """Fallback initial population, used only when the caller does not
        supply ``initial_population`` (every use case currently passes a
        dataset slice, so this path is rare).

        Generated as ``query + N(0, (0.05 * std)^2)`` per feature so each
        candidate is a small perturbation around the query rather than a
        uniform random point with no relation to the input. This makes
        the genetic search start near the query and walk outward via
        crossover and mutation -- preserving the step-by-step minimal
        change semantics expected of a counterfactual.
        """
        # Per-feature std of the query (normalised space). For T == 1
        # there is no temporal variance, so fall back to a scale of 1.0.
        std = np.std(query_instance, axis=0, keepdims=True)
        std = np.where(std < 1e-8, 1.0, std).astype(np.float32)
        noise = (0.05 * std) * np.random.randn(
            size, *query_instance.shape
        ).astype(np.float32)
        pop = query_instance.astype(np.float32) + noise
        return self._apply_value_bounds(pop).astype(np.float32)
