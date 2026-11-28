"""
Gradient-based counterfactual generation — shape-aware enhanced version.

Algorithm per iteration
-----------------------
1. Pick a parent: query instance (default) or a confirmed CF (refinement).
2. Run n_inner_steps successive gradient steps from that parent.
   Each step:
   a. GradientTape → raw gradient.
   b. Adaptive normalisation (RMSProp-style, per feature).
   c. Low-pass FFT filter of gradient  [Parseval's theorem].
   d. Gaussian smoothing with AUTO sigma = max(3, T/50)  [temporal coherence].
   e. Trend alignment: amplify delta components that agree with the query's
      local slope; dampen those that oppose it  [Papoulis 1977 — matched filter].
   f. Build delta = direction * noise_level * noise_scale * aligned_grad * std.
      Noise is structured: filtered to same bandwidth as the gradient so it
      cannot introduce higher frequencies than the signal already contains.
   g. Filter the whole delta (not just the gradient) for a final spectral cap.
   h. L1 soft-threshold for sparsity.
   i. Direct addition; optional shape-blend anchors output to query.
3. Savitzky-Golay final polish.
4. Validate direction constraint; compute shape_preservation_score.

Backward compatibility
----------------------
All new parameters have defaults that preserve the previous behaviour for
tabular data (T == 1): every frequency-domain, smoothing, and trend-alignment
operation is automatically skipped when T == 1.
"""

from __future__ import annotations

import random
from contextlib import contextmanager
from typing import Any, Dict, List, Optional, Tuple

import numpy as np

from core.counterfactual import Counterfactual, CounterfactualSet
from core.problem import ProblemConfig
from .base import CFGenerator
from .shape_utils import (
    frequency_filter_gradient,
    apply_frequency_perturbation,
    smooth_delta_gaussian,
    soft_threshold,
    shape_preservation_score,
)


class GradientCFGenerator(CFGenerator):
    """
    Gradient perturbation-based counterfactual generation.

    Shape-aware enhancements
    ------------------------
    * **Query-anchored starts**: generation begins at the query instance
      (not a random population member) so the CF walks smoothly away from
      the original rather than jumping to a distant seed.
    * **Multi-step inner loop** (``n_inner_steps``): each outer iteration runs
      several successive gradient steps, accumulating a coherent perturbation
      direction instead of a single noisy step.
    * **Auto-scaled Gaussian sigma**: ``σ = max(3, T/50)`` so for T=1 500 the
      kernel spans ~30 samples — enough to suppress single-step spikes.
    * **Structured noise**: the stochastic component is filtered to the same
      low-frequency band as the gradient, preventing the noise from reintroducing
      high-frequency content that the gradient filter removed.
    * **Trend alignment** (``trend_align_beta``): delta components that agree with
      the query's local slope are amplified; those that oppose it are damped.
      This keeps the CF rising where the query rises and falling where it falls.
    * **Delta-level FFT cap**: the entire delta (gradient × noise) is filtered
      once more before being applied, acting as a hard spectral ceiling.
    * **Shape blend** (``shape_blend``): a small fraction of the query is mixed
      back into each candidate, acting as a soft anchor that prevents the CF
      from drifting into implausible spectral territory.
    * **Adaptive step** (RMSProp): per-feature learning rate stabilises training.
    * **L1 soft-thresholding**: produces truly sparse perturbations.
    * **Shape score**: DTW + derivative-penalty composite used as a tie-breaker.

    Parameters
    ----------
    model : callable
        Differentiable model; tf.GradientTape is used for Keras/TF models.
        PyTorch models require the ``xquality_wrapper`` pattern (manual backward).
    problem_config : ProblemConfig
    total_cfs : int
    permitted_features : list[int], optional
    correlated_features : list[list[int]], optional
    validator : OntologyValidator | None, optional
    noise_level : float
        Global perturbation scale (default 0.1).
    max_iterations : int
    smooth : bool
        Savitzky-Golay final polish (default True; auto-off for T=1).
    smooth_window : int
    smooth_poly : int
    validity_threshold : float
    use_frequency_domain : bool
        Low-pass gradient/delta filtering (default True; auto-off for T=1).
    freq_cutoff : float
        Fraction of Nyquist retained (default 0.10 → bottom 10 %).
    sparsity_lambda : float
        L1 soft-threshold coefficient; 0 disables (default 0.02).
    smooth_sigma : float
        Gaussian σ for gradient smoothing. 0 = auto: max(3, T/50).
        Auto is strongly recommended for long sequences.
    use_adaptive_step : bool
        RMSProp-style per-feature normalisation (default True).
    n_inner_steps : int
        Gradient steps per outer iteration (default 3). Higher = smoother CFs
        but more model evaluations.
    shape_blend : float
        Fraction of query blended back into each inner step output (default 0.08).
        Acts as a soft shape anchor. Set to 0 to disable.
    trend_align_beta : float
        Trend-alignment strength (default 0.4). 0 disables alignment.
    """

    def __init__(
        self,
        model,
        problem_config: ProblemConfig,
        total_cfs: int = 5,
        permitted_features: Optional[List[int]] = None,
        correlated_features: Optional[List[List[int]]] = None,
        validator=None,
        noise_level: float = 0.1,
        max_iterations: int = 100,
        smooth: bool = True,
        smooth_window: int = 5,
        smooth_poly: int = 2,
        validity_threshold: float = 0.01,
        # ── spectral / smoothness controls ────────────────────────────
        use_frequency_domain: bool = True,
        freq_cutoff: float = 0.05,
        sparsity_lambda: float = 0.02,
        smooth_sigma: float = 0.0,        # 0 = auto: max(3, T/50)
        use_adaptive_step: bool = True,
        # ── new shape-aware controls ───────────────────────────────────
        n_inner_steps: int = 3,
        shape_blend: float = 0.1,
        trend_align_beta: float = 0.4,
        step_delta_clip: float = 0.05,
        structured_noise_weight: float = 0.03,
        query_deviation_clip: float = 0.10,
        value_bounds: Optional["tuple[float, float]"] = (0.0, 1.0),
        feature_bounds: Optional[Dict[int, "tuple[float, float]"]] = None,
        # When the query is nearly constant on one or more features, the
        # per-feature std collapses to ~0 and `delta = noise * std * grad`
        # vanishes regardless of noise_level. This floor keeps the
        # perturbation alive on low-variance queries.
        std_floor: float = 1e-8,
        # ── ablation switches (defaults keep the published behaviour) ──
        # use_gaussian_smoothing=False skips both Gaussian passes (gradient
        # step 4 and delta polish 8b); use_query_matched_noise=False replaces
        # the phase-randomised query spectrum by white Gaussian noise.
        use_gaussian_smoothing: bool = True,
        use_query_matched_noise: bool = True,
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
        self.noise_level        = noise_level
        self.max_iterations     = max_iterations
        self.smooth             = smooth
        self.smooth_window      = smooth_window
        self.smooth_poly        = smooth_poly
        self.validity_threshold = validity_threshold
        self.use_frequency_domain = use_frequency_domain
        self.freq_cutoff        = freq_cutoff
        self.sparsity_lambda    = sparsity_lambda
        self.smooth_sigma       = smooth_sigma
        self.use_adaptive_step  = use_adaptive_step
        self.n_inner_steps      = n_inner_steps
        self.shape_blend        = shape_blend
        self.trend_align_beta   = trend_align_beta
        self.step_delta_clip    = step_delta_clip
        self.structured_noise_weight = structured_noise_weight
        self.query_deviation_clip = query_deviation_clip
        self.std_floor = float(std_floor)
        self.use_gaussian_smoothing = bool(use_gaussian_smoothing)
        self.use_query_matched_noise = bool(use_query_matched_noise)

        # Map runtime knobs to ConstraintHints multiplier field names so
        # `_apply_hints()` can rescale them for one generate() call.
        self._HINT_KNOB_MAP = {
            "noise_level":      "noise_scale_mult",
            "sparsity_lambda":  "sparsity_lambda_mult",
            "shape_blend":      "shape_blend_mult",
            "trend_align_beta": "trend_align_mult",
            "freq_cutoff":      "freq_cutoff_mult",
            "structured_noise_weight": "structured_noise_mult"
        }

        # RMSProp accumulator — initialised lazily in generate()
        self._grad_sq_accum: Optional[np.ndarray] = None

    # ------------------------------------------------------------------
    # Public entry point
    # ------------------------------------------------------------------

    def generate(
        self,
        query_instance: np.ndarray,
        initial_population: Optional[np.ndarray] = None,
        constraint_hints=None,
        **kwargs,
    ) -> CounterfactualSet:
        """
        Generate shape-aware counterfactuals for *query_instance*.

        Parameters
        ----------
        query_instance : np.ndarray
            Normalised input, shape (T, F) or (1, F) for tabular.
        initial_population : np.ndarray, optional
            Seed candidates, shape (N, T, F).  Used for occasional
            refinement starts; the primary start point is the query.
        constraint_hints : ConstraintHints, optional
            Teaching signal from the ontology. When provided, rescales
            noise / sparsity / shape / trend / freq_cutoff knobs for this
            call only (restored on return) and applies any
            ``feature_bounds`` via ``_enforce_permitted_features``.
        """
        with self._apply_hints(constraint_hints):
            return self._generate_core(query_instance, initial_population)

    def _generate_core(
        self,
        query_instance: np.ndarray,
        initial_population: Optional[np.ndarray],
    ) -> CounterfactualSet:
        T = query_instance.shape[0]
        is_timeseries = T > 1

        use_freq         = self.use_frequency_domain and is_timeseries
        use_smooth_final = self.smooth and is_timeseries
        # For very long sequences, limit inner steps to avoid excessive forward
        # passes (each inner step = 1 analytic or 2×F numerical forward passes).
        # T=37500 with n_inner=3 and F=3 numerical = 3×7 = 21 forward passes/iter.
        n_inner = self.n_inner_steps if T <= 5000 else 1

        if initial_population is not None:
            pop_data = initial_population
        else:
            n_seed = max(10, self.total_cfs * 2)
            # Uniform [0, 1) seed only makes sense for min-max data. For other
            # ranges (z-score, custom bounds) anchor the seed to the query.
            if self.value_bounds == (0.0, 1.0):
                pop_data = np.random.rand(n_seed, *query_instance.shape).astype(np.float32)
            else:
                std = np.std(query_instance, axis=0, keepdims=True)
                std = np.where(std < 1e-8, 1.0, std).astype(np.float32)
                noise = (0.05 * std) * np.random.randn(
                    n_seed, *query_instance.shape
                ).astype(np.float32)
                pop_data = (query_instance.astype(np.float32) + noise).astype(np.float32)
                pop_data = self._apply_value_bounds(pop_data)

        # Initialise RMSProp accumulator
        self._grad_sq_accum = np.full(
            query_instance.shape, 1e-4, dtype=np.float64
        )

        confirmed_pool: List[Counterfactual] = []
        all_candidates: List[Counterfactual] = []
        population:     List[Counterfactual] = []

        noise_scale = self._compute_noise_scale(query_instance) # compute the percentage of change the the query show per feature, used to scale the noise level per feature.

        from core.progress import track
        for iteration in track(range(self.max_iterations), label="gradient"):
            if len(confirmed_pool) >= self.total_cfs:
                break

            # ── Parent selection ─────────────────────────────────────────
            # Primary: start from the query (guaranteed smooth start).
            # Secondary (35 % chance): refine a confirmed CF to improve it.
            # Fallback: seed from initial population when no CFs yet found
            # and stochastic diversity is needed.
            if confirmed_pool and random.random() < 0.35 and iteration > 2:
                parent_data = random.choice(confirmed_pool).data.copy()
            else:
                parent_data = query_instance.copy()

            # ── Inner gradient descent loop ───────────────────────────────
            # Multiple steps from the same starting point accumulate a
            # coherent, smooth perturbation rather than a single noisy jump.
            current = parent_data
            for _inner in range(n_inner):
                current, _ = self._gradient_step_enhanced(
                    current, query_instance, noise_scale, use_freq=use_freq,
                )
                current = self._freeze_padding(current, query_instance)

            perturbed = current

            # Final Savitzky-Golay polish
            if use_smooth_final:
                perturbed = self._smooth(perturbed)

            perturbed = self._apply_value_bounds(perturbed)
            perturbed = self._enforce_permitted_features(perturbed, query_instance)
            perturbed = self._apply_query_deviation_clip(
                perturbed, query_instance, self.query_deviation_clip
            )

            candidate = self._wrap_counterfactual(perturbed, query_instance, population)
            all_candidates.append(candidate)

            if candidate.validity < self.validity_threshold:
                continue

            # Shape score used as tie-breaker in ranking
            candidate.shape_score = shape_preservation_score(
                query_instance, candidate.data
            )

            batch_accepted = self._validate_batch([candidate], query_instance)
            for cf in batch_accepted:
                if cf not in confirmed_pool:
                    confirmed_pool.append(cf)
                    population.append(cf)
                    for c in confirmed_pool:
                        c.update_diversity(confirmed_pool)

        # Fall back to all valid candidates if confirmed pool is empty
        result = confirmed_pool if confirmed_pool else [
            c for c in all_candidates if c.is_valid()
        ]

        # Rank: higher fitness and higher shape score both preferred
        result.sort(key=lambda c: c.fitness - 0.2 * c.shape_score)
        return CounterfactualSet(result[: self.total_cfs], query_instance, self.model)

    # ------------------------------------------------------------------
    # Enhanced gradient step
    # ------------------------------------------------------------------

    def _gradient_step_enhanced(
        self,
        data: np.ndarray,
        query_instance: np.ndarray,
        noise_scale: np.ndarray,
        use_freq: bool = True,
    ) -> Tuple[np.ndarray, np.ndarray]:
        """
        One shape-aware gradient perturbation step.

        Steps
        -----
        1. GradientTape → raw gradient w.r.t. model output.
        2. RMSProp adaptive normalisation (or min-max fallback).
        3. Low-pass FFT filter of gradient (spectral cap on gradient).
        4. Gaussian smoothing with auto σ = max(3, T/50).
        5. Trend alignment: amplify/dampen gradient where it agrees/disagrees
           with the query's local slope direction.
        6. Construct delta from smoothed, aligned gradient × structured noise.
           Structured noise is FFT-filtered to the same bandwidth — it cannot
           reintroduce frequencies that step 3 already removed.
        7. Filter the *whole* delta in FFT domain (second spectral cap).
        8. L1 soft-threshold for sparsity.
        9. Add delta to data.
        10. Shape blend: mix a small fraction of the query back in.

        Returns
        -------
        perturbed : np.ndarray  shape (T, F)
        processed_grad : np.ndarray  shape (T, F)  (for diagnostics)
        """
        try:
            import tensorflow as tf
        except ImportError as exc:
            raise ImportError(
                "TensorFlow is required for GradientCFGenerator."
            ) from exc

        T = data.shape[0]
        is_ts = T > 1

        # Auto-compute Gaussian σ: for T=1500 → σ=30 (smooth over 60 samples)
        sigma = (
            self.smooth_sigma
            if self.smooth_sigma > 0
            else (max(3.0, T / 50.0) if is_ts else 0.0)
        )
        if not self.use_gaussian_smoothing:
            sigma = 0.0

        # ── 1. Gradient (analytic via GradientTape, or numerical fallback) ──
        raw_grad = self._compute_gradient(data)
        if raw_grad is None:
            return data, np.zeros_like(data)

        # ── 2. Adaptive normalisation with sign preservation ────────────
        if self.use_adaptive_step and is_ts:
            self._grad_sq_accum = (
                0.9 * self._grad_sq_accum + 0.1 * raw_grad ** 2
            )
            adapted_grad = raw_grad / np.sqrt(self._grad_sq_accum + 1e-8)
            # Keep gradient sign; scale by per-feature max absolute value.
            feat_scale = np.max(np.abs(adapted_grad), axis=0, keepdims=True)
            adapted_grad = adapted_grad / (feat_scale + 1e-8)
        else:
            feat_scale = np.max(np.abs(raw_grad), axis=0, keepdims=True)
            adapted_grad = raw_grad / (feat_scale + 1e-8)

        # ── 3. Low-pass FFT filter on gradient ────────────────────────
        if use_freq:
            filtered_grad = frequency_filter_gradient(
                adapted_grad.astype(np.float32), self.freq_cutoff
            ).astype(np.float64)
        else:
            filtered_grad = adapted_grad

        # ── 4. Gaussian temporal smoothing with auto sigma ─────────────
        if is_ts and sigma > 0:
            smooth_grad = smooth_delta_gaussian(
                filtered_grad.astype(np.float32), sigma
            ).astype(np.float64)
        else:
            smooth_grad = filtered_grad

        # ── 5. Trend alignment ─────────────────────────────────────────
        # The query's local slope is the reference shape.  Delta components
        # that follow the slope are amplified; those that oppose it are damped.
        # This biases the perturbation to move in directions the signal
        # already moves — preserving peaks, troughs, and gradual trends.
        if is_ts and self.trend_align_beta > 0:
            pre_trend = smooth_grad.copy()
            q_slope = np.diff(
                query_instance.astype(np.float64),
                axis=0,
                prepend=query_instance[:1].astype(np.float64),
            )  # (T, F)
            trend_dir = np.sign(q_slope)
            direction_sign = 1.0 if self.problem_config.direction == "greater" else -1.0
            # Compare sign of (direction * smooth_grad) with trend direction
            effective_sign = np.sign(direction_sign * smooth_grad)
            agrees = (effective_sign == trend_dir).astype(np.float64)
            # agrees=1 → factor = 1 + beta; agrees=0 → factor = 1 - beta
            trend_factor = 1.0 + self.trend_align_beta * (2.0 * agrees - 1.0)
            smooth_grad = smooth_grad * trend_factor
            max_abs = np.max(np.abs(pre_trend), axis=0, keepdims=True)
            smooth_grad = np.clip(smooth_grad, -max_abs, max_abs)

        # ── 6. Build delta with query-matched spectral noise ──────────
        # Instead of generic filtered Gaussian noise, randomise the *phases*
        # of the query's own FFT spectrum.  The result has the same amplitude
        # spectrum (same peaks, troughs, periodicities) as the query but with
        # a randomised temporal arrangement — so it "looks like" the query
        # rather than arbitrary smooth wiggles.
        std = np.std(query_instance, axis=0, keepdims=True).astype(np.float64)
        # Per-feature std floor so nearly-constant features still receive a
        # meaningful perturbation (otherwise delta collapses to ~0 on
        # low-variance queries — see `std_floor` constructor arg).
        std = np.maximum(std, float(self.std_floor)) + 1e-8
        direction = 1.0 if self.problem_config.direction == "greater" else -1.0

        if is_ts and use_freq and self.use_query_matched_noise:
            structured_noise = self._query_matched_noise(
                query_instance, T, self.freq_cutoff, sigma
            )
        else:
            structured_noise = np.random.randn(*data.shape).astype(np.float64)

        delta = (
            direction
            * self.noise_level
            * noise_scale.astype(np.float64)
            * smooth_grad
            * std
            +(structured_noise*self.noise_level*std*self.structured_noise_weight*noise_scale.astype(np.float64))
        )

        # ── 7. Filter the full delta (hard spectral ceiling) ───────────
        # Even after filtering the gradient, the product gradient×noise_scale×std
        # may have been modulated in a way that reintroduces higher harmonics.
        # A second filter on the complete delta removes those residuals.
        if use_freq:
            delta = frequency_filter_gradient(
                delta.astype(np.float32), self.freq_cutoff
            ).astype(np.float64)

        # ── 8. L1 soft-threshold for sparsity ─────────────────────────
        if self.sparsity_lambda > 0:
            lam = self.sparsity_lambda * self.noise_level
            delta = soft_threshold(delta, lam)

        # ── 8b. Final Gaussian polish on the assembled delta ───────────
        # Trend alignment (step 5) multiplies the gradient by a piecewise
        # (1+/-beta) factor that jumps discretely at every sign-change of
        # the query's local slope, re-introducing high-frequency content.
        # Soft-threshold can leave narrow ridges and the structured-noise
        # term can leak frequencies the gradient filter already removed.
        # One Gaussian pass at the same sigma used on the gradient
        # guarantees the delta is no rougher than the filtered gradient.
        if is_ts and sigma > 0:
            delta = smooth_delta_gaussian(
                delta.astype(np.float32), sigma
            ).astype(np.float64)

        # ── 9. Apply delta ─────────────────────────────────────────────
        perturbed = (data.astype(np.float64) + delta).astype(np.float32)

        # Limit per-step movement to avoid runaway jagged trajectories.
        if is_ts and self.step_delta_clip > 0:
            perturbed = np.clip(
                perturbed,
                data.astype(np.float32) - self.step_delta_clip,
                data.astype(np.float32) + self.step_delta_clip,
            )

        # ── 10. Shape blend (soft anchor to query) ─────────────────────
        # Mix a small fraction of the query back in.  This prevents the CF
        # from drifting into spectral territory far from the original signal
        # without significantly reducing the prediction change.
        if is_ts and self.shape_blend > 0:
            perturbed = (
                (1.0 - self.shape_blend) * perturbed.astype(np.float64)
                + self.shape_blend * query_instance.astype(np.float64)
            ).astype(np.float32)

        # Keep final candidate in a bounded tube around the original query.
        # This prevents long iterative runs from drifting into mixed, implausible
        # trajectories even when each per-step delta is clipped.
        if is_ts and self.query_deviation_clip > 0:
            perturbed = np.clip(
                perturbed,
                query_instance.astype(np.float32) - self.query_deviation_clip,
                query_instance.astype(np.float32) + self.query_deviation_clip,
            )

        return perturbed, smooth_grad.astype(np.float32)

    # ------------------------------------------------------------------
    # Query-matched spectral noise
    # ------------------------------------------------------------------

    def _query_matched_noise(
        self,
        query: np.ndarray,
        T: int,
        cutoff: float,
        sigma: float,
    ) -> np.ndarray:
        """
        Generate noise whose frequency amplitude profile matches the query.

        Algorithm
        ---------
        1. Compute rfft(query[:, f]) per feature → complex spectrum Q_f.
        2. Keep only the low-frequency bins (below cutoff × Nyquist).
        3. Randomise the phase of each surviving bin while preserving amplitude.
        4. irfft → time-domain noise with the same spectral shape as the query.
        5. Normalise to zero mean, unit std per feature.
        6. Apply Gaussian smoothing (same σ as gradient).

        This guarantees the noise "looks like" the query's own temporal pattern
        (same peaks-to-troughs periodicity) rather than generic random wiggles.
        """
        q = np.asarray(query, dtype=np.float64)   # (T, F)
        F = q.shape[1] if q.ndim > 1 else 1
        if q.ndim == 1:
            q = q[:, None]

        n_freq = T // 2 + 1
        cutoff_bin = max(1, int(n_freq * cutoff))

        out = np.zeros((T, F), dtype=np.float64)
        for f in range(F):
            Q = np.fft.rfft(q[:, f])                    # complex (n_freq,)
            amplitudes = np.abs(Q)                       # preserve magnitudes

            # Zero out high frequencies (bandlimit)
            amplitudes[cutoff_bin:] = 0.0

            # Randomise phases for low-frequency bins only
            phases = np.zeros(n_freq, dtype=np.float64)
            phases[:cutoff_bin] = np.random.uniform(0, 2 * np.pi, cutoff_bin)

            Q_noise = amplitudes * np.exp(1j * phases)
            col = np.fft.irfft(Q_noise, n=T).real       # (T,)

            # Normalise to zero mean, unit std
            mu  = col.mean()
            std = col.std()
            if std > 1e-10:
                col = (col - mu) / std
            out[:, f] = col

        # Apply same Gaussian smoothing as the gradient
        if sigma > 0:
            from .shape_utils import smooth_delta_gaussian
            out = smooth_delta_gaussian(
                out.astype(np.float32), sigma
            ).astype(np.float64)

        return out

    # ------------------------------------------------------------------
    # Gradient computation (analytic → numerical fallback)
    # ------------------------------------------------------------------
    #inspected
    def _compute_gradient(self, data: np.ndarray) -> Optional[np.ndarray]:
        """
        Compute ∂output/∂input for *data* (shape (T, F)).

        Strategy
        --------
        1. Try analytic gradient via tf.GradientTape.
        2. If the model doesn't support backprop (e.g. TFSMLayer SavedModel),
           fall back to central-difference numerical gradient per feature:
               grad[:, f] ≈ (f(x+ε) − f(x−ε)) / (2ε)
           This requires 2×F forward passes (e.g. 6 for F=3).
           The gradient is broadcast uniformly across timesteps for each
           feature — the spectral + Gaussian pipeline then shapes it
           temporally, so the CF still follows the signal structure.

        Returns None on unrecoverable error.
        """
        try:
            import tensorflow as tf
        except ImportError:
            return None

        # ── Analytic gradient ─────────────────────────────────────────
        try:
            data_tf = tf.Variable(
                np.expand_dims(data, 0).astype(np.float32), dtype=tf.float32
            )
            with tf.GradientTape() as tape:
                pred = self.model(data_tf)
            grads = tape.gradient(pred, data_tf)
            if grads is not None:
                raw_grad = grads.numpy().squeeze(0).astype(np.float64)
                if np.isfinite(raw_grad).all():
                    return raw_grad
        except Exception:
            pass  # fall through to numerical

        # ── Numerical gradient (central differences, per feature) ─────
        # eps chosen relative to the signal std so it's meaningful but small
        eps = float(np.std(data) * 0.01 + 1e-5)
        T, F = data.shape
        raw_grad = np.zeros((T, F), dtype=np.float64)

        try:
            base_pred = float(np.squeeze(
                self.model(np.expand_dims(data, 0).astype(np.float32))
            ))

            # Perturb only the steps the generator may change (not the padding).
            fz = self.frozen_steps
            live = (~fz) if (fz is not None and len(fz) == T) else slice(None)
            for f in range(F):
                x_plus  = data.copy().astype(np.float32)
                x_minus = data.copy().astype(np.float32)
                x_plus[live, f]  += eps
                x_minus[live, f] -= eps

                p_plus  = float(np.squeeze(
                    self.model(np.expand_dims(x_plus, 0))
                ))
                p_minus = float(np.squeeze(
                    self.model(np.expand_dims(x_minus, 0))
                ))

                # Uniform gradient across all timesteps for this feature
                raw_grad[:, f] = (p_plus - p_minus) / (2.0 * eps)

            return raw_grad if np.isfinite(raw_grad).all() else None

        except Exception:
            return None

    # ------------------------------------------------------------------
    # Savitzky-Golay final polish
    # ------------------------------------------------------------------

    def _smooth(self, data: np.ndarray) -> np.ndarray:
        """Apply Savitzky-Golay smoothing along the time axis per feature."""
        try:
            from scipy.signal import savgol_filter
        except ImportError:
            T = data.shape[0]
            window = min(self.smooth_window, T if T % 2 == 1 else T - 1)
            if window < 3:
                return data
            if window % 2 == 0:
                window -= 1
            if window < 3:
                return data
            kernel = np.ones(window, dtype=np.float64) / float(window)
            result = data.copy().astype(np.float64)
            for f in range(data.shape[-1]):
                result[:, f] = np.convolve(result[:, f], kernel, mode="same")
            return result.astype(np.float32)

        T = data.shape[0]
        window = min(self.smooth_window, T if T % 2 == 1 else T - 1)
        if window < 3:
            return data
        result = data.copy()
        for f in range(data.shape[-1]):
            result[:, f] = savgol_filter(data[:, f], window, self.smooth_poly)
        return result.astype(np.float32)

    # ------------------------------------------------------------------
    # Noise scale
    # ------------------------------------------------------------------

    def _compute_noise_scale(self, query_instance: np.ndarray) -> np.ndarray:
        """Per-feature noise scale: normalised absolute deviation from mean."""
        mean = np.mean(query_instance, axis=0, keepdims=True)
        scale = np.abs(query_instance - mean) + 1e-8
        s_min, s_max = scale.min(), scale.max()
        if s_max - s_min > 1e-9:
            scale = (scale - s_min) / (s_max - s_min)
        return scale.astype(np.float32)
