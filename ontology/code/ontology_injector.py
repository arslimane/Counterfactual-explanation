"""
Counterfactual-explanation injector for the battery XAI ontology.

Given a generated counterfactual and its query context, this module:
  1. Creates the ontology individuals (CF, query, cell-spec link, both
     TimeSeriesInput individuals with per-timestep Measurements, aggregate
     data properties, CF-property scores, and the per-CF threshold bundle).
  2. Runs the Pellet reasoner so the 19 SWRL rules fire and classify any
     CF that violates at least one family into `UnrealisticCounterfactual`
     via the three subclasses NotRespectingCFProperties /
     NotConformToDatasheet / ViolatesPhysicalLaw.
  3. Tags every remaining CF as `RealisticCounterfactual` (Python pass —
     SWRL + OWA cannot express "no rule fired").

Aggregate computation is intentional: SWRL rules read only the aggregate
data properties on `TimeSeriesInput`, never individual `Measurement`
values. Use `detailed=False` to skip per-timestep Measurement creation
for large SOH multi-cycle inputs.
"""
from __future__ import annotations

from typing import Literal, Optional

import numpy as np
from owlready2 import sync_reasoner_pellet


Target = Literal["SOC", "SOH", "EOL"]

_PROPERTY_CLASS_NAMES = {
    "validity":      "Validity",
    "proximity":     "Proximity",
    "sparsity":      "Sparsity",
    "actionability": "Actionability",
    "plausibility":  "Plausibility",
}

_SCORE_PROPERTY_NAMES = {
    "validity":      "hasValidityScore",
    "proximity":     "hasProximityScore",
    "sparsity":      "hasSparsityScore",
    "actionability": "hasActionabilityScore",
    "plausibility":  "hasPlausibilityScore",
}

_THRESHOLD_PROPERTY_NAMES = {
    "validity":      "hasValidityThreshold",
    "proximity":     "hasProximityThreshold",
    "sparsity":      "hasSparsityThreshold",
    "actionability": "hasActionabilityThreshold",
    "plausibility":  "hasPlausibilityThreshold",
}


def _as_3_channel(arr: np.ndarray) -> np.ndarray:
    """Accept (T, 3) or (3, T); return (T, 3) with columns [I, V, T]."""
    a = np.asarray(arr, dtype=float)
    if a.ndim != 2:
        raise ValueError(f"Expected 2-D array, got shape {a.shape}")
    if a.shape[1] == 3:
        return a
    if a.shape[0] == 3:
        return a.T
    raise ValueError(f"Expected one axis of size 3 (channels), got {a.shape}")


def _active_charge_mask(series: np.ndarray) -> np.ndarray:
    """Boolean mask of the *active* timesteps of a charge profile.

    The SOH models consume charge-phase channels (Ic/Vc/Tc) that zero-fill
    the rest / non-charge portion of each cycle. Those zeros are "no
    measurement", not a real 0 V / 0 °C reading, and would otherwise drag the
    min/mean voltage and temperature aggregates to non-physical values (e.g.
    min voltage 0 V, spuriously tripping the discharge-cutoff rule). A live
    cell terminal is always well above ~0.5 V, so anything at/near 0 V is rest
    or padding. Falls back to all-True when nothing looks active (e.g. legacy
    full-cycle inputs that include discharge)."""
    series = _as_3_channel(series)
    mask = series[:, 1] > 0.5
    return mask if mask.any() else np.ones(series.shape[0], dtype=bool)


def _compute_aggregates(
    series: np.ndarray,
    charge_cutoff_voltage: float,
    active_mask: Optional[np.ndarray] = None,
) -> dict:
    """Aggregates used by SWRL Families B and C. Channels: [I, V, T].

    ``active_mask`` (when given) restricts the min/mean voltage and
    temperature aggregates to the active charge timesteps — see
    ``_active_charge_mask``. It should be derived from the *query* series and
    reused for the CF so that both are aggregated over the same timesteps
    (the generator can perturb the rest region of a CF to arbitrary non-zero
    values, so a per-series floor would not catch it)."""
    series = _as_3_channel(series)
    I = series[:, 0]
    V = series[:, 1]
    T = series[:, 2]

    if active_mask is None:
        active_mask = np.ones(series.shape[0], dtype=bool)
    Va = V[active_mask]
    Ta = T[active_mask]

    pos = I[I > 0.0]
    neg = np.abs(I[I < 0.0])

    max_charge = float(pos.max()) if pos.size else 0.0
    max_discharge = float(neg.max()) if neg.size else 0.0
    mean_discharge = float(neg.mean()) if neg.size else 0.0

    return {
        "hasMaxVoltage": float(V.max()),
        "hasMinVoltage": float(Va.min()),
        "hasMeanVoltage": float(Va.mean()),
        "hasMaxTemperature": float(T.max()),
        "hasMinTemperature": float(Ta.min()),
        "hasMeanTemperature": float(Ta.mean()),
        "hasMaxChargeCurrentInSeries": max_charge,
        "hasMaxDischargeCurrent": max_discharge,
        "hasMeanDischargeCurrent": mean_discharge,
        "hasMeanCurrentSigned": float(I.mean()),
        "hasTimeAboveChargeCutoff": int((V >= charge_cutoff_voltage).sum()),
    }


def _build_time_series_input(
    onto,
    name: str,
    series: np.ndarray,
    charge_cutoff_voltage: float,
    detailed: bool,
    active_mask: Optional[np.ndarray] = None,
):
    """Create a TimeSeriesInput individual, populate aggregates, and
    optionally create per-timestep Measurement individuals."""
    series = _as_3_channel(series)
    ts_cls = onto.TimeSeriesInput
    ts = ts_cls(name)

    aggs = _compute_aggregates(series, charge_cutoff_voltage, active_mask=active_mask)
    for prop_name, value in aggs.items():
        setattr(ts, prop_name, [value])

    if detailed:
        meas_cls = onto.Measurement
        measurements = []
        for t in range(series.shape[0]):
            m = meas_cls(f"{name}_m{t}")
            m.atTimestep = [int(t)]
            m.hasMeasurementCurrent = [float(series[t, 0])]
            m.hasMeasurementVoltage = [float(series[t, 1])]
            m.hasMeasurementTemperature = [float(series[t, 2])]
            measurements.append(m)
        ts.hasMeasurement = measurements

    # Optional direct sensor linkage for queryability:
    # TimeSeriesInput -> hasSourceSensor -> SosaSensor.
    if hasattr(onto, "hasSourceSensor") and hasattr(onto, "SosaSensor"):
        sensor_names = ["Current", "Voltage", "Temperature"]
        sensors = []
        for s in sensor_names:
            ind_name = f"Sensor_{s}"
            sensor = onto.search_one(iri=f"*{ind_name}")
            if sensor is None:
                sensor = onto.SosaSensor(ind_name)
            sensors.append(sensor)
        ts.hasSourceSensor = sensors

    return ts


def inject_cf(
    onto,
    cf_id: str,
    cf_array: np.ndarray,
    query_array: np.ndarray,
    original_pred: float,
    target_pred: float,
    target_kind: Target,
    cell_spec_iri: str,
    thresholds: dict,
    property_scores: dict,
    charge_cutoff_voltage: float,
    query_id: Optional[str] = None,
    detailed: bool = False,
):
    """Create all ontology individuals for one counterfactual.

    Parameters
    ----------
    onto : owlready2 ontology (already loaded)
    cf_id : unique individual name for the CF
    cf_array / query_array : time-series of shape (T, 3) or (3, T),
        channels [Current, Voltage, Temperature].
    original_pred / target_pred : the model's original prediction and
        the CF's target prediction (numeric).
    target_kind : "SOC" | "SOH" | "EOL" — gates Family C rules.
    cell_spec_iri : IRI of an existing BatteryCellSpecification individual
        carrying the datasheet limits used by Family B.
    thresholds : dict with keys (plausibility, actionability).
    property_scores : same keys — the CF's quality-metric scores.
    charge_cutoff_voltage : used to compute `hasTimeAboveChargeCutoff`.
    query_id : optional explicit name for the QueryInstance; if omitted,
        one is derived from `cf_id`.
    detailed : if True, create per-timestep Measurement individuals
        (expensive for long series).
    """
    missing = set(_PROPERTY_CLASS_NAMES) - set(thresholds)
    if missing:
        raise ValueError(f"thresholds missing keys: {missing}")
    missing = set(_PROPERTY_CLASS_NAMES) - set(property_scores)
    if missing:
        raise ValueError(f"property_scores missing keys: {missing}")

    cell_spec = onto.world[cell_spec_iri]
    if cell_spec is None:
        raise ValueError(f"No individual at IRI {cell_spec_iri!r}")

    cf = onto.CounterfactualExplanation(cf_id)
    cf.hasOriginalValue = [float(original_pred)]
    cf.hasTargetValue = [float(target_pred)]
    cf.hasPredictedTarget = [str(target_kind)]

    # Derive the active-charge mask from the query (where the rest region is a
    # clean zero) and reuse it for the CF, so both aggregate over the same
    # timesteps and the CF's perturbed rest region cannot fake a min/mean.
    active_mask = _active_charge_mask(query_array)

    cf_ts = _build_time_series_input(
        onto,
        name=f"{cf_id}_cf_ts",
        series=cf_array,
        charge_cutoff_voltage=charge_cutoff_voltage,
        detailed=detailed,
        active_mask=active_mask,
    )
    cf.hasCounterfactualTimeSeries = cf_ts

    qi_name = query_id or f"{cf_id}_query"
    qi = onto.QueryInstance(qi_name)
    query_ts = _build_time_series_input(
        onto,
        name=f"{qi_name}_ts",
        series=query_array,
        charge_cutoff_voltage=charge_cutoff_voltage,
        detailed=detailed,
        active_mask=active_mask,
    )
    qi.hasQueryTimeSeries = query_ts
    qi.referencesCellSpecification = cell_spec

    cf.explainsQueryInstance = [qi]

    prop_individuals = []
    for key, cls_name in _PROPERTY_CLASS_NAMES.items():
        prop_cls = getattr(onto, cls_name)
        prop_ind = prop_cls(f"{cf_id}_{key}")
        setattr(prop_ind, _SCORE_PROPERTY_NAMES[key], [float(property_scores[key])])
        prop_individuals.append(prop_ind)
    cf.hasCounterfactualProperty = prop_individuals

    thr = onto.CFPropertyThreshold(f"{cf_id}_thresholds")
    for key, prop_name in _THRESHOLD_PROPERTY_NAMES.items():
        setattr(thr, prop_name, [float(thresholds[key])])
    cf.hasCFPropertyThreshold = thr

    return cf


def run_reasoner_and_tag_realistic(onto) -> dict:
    """Run Pellet and tag every non-Unrealistic CF as Realistic.

    Returns a dict {cf_iri: [class_name, ...]} for inspection.
    """
    with onto:
        sync_reasoner_pellet(
            infer_property_values=True,
            infer_data_property_values=True,
        )

    CF = onto.CounterfactualExplanation
    Unrealistic = onto.UnrealisticCounterfactual
    Realistic = onto.RealisticCounterfactual

    result = {}
    for ind in CF.instances():
        classes = set(ind.is_a)
        if Unrealistic not in classes and not any(
            issubclass(c, Unrealistic) for c in classes if hasattr(c, "mro")
        ):
            if Realistic not in ind.is_a:
                ind.is_a.append(Realistic)
        result[ind.iri] = [c.name for c in ind.is_a if hasattr(c, "name")]
    return result
