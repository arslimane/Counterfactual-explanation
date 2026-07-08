"""
Ontology-based realism filter for counterfactual candidates.

Given a batch of `Counterfactual` objects, this module injects them into a
freshly-loaded copy of the battery-XAI ontology, runs Pellet, and returns
only those classified as `RealisticCounterfactual`.

A fresh `owlready2.World` is used per call so there's no cross-call state
or ABox cleanup bookkeeping. This matches the ontology test-suite's
convention: the SWRL rules operate on aggregate data properties
(`TimeSeriesInput`), so injection is cheap (`detailed=False`).
"""
from __future__ import annotations

import time
from itertools import count
from pathlib import Path
from typing import Callable, List, Literal, Optional

import numpy as np
from owlready2 import destroy_entity, get_ontology

from core.counterfactual import Counterfactual

from .cell_datasheet import CellDatasheet
from .ontology_injector import inject_cf, run_reasoner_and_tag_realistic
from .run_metrics import CFClassification, ValidationMetrics


# SWRL rule families classify an unrealistic CF into one of these three
# subclasses. The validator tags each CF with whichever ones it matches.
_UNREALISTIC_SUBCLASSES = (
    "NotRespectingCFProperties",   # Family A: CF-property thresholds failed
    "NotConformToDatasheet",       # Family B: datasheet limits violated
    "ViolatesPhysicalLaw",         # Family C: physics-aggregate rules (R3)
)


# Each SWRL rule asserts `is<Something>Respected(?cf, false)` when it
# fires. The tables below let us walk every flag on a classified CF, see
# which ones are False, and look up the numeric values being compared so
# the log can show "hasMaxVoltage=4.5 > hasChargeCutoffVoltage=3.6" instead
# of the bare class-level tag "NotConformToDatasheet".

# Family A: CF-quality-metric thresholds.
# flag -> (human description, CF-property key used by the injector)
_FAIL_A = {
    "isValidityRespected":
        ("Validity score below threshold.",      "validity"),
    "isProximityRespected":
        ("Proximity score above threshold.",     "proximity"),
    "isSparsityRespected":
        ("Sparsity score above threshold.",      "sparsity"),
    "isActionabilityRespected":
        ("Actionability score below threshold.", "actionability"),
    "isPlausibilityRespected":
        ("Plausibility score below threshold.",  "plausibility"),
}

# Score / threshold data-property names on Property / CFPropertyThreshold
# individuals — keyed by the same `_FAIL_A` key so we can look them up.
_A_SCORE_PROP = {
    "validity":      "hasValidityScore",
    "proximity":     "hasProximityScore",
    "sparsity":      "hasSparsityScore",
    "actionability": "hasActionabilityScore",
    "plausibility":  "hasPlausibilityScore",
}
_A_THRESHOLD_PROP = {
    "validity":      "hasValidityThreshold",
    "proximity":     "hasProximityThreshold",
    "sparsity":      "hasSparsityThreshold",
    "actionability": "hasActionabilityThreshold",
    "plausibility":  "hasPlausibilityThreshold",
}
# Class-name (on the Property individual) -> `_FAIL_A` key.
_A_CLASS_TO_KEY = {
    "Validity":      "validity",
    "Proximity":     "proximity",
    "Sparsity":      "sparsity",
    "Actionability": "actionability",
    "Plausibility":  "plausibility",
}

# Family B: datasheet limits. Each row pairs the CF's aggregate data
# property (on TimeSeriesInput) with the spec's limit property.
#     flag -> (description, cf_aggregate_prop, spec_limit_prop)
_FAIL_B = {
    "isVoltageUpperLimitRespected": (
        "Max voltage exceeds datasheet charge cutoff.",
        "hasMaxVoltage", "hasChargeCutoffVoltage",
    ),
    "isVoltageLowerLimitRespected": (
        "Min voltage below datasheet discharge cutoff.",
        "hasMinVoltage", "hasDischargeCutoffVoltage",
    ),
    "isMaxTemperatureRespected": (
        "Max temperature exceeds datasheet operating range.",
        "hasMaxTemperature", "hasMaxOperatingTemperature",
    ),
    "isMinTemperatureRespected": (
        "Min temperature below datasheet operating range.",
        "hasMinTemperature", "hasMinOperatingTemperature",
    ),
    "isContinuousDischargeCurrentRespected": (
        "Mean discharge current exceeds max continuous rating.",
        "hasMeanDischargeCurrent", "hasMaxContinuousCurrent",
    ),
    "isPeakDischargeCurrentRespected": (
        "Peak discharge current exceeds max pulse rating.",
        "hasMaxDischargeCurrent", "hasMaxPeakDischargeCurrent",
    ),
    "isChargeCurrentLimitRespected": (
        "Charge current exceeds max charge rating.",
        "hasMaxChargeCurrentInSeries", "hasMaxChargeCurrent",
    ),
}

# Family C: physical-law rules compare the CF aggregate against the
# *query* aggregate (same property on both TimeSeriesInputs).
#     flag -> (description, aggregate_prop_on_both)
_FAIL_C = {
    "isCoulombCountingLawRespected": (
        "SOC change direction not matched by net signed current "
        "(Coulomb counting).",
        "hasMeanCurrentSigned",
    ),
    "isOCVSOCEndpointLawRespected": (
        "SOC change direction not matched by end-of-charge max voltage "
        "(OCV-SOC endpoint).",
        "hasMaxVoltage",
    ),
    "isArrheniusSOHLawRespected": (
        "Target SOH increased but CF mean temperature increased (Arrhenius).",
        "hasMeanTemperature",
    ),
    "isChargeCRateSOHLawRespected": (
        "Target SOH increased but CF peak charge current increased "
        "(lithium-plating C-rate).",
        "hasMaxChargeCurrentInSeries",
    ),
    "isDischargeCurrentSOHLawRespected": (
        "Target SOH increased but CF mean discharge current increased.",
        "hasMeanDischargeCurrent",
    ),
    "isVoltageStressSOHLawRespected": (
        "Target SOH increased but CF time-above-charge-cutoff increased.",
        "hasTimeAboveChargeCutoff",
    ),
    "isLowTempChargingSOHLawRespected": (
        "Target SOH increased but CF min temperature decreased "
        "(low-temperature plating).",
        "hasMinTemperature",
    ),
    "isVoltageWindowSOHLawRespected": (
        "Target SOH increased but CF voltage window (Vmax-Vmin) widened "
        "(DOD stress).",
        # Reported as a pair; the validator falls back to hasMaxVoltage
        # for single-value diagnostics, full window is reconstructable.
        "hasMaxVoltage",
    ),
}


def _first(obj, prop_name):
    """Read the first value of a (possibly-listed) data property, or None."""
    if obj is None:
        return None
    val = getattr(obj, prop_name, None)
    if val is None:
        return None
    if isinstance(val, list):
        return val[0] if val else None
    return val


def _collect_violations(ind, spec) -> List[dict]:
    """Walk every `is*Respected` flag on *ind* and record the Falses.

    Returns a list of dicts, one per fired rule, each carrying the rule
    name, family, description, and the actual vs. limit/query values.
    """
    out: List[dict] = []
    cfts = ind.hasCounterfactualTimeSeries
    qts = None
    qis = list(ind.explainsQueryInstance)
    if qis:
        qts = qis[0].hasQueryTimeSeries

    # Property-key -> the matching score-carrying Property individual.
    prop_lookup = {}
    for p in (ind.hasCounterfactualProperty or []):
        for cls in p.is_a:
            cls_name = getattr(cls, "name", "")
            key = _A_CLASS_TO_KEY.get(cls_name)
            if key is not None:
                prop_lookup[key] = p
    threshold_ind = ind.hasCFPropertyThreshold

    # Family A
    for flag, (desc, key) in _FAIL_A.items():
        if _first(ind, flag) is False:
            cf_val = _first(prop_lookup.get(key), _A_SCORE_PROP[key])
            lim_val = _first(threshold_ind, _A_THRESHOLD_PROP[key])
            out.append({
                "rule":           flag,
                "family":         "A",
                "description":    desc,
                "property":       key,
                "cf_value":       cf_val,
                "limit_value":    lim_val,
                "cf_property":    _A_SCORE_PROP[key],
                "limit_property": _A_THRESHOLD_PROP[key],
            })

    # Family B
    for flag, (desc, cf_prop, lim_prop) in _FAIL_B.items():
        if _first(ind, flag) is False:
            out.append({
                "rule":           flag,
                "family":         "B",
                "description":    desc,
                "cf_property":    cf_prop,
                "cf_value":       _first(cfts, cf_prop),
                "limit_property": lim_prop,
                "limit_value":    _first(spec, lim_prop),
            })

    # Family C
    for flag, (desc, prop) in _FAIL_C.items():
        if _first(ind, flag) is False:
            out.append({
                "rule":         flag,
                "family":       "C",
                "description":  desc,
                "property":     prop,
                "cf_value":     _first(cfts, prop),
                "query_value":  _first(qts, prop),
            })

    return out


def _label(entity) -> str:
    """Best human-readable name for an owlready2 entity (rdfs:label fallback to .name)."""
    if entity is None:
        return ""
    labels = getattr(entity, "label", None) or []
    for lab in labels:
        if lab:
            return str(lab)
    return getattr(entity, "name", "") or str(entity)


def _collect_causal_summary(ind) -> List[dict]:
    """Walk Family D inferences on a CF individual and produce a flat summary.

    For each `revealsCausalRelationship` triple, follow
    `explainedByPhenomenon -> invokesPhenomenon/Model/Law` and produce
    one dict with the relation + the phenomenon/model/law it grounds.
    Returns [] if no Family D rule fired (e.g. the CF improved its
    target through a feature interaction the ontology doesn't model).
    """
    out: List[dict] = []
    for rel in getattr(ind, "revealsCausalRelationship", []) or []:
        phenomena, models, laws = [], [], []
        for expl in getattr(rel, "explainedByPhenomenon", []) or []:
            phenomena.extend(_label(p) for p in (getattr(expl, "invokesPhenomenon", []) or []))
            models.extend(_label(m)    for m in (getattr(expl, "invokesModel",      []) or []))
            laws.extend(_label(lw)     for lw in (getattr(expl, "invokesLaw",       []) or []))
        cause = next(iter(getattr(rel, "hasCauseFeature",  []) or []), None)
        effect = next(iter(getattr(rel, "hasEffectFeature", []) or []), None)
        out.append({
            "relation":       getattr(rel, "name", str(rel)),
            "relation_label": _label(rel),
            "cause":          _label(cause),
            "effect":         _label(effect),
            "phenomena":      phenomena,
            "models":         models,
            "laws":           laws,
        })
    return out


def format_causal_summary(summary: List[dict]) -> str:
    """One-line human-readable rendering of a CF's causal_summary."""
    if not summary:
        return "(no Family D mechanism matched)"
    parts = []
    for s in summary:
        bits = [f"{s['cause']} -> {s['effect']}"] if s.get("cause") and s.get("effect") else [s.get("relation_label", s["relation"])]
        if s["phenomena"]:
            bits.append("phenomena=" + "/".join(s["phenomena"]))
        if s["models"]:
            bits.append("models=" + "/".join(s["models"]))
        if s["laws"]:
            bits.append("laws=" + "/".join(s["laws"]))
        parts.append("[" + "; ".join(bits) + "]")
    return " ".join(parts)


Target = Literal["SOC", "SOH", "EOL"]


# Global counter so successive OntologyValidator calls produce distinct
# individual names in the shared default owlready2 world.
_GLOBAL_CF_COUNTER = count()


class OntologyValidator:
    """Injects CF candidates, runs Pellet, returns only realistic ones."""

    def __init__(
        self,
        owl_file: Path,
        datasheet: CellDatasheet,
        thresholds: dict,
        target_kind: Target,
        denorm_fn: Optional[Callable[[np.ndarray], np.ndarray]] = None,
    ):
        if not owl_file.exists():
            raise FileNotFoundError(
                f"Ontology OWL file not found at {owl_file}. "
                "Build it first: python ontology/code/battery_xai_ontology_builder.py"
            )
        self.owl_file = owl_file
        self.datasheet = datasheet
        self.thresholds = dict(thresholds)
        self.target_kind = target_kind
        self.denorm_fn = denorm_fn
        self._onto = None
        self._spec = None
        self._spec_iri: Optional[str] = None
        # Metrics from the most recent filter_realistic() call. Populated
        # even on empty-input or early-exit paths so callers can always
        # inspect it.
        self.last_metrics: ValidationMetrics = ValidationMetrics()
        # Unrealistic CFs from the most recent filter_realistic() call, each
        # tagged with `.realistic=False`, `.violations` and `.unrealistic_tags`
        # so a caller can retain them in the KG for traceability.
        self.last_unrealistic: List[Counterfactual] = []

    # ------------------------------------------------------------------

    def _to_physical(self, arr: np.ndarray) -> np.ndarray:
        if self.denorm_fn is None:
            return np.asarray(arr)
        return np.asarray(self.denorm_fn(arr))

    @staticmethod
    def _scores_from_cf(cf: Counterfactual) -> dict:
        # validity / proximity / sparsity come straight off the CF.
        # actionability is 1.0 because it's enforced at generation time
        # (permitted_features); plausibility is the DTW-based shape score.
        return {
            "validity":      float(cf.validity),
            "proximity":     float(cf.proximity),
            "sparsity":      float(cf.sparsity),
            "actionability": 1.0,
            "plausibility":  float(cf.shape_score),
        }

    # ------------------------------------------------------------------

    def _ensure_loaded(self) -> None:
        """Load the ontology into the default world once and attach the spec.

        SWRL classification via Pellet does not fire reliably against a
        freshly-instantiated `owlready2.World`, so we share the default
        world across calls and use unique individual names to avoid IRI
        collisions.
        """
        if self._onto is not None:
            return
        self._onto = get_ontology(str(self.owl_file)).load()
        self._spec, self._spec_iri = self.datasheet.attach_to_ontology(
            self._onto, ind_name="CellSpec_validator",
        )

    @staticmethod
    def _collect_related(cf_ind) -> List:
        """Collect every individual that belongs exclusively to *cf_ind*.

        Returned in destroy-safe order (leaves first) so `destroy_entity`
        does not leave dangling property links.
        """
        victims: List = []
        qis = list(cf_ind.explainsQueryInstance)
        # CF-property individuals & their time series
        victims.extend(cf_ind.hasCounterfactualProperty or [])
        cf_ts = cf_ind.hasCounterfactualTimeSeries
        if cf_ts is not None:
            victims.extend(cf_ts.hasMeasurement or [])
            victims.append(cf_ts)
        thr = cf_ind.hasCFPropertyThreshold
        if thr is not None:
            victims.append(thr)
        for qi in qis:
            q_ts = qi.hasQueryTimeSeries
            if q_ts is not None:
                victims.extend(q_ts.hasMeasurement or [])
                victims.append(q_ts)
            victims.append(qi)
        victims.append(cf_ind)
        return victims

    def filter_realistic(
        self,
        candidates: List[Counterfactual],
        query_instance: np.ndarray,
        original_pred: float,
    ) -> List[Counterfactual]:
        """Return the subset of *candidates* classified `RealisticCounterfactual`.

        Side-effect: populates `self.last_metrics` with per-call timings
        and per-CF classification tags (the "why" for each unrealistic CF).
        """
        metrics = ValidationMetrics(n_candidates=len(candidates))
        self.last_metrics = metrics
        self.last_unrealistic = []
        if not candidates:
            return []

        self._ensure_loaded()
        onto = self._onto

        query_phys = self._to_physical(query_instance)
        charge_cutoff = float(self.datasheet.charge_cutoff_v)

        inj_start = time.perf_counter()
        cf_to_ind: List = []
        for cf in candidates:
            cf_phys = self._to_physical(cf.data)
            target_pred = float(np.squeeze(cf.prediction))
            uniq = next(_GLOBAL_CF_COUNTER)
            cf_id = f"CF_cand_{uniq:07d}"
            ind = inject_cf(
                onto,
                cf_id=cf_id,
                cf_array=cf_phys,
                query_array=query_phys,
                original_pred=float(original_pred),
                target_pred=target_pred,
                target_kind=self.target_kind,
                cell_spec_iri=self._spec_iri,
                thresholds=self.thresholds,
                property_scores=self._scores_from_cf(cf),
                charge_cutoff_voltage=charge_cutoff,
                query_id=f"QI_{cf_id}",
                detailed=False,
            )
            cf_to_ind.append((cf, ind, cf_id))
        metrics.injection_seconds = time.perf_counter() - inj_start

        reasoner_start = time.perf_counter()
        run_reasoner_and_tag_realistic(onto)
        metrics.reasoner_seconds = time.perf_counter() - reasoner_start

        Realistic = onto.RealisticCounterfactual
        breakdown = {name: 0 for name in _UNREALISTIC_SUBCLASSES}
        rule_counter: dict = {}
        kept: List[Counterfactual] = []
        rejected: List[Counterfactual] = []
        for cf, ind, cf_id in cf_to_ind:
            tags = [
                c.name for c in ind.is_a
                if getattr(c, "name", None) in _UNREALISTIC_SUBCLASSES
            ]
            is_real = Realistic in ind.is_a
            violations = [] if is_real else _collect_violations(ind, self._spec)
            causal_summary = _collect_causal_summary(ind) if is_real else []
            # Tag the CF so downstream consumers (visualizer, serialiser,
            # refiner) can filter on realism without re-running Pellet. The
            # violations / tags are carried on the object too so unrealistic
            # CFs retained for traceability keep their "why".
            cf.realistic = bool(is_real)
            cf.causal_summary = causal_summary
            cf.violations = violations
            cf.unrealistic_tags = tags
            metrics.per_cf.append(CFClassification(
                cf_id=cf_id,
                realistic=is_real,
                unrealistic_tags=tags,
                violations=violations,
                causal_summary=causal_summary,
            ))
            if is_real:
                kept.append(cf)
            else:
                rejected.append(cf)
            for tag in tags:
                breakdown[tag] += 1
            for v in violations:
                rule_counter[v["rule"]] = rule_counter.get(v["rule"], 0) + 1

        self.last_unrealistic = rejected

        metrics.n_realistic = len(kept)
        metrics.n_unrealistic = len(candidates) - len(kept)
        metrics.unrealistic_breakdown = breakdown
        metrics.violations_by_rule = rule_counter

        # Drop the injected ABox so the next call starts clean (the cell
        # spec is kept — it's a long-lived datasheet anchor).
        for _, ind, _ in cf_to_ind:
            for entity in self._collect_related(ind):
                try:
                    destroy_entity(entity)
                except Exception:
                    pass

        return kept

    # Alias so the `CFGenerator.validator` hook (.validate) also works.
    def validate(
        self,
        candidates: List[Counterfactual],
        query_instance: np.ndarray,
    ) -> List[Counterfactual]:
        """Compatibility shim — original_pred is required for full usage;
        this one-arg form prefers the dedicated outer-loop call in
        `OntologyRefiner.refine()` instead."""
        if not candidates:
            return []
        ref_model = candidates[0].model
        original_pred = float(np.squeeze(
            ref_model(np.expand_dims(query_instance, 0))
        ))
        return self.filter_realistic(candidates, query_instance, original_pred)
