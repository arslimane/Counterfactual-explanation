"""
Constraint-feedback translator: turn ontology validation metrics into
structured hints that the generation methods can apply on the next
refinement iteration.

This is the "teaching signal" that makes the ontology an active partner
rather than a pure filter. When Pellet rejects a batch of CFs, the rules
that fired tell us *why* — and this module maps that into multiplicative
adjustments to the generator's runtime knobs plus hard bounds for
Family-B datasheet violations.

The translator is pure: given a `ValidationMetrics` (and optionally the
per-CF classifications it contains), it returns a `ConstraintHints`
dataclass. No I/O, no state.

Hint magnitude is **graded by failure fraction** — if 80 % of CFs failed
a rule we push harder than if only 20 % did. Formula:

    applied = 1 + (base - 1) * fraction

so a base multiplier of 0.7 with fraction 0.8 yields 0.76, while the same
base with fraction 0.2 yields 0.94. This keeps the teaching loop smooth
and avoids oscillation when only a minority of CFs violate a rule.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple

import numpy as np

from .run_metrics import ValidationMetrics


# ---------------------------------------------------------------------------
# Base multipliers (hit at 100 % failure fraction; scaled by actual fraction).
# ---------------------------------------------------------------------------

# Family A — CF-property threshold failures. Keys match the SWRL flag name.
_A_BASE = {
    "isProximityRespected":           {"noise_scale": 0.7, "sparsity_lambda": 1.5},
    "isSparsityRespected":            {"sparsity_lambda": 2.0, "mutation_prob": 0.8},
    "isPlausibilityRespected":        {"shape_blend": 1.3, "trend_align": 1.3,
                                       "freq_cutoff": 0.7},
    "isPhysicalConsistencyRespected": {"shape_blend": 1.3, "trend_align": 1.3,
                                       "freq_cutoff": 0.7},
    "isValidityRespected":            {"noise_scale": 1.2},  # too close → push harder
    "isDiversityRespected":           {"mutation_prob": 1.2},
    "isActionabilityRespected":       {},  # handled via permitted_features
}

# Family B — datasheet limits. All produce feature_bounds and a
# conservative noise shrink.
_B_NOISE_SHRINK = 0.5

# Family C — physical-law violations.
_C_BASE = {
    "shape_blend":  1.2,
    "trend_align":  1.5,
    "freq_cutoff":  0.85,
}


@dataclass
class ConstraintHints:
    """Teaching signal passed from the refiner to the generator.

    All multiplier fields default to ``1.0`` (no-op). The generator
    multiplies its own current knob values by these at ``generate()``
    entry and restores afterwards.
    """

    # ── Gradient knobs (also honoured by genetic where meaningful) ──
    noise_scale_mult: float = 1.0
    sparsity_lambda_mult: float = 1.0
    shape_blend_mult: float = 1.0
    trend_align_mult: float = 1.0
    freq_cutoff_mult: float = 1.0

    # ── Genetic-specific ────────────────────────────────────────────
    mutation_prob_mult: float = 1.0

    # ── Hard per-feature clamps from Family-B datasheet failures.
    # Keys are flat feature indices; values are (lo, hi) in normalised space.
    feature_bounds: Dict[int, Tuple[float, float]] = field(default_factory=dict)

    # ── Targeted refinement seeds (CFs close to realistic).
    refine_seeds: List[np.ndarray] = field(default_factory=list)

    # ── Audit trail — serialisable summary of what drove the hints.
    reason: Dict[str, float] = field(default_factory=dict)

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    def is_identity(self) -> bool:
        """True when nothing would change if these hints were applied."""
        return (
            self.noise_scale_mult == 1.0
            and self.sparsity_lambda_mult == 1.0
            and self.shape_blend_mult == 1.0
            and self.trend_align_mult == 1.0
            and self.freq_cutoff_mult == 1.0
            and self.mutation_prob_mult == 1.0
            and not self.feature_bounds
        )

    def to_dict(self) -> dict:
        """JSON-safe summary for RunMetrics."""
        return {
            "noise_scale_mult":     round(self.noise_scale_mult, 4),
            "sparsity_lambda_mult": round(self.sparsity_lambda_mult, 4),
            "shape_blend_mult":     round(self.shape_blend_mult, 4),
            "trend_align_mult":     round(self.trend_align_mult, 4),
            "freq_cutoff_mult":     round(self.freq_cutoff_mult, 4),
            "mutation_prob_mult":   round(self.mutation_prob_mult, 4),
            "feature_bounds":       {str(k): list(v) for k, v in
                                     self.feature_bounds.items()},
            "n_refine_seeds":       len(self.refine_seeds),
            "reason":               dict(self.reason),
        }

    def approx_equal(self, other: "ConstraintHints", tol: float = 1e-3) -> bool:
        """True when two hint objects are materially identical (for stall detection)."""
        if not isinstance(other, ConstraintHints):
            return False
        for attr in ("noise_scale_mult", "sparsity_lambda_mult",
                     "shape_blend_mult", "trend_align_mult",
                     "freq_cutoff_mult", "mutation_prob_mult"):
            if abs(getattr(self, attr) - getattr(other, attr)) > tol:
                return False
        if set(self.feature_bounds.keys()) != set(other.feature_bounds.keys()):
            return False
        return True


# ---------------------------------------------------------------------------
# Translator
# ---------------------------------------------------------------------------

def _graded(base: float, fraction: float) -> float:
    """Scale a base multiplier by the failure fraction.

    For base=0.7, fraction=0.8 → 0.76; base=0.7, fraction=0.2 → 0.94.
    Identity at fraction=0 (nobody failed → no adjustment).
    """
    return 1.0 + (base - 1.0) * max(0.0, min(1.0, fraction))


def _combine(current: float, new_candidate: float, is_shrink: bool) -> float:
    """Combine two multipliers acting on the same knob in one iteration.

    For shrinking rules (base < 1) we take the more aggressive (smaller);
    for growing rules (base > 1) we take the more aggressive (larger).
    This prevents opposing rules from cancelling each other out.
    """
    if is_shrink:
        return min(current, new_candidate)
    return max(current, new_candidate)


def hints_from_metrics(
    metrics: ValidationMetrics,
    refine_seed_limit: int = 5,
) -> ConstraintHints:
    """Translate a `ValidationMetrics` object into `ConstraintHints`.

    Parameters
    ----------
    metrics
        Populated by `OntologyValidator.filter_realistic`. Needs
        `violations_by_rule` and `per_cf`.
    refine_seed_limit
        Max number of "near-miss" CFs to stash as priority seeds for
        the next iteration (CFs that failed only one rule).

    Returns
    -------
    ConstraintHints
        Identity hints (multipliers all 1.0) when nothing failed.
    """
    hints = ConstraintHints()
    if metrics.n_candidates == 0 or metrics.n_unrealistic == 0:
        return hints

    n = float(metrics.n_candidates)
    reason: Dict[str, float] = {}

    # ── Family A: per-rule multiplier adjustments ───────────────────
    for rule, count in metrics.violations_by_rule.items():
        fraction = count / n
        reason[rule] = round(fraction, 3)

        if rule in _A_BASE:
            for knob, base in _A_BASE[rule].items():
                adj = _graded(base, fraction)
                _apply_knob(hints, knob, adj, is_shrink=base < 1.0)

    # ── Family B: datasheet-limit violations → feature clamps ──────
    # We extract numeric cf_value / limit_value from per-CF records.
    b_fraction = _family_fraction(metrics, "B") / n if n else 0.0
    if b_fraction > 0:
        adj = _graded(_B_NOISE_SHRINK, b_fraction)
        hints.noise_scale_mult = min(hints.noise_scale_mult, adj)
        reason["family_B_any"] = round(b_fraction, 3)
        hints.feature_bounds = _bounds_from_family_b(metrics)

    # ── Family C: physics-law violations ────────────────────────────
    c_fraction = _family_fraction(metrics, "C") / n if n else 0.0
    if c_fraction > 0:
        reason["family_C_any"] = round(c_fraction, 3)
        hints.shape_blend_mult = max(
            hints.shape_blend_mult,
            _graded(_C_BASE["shape_blend"], c_fraction),
        )
        hints.trend_align_mult = max(
            hints.trend_align_mult,
            _graded(_C_BASE["trend_align"], c_fraction),
        )
        hints.freq_cutoff_mult = min(
            hints.freq_cutoff_mult,
            _graded(_C_BASE["freq_cutoff"], c_fraction),
        )

    hints.reason = reason
    return hints


def _apply_knob(
    hints: ConstraintHints, knob: str, adj: float, is_shrink: bool,
) -> None:
    """Dispatch a knob name to the matching ConstraintHints field."""
    attr = {
        "noise_scale":     "noise_scale_mult",
        "sparsity_lambda": "sparsity_lambda_mult",
        "shape_blend":     "shape_blend_mult",
        "trend_align":     "trend_align_mult",
        "freq_cutoff":     "freq_cutoff_mult",
        "mutation_prob":   "mutation_prob_mult",
    }.get(knob)
    if attr is None:
        return
    current = getattr(hints, attr)
    setattr(hints, attr, _combine(current, adj, is_shrink))


def _family_fraction(metrics: ValidationMetrics, family: str) -> int:
    """Count how many CFs had at least one violation in *family*."""
    count = 0
    for rec in metrics.per_cf:
        if any(v.get("family") == family for v in rec.violations):
            count += 1
    return count


# Family-B rule -> (channel index in [I, V, T], side, datasheet field, sign).
# Current is signed (positive = charge), so discharge limits bound it below.
_B_RULE_BOUNDS = {
    "isVoltageUpperLimitRespected":          (1, "hi", "charge_cutoff_v", +1.0),
    "isVoltageLowerLimitRespected":          (1, "lo", "discharge_cutoff_v", +1.0),
    "isMaxTemperatureRespected":             (2, "hi", "max_operating_temp", +1.0),
    "isMinTemperatureRespected":             (2, "lo", "min_operating_temp", +1.0),
    "isChargeCurrentLimitRespected":         (0, "hi", "max_charge_current", +1.0),
    "isPeakDischargeCurrentRespected":       (0, "lo", "max_peak_discharge_current", -1.0),
    "isContinuousDischargeCurrentRespected": (0, "lo", "max_continuous_current", -1.0),
}


def datasheet_bounds_from_violations(
    metrics: ValidationMetrics,
    datasheet,
    denorm_fn,
    query_norm: np.ndarray,
    margin: float = 0.005,
) -> Dict[int, Tuple[float, float]]:
    """Family-B feedback: clamp each channel whose datasheet limit was
    violated to the admissible side of that limit, in normalised units.

    The limit is mapped through the validator's own (linear) normalisation,
    moved ``margin`` of the channel range inside the admissible region, and
    returned as a (lo, hi) pair with the open side at -inf / +inf. A lower
    bound is skipped when the query itself lies below it on some step (the
    zero padding of SOH charge windows), so padding is never moved.
    """
    rules = {v.get("rule") for pc in (metrics.per_cf or []) for v in (pc.violations or [])
             if v.get("family") == "B"}
    if not rules or denorm_fn is None:
        return {}
    n_f = np.asarray(query_norm).shape[-1]
    lo_phys = np.asarray(denorm_fn(np.zeros((1, n_f), np.float32)), np.float64)[0]
    hi_phys = np.asarray(denorm_fn(np.ones((1, n_f), np.float32)), np.float64)[0]
    span = hi_phys - lo_phys
    q_min = np.asarray(query_norm, np.float64).min(axis=0)
    out: Dict[int, Tuple[float, float]] = {}
    for rule in rules:
        if rule not in _B_RULE_BOUNDS:
            continue
        ch, side, field_name, sign = _B_RULE_BOUNDS[rule]
        x = (sign * float(getattr(datasheet, field_name)) - lo_phys[ch]) / span[ch]
        lo, hi = out.get(ch, (-np.inf, np.inf))
        if side == "hi":
            hi = min(hi, x - margin)
        else:
            if q_min[ch] < x:   # query already below the limit (padding): skip
                continue
            lo = max(lo, x + margin)
        out[ch] = (lo, hi)
    return out


def _bounds_from_family_b(
    metrics: ValidationMetrics,
) -> Dict[int, Tuple[float, float]]:
    """Family-B violations reference datasheet limits on aggregate
    properties (e.g. hasMaxVoltage > hasChargeCutoffVoltage). We don't
    have a clean aggregate-to-feature mapping here — that depends on the
    use case's feature layout — so we leave this empty by default.

    A use case that wants hard clamps can post-process the metrics and
    add bounds before calling the generator. The hook is preserved so
    the generator contract already accepts `feature_bounds`; this
    translator just doesn't infer them.
    """
    return {}
