"""
Shape-preservation utilities for counterfactual generation.

All functions are pure NumPy / optional SciPy — no ML framework dependency.
Each function documents the mathematical theorem it implements.

Functions
---------
dtw_distance              Sakoe-Chiba constrained DTW  [Sakoe & Chiba 1978]
multivariate_dtw          Average DTW across features
derivative_penalty        Trend-reversal fraction
total_variation           Rudin-Osher-Fatemi roughness  [ROF 1992]
soft_threshold            L1 proximal operator          [Tibshirani 1996]
frequency_filter_gradient Low-pass gradient filter      [Parseval's theorem]
apply_frequency_perturbation  Frequency-domain delta application
smooth_delta_gaussian     Gaussian temporal smoothing
cosine_blend              Hann-window crossover blending
shape_preservation_score  Composite shape metric
"""

from __future__ import annotations

import numpy as np
from typing import Optional


# ---------------------------------------------------------------------------
# 1. Sakoe-Chiba constrained Dynamic Time Warping
# ---------------------------------------------------------------------------
#inspected
def dtw_distance(
    x: np.ndarray,
    y: np.ndarray,
    band: Optional[int] = None,
) -> float:
    """
    Compute the path-normalised DTW distance between two 1-D signals.

    **Theorem** (Sakoe & Chiba, 1978):
    Constrain the warping path to a diagonal band |i-j| ≤ band, reducing
    complexity from O(T²) to O(T·band) while preventing degenerate alignments.
    The normalised distance divides by path length T so values are
    scale-independent.

    Parameters
    ----------
    x, y : np.ndarray
        1-D signals of the same length T.
    band : int, optional
        Sakoe-Chiba bandwidth. Defaults to max(5, T//5).

    Returns
    -------
    float
        Normalised DTW distance ≥ 0.  Returns 0 for identical signals.
    """
    x = np.asarray(x, dtype=np.float64)
    y = np.asarray(y, dtype=np.float64)
    T = len(x)
    if T != len(y):
        raise ValueError("x and y must have the same length.")
    if T == 0:
        return 0.0
    if T == 1:
        return float(abs(x[0] - y[0]))

    band = band if band is not None else max(5, T // 5)

    D = np.full((T, T), np.inf, dtype=np.float64)
    D[0, 0] = (x[0] - y[0]) ** 2

    for i in range(T):
        j_lo = max(0, i - band)
        j_hi = min(T, i + band + 1)
        for j in range(j_lo, j_hi):
            cost = (x[i] - y[j]) ** 2
            candidates = []
            if i > 0 and not np.isinf(D[i - 1, j]):
                candidates.append(D[i - 1, j])
            if j > 0 and not np.isinf(D[i, j - 1]):
                candidates.append(D[i, j - 1])
            if i > 0 and j > 0 and not np.isinf(D[i - 1, j - 1]):
                candidates.append(D[i - 1, j - 1])
            prev = min(candidates) if candidates else 0.0
            D[i, j] = cost + prev

    raw = D[T - 1, T - 1]
    if np.isinf(raw):
        # Fallback: Euclidean distance if band too narrow
        return float(np.sqrt(np.mean((x - y) ** 2)))
    return float(np.sqrt(raw) / T)


# ---------------------------------------------------------------------------
# 2. Multivariate DTW
# ---------------------------------------------------------------------------
#inspected
def multivariate_dtw(
    original: np.ndarray,
    perturbed: np.ndarray,
    band: Optional[int] = None,
) -> float:
    """
    Average DTW distance across all features of two (T, F) arrays.

    Returns 0.0 when T == 1 (tabular data — no temporal structure).
    """
    original = np.asarray(original, dtype=np.float64)
    perturbed = np.asarray(perturbed, dtype=np.float64)

    if original.ndim == 1:
        original = original[:, None]
        perturbed = perturbed[:, None]

    T, F = original.shape
    if T <= 1:
        return 0.0

    distances = [
        dtw_distance(original[:, f], perturbed[:, f], band)
        for f in range(F)
    ]
    return float(np.mean(distances))


# ---------------------------------------------------------------------------
# 3. Derivative (trend) penalty
# ---------------------------------------------------------------------------
#inspected
def derivative_penalty(
    original: np.ndarray,
    perturbed: np.ndarray,
) -> float:
    """
    Fraction of (t, f) steps where the CF reverses the query's local slope.

    A slope reversal means sign(Δcf[t]) ≠ sign(Δquery[t]) for a given
    feature f at time step t.  Range [0, 1].  0 = perfect trend match;
    1 = every trend is reversed.

    Returns 0.0 for T ≤ 1 (no derivative defined for tabular data).
    """
    o = np.asarray(original, dtype=np.float64)
    p = np.asarray(perturbed, dtype=np.float64)
    if o.ndim == 1:
        o = o[:, None]
        p = p[:, None]

    T = o.shape[0]
    if T <= 1:
        return 0.0

    d_orig = np.diff(o, axis=0)   # (T-1, F)
    d_pert = np.diff(p, axis=0)

    # Ignore flat regions (zero derivative in query)
    active = np.abs(d_orig) > 1e-9
    if active.sum() == 0:
        return 0.0

    reversed_sign = (np.sign(d_orig) != np.sign(d_pert)) & active
    return float(reversed_sign.sum() / active.sum()) # close to 0 = good, close to 1 = bad as each change in the query is reversed in the CF


# ---------------------------------------------------------------------------
# 4. Total variation (roughness)
# ---------------------------------------------------------------------------
#inspected
def total_variation(signal: np.ndarray) -> float:
    """
    Normalised total variation: TV(x) = Σ_t |x[t+1] - x[t]| / T.

    **Reference**: Rudin, Osher & Fatemi [1992] — "Total variation based
    noise removal algorithms."  Lower TV = smoother signal.
    Useful as a diagnostic metric to compare CF roughness against the query.

    Works on 1-D signals or (T, F) arrays (returns mean TV over features).
    """
    s = np.asarray(signal, dtype=np.float64)
    if s.ndim == 1:
        T = len(s)
        if T <= 1:
            return 0.0
        return float(np.sum(np.abs(np.diff(s))) / T) # total variation for 1-D signal
    T = s.shape[0]
    if T <= 1:
        return 0.0
    return float(np.mean(np.sum(np.abs(np.diff(s, axis=0)), axis=0) / T)) # total variation per feature, averaged over features


# ---------------------------------------------------------------------------
# 5. Soft-thresholding (L1 proximal operator)
# ---------------------------------------------------------------------------
#inspected
def soft_threshold(delta: np.ndarray, lam: float) -> np.ndarray:
    """
    Apply the proximal operator of the L1 norm to *delta*.

    **Theorem** (Tibshirani, 1996 — LASSO):
    The closed-form solution to:
        min_x { λ ‖x‖₁  +  ½ ‖x - δ‖₂² }
    is:
        x* = sign(δ) · max(|δ| - λ, 0)

    This zeroes out any component of *delta* whose magnitude is smaller than
    λ — producing true structural sparsity rather than just small values.
    Components that survive are shrunk by λ toward zero.

    Parameters
    ----------
    delta : np.ndarray
        Perturbation array of any shape.
    lam : float
        Threshold (≥ 0).  Set to 0 to disable.

    Returns
    -------
    np.ndarray
        Thresholded delta, same shape as input.
    """
    if lam <= 0.0:
        return delta
    return np.sign(delta) * np.maximum(np.abs(delta) - lam, 0.0)


# ---------------------------------------------------------------------------
# 6. Frequency-domain gradient filter
# ---------------------------------------------------------------------------
#inspected
def frequency_filter_gradient(
    grad: np.ndarray,
    cutoff_ratio: float = 0.15,
) -> np.ndarray:
    """
    Retain only the low-frequency components of *grad* along the time axis.

    **Theorem** (Parseval, 1799 / DFT energy theorem):
    Energy is conserved under the DFT:  Σ|x|² = (1/T) Σ|X|².
    Zeroing high-frequency DFT coefficients is equivalent to convolving with
    a rectangular low-pass filter in the time domain.  The cutoff is set at
    ``cutoff_ratio × Nyquist`` (0.15 → bottom 15 % of frequencies).

    For tabular data (T == 1) the input is returned unchanged.

    Parameters
    ----------
    grad : np.ndarray
        Gradient array, shape (T, F).
    cutoff_ratio : float
        Fraction of Nyquist to keep (0 < cutoff_ratio ≤ 1).

    Returns
    -------
    np.ndarray
        Filtered gradient, same shape.
    """
    grad = np.asarray(grad, dtype=np.float64)
    T = grad.shape[0]
    if T <= 1:
        return grad.astype(np.float32)

    G = np.fft.rfft(grad, axis=0)          # (T//2+1, F)
    cutoff = max(1, int(G.shape[0] * cutoff_ratio))
    G[cutoff:] = 0.0
    filtered = np.fft.irfft(G, n=T, axis=0)
    return filtered.astype(np.float32)


# ---------------------------------------------------------------------------
# 7. Frequency-domain perturbation application
# ---------------------------------------------------------------------------

def apply_frequency_perturbation(
    data: np.ndarray,
    delta: np.ndarray,
    cutoff_ratio: float = 0.15,
) -> np.ndarray:
    """
    Apply *delta* to *data* only via low-frequency spectral components.

    This ensures that the perturbation inherits the spectral shape of the
    original signal: high-frequency artifacts in *delta* are discarded before
    adding, so the result stays spectrally close to the query.

    Steps:
    1. Compute rfft(data) and rfft(delta).
    2. Zero-out delta's components above ``cutoff_ratio × Nyquist``.
    3. Add the filtered delta spectrum to data's spectrum.
    4. Inverse rfft → perturbed signal.

    For T == 1 (tabular) falls back to ``data + delta``.
    """
    data = np.asarray(data, dtype=np.float64)
    delta = np.asarray(delta, dtype=np.float64)
    T = data.shape[0]
    if T <= 1:
        return (data + delta).astype(np.float32)

    D = np.fft.rfft(data, axis=0)
    dG = np.fft.rfft(delta, axis=0)

    cutoff = max(1, int(dG.shape[0] * cutoff_ratio))
    dG[cutoff:] = 0.0

    result = np.fft.irfft(D + dG, n=T, axis=0)
    return result.astype(np.float32)


# ---------------------------------------------------------------------------
# 8. Gaussian temporal smoothing of delta
# ---------------------------------------------------------------------------

def smooth_delta_gaussian(
    delta: np.ndarray,
    sigma: float = 1.0,
) -> np.ndarray:
    """
    Gaussian-smooth *delta* along the time axis, independently per feature.

    Gaussian smoothing is equivalent to convolution with a kernel
        k(t) = (1/√(2πσ²)) · exp(-t²/(2σ²))
    which enforces temporal coherence: isolated single-step spikes are spread
    across neighbouring time steps, producing smoother perturbation profiles.

    Falls back to Savitzky-Golay (window=5, poly=2) if scipy is unavailable,
    or returns *delta* unchanged if T ≤ 2.

    Parameters
    ----------
    delta : np.ndarray
        Perturbation array, shape (T, F) or (T,).
    sigma : float
        Standard deviation of the Gaussian kernel in time steps.

    Returns
    -------
    np.ndarray
        Smoothed delta, same shape.
    """
    delta = np.asarray(delta, dtype=np.float64)
    T = delta.shape[0]
    if T <= 2 or sigma <= 0.0:
        return delta.astype(np.float32)

    try:
        from scipy.ndimage import gaussian_filter1d  # type: ignore
        out = gaussian_filter1d(delta, sigma=sigma, axis=0)
        return out.astype(np.float32)
    except ImportError:
        pass

    # Savitzky-Golay fallback
    try:
        from scipy.signal import savgol_filter  # type: ignore
        window = min(5, T if T % 2 == 1 else T - 1)
        if window >= 3:
            return savgol_filter(delta, window_length=window, polyorder=2, axis=0).astype(np.float32)
    except ImportError:
        pass

    if sigma > 0.0 and T > 2:
        radius = int(max(1, 3 * sigma))
        x = np.arange(-radius, radius + 1, dtype=np.float64)
        kernel = np.exp(-(x ** 2) / (2.0 * sigma ** 2))
        kernel /= kernel.sum()
        if delta.ndim == 1:
            return np.convolve(delta, kernel, mode="same").astype(np.float32)
        out = np.empty_like(delta, dtype=np.float64)
        for f in range(delta.shape[1]):
            out[:, f] = np.convolve(delta[:, f], kernel, mode="same")
        return out.astype(np.float32)

    return delta.astype(np.float32)


# ---------------------------------------------------------------------------
# 9. Cosine (Hann) blending at crossover boundaries
# ---------------------------------------------------------------------------
#inspected
def cosine_blend(
    arr: np.ndarray,
    other: np.ndarray,
    t_start: int,
    window: int,
    overlap: int,
) -> np.ndarray:
    """
    Smooth the boundary discontinuity introduced by a hard crossover swap.

    **Theory**: The Hann window α(t) = ½·(1 − cos(π·t/overlap)) is a
    smooth approximation of the Heaviside step function.  At t=0 it equals 0
    (retain *arr*) and at t=overlap it equals 1 (fully take *other*).  The
    derivative at both endpoints is zero, guaranteeing a C¹-continuous blend
    — eliminating the jump discontinuity of a hard cut.

    Two overlap regions are smoothed:
    * Left boundary  [t_start,          t_start + overlap):  arr → other
    * Right boundary [t_start+window-overlap, t_start+window): other → arr

    Parameters
    ----------
    arr : np.ndarray
        1-D array (the CF feature signal, already contains swapped segment).
    other : np.ndarray
        1-D array (the other parent's feature signal, same length).
    t_start : int
        Start index of the swapped window.
    window : int
        Length of the swapped window.
    overlap : int
        Length of the blend zone at each boundary (≥ 1).

    Returns
    -------
    np.ndarray
        Blended 1-D array.
    """
    result = arr.copy().astype(np.float64)
    T = len(result)
    overlap = min(overlap, window // 2, T - t_start)
    if overlap <= 0:
        return result.astype(np.float32)

    t_vals = np.arange(overlap)
    alpha = 0.5 * (1.0 - np.cos(np.pi * t_vals / overlap))  # Hann ramp 0→1

    # Left boundary: blend arr (0) → other (1) at t_start
    t_end_left = min(t_start + overlap, T)
    n_left = t_end_left - t_start
    result[t_start:t_end_left] = (
        (1.0 - alpha[:n_left]) * arr[t_start:t_end_left]
        + alpha[:n_left] * other[t_start:t_end_left]
    )

    # Right boundary: blend other (1) → arr (0) at t_start + window
    rb_start = t_start + window - overlap
    if rb_start >= 0:
        t_end_right = min(rb_start + overlap, T)
        n_right = t_end_right - rb_start
        alpha_rev = alpha[overlap - n_right:][::-1]   # reversed: 1→0
        result[rb_start:t_end_right] = (
            alpha_rev * arr[rb_start:t_end_right]
            + (1.0 - alpha_rev) * other[rb_start:t_end_right]
        )

    return result.astype(np.float32)


# ---------------------------------------------------------------------------
# 10. Fast correlation-based shape score (O(T·F), for long sequences)
# ---------------------------------------------------------------------------

# Sequences longer than this threshold use the fast correlation-based score
# instead of DTW to avoid O(T·band·F) cost.
# T=1500 takes ~12s per DTW call in pure Python; the threshold is set
# conservatively so even short time-series configs remain fast.
_DTW_T_LIMIT = 200

#inspected
def _fast_shape_score(original: np.ndarray, perturbed: np.ndarray) -> float:
    """
    Fast shape-preservation score for long sequences. O(T·F).

    Three criteria, each ∈ [0, 1], combined as a geometric mean:

    1. **Pearson correlation** per feature (averaged):
       Captures whether the CF follows the same temporal pattern as the query.
       High correlation = CF rises and falls with the query.

    2. **Trend fidelity** (1 − derivative_penalty):
       Penalises local slope reversals — same as the DTW-based score.

    3. **Total-variation ratio** min(TV_query / TV_CF, 1):
       Penalises CFs that are rougher than the query.  A smooth query should
       produce smooth CFs; a CF with dramatically higher TV is penalised.

    Returns 1.0 for T ≤ 1 (tabular, no temporal structure).
    """
    o = np.asarray(original, dtype=np.float64)
    p = np.asarray(perturbed, dtype=np.float64)

    T = o.shape[0]
    if T <= 1:
        return 1.0

    F = o.shape[1] if o.ndim > 1 else 1
    if o.ndim == 1:
        o = o[:, None]
        p = p[:, None]

    # 1. Pearson correlation per feature
    corr_vals = []
    for f in range(F):
        std_o = o[:, f].std()
        std_p = p[:, f].std()
        if std_o < 1e-9 or std_p < 1e-9:
            corr_vals.append(1.0)
        else:
            c = float(np.corrcoef(o[:, f], p[:, f])[0, 1])
            corr_vals.append(max(0.0, c))   # clamp negatives to 0

    shape_closeness = float(np.mean(corr_vals))   # ∈ [0, 1] 1 = perfect correlation, 0 = no correlation or anticorrelation

    # 2. Trend fidelity
    dp = derivative_penalty(original, perturbed)
    trend_fidelity = float(1.0 - dp)              # ∈ [0, 1] 1 = perfect trend match, 0 = every trend reversed

    # 3. TV ratio — penalise rougher CFs
    tv_q = total_variation(original) + 1e-12
    tv_p = total_variation(perturbed) + 1e-12
    tv_ratio = float(min(1.0, tv_q / tv_p))       # ∈ (0, 1] close to 1 = CF is as smooth as query, close to 0 = CF is much rougher than query

    score = float((shape_closeness * trend_fidelity * tv_ratio) ** (1.0 / 3.0)) # to avoid one metric dominate the results
    return min(1.0, max(0.0, score))


# ---------------------------------------------------------------------------
# 11. Composite shape preservation score (auto-selects DTW vs fast proxy)
# ---------------------------------------------------------------------------
#inspected
def shape_preservation_score(
    original: np.ndarray,
    perturbed: np.ndarray,
    band: Optional[int] = None,
) -> float:
    """
    Composite shape-preservation score ∈ [0, 1].

    **For T ≤ 2000**: geometric mean of DTW-based closeness and trend fidelity.

        score = √( exp(-DTW(orig, pert))  ×  (1 − derivative_penalty) )

    **For T > 2000**: fast correlation-based proxy ``_fast_shape_score()``.
    DTW at T=37 500 costs O(T·band·F) ≈ 200 M operations per call — too slow
    for genetic algorithms that score every crossover child and mutant.
    The correlation proxy is O(T·F) and captures the same shape properties.

    Returns 1.0 for tabular data (T == 1).

    Parameters
    ----------
    original : np.ndarray  shape (T, F)
    perturbed : np.ndarray  shape (T, F)
    band : int, optional  Sakoe-Chiba bandwidth for DTW (ignored when T > 2000).

    Returns
    -------
    float ∈ [0, 1].  Higher is better.
    """
    original  = np.asarray(original,  dtype=np.float64)
    perturbed = np.asarray(perturbed, dtype=np.float64)

    T = original.shape[0]
    if T <= 1:
        return 1.0

    # Use fast proxy for long sequences to avoid DTW overhead
    if T > _DTW_T_LIMIT:
        return _fast_shape_score(original, perturbed)

    dtw = multivariate_dtw(original, perturbed, band)
    dp  = derivative_penalty(original, perturbed)

    shape_closeness = float(np.exp(-dtw))
    trend_fidelity  = float(1.0 - dp)

    score = float(np.sqrt(shape_closeness * trend_fidelity + 1e-12))
    return min(1.0, max(0.0, score))
