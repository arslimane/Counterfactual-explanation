"""
Pure-NumPy replay of the deployed SWRL rule Families B, C and D
(Data/Ontologies/Energetic/battery_xai_ontology.owl, built by
ontology/code/battery_xai_ontology_builder.py).

Aggregates follow ontology/code/ontology_injector._compute_aggregates and
the active-step mask (query V > 0.5 V, reused for the CF). Bands are the
deployed constants unless overridden, so the same code serves

  * the agreement check against Pellet's verdicts (default bands),
  * the threshold-sensitivity sweep (E4),
  * the PyBaMM ground-truth audit (P2).

Family A (CF-quality thresholds) is not replayed: it depends on the
generator's metric objects, not on the signals.
"""
from __future__ import annotations

import numpy as np

DEFAULT_BANDS = {
    # SOC (Family C reject / Family D attach)
    "ocv_up": 0.05, "ocv_down": 0.07, "coulomb": 2.0, "d_ocv": 0.05, "d_coulomb": 2.0,
    # SOH (Family C)
    "arrhenius": 5.0, "charge_crate": 1.0, "discharge": 0.5, "vstress": 5.0,
    "lowtemp": 5.0, "vwindow": 0.1,
    # SOH (Family D)
    "d_arrhenius": 5.0,
}


def active_mask(series):
    m = np.asarray(series)[:, 1] > 0.5
    return m if m.any() else np.ones(len(series), bool)


def aggregates(series, charge_cutoff_v, mask=None):
    s = np.asarray(series, np.float64)
    I, V, T = s[:, 0], s[:, 1], s[:, 2]
    if mask is None:
        mask = np.ones(len(s), bool)
    pos, neg = I[I > 0], np.abs(I[I < 0])
    return {
        "maxV": float(V.max()), "minV": float(V[mask].min()), "meanV": float(V[mask].mean()),
        "maxT": float(T.max()), "minT": float(T[mask].min()), "meanT": float(T[mask].mean()),
        "maxIc": float(pos.max()) if pos.size else 0.0,
        "maxId": float(neg.max()) if neg.size else 0.0,
        "meanId": float(neg.mean()) if neg.size else 0.0,
        "meanI": float(I.mean()),
        "tAbove": int((V >= charge_cutoff_v).sum()),
    }


def family_b(cf, ds):
    """Datasheet limits on the CF aggregates. ``ds`` is a CellDatasheet-like dict."""
    v = []
    if cf["maxV"] > ds["charge_cutoff_v"]: v.append("isVoltageUpperLimitRespected")
    if cf["minV"] < ds["discharge_cutoff_v"]: v.append("isVoltageLowerLimitRespected")
    if cf["maxT"] > ds["max_operating_temp"]: v.append("isMaxTemperatureRespected")
    if cf["minT"] < ds["min_operating_temp"]: v.append("isMinTemperatureRespected")
    # deployed rule compares the MEAN discharge current with the continuous rating
    if cf["meanId"] > ds["max_continuous_current"]: v.append("isContinuousDischargeCurrentRespected")
    if cf["maxId"] > ds["max_peak_discharge_current"]: v.append("isPeakDischargeCurrentRespected")
    if cf["maxIc"] > ds["max_charge_current"]: v.append("isChargeCurrentLimitRespected")
    return v


def family_c(cf, q, target, up, b=DEFAULT_BANDS):
    """Physical-law rejections. ``up``: requested change is an increase."""
    v = []
    if target == "SOC":
        if up:
            if q["meanI"] - cf["meanI"] > b["coulomb"]: v.append("isCoulombCountingLawRespected")
            if q["maxV"] - cf["maxV"] > b["ocv_up"]: v.append("isOCVSOCEndpointLawRespected")
        else:
            if cf["meanI"] - q["meanI"] > b["coulomb"]: v.append("isCoulombCountingLawRespected")
            if cf["maxV"] - q["maxV"] > b["ocv_down"]: v.append("isOCVSOCEndpointLawRespected")
    elif target == "SOH" and up:
        if cf["meanT"] - q["meanT"] > b["arrhenius"]: v.append("isArrheniusSOHLawRespected")
        if cf["maxIc"] - q["maxIc"] > b["charge_crate"]: v.append("isChargeCRateSOHLawRespected")
        if cf["meanId"] - q["meanId"] > b["discharge"]: v.append("isDischargeCurrentSOHLawRespected")
        if cf["tAbove"] - q["tAbove"] > b["vstress"]: v.append("isVoltageStressSOHLawRespected")
        if q["minT"] - cf["minT"] > b["lowtemp"]: v.append("isLowTempChargingSOHLawRespected")
        if (cf["maxV"] - cf["minV"]) - (q["maxV"] - q["minV"]) > b["vwindow"]:
            v.append("isVoltageWindowSOHLawRespected")
    return v


def family_d(cf, q, target, up, b=DEFAULT_BANDS):
    """Semantic chains attached to the CF (positive direction)."""
    ch = []
    if target == "SOC":
        if up:
            if cf["maxV"] - q["maxV"] > b["d_ocv"]: ch.append("Relation_OCVSOCEndpoint")
            if cf["meanI"] - q["meanI"] > b["d_coulomb"]: ch.append("Relation_CoulombCounting")
        else:
            if q["maxV"] - cf["maxV"] > b["d_ocv"]: ch.append("Relation_OCVSOCEndpoint")
            if q["meanI"] - cf["meanI"] > b["d_coulomb"]: ch.append("Relation_CoulombCounting")
    elif target == "SOH" and up:
        if q["meanT"] - cf["meanT"] > b["d_arrhenius"]: ch.append("Relation_ArrheniusAging")
        if q["maxIc"] - cf["maxIc"] > b["charge_crate"]: ch.append("Relation_ChargeCRatePlating")
        if q["meanId"] - cf["meanId"] > b["discharge"]: ch.append("Relation_DischargeStress")
        if q["tAbove"] - cf["tAbove"] > b["vstress"]: ch.append("Relation_VoltageStressSEI")
        if cf["minT"] - q["minT"] > b["lowtemp"]: ch.append("Relation_LowTempPlating")
        if (q["maxV"] - q["minV"]) - (cf["maxV"] - cf["minV"]) > b["vwindow"]:
            ch.append("Relation_VoltageWindow")
    return ch


def judge(cf_series, q_series, ds, target, up, bands=None):
    """Full B+C verdict and D chains for one CF (physical units, [I, V, T])."""
    b = {**DEFAULT_BANDS, **(bands or {})}
    m = active_mask(q_series)
    cf = aggregates(cf_series, ds["charge_cutoff_v"], m)
    q = aggregates(q_series, ds["charge_cutoff_v"], m)
    vb, vc = family_b(cf, ds), family_c(cf, q, target, up, b)
    return {"B": vb, "C": vc, "D": family_d(cf, q, target, up, b),
            "realistic_BC": not (vb or vc)}
