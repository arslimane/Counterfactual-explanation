"""Utilities for sanitizing time arrays used by time-series loaders."""

from __future__ import annotations

import numpy as np


def repair_time_array(time_arr) -> np.ndarray:
    """
    Ensure a time array is strictly increasing and does not reset to zero.

    If the input is already valid, returns a float32 copy preserving shape.
    Otherwise, rebuilds as:
        start_time + mean_positive_delta * index

    where mean_positive_delta is computed from positive diffs only.
    Falls back to 1.0 when no positive finite diff is available.
    """
    arr = np.asarray(time_arr, dtype=np.float64)
    original_shape = arr.shape

    if arr.size == 0:
        return arr.astype(np.float32)

    flat = arr.reshape(-1)

    if flat.size <= 1:
        return flat.astype(np.float32).reshape(original_shape)

    diffs = np.diff(flat)

    positive_diffs = diffs[(diffs > 0.0) & np.isfinite(diffs)]
    if positive_diffs.size > 0:
        mean_diff = float(np.mean(positive_diffs))
    else:
        mean_diff = 1.0

    if not np.isfinite(mean_diff) or mean_diff <= 0.0:
        mean_diff = 1.0

    has_non_increasing = bool(np.any(diffs <= 0.0))
    has_reset_or_non_positive = bool(np.any(flat[1:] <= 0.0))

    if not has_non_increasing and not has_reset_or_non_positive:
        return flat.astype(np.float32).reshape(original_shape)

    start = float(flat[0]) if np.isfinite(flat[0]) else 0.0
    rebuilt = start + mean_diff * np.arange(flat.size, dtype=np.float64)

    return rebuilt.astype(np.float32).reshape(original_shape)
