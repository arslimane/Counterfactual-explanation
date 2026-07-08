"""
Map counterfactual feature changes to the battery phenomena that the
modifications would invoke, and wire them into the KG via the
CounterfactualExplanation -> CausalRelationship -> PhenomenonExplanation
-> BatteryPhenomenon chain that the ontology already defines.

Used by `kg_export.py` to populate the empty Q4-style SPARQL query
("phenomena linked to a CF") with concrete instances.

Mapping rules use the same aggregates that `_compute_aggregates`
(in ontology_injector) writes onto each TimeSeriesInput, so this module
re-uses that vocabulary and never re-derives them from raw arrays.
"""
from __future__ import annotations

import types
from typing import Dict, List, Optional, Tuple

import numpy as np
from owlready2 import DataProperty, ObjectProperty, Thing


# Six canonical phenomena that the SOH/SOC SWRL Family-C rules already
# implicitly target. Class names match the ontology builder's classes.
# Descriptions are kept short and actionable for the summary.md.
CANONICAL_PHENOMENA = [
    {
        "class_name": "SEI_Growth",
        "individual": "Phenomenon_SEI_Growth",
        "label": "SEI Growth",
        "description": (
            "Continuous formation of the solid electrolyte interphase on the "
            "anode surface, irreversibly consuming cyclable lithium. "
            "Accelerated by high voltage, high temperature, and time spent "
            "near full state of charge."
        ),
        "mitigation_hint": (
            "Reduce time spent above the charge cutoff and avoid prolonged "
            "high-SoC float."
        ),
    },
    {
        "class_name": "LithiumPlating",
        "individual": "Phenomenon_LithiumPlating",
        "label": "Lithium Plating",
        "description": (
            "Metallic lithium deposition on the anode that occurs when the "
            "negative-electrode potential drops below 0 V vs Li/Li+. Triggered "
            "by high charge C-rates and low temperatures."
        ),
        "mitigation_hint": (
            "Cap charge current and avoid charging at low temperatures."
        ),
    },
    {
        "class_name": "AcceleratedSEIGrowth",
        "individual": "Phenomenon_AcceleratedSEIGrowth",
        "label": "Accelerated SEI Growth",
        "description": (
            "Temperature-enhanced SEI growth following Arrhenius kinetics. "
            "Mean operating temperature is the dominant accelerator."
        ),
        "mitigation_hint": (
            "Lower mean operating temperature; improve thermal management."
        ),
    },
    {
        "class_name": "LowTemperatureDegradation",
        "individual": "Phenomenon_LowTemperatureDegradation",
        "label": "Low-Temperature Degradation",
        "description": (
            "Loss of usable capacity and lithium-plating susceptibility "
            "caused by charging or operating below the manufacturer "
            "recommended minimum temperature."
        ),
        "mitigation_hint": (
            "Pre-heat the cell or restrict charge current when cold."
        ),
    },
    {
        "class_name": "ElectrodeParticleCracking",
        "individual": "Phenomenon_ElectrodeParticleCracking",
        "label": "Electrode Particle Cracking",
        "description": (
            "Mechanical fracture of electrode active-material particles due "
            "to repeated lithiation/delithiation strain, especially under "
            "wide voltage windows (deep depth-of-discharge)."
        ),
        "mitigation_hint": (
            "Narrow the voltage window and avoid full-DoD cycling."
        ),
    },
    {
        "class_name": "ResistanceIncrease",
        "individual": "Phenomenon_ResistanceIncrease",
        "label": "Resistance Increase",
        "description": (
            "Internal-resistance growth from SEI thickening, contact loss, "
            "and electrolyte depletion. Manifests as power fade and joule "
            "heating under sustained high discharge currents."
        ),
        "mitigation_hint": (
            "Reduce sustained discharge current; allow recovery rest "
            "periods."
        ),
    },
]


# =====================================================================
# Focused observable-phenomena catalogue (SOH + SOC)
# ---------------------------------------------------------------------
# A small, scientifically-grounded set of phenomena that can be detected
# directly from the (current, voltage, temperature) traces of a single
# query window. Each entry is materialised as an instance of an existing
# `BatteryPhenomenon` subclass in the OWL, with extra detail properties
# (observability rule, mitigation hint, scientific reference) attached
# at runtime so SPARQL can return a self-contained micro-explainer.
#
# Mapping rationale (per phenomenon -> existing OWL class):
#   SOH-1 PolarizationVoltageShift     -> ChargeTransferKinetics
#   SOH-2 InternalResistanceGrowth     -> ResistanceIncrease
#   SOH-3 CapacityFadeViaShortCC       -> CapacityFade
#   SOH-4 TemperatureRiseUnderLoad     -> JouleHeating
#   SOC-1 TemperatureEffect            -> LowTemperatureDegradation
#   SOC-2 VoltageHysteresis            -> OCV_SOC_Relationship
#   SOC-3 PolarizationOverpotential    -> ChargeTransferKinetics
# =====================================================================

OBSERVABLE_PHENOMENA = {
    "SOH": [
        {
            "class_name": "ChargeTransferKinetics",
            "individual": "Phenomenon_SOH_PolarizationVoltageShift",
            "label": "Polarization-Driven Voltage Curve Shift",
            "detector_id": "soh_polarization",
            "description": (
                "As the cell ages, the effective overpotential under a "
                "given current grows: the discharge / charge voltage "
                "curve flattens earlier and incremental-capacity (ICA) "
                "peaks shift toward lower voltages. Wang et al. "
                "(ACS Omega 2022) report that at 90% SOH after high-T "
                "aging the SEI-film resistance and charge-transfer "
                "resistance approximately double versus a fresh cell, "
                "which is exactly the observed |dV/dt| / ICA-shift "
                "signature."
            ),
            "observability": (
                "On any sustained-current window (|I| > 0.05 * "
                "nominal_capacity for >= 5 consecutive steps), compute "
                "max |dV/dt|. The 0.005 V/step detector threshold is "
                "set at the 'doubled-polarization' regime documented "
                "for ~90% SOH in Wang et al. 2022, so the rule fires "
                "only on cells that have left the fresh-cell envelope."
            ),
            "mitigation_hint": (
                "Lower the applied current or operate in a narrower "
                "voltage band so the polarization overpotential stays "
                "small."
            ),
            "references": [
                "Wang et al. 2022, ACS Omega - Heat Generation and "
                "Degradation Mechanism of Li-ion Batteries during "
                "High-Temperature Aging - "
                "https://doi.org/10.1021/acsomega.2c04093",
                "Eddahech et al. 2014, J. Power Sources 258, 218-227 "
                "- Determination of Li-ion battery SOH based on "
                "constant-voltage charge phase - "
                "https://doi.org/10.1016/j.jpowsour.2013.11.052",
            ],
        },
        {
            "class_name": "ResistanceIncrease",
            "individual": "Phenomenon_SOH_InternalResistanceGrowth",
            "label": "Internal Resistance Growth",
            "detector_id": "soh_resistance",
            "description": (
                "The cell's effective ohmic + interface resistance "
                "grows with cycles (SEI thickening, contact loss, "
                "electrolyte depletion). At every change in current "
                "the terminal voltage shifts by R_internal*dI plus "
                "the polarization overpotential, so |dV/dI| at step "
                "transitions probes resistance directly. Schmitt et "
                "al. (J. Power Sources 2025) report across 814 "
                "commercial NMC / NCA / LFP cells that capacity fade "
                "and 10-second DC-pulse resistance increase follow a "
                "power-law relationship with strong negative Pearson "
                "correlation (>97% of cells)."
            ),
            "observability": (
                "Find timesteps with |dI| > 0.05 * nominal_capacity "
                "(~60 mA for a 1.2 Ah cell) and compute "
                "R_eff = |dV / dI|. A fresh quality 18650 (e.g. "
                "Samsung 25R) shows ~25-50 mOhm DC-IR (Battery "
                "University BU-902); end-of-life cells reach 2-10x "
                "the fresh value (Schmitt et al. 2025). The detector "
                "emits when median R_eff at step transitions exceeds "
                "0.05 Ohm, i.e. at least doubled vs the fresh-cell "
                "baseline."
            ),
            "mitigation_hint": (
                "Reduce current step magnitudes; introduce rest "
                "periods so the next pulse starts from equilibrium. "
                "If R has more than tripled, retire the cell."
            ),
            "references": [
                "Schmitt et al. 2025, J. Power Sources 645, 237907 - "
                "How degradation of Li-ion batteries impacts capacity "
                "fade and resistance increase - "
                "https://doi.org/10.1016/j.jpowsour.2025.237907",
                "Battery University BU-902 - How does internal "
                "resistance affect performance? - "
                "https://batteryuniversity.com/article/"
                "how-does-internal-resistance-affect-performance",
            ],
        },
        {
            "class_name": "CapacityFade",
            "individual": "Phenomenon_SOH_CapacityFadeViaShortCC",
            "label": "Capacity Fade via Shortened CC Phase",
            "detector_id": "soh_short_cc",
            "description": (
                "A standard charge has a constant-current (CC) leg "
                "during which voltage rises to cutoff, then a "
                "constant-voltage (CV) leg during which current "
                "decays at fixed voltage. As usable capacity drops, "
                "the CC leg ends sooner because the cell reaches the "
                "cutoff with less charge delivered. Eddahech et al. "
                "(J. Power Sources 2014) showed the CV-current decay "
                "constant correlates linearly with capacity loss "
                "across NMC / LFP cells, and Weng et al. (J. Power "
                "Sources 2013) used the ICA peak shifts derived from "
                "the same CC trajectory as a robust on-board SOH "
                "indicator."
            ),
            "observability": (
                "Detect a sustained charging period (I > 0.1 * "
                "nominal_capacity for >= 20 steps). Split into CC (V "
                "rising under near-constant I) and CV (V at cutoff, "
                "I decaying). A new cell typically holds CC for "
                "70-90% of the charging window before transitioning "
                "to CV (Eddahech 2014, Weng 2013). The detector "
                "fires when cc_ratio < 0.5, meaning the CC leg has "
                "shrunk by at least 30 percentage points relative to "
                "a fresh cell."
            ),
            "mitigation_hint": (
                "Either accept a longer total charge (larger CV "
                "tail) or replace / recondition the cell; CC "
                "shortening is an irreversible aging signal."
            ),
            "references": [
                "Eddahech et al. 2014, J. Power Sources 258, 218-227 "
                "- Determination of Li-ion battery SOH based on "
                "constant-voltage charge phase - "
                "https://doi.org/10.1016/j.jpowsour.2013.11.052",
                "Weng et al. 2013, J. Power Sources 235, 36-44 - "
                "On-board state of health monitoring of Li-ion "
                "batteries using incremental capacity analysis - "
                "https://doi.org/10.1016/j.jpowsour.2013.02.012",
            ],
        },
        {
            "class_name": "JouleHeating",
            "individual": "Phenomenon_SOH_TemperatureRiseUnderLoad",
            "label": "Temperature Rise Under Load",
            "detector_id": "soh_temp_rise",
            "description": (
                "Aged cells dissipate more energy as heat under the "
                "same applied current because Joule heat scales with "
                "I^2*R and R has grown. Wang et al. (ACS Omega 2022) "
                "report 'when SOH is degraded significantly, the cell "
                "impedance has increased very significantly, "
                "resulting in an increase in Joule heating', and "
                "'with further aging the temperature rise rate "
                "increases significantly'. Waldmann et al. (J. Power "
                "Sources 2014) frame the same phenomenon via an "
                "Arrhenius plot on cycled 18650 cells and identify "
                "25 C as the regime boundary between cold-side "
                "lithium plating and warm-side SEI / cathode "
                "degradation."
            ),
            "observability": (
                "Pick sustained-load windows (|I| > 0.1 * "
                "nominal_capacity for >= 10 steps). Compute "
                "dT = T_end - T_start and dT/dt. Detector thresholds "
                "(dT/dt > 0.05 C/step OR |dT| > 1.0 C over the "
                "loaded window) are calibrated against the ACS Omega "
                "2022 finding that aged-cell temperature rise per "
                "discharge segment is several times the fresh-cell "
                "baseline; well-cooled fresh 18650s typically rise "
                "< 1 C during a few-minute 1C continuous discharge."
            ),
            "mitigation_hint": (
                "Lower the load amplitude, improve cooling, or "
                "shorten the load window. Persistent dT > 5 C at 1C "
                "rate is a clear retirement signal."
            ),
            "references": [
                "Wang et al. 2022, ACS Omega - Heat Generation and "
                "Degradation Mechanism of Li-ion Batteries during "
                "High-Temperature Aging - "
                "https://doi.org/10.1021/acsomega.2c04093",
                "Waldmann et al. 2014, J. Power Sources 262, 129-135 "
                "- Temperature dependent ageing mechanisms - "
                "https://doi.org/10.1016/j.jpowsour.2014.03.112",
            ],
        },
    ],
    "SOC": [
        {
            "class_name": "LowTemperatureDegradation",
            "individual": "Phenomenon_SOC_TemperatureEffect",
            "label": "Temperature Effect on V<->SOC",
            "detector_id": "soc_temperature_effect",
            "description": (
                "Lithium-ion diffusion, electrolyte conductivity and "
                "charge-transfer kinetics change with temperature, so "
                "the open-circuit voltage at a given true SOC shifts. "
                "Zhang et al. (Energies 2018) characterised the "
                "OCV-SOC curve at -20, 0, 25 and 45 C and report a "
                "uniform downward shift at higher T versus the room-"
                "temperature reference. The temperature-coefficient "
                "of voltage (TCV) on common chemistries lies around "
                "200-500 uV/C (Plett ECE5710 lecture notes; Linear "
                "Tech app notes), so a 10 C deviation from the "
                "OCV-table reference biases the inferred SOC by "
                "2-5 mV worth of voltage - small in absolute terms "
                "but enough to skew estimates in the flat LFP / NMC "
                "plateaus where dV/dSOC is small."
            ),
            "observability": (
                "Bidirectional: emit if the window's mean temperature "
                "lies more than 5 C outside the 20-25 C reference range "
                "the OCV table was characterised against. Cold (mean T "
                "< 15 C) biases V-based SOC downward; hot (mean T > 30 "
                "C) biases it upward."
            ),
            "mitigation_hint": (
                "Use a temperature-dependent OCV table or a "
                "temperature-aware equivalent-circuit / Kalman model "
                "with a temperature state, as in Plett (J. Power "
                "Sources 2004 Part 2)."
            ),
            "references": [
                "Zhang et al. 2018, Energies 11(9), 2408 - OCV and "
                "SOC characterization of high-capacity Li-ion battery "
                "under different temperatures - "
                "https://doi.org/10.3390/en11092408",
                "Plett 2004, J. Power Sources 134(2), 262-276 - EKF "
                "for BMS, Part 2: Modeling and Identification - "
                "https://doi.org/10.1016/j.jpowsour.2004.02.032",
                "Waldmann et al. 2014, J. Power Sources 262, 129-135 "
                "- Temperature-dependent ageing mechanisms (defines "
                "the 25 C regime boundary) - "
                "https://doi.org/10.1016/j.jpowsour.2014.03.112",
            ],
        },
        {
            "class_name": "OCV_SOC_Relationship",
            "individual": "Phenomenon_SOC_VoltageHysteresis",
            "label": "Voltage Hysteresis (Charge vs Discharge)",
            "detector_id": "soc_voltage_hysteresis",
            "description": (
                "At the same true SOC, the open-circuit voltage after "
                "a charging trajectory is higher than after a "
                "discharging trajectory by tens of millivolts. The "
                "effect is especially strong in LFP / graphite "
                "chemistries because of staging in graphite and the "
                "two-phase Li-FePO4 transition. Hofmann et al. "
                "(Communications Engineering 2024) quantify LFP "
                "hysteresis at up to 20 mV; Roscher & Sauer (IEEE "
                "PESS 2016) report that LFP hysteresis grows by "
                "~13 mV between 25 C and 0 C. A naive V -> SOC "
                "inversion is therefore multi-valued: the same "
                "voltage maps to different SOCs depending on the "
                "direction of travel."
            ),
            "observability": (
                "Split the window into charging steps (I > 0.1 A) "
                "and discharging steps (I < -0.1 A). If both subsets "
                "have >= 5 steps and |mean(V_charge) - "
                "mean(V_discharge)| > 0.05 V, the gap is well above "
                "the intrinsic 5-20 mV LFP hysteresis (Hofmann et "
                "al. 2024) and into the regime where voltage-only "
                "SOC inversion meaningfully fails."
            ),
            "mitigation_hint": (
                "Use Plett's one-state hysteresis model "
                "(J. Power Sources 2004 Part 2) or dual OCV maps "
                "(charge / discharge) with an extended Kalman "
                "filter that carries a hysteresis state."
            ),
            "references": [
                "Plett 2004, J. Power Sources 134(2), 262-276 - EKF "
                "for BMS Part 2: Modeling and Identification "
                "(one-state hysteresis) - "
                "https://doi.org/10.1016/j.jpowsour.2004.02.032",
                "Hofmann et al. 2024, Communications Engineering - "
                "A physically motivated voltage hysteresis model "
                "for Li-ion batteries - "
                "https://doi.org/10.1038/s44172-024-00221-4",
                "Roscher & Sauer 2016, IEEE PESS - Influence of "
                "temperature and charge-discharge rate on OCV "
                "hysteresis of an LFP cell - "
                "https://doi.org/10.1109/PESS.2016.7520299",
            ],
        },
        {
            "class_name": "ChargeTransferKinetics",
            "individual": "Phenomenon_SOC_PolarizationOverpotential",
            "label": "Polarization Overpotential / IR Drop",
            "detector_id": "soc_polarization",
            "description": (
                "Under load the measured terminal voltage is "
                "V = OCV - I*R - eta(I, SOC, T). Sudden current "
                "increases produce a voltage sag of magnitude R*dI "
                "(immediate, ohmic) plus a slower diffusion / "
                "charge-transfer eta build-up; once current is "
                "removed, voltage rebounds toward OCV. Plett (J. "
                "Power Sources 2004 Parts 2-3) standardised the RC "
                "ECM that decomposes V_term into these three terms "
                "for use in extended Kalman filters. Yang et al. "
                "(PNAS 2018) show that during fast charging the "
                "anode polarization can drive the graphite potential "
                "below 0 V vs Li/Li+, the threshold for lithium "
                "plating - so the same overpotential signal is also "
                "the leading indicator of plating risk on the SOH "
                "side."
            ),
            "observability": (
                "Two complementary signals. (a) step-onset: at any "
                "current step where |dI| > 1 A, the immediate |dV| at "
                "the transition exceeds 0.05 V (= R*dI + eta). "
                "(b) sustained-load drift: across any sustained window "
                "(|I| > 1 A for >= 8 steps), the V range under "
                "near-constant current exceeds 0.05 V (polarization + "
                "diffusion build-up)."
            ),
            "mitigation_hint": (
                "Apply a rest-period correction, use Plett's RC ECM "
                "(J. Power Sources 2004 Parts 2-3), or run a Kalman "
                "filter that carries explicit polarization states."
            ),
            "references": [
                "Plett 2004, J. Power Sources 134(2), 262-276 - EKF "
                "for BMS Part 2: Modeling and Identification - "
                "https://doi.org/10.1016/j.jpowsour.2004.02.032",
                "Plett 2004, J. Power Sources 134(2), 277-292 - EKF "
                "for BMS Part 3: State and Parameter Estimation - "
                "https://doi.org/10.1016/j.jpowsour.2004.02.033",
                "Yang et al. 2018, PNAS 115(28), 7266-7271 - Fast "
                "charging of Li-ion batteries at all temperatures "
                "(graphite anode potential vs Li/Li+ threshold) - "
                "https://doi.org/10.1073/pnas.1807115115",
            ],
        },
    ],
}


def _all_observable_phenomena() -> List[dict]:
    seen: set = set()
    out: List[dict] = []
    for entries in OBSERVABLE_PHENOMENA.values():
        for spec in entries:
            if spec["individual"] in seen:
                continue
            seen.add(spec["individual"])
            out.append(spec)
    return out


def bootstrap_phenomena(onto, target_kind: Optional[str] = None) -> Dict[str, object]:
    """Create or update phenomenon individuals for the given target.

    Two layers are bootstrapped:
      1. The legacy `CANONICAL_PHENOMENA` (SEI growth, lithium plating, ...)
         which the per-CF aggregate-shift inference still references.
      2. The focused `OBSERVABLE_PHENOMENA[target_kind]` set (4 SOH or
         3 SOC), with observability rule, mitigation hint and scientific
         references attached as data properties.

    `target_kind` may be "SOH", "SOC" or None (None bootstraps both
    catalogues). Returns `{individual_name: ind}` for every phenomenon
    individual that was created or found.

    The data properties `hasObservabilityRule`, `hasMitigationHint`,
    `hasScientificReference` are declared at runtime via `_make_prop`
    (the same idiom that already works for `revealsRootCause` etc.) so
    no edits to the source OWL file are required.
    """
    out: Dict[str, object] = {}

    # Layer 1: legacy underlying-mechanism catalogue ---------------------
    for spec in CANONICAL_PHENOMENA:
        ind = onto.search_one(iri=f"*{spec['individual']}")
        if ind is None:
            cls = getattr(onto, spec["class_name"], None)
            if cls is None:
                continue
            ind = cls(spec["individual"])
        if getattr(onto, "hasPhenomenonName", None) is not None:
            ind.hasPhenomenonName = [spec["label"]]
        if getattr(onto, "hasPhenomenonDescription", None) is not None:
            ind.hasPhenomenonDescription = [spec["description"]]
        out[spec["individual"]] = ind

    # Layer 2: focused observable phenomena (target-aware) --------------
    _ensure_observable_detail_props(onto)
    selected: List[dict]
    if target_kind in OBSERVABLE_PHENOMENA:
        selected = list(OBSERVABLE_PHENOMENA[target_kind])
    else:
        selected = _all_observable_phenomena()

    for spec in selected:
        ind = onto.search_one(iri=f"*{spec['individual']}")
        if ind is None:
            cls = getattr(onto, spec["class_name"], None)
            if cls is None:
                continue
            ind = cls(spec["individual"])
        if getattr(onto, "hasPhenomenonName", None) is not None:
            ind.hasPhenomenonName = [spec["label"]]
        if getattr(onto, "hasPhenomenonDescription", None) is not None:
            ind.hasPhenomenonDescription = [spec["description"]]
        if getattr(onto, "hasObservabilityRule", None) is not None:
            ind.hasObservabilityRule = [spec["observability"]]
        if getattr(onto, "hasMitigationHint", None) is not None:
            ind.hasMitigationHint = [spec["mitigation_hint"]]
        if getattr(onto, "hasScientificReference", None) is not None:
            ind.hasScientificReference = list(spec["references"])
        out[spec["individual"]] = ind

    return out


def _ensure_observable_detail_props(onto) -> None:
    """Declare the four runtime data properties used by the focused
    observable-phenomena catalogue. Idempotent.

    These are attached to phenomenon individuals (not OperatingEpisodes)
    so SPARQL can answer "what is this phenomenon, how is it observed,
    what makes it go away?" for any phenomenon -- not just the ones
    triggered in this query.
    """
    _make_prop(onto, "hasObservabilityRule", DataProperty, {
        "range": [str],
        "comment": [
            "Free-text rule describing how this phenomenon is detected "
            "from raw sensor traces."
        ],
    })
    _make_prop(onto, "hasMitigationHint", DataProperty, {
        "range": [str],
        "comment": [
            "Free-text suggestion describing how to remove or reduce "
            "this phenomenon."
        ],
    })
    _make_prop(onto, "hasScientificReference", DataProperty, {
        "range": [str],
        "comment": [
            "Citation supporting the phenomenon's mechanism or "
            "observability rule."
        ],
    })
    _make_prop(onto, "hasObservedSignal", DataProperty, {
        "range": [str],
        "comment": [
            "Numeric description of the raw signal measurement that "
            "actually fired the detector for this episode."
        ],
    })


def _delta(cf_val: float, q_val: float) -> Dict[str, float]:
    return {
        "query": float(q_val),
        "cf": float(cf_val),
        "delta": float(cf_val - q_val),
    }


def infer_phenomena_from_changes(
    query_aggs: dict,
    cf_aggs: dict,
    target_kind: str,
    direction: str = "greater",
    datasheet=None,
) -> List[dict]:
    """Pick the legacy underlying-mechanism phenomena that the CF's
    aggregate-level shifts plausibly invoke or relieve.

    Each rule only fires when the change crosses a literature-grounded
    regime boundary, not on arbitrary small deltas. Source citations:

      * 25 C is the plating-vs-SEI-degradation boundary on cycled
        18650 cells: Waldmann et al. 2014, J. Power Sources 262,
        129-135 (https://doi.org/10.1016/j.jpowsour.2014.03.112).
      * Safe charge C-rate vs T: 4C @ 25 C, 1.5C @ 10 C, ~C/1.5 @ 0 C:
        Yang et al. 2018, PNAS 115(28), 7266-7271
        (https://doi.org/10.1073/pnas.1807115115). We use the cell's
        datasheet `max_charge_current` as the regime boundary.
      * SOH temperature-rise / Joule-heating regime grows steeply
        once R has roughly doubled at high-T cycling: Wang et al.
        2022, ACS Omega (https://doi.org/10.1021/acsomega.2c04093).
      * Wide voltage window / DoD stress is reported as an
        electrode-particle-cracking driver in standard aging reviews
        (Vetter et al. 2005, J. Power Sources, https://doi.org/10.1016/
        j.jpowsour.2005.01.006).

    `datasheet` carries the cell-specific limits used as boundaries.
    If absent, we fall back to safe defaults that minimise false
    positives on benign measurement windows.
    """
    out: List[dict] = []
    if not query_aggs or not cf_aggs:
        return out

    # --- Boundaries (literature-grounded; no arbitrary deltas) -------
    # Waldmann 2014 plating-vs-SEI regime boundary; we only flag a
    # cold-charge concern when one side of the comparison actually
    # falls below the boundary.
    PLATING_T_C = 25.0
    # Yang 2018 PNAS: at 25 C up to 4C is safe; we use the cell's
    # rated continuous charge current as the in-spec C-rate boundary.
    rated_charge = float(getattr(datasheet, "max_charge_current", 4.0) or 4.0)
    # Wang 2022 ACS Omega: doubled R is the visible regime; for
    # discharge current we use rated continuous as the spec boundary.
    rated_discharge = float(getattr(datasheet, "max_continuous_current", 30.0) or 30.0)
    # Vetter 2005: deep DoD = > ~80% of nominal V window.
    cutoff_high = float(getattr(datasheet, "charge_cutoff_v", 3.6) or 3.6)
    cutoff_low = float(getattr(datasheet, "discharge_cutoff_v", 2.0) or 2.0)
    nominal_window = max(0.1, cutoff_high - cutoff_low)
    DEEP_DOD_FRACTION = 0.8  # > 80% of nominal V swing

    def _record(individual: str, evidence: str, change: dict) -> None:
        out.append({
            "individual": individual,
            "evidence": evidence,
            "change": change,
        })

    # --- Lithium plating: peak charge current vs datasheet C-rate ----
    q_max_charge = float(query_aggs.get("hasMaxChargeCurrentInSeries", 0.0))
    cf_max_charge = float(cf_aggs.get("hasMaxChargeCurrentInSeries", 0.0))
    q_above_rate = q_max_charge > rated_charge
    cf_above_rate = cf_max_charge > rated_charge
    if q_above_rate != cf_above_rate:
        if cf_above_rate:
            evidence = (
                f"Peak charge current rose {q_max_charge:.3f} A -> "
                f"{cf_max_charge:.3f} A and crossed the {rated_charge:.2f} A "
                f"datasheet limit. Yang et al. (PNAS 2018) show that anode "
                f"polarization at supra-rated C-rates can drive the graphite "
                f"potential below 0 V vs Li/Li+, the lithium-plating "
                f"threshold."
            )
        else:
            evidence = (
                f"Peak charge current dropped {q_max_charge:.3f} A -> "
                f"{cf_max_charge:.3f} A, returning below the "
                f"{rated_charge:.2f} A datasheet limit and out of the "
                f"plating regime described by Yang et al. (PNAS 2018)."
            )
        _record("Phenomenon_LithiumPlating", evidence,
                _delta(cf_max_charge, q_max_charge))

    # --- Accelerated SEI growth: mean temperature crossing 25 C ------
    # Waldmann 2014: above 25 C cycling shifts the dominant aging mode
    # toward cathode degeneration + SEI growth (i.e. Arrhenius-side).
    q_mean_t = float(query_aggs.get("hasMeanTemperature", 25.0))
    cf_mean_t = float(cf_aggs.get("hasMeanTemperature", 25.0))
    q_warm = q_mean_t > PLATING_T_C
    cf_warm = cf_mean_t > PLATING_T_C
    if q_warm != cf_warm and abs(q_mean_t - cf_mean_t) >= 1.0:
        if cf_warm:
            evidence = (
                f"Mean temperature rose {q_mean_t:.2f} C -> "
                f"{cf_mean_t:.2f} C and crossed the 25 C boundary above "
                f"which Waldmann et al. (2014) identify Arrhenius-driven "
                f"SEI growth as the dominant aging mode."
            )
        else:
            evidence = (
                f"Mean temperature dropped {q_mean_t:.2f} C -> "
                f"{cf_mean_t:.2f} C and fell below the 25 C boundary used "
                f"by Waldmann et al. (2014) to separate SEI-growth-"
                f"dominated aging from plating-dominated aging."
            )
        _record("Phenomenon_AcceleratedSEIGrowth", evidence,
                _delta(cf_mean_t, q_mean_t))

    # --- SEI growth: time above charge cutoff (high-V residence) -----
    # Vetter 2005 / Wang 2022: time spent at the upper voltage limit
    # is a primary driver of SEI thickening. Threshold: any non-trivial
    # change of >= 5 timesteps (a real second(s)-of-residence change,
    # not 1-step jitter).
    q_above = float(query_aggs.get("hasTimeAboveChargeCutoff", 0.0))
    cf_above = float(cf_aggs.get("hasTimeAboveChargeCutoff", 0.0))
    if abs(cf_above - q_above) >= 5.0:
        if cf_above < q_above:
            evidence = (
                f"Time above charge cutoff dropped {q_above:.0f} -> "
                f"{cf_above:.0f} steps, reducing the high-voltage "
                f"residence time that Vetter et al. (2005) identify as a "
                f"primary SEI-growth driver."
            )
        else:
            evidence = (
                f"Time above charge cutoff rose {q_above:.0f} -> "
                f"{cf_above:.0f} steps, increasing the high-voltage "
                f"residence time that Vetter et al. (2005) identify as a "
                f"primary SEI-growth driver."
            )
        _record("Phenomenon_SEI_Growth", evidence,
                _delta(cf_above, q_above))

    # --- Low-temperature degradation: min T crosses 25 C boundary ----
    # We only fire when the cold-side condition actually crosses the
    # Waldmann 25 C plating boundary. A change like 26 C -> 24 C does
    # cross it but is at the edge -- we additionally require >= 5 C
    # of separation between the regimes so we don't claim a meaningful
    # plating risk shift on micro-deltas.
    q_min_t = float(query_aggs.get("hasMinTemperature", 25.0))
    cf_min_t = float(cf_aggs.get("hasMinTemperature", 25.0))
    q_cold = q_min_t < PLATING_T_C
    cf_cold = cf_min_t < PLATING_T_C
    if q_cold != cf_cold and abs(q_min_t - cf_min_t) >= 5.0:
        if cf_cold:
            evidence = (
                f"Minimum temperature dropped {q_min_t:.2f} C -> "
                f"{cf_min_t:.2f} C, crossing the 25 C boundary below which "
                f"Waldmann et al. (2014) identify lithium plating as the "
                f"dominant aging mode under charging."
            )
        else:
            evidence = (
                f"Minimum temperature rose {q_min_t:.2f} C -> "
                f"{cf_min_t:.2f} C, returning above the 25 C boundary that "
                f"Waldmann et al. (2014) use to delimit the plating-driven "
                f"aging regime."
            )
        _record("Phenomenon_LowTemperatureDegradation", evidence,
                _delta(cf_min_t, q_min_t))

    # --- Resistance increase: mean discharge magnitude vs spec -------
    q_mean_dis = float(query_aggs.get("hasMeanDischargeCurrent", 0.0))
    cf_mean_dis = float(cf_aggs.get("hasMeanDischargeCurrent", 0.0))
    q_above_dis = q_mean_dis > rated_discharge
    cf_above_dis = cf_mean_dis > rated_discharge
    if q_above_dis != cf_above_dis:
        if cf_above_dis:
            evidence = (
                f"Mean discharge current rose {q_mean_dis:.3f} A -> "
                f"{cf_mean_dis:.3f} A and crossed the {rated_discharge:.2f} "
                f"A continuous rating - Joule heating (~ I^2 R, ACS Omega "
                f"2022) accelerates impedance growth above this boundary."
            )
        else:
            evidence = (
                f"Mean discharge current dropped {q_mean_dis:.3f} A -> "
                f"{cf_mean_dis:.3f} A, returning below the "
                f"{rated_discharge:.2f} A continuous rating and out of the "
                f"Joule-heating-driven impedance-growth regime (ACS Omega "
                f"2022)."
            )
        _record("Phenomenon_ResistanceIncrease", evidence,
                _delta(cf_mean_dis, q_mean_dis))

    # --- Electrode particle cracking: deep-DoD threshold -------------
    q_window = float(query_aggs.get("hasMaxVoltage", 0.0)) - float(
        query_aggs.get("hasMinVoltage", 0.0)
    )
    cf_window = float(cf_aggs.get("hasMaxVoltage", 0.0)) - float(
        cf_aggs.get("hasMinVoltage", 0.0)
    )
    deep_dod_threshold = DEEP_DOD_FRACTION * nominal_window
    q_deep = q_window > deep_dod_threshold
    cf_deep = cf_window > deep_dod_threshold
    if q_deep != cf_deep:
        if cf_deep:
            evidence = (
                f"Voltage window widened {q_window:.3f} V -> "
                f"{cf_window:.3f} V, crossing the {deep_dod_threshold:.3f} "
                f"V (= {int(DEEP_DOD_FRACTION * 100)}% of {nominal_window:.3f} "
                f"V nominal) deep-DoD threshold associated with electrode "
                f"particle cracking (Vetter et al. 2005, J. Power Sources)."
            )
        else:
            evidence = (
                f"Voltage window narrowed {q_window:.3f} V -> "
                f"{cf_window:.3f} V, returning below the "
                f"{deep_dod_threshold:.3f} V deep-DoD threshold (Vetter et "
                f"al. 2005)."
            )
        _record("Phenomenon_ElectrodeParticleCracking", evidence,
                _delta(cf_window, q_window))

    # --- Directional (within-regime) interventions ------------------
    # The boundary rules above only fire when a quantity CROSSES a regime
    # threshold. A realistic SOH-recovery CF usually RELIEVES stress without
    # crossing a boundary — e.g. trimming peak temperature 56 -> 51 C or peak
    # charge current 4.0 -> 3.5 A. Surface those so the explanation reflects the
    # actual intervention (e.g. "the change lowered temperature"). Fire only on a
    # meaningful relieving reduction, and skip a phenomenon a boundary rule above
    # already recorded.
    recorded = {e["individual"] for e in out}

    q_max_t = float(query_aggs.get("hasMaxTemperature", 0.0))
    cf_max_t = float(cf_aggs.get("hasMaxTemperature", 0.0))
    if ("Phenomenon_AcceleratedSEIGrowth" not in recorded
            and (q_max_t - cf_max_t) >= 2.0):
        _record(
            "Phenomenon_AcceleratedSEIGrowth",
            f"Peak temperature lowered {q_max_t:.2f} C -> {cf_max_t:.2f} C "
            f"(-{q_max_t - cf_max_t:.2f} C). A lower peak temperature slows the "
            f"Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang "
            f"2022, ACS Omega) — a direct SOH-recovery lever.",
            _delta(cf_max_t, q_max_t),
        )

    q_mean_t2 = float(query_aggs.get("hasMeanTemperature", 0.0))
    cf_mean_t2 = float(cf_aggs.get("hasMeanTemperature", 0.0))
    if ("Phenomenon_AcceleratedSEIGrowth" not in {e["individual"] for e in out}
            and (q_mean_t2 - cf_mean_t2) >= 1.0):
        _record(
            "Phenomenon_AcceleratedSEIGrowth",
            f"Mean temperature lowered {q_mean_t2:.2f} C -> {cf_mean_t2:.2f} C "
            f"(-{q_mean_t2 - cf_mean_t2:.2f} C), reducing the Arrhenius-driven "
            f"SEI-growth rate (Waldmann 2014).",
            _delta(cf_mean_t2, q_mean_t2),
        )

    if ("Phenomenon_LithiumPlating" not in recorded
            and (q_max_charge - cf_max_charge) >= 0.3):
        _record(
            "Phenomenon_LithiumPlating",
            f"Peak charge current lowered {q_max_charge:.2f} A -> "
            f"{cf_max_charge:.2f} A (-{q_max_charge - cf_max_charge:.2f} A). A "
            f"gentler charge rate reduces anode polarization / lithium-plating "
            f"stress (Yang et al., PNAS 2018) — an SOH-recovery lever.",
            _delta(cf_max_charge, q_max_charge),
        )

    return out


def link_cf_to_phenomena(
    onto,
    cf_ind,
    mapped: List[dict],
    cell_ind=None,
    phenomena_inds: Optional[Dict[str, object]] = None,
) -> List[dict]:
    """For each entry in `mapped`, create a CausalRelationship and a
    PhenomenonExplanation, wire them through the CF, and assert
    cell exhibits phenomenon.

    Returns the input `mapped` list augmented with the created
    individuals so the caller can render evidence in summary.md.
    """
    if not mapped:
        return mapped

    if phenomena_inds is None:
        phenomena_inds = {
            spec["individual"]: onto.search_one(iri=f"*{spec['individual']}")
            for spec in CANONICAL_PHENOMENA
        }

    cr_cls = getattr(onto, "DirectCausalRelationship", None) or getattr(
        onto, "CausalRelationship"
    )
    pe_cls = onto.PhenomenonExplanation

    cf_name = getattr(cf_ind, "name", "CF")
    crs = list(getattr(cf_ind, "revealsCausalRelationship", []) or [])

    for idx, item in enumerate(mapped):
        ph_ind = phenomena_inds.get(item["individual"])
        if ph_ind is None:
            continue

        cr = cr_cls(f"{cf_name}_CR_{idx}")
        if hasattr(onto, "hasCausalDirection"):
            cr.hasCausalDirection = ["modification -> mitigation"]

        pe = pe_cls(f"{cf_name}_PE_{idx}")
        if hasattr(onto, "hasPhenomenonExplanationText"):
            pe.hasPhenomenonExplanationText = [item["evidence"]]
        if hasattr(onto, "hasExplanationConfidence"):
            pe.hasExplanationConfidence = [0.8]

        cr.explainedByPhenomenon = [pe]
        pe.invokesPhenomenon = [ph_ind]

        crs.append(cr)
        item["cr_ind"] = cr
        item["pe_ind"] = pe
        item["phenomenon_ind"] = ph_ind

    cf_ind.revealsCausalRelationship = crs

    if cell_ind is not None and hasattr(onto, "exhibits"):
        existing = list(getattr(cell_ind, "exhibits", []) or [])
        for item in mapped:
            ph_ind = item.get("phenomenon_ind")
            if ph_ind is not None and ph_ind not in existing:
                existing.append(ph_ind)
        cell_ind.exhibits = existing

    return mapped


# =====================================================================
# Operating-episode layer
# ---------------------------------------------------------------------
# The CF<->phenomenon mapping above explains *modifications*. But the
# user often wants to know "what actually happened to the cell, and why
# does that matter?" -- i.e. concrete physical events recorded in the
# query window (high-V hold, cold-charge pulse, deep discharge ...) and
# the named phenomenon each event drives.
#
# This layer detects such episodes from the raw query time series, lifts
# them into KG individuals tied to the cell, links each episode to the
# phenomenon(s) it triggers, and lets each CF declare which episodes it
# resolved. SPARQL can then answer: "what events did this cell experience,
# what phenomena do they invoke, and which CF mitigates each event?"
# =====================================================================

EPISODE_CLASSES = [
    ("OperatingEpisode", None,
     "A concrete physical event detected on the cell's measured time "
     "series. Subclasses correspond to focused observable phenomena "
     "for SOH and SOC."),
    # ---- SOH episodes ------------------------------------------------
    ("SOHPolarizationVoltageShiftEpisode", "OperatingEpisode",
     "Window where the voltage curve flattens / shifts under sustained "
     "current at a rate well above a healthy cell's baseline."),
    ("SOHInternalResistanceGrowthEpisode", "OperatingEpisode",
     "Window where the |dV/dI| extracted at current step transitions "
     "exceeds the expected fresh-cell internal resistance."),
    ("SOHCapacityFadeViaShortCCEpisode", "OperatingEpisode",
     "Charging window in which the constant-current (CC) phase ends "
     "early because the cell hits the cutoff voltage with reduced "
     "delivered capacity."),
    ("SOHTemperatureRiseUnderLoadEpisode", "OperatingEpisode",
     "Sustained-load window where dT/dt or total dT exceeds the "
     "expected heat-generation envelope for a healthy cell."),
    # ---- SOC episodes ------------------------------------------------
    ("SOCTemperatureEffectEpisode", "OperatingEpisode",
     "Window operated at low temperature so that the room-temperature "
     "OCV table biases any voltage-based SOC estimate."),
    ("SOCVoltageHysteresisEpisode", "OperatingEpisode",
     "Window containing both charge and discharge segments whose mean "
     "terminal voltages differ significantly at similar SOC -- the "
     "V <-> SOC mapping becomes multi-valued."),
    ("SOCPolarizationOverpotentialEpisode", "OperatingEpisode",
     "Window containing a current pulse that produces a substantial "
     "voltage sag, exposing the IR + polarization overpotential that "
     "drifts a V-based SOC estimator."),
]

EPISODE_PROPERTIES = {
    "experiencedEpisode": ("ObjectProperty", "BatteryCell", "OperatingEpisode",
        "Links a battery cell to an operating episode detected on its "
        "time-series window."),
    "triggersPhenomenon": ("ObjectProperty", "OperatingEpisode", None,
        "Links an operating episode to the battery phenomenon(s) it "
        "drives or accelerates."),
    "cfResolvesEpisode": ("ObjectProperty", "CounterfactualExplanation",
        "OperatingEpisode",
        "Asserts that the counterfactual modification eliminates the "
        "physical condition that defines this episode."),
    "episodeOfCF": ("ObjectProperty", "OperatingEpisode",
        "CounterfactualExplanation",
        "Links an operating episode detected on a counterfactual "
        "time series back to the CF that produced it."),
    "episodeOfQuery": ("ObjectProperty", "OperatingEpisode", "QueryInstance",
        "Links an operating episode back to the query window that "
        "evidenced it."),
}

EPISODE_DATA_PROPERTIES = {
    "hasEpisodeStartStep": "Index of the first timestep of the episode.",
    "hasEpisodeEndStep": "Index of the last timestep of the episode (inclusive).",
    "hasEpisodeDurationSteps": "Number of timesteps the episode spans.",
    "hasEpisodeMagnitude": "Severity-defining magnitude of the episode "
        "(e.g. peak current in A, peak voltage in V, mean temperature in C).",
    "hasEpisodeNarrative": "One-sentence human-readable description of "
        "what happened during this episode.",
    "hasEpisodeSeverity": "Qualitative severity tag: 'low' | 'medium' | 'high'.",
    "hasEpisodeMagnitudeUnit": "Physical unit of hasEpisodeMagnitude.",
}


def _make_prop(onto, name: str, base, attrs: dict):
    """Bind a runtime-declared property to *onto*'s namespace.

    The standard ``with onto: class Foo(ObjectProperty): ...`` idiom
    fails to register a property on the underlying world's quad store
    when called from inside an imported helper function. ``types.new_class``
    with an explicit namespace via ``exec_body`` works in both contexts.
    """
    existing = getattr(onto, name, None)
    if existing is not None:
        return existing
    body = dict(attrs)
    body["namespace"] = onto

    def _exec(ns):
        ns.update(body)

    return types.new_class(name, (base,), {}, _exec)


def _make_class(onto, name: str, parent_name: Optional[str], comment: str):
    existing = getattr(onto, name, None)
    if existing is not None:
        return existing
    parent = (
        getattr(onto, parent_name) if parent_name and getattr(onto, parent_name, None)
        else Thing
    )
    body = {"namespace": onto, "comment": [comment]}

    def _exec(ns):
        ns.update(body)

    return types.new_class(name, (parent,), {}, _exec)


def bootstrap_episode_schema(onto) -> None:
    """Idempotently declare the OperatingEpisode class hierarchy plus
    the four object properties and the seven data properties used by
    the episode layer."""
    for name, parent_name, comment in EPISODE_CLASSES:
        _make_class(onto, name, parent_name, comment)

    for prop_name, (kind, dom_name, rng_name, comment) in EPISODE_PROPERTIES.items():
        base = ObjectProperty if kind == "ObjectProperty" else DataProperty
        attrs: dict = {"comment": [comment]}
        dom = getattr(onto, dom_name, None) if dom_name else None
        rng = getattr(onto, rng_name, None) if rng_name else None
        if dom is not None:
            attrs["domain"] = [dom]
        if rng is not None:
            attrs["range"] = [rng]
        _make_prop(onto, prop_name, base, attrs)

    for prop_name, comment in EPISODE_DATA_PROPERTIES.items():
        attrs = {
            "domain": [onto.OperatingEpisode],
            "range": [str if "Severity" in prop_name or "Narrative" in prop_name
                      or "Unit" in prop_name else float],
            "comment": [comment],
        }
        _make_prop(onto, prop_name, DataProperty, attrs)


# --------------------------------------------------------------- detection

def _find_runs(mask: np.ndarray) -> List[Tuple[int, int]]:
    """Return list of (start, end_inclusive) for True runs in `mask`."""
    if not np.any(mask):
        return []
    diff = np.diff(np.concatenate([[0], mask.astype(int), [0]]))
    starts = np.where(diff == 1)[0]
    ends = np.where(diff == -1)[0] - 1
    return list(zip(starts.tolist(), ends.tolist()))


def _episode(
    cls_name: str,
    label: str,
    narrative: str,
    start: int,
    end: int,
    magnitude: float,
    magnitude_unit: str,
    severity: str,
    phenomena: List[str],
    extra: Optional[dict] = None,
) -> dict:
    out = {
        "class": cls_name,
        "label": label,
        "narrative": narrative,
        "start_step": int(start),
        "end_step": int(end),
        "duration_steps": int(end - start + 1),
        "magnitude": float(magnitude),
        "magnitude_unit": magnitude_unit,
        "severity": severity,
        "phenomena": list(phenomena),
    }
    if extra:
        out.update(extra)
    return out


# =====================================================================
# Focused observable-phenomena detectors
# ---------------------------------------------------------------------
# Each detector takes (query_phys, datasheet) and returns zero or more
# `_episode(...)` dicts. Detectors are registered by their `detector_id`
# in DETECTOR_REGISTRY so `cf_resolves_episode` can re-run the same
# detector on the CF to decide whether the CF eliminated the condition.
# Each emitted episode also carries:
#   - `detector_id`: re-run lookup key
#   - `observed_signal`: short human-readable summary of the actual
#                         numeric value(s) that fired the rule (used
#                         for `hasObservedSignal` data property and
#                         the section-4 micro-explainer in summary.md)
# =====================================================================


def _sustained_runs(mask: np.ndarray, min_steps: int) -> List[Tuple[int, int]]:
    return [(s, e) for s, e in _find_runs(mask) if (e - s + 1) >= min_steps]


# --- SOH-1: Polarization-Driven Voltage Curve Shift ------------------
def detector_soh_polarization(
    query_phys: np.ndarray, datasheet,
    *, slope_threshold: float = 0.005, min_steps: int = 5,
) -> List[dict]:
    arr = np.asarray(query_phys, dtype=float)
    I, V = arr[:, 0], arr[:, 1]
    nominal_cap = float(datasheet.nominal_capacity_ah) or 1.0
    sustained = np.abs(I) > 0.05 * nominal_cap
    runs = _sustained_runs(sustained, min_steps)
    out: List[dict] = []
    for start, end in runs:
        v_seg = V[start:end + 1]
        if len(v_seg) < 2:
            continue
        dv = np.abs(np.diff(v_seg))
        if dv.size == 0:
            continue
        max_slope = float(dv.max())
        mean_slope = float(dv.mean())
        if max_slope < slope_threshold:
            continue
        severity = (
            "high" if max_slope >= 4 * slope_threshold
            else "medium" if max_slope >= 2 * slope_threshold
            else "low"
        )
        i_mean = float(np.mean(np.abs(I[start:end + 1])))
        signal = (
            f"max |dV/dt| = {max_slope:.4f} V/step, mean = "
            f"{mean_slope:.4f} V/step over {end - start + 1} sustained "
            f"steps at |I| ~ {i_mean:.3f} A "
            f"(threshold {slope_threshold:.4f} V/step)"
        )
        narrative = (
            f"Voltage curve flattens steeply during {end - start + 1} "
            f"steps of sustained ~{i_mean:.3f} A: |dV/dt| peaks at "
            f"{max_slope:.4f} V/step (healthy 1C baseline ~ 0.001 V/"
            f"step). The polarization overpotential has grown."
        )
        ep = _episode(
            "SOHPolarizationVoltageShiftEpisode",
            "Polarization-Driven Voltage Curve Shift",
            narrative,
            start, end, max_slope, "V/step", severity,
            ["Phenomenon_SOH_PolarizationVoltageShift"],
            extra={
                "detector_id": "soh_polarization",
                "observed_signal": signal,
            },
        )
        out.append(ep)
    return out


# --- SOH-2: Internal Resistance Growth -------------------------------
def detector_soh_resistance(
    query_phys: np.ndarray, datasheet,
    *, r_threshold: float = 0.05,
) -> List[dict]:
    arr = np.asarray(query_phys, dtype=float)
    I, V = arr[:, 0], arr[:, 1]
    nominal_cap = float(datasheet.nominal_capacity_ah) or 1.0
    di_threshold = 0.05 * nominal_cap
    if len(I) < 2:
        return []
    dI = np.diff(I)
    dV = np.diff(V)
    transitions = np.where(np.abs(dI) > di_threshold)[0]
    # Exclude transitions that touch zero-padding: a fixed-length SOH window
    # zero-pads each cycle's tail, so the real->0 current/voltage drop at a
    # padding boundary is a fake "transition" that would otherwise register a
    # huge spurious dV/dI. A live cell terminal is always well above ~0.5 V.
    if transitions.size:
        live = V > 0.5
        transitions = transitions[live[transitions] & live[transitions + 1]]
    if transitions.size == 0:
        return []
    r_values = np.abs(dV[transitions]) / np.maximum(np.abs(dI[transitions]), 1e-9)
    median_r = float(np.median(r_values))
    max_r = float(np.max(r_values))
    if median_r < r_threshold:
        return []
    severity = (
        "high" if median_r >= 2 * r_threshold
        else "medium" if median_r >= 1.5 * r_threshold
        else "low"
    )
    start = int(transitions[0])
    end = int(transitions[-1])
    signal = (
        f"|dV/dI| across {transitions.size} current step(s): "
        f"median = {median_r:.4f} Ohm, max = {max_r:.4f} Ohm "
        f"(threshold {r_threshold:.4f} Ohm; fresh 18650 ~ 0.03 Ohm)"
    )
    narrative = (
        f"At {transitions.size} current step transition(s) the cell's "
        f"effective dV/dI sat at a median of {median_r:.4f} Ohm "
        f"(threshold {r_threshold:.4f} Ohm). This is the direct ohmic + "
        f"interface resistance signature of an aged cell."
    )
    return [_episode(
        "SOHInternalResistanceGrowthEpisode",
        "Internal Resistance Growth",
        narrative,
        start, end, median_r, "Ohm", severity,
        ["Phenomenon_SOH_InternalResistanceGrowth"],
        extra={
            "detector_id": "soh_resistance",
            "observed_signal": signal,
        },
    )]


# --- SOH-3: Capacity Fade via Shortened CC Phase ---------------------
def detector_soh_short_cc(
    query_phys: np.ndarray, datasheet,
    *, cc_ratio_threshold: float = 0.5, min_total_steps: int = 20,
) -> List[dict]:
    arr = np.asarray(query_phys, dtype=float)
    I, V = arr[:, 0], arr[:, 1]
    nominal_cap = float(datasheet.nominal_capacity_ah) or 1.0
    cutoff_v = float(datasheet.charge_cutoff_v)

    charging_mask = I > 0.1 * nominal_cap
    runs = _sustained_runs(charging_mask, min_total_steps)
    if not runs:
        return []
    start, end = max(runs, key=lambda r: r[1] - r[0])
    total = end - start + 1
    v_seg = V[start:end + 1]
    near_cutoff = v_seg >= (cutoff_v - 0.02)
    cv_steps = int(near_cutoff.sum())
    cc_steps = total - cv_steps
    cc_ratio = cc_steps / max(1, total)
    if cc_ratio >= cc_ratio_threshold:
        return []
    severity = (
        "high" if cc_ratio < 0.3
        else "medium" if cc_ratio < 0.4
        else "low"
    )
    signal = (
        f"cc_ratio = {cc_ratio:.2f} (cc_steps = {cc_steps}, cv_steps = "
        f"{cv_steps}, total_charge_steps = {total}, threshold "
        f"{cc_ratio_threshold:.2f})"
    )
    narrative = (
        f"During the {total}-step charging period, only {cc_steps} "
        f"steps held the constant-current regime before the cell hit "
        f"the {cutoff_v:.3f} V cutoff (CC ratio = {cc_ratio:.2f} vs "
        f"healthy >= {cc_ratio_threshold:.2f}). Capacity fade has "
        f"shortened the CC leg."
    )
    return [_episode(
        "SOHCapacityFadeViaShortCCEpisode",
        "Capacity Fade via Shortened CC Phase",
        narrative,
        start, end, cc_ratio, "ratio", severity,
        ["Phenomenon_SOH_CapacityFadeViaShortCC"],
        extra={
            "detector_id": "soh_short_cc",
            "observed_signal": signal,
        },
    )]


# --- SOH-4: Temperature Rise Under Load ------------------------------
def detector_soh_temp_rise(
    query_phys: np.ndarray, datasheet,
    *, dt_per_step_threshold: float = 0.05,
    total_dt_threshold: float = 1.0, min_steps: int = 10,
) -> List[dict]:
    arr = np.asarray(query_phys, dtype=float)
    I, _, T = arr[:, 0], arr[:, 1], arr[:, 2]
    nominal_cap = float(datasheet.nominal_capacity_ah) or 1.0
    sustained = np.abs(I) > 0.1 * nominal_cap
    runs = _sustained_runs(sustained, min_steps)
    out: List[dict] = []
    for start, end in runs:
        t_seg = T[start:end + 1]
        if len(t_seg) < 2:
            continue
        delta_t = float(t_seg[-1] - t_seg[0])
        dt_per_step = delta_t / max(1, end - start)
        if abs(dt_per_step) < dt_per_step_threshold and abs(delta_t) < total_dt_threshold:
            continue
        i_mean = float(np.mean(np.abs(I[start:end + 1])))
        severity = (
            "high" if abs(delta_t) > 3 * total_dt_threshold or abs(dt_per_step) > 4 * dt_per_step_threshold
            else "medium" if abs(delta_t) > 1.5 * total_dt_threshold
            else "low"
        )
        signal = (
            f"dT = {delta_t:+.3f} C, dT/dt = {dt_per_step:+.4f} C/step "
            f"over {end - start + 1} steps at |I| ~ {i_mean:.3f} A "
            f"(thresholds dT/dt={dt_per_step_threshold} C/step, "
            f"|dT|={total_dt_threshold} C)"
        )
        narrative = (
            f"Across {end - start + 1} steps of sustained ~{i_mean:.3f} "
            f"A load, temperature shifted by {delta_t:+.3f} C "
            f"(dT/dt = {dt_per_step:+.4f} C/step). Elevated heating "
            f"under the same current flags grown internal dissipation."
        )
        out.append(_episode(
            "SOHTemperatureRiseUnderLoadEpisode",
            "Temperature Rise Under Load",
            narrative,
            start, end, delta_t, "C", severity,
            ["Phenomenon_SOH_TemperatureRiseUnderLoad"],
            extra={
                "detector_id": "soh_temp_rise",
                "observed_signal": signal,
            },
        ))
    return out


# --- SOC-1: Temperature Effect on V<->SOC ----------------------------
def detector_soc_temperature_effect(
    query_phys: np.ndarray, datasheet,
    *, reference_low: float = 20.0, reference_high: float = 25.0,
    cold_alarm: float = 15.0, hot_alarm: float = 35.0,
    deviation_threshold: float = 5.0,
) -> List[dict]:
    """Bidirectional: voltage-based SOC is biased whenever the cell
    operates noticeably colder OR warmer than the reference 20-25 C
    range used to characterise the OCV table."""
    arr = np.asarray(query_phys, dtype=float)
    T = arr[:, 2]
    if len(T) == 0:
        return []
    mean_t = float(T.mean())
    min_t = float(T.min())
    max_t = float(T.max())
    if mean_t < reference_low:
        deviation = reference_low - mean_t
        direction = "cold"
    elif mean_t > reference_high:
        deviation = mean_t - reference_high
        direction = "hot"
    else:
        return []
    if deviation < deviation_threshold:
        return []
    if direction == "cold":
        severity = (
            "high" if mean_t < cold_alarm - 5 else
            "medium" if mean_t < cold_alarm else "low"
        )
        bias_dir = "downward"
    else:
        severity = (
            "high" if mean_t > hot_alarm + 5 else
            "medium" if mean_t > hot_alarm else "low"
        )
        bias_dir = "upward"
    signal = (
        f"mean(T) = {mean_t:.2f} C, min(T) = {min_t:.2f} C, "
        f"max(T) = {max_t:.2f} C; reference OCV-table window is "
        f"{reference_low:.0f}-{reference_high:.0f} C, deviation = "
        f"{deviation:.2f} C ({direction})"
    )
    narrative = (
        f"The cell operated {direction} (mean T = {mean_t:.2f} C, "
        f"{deviation:.2f} C outside the {reference_low:.0f}-"
        f"{reference_high:.0f} C OCV-table reference). The same true "
        f"SOC reads at a {bias_dir}-shifted voltage, so a voltage-"
        f"only SOC estimator using the room-temperature OCV table "
        f"is biased {bias_dir}."
    )
    return [_episode(
        "SOCTemperatureEffectEpisode",
        "Temperature Effect on V<->SOC",
        narrative,
        0, len(T) - 1, mean_t, "C", severity,
        ["Phenomenon_SOC_TemperatureEffect"],
        extra={
            "detector_id": "soc_temperature_effect",
            "observed_signal": signal,
        },
    )]


# --- SOC-2: Voltage Hysteresis (charge vs discharge) -----------------
def detector_soc_voltage_hysteresis(
    query_phys: np.ndarray, datasheet,
    *, current_threshold: float = 0.1, dv_threshold: float = 0.05,
    min_steps_per_side: int = 5,
) -> List[dict]:
    arr = np.asarray(query_phys, dtype=float)
    I, V = arr[:, 0], arr[:, 1]
    charge_mask = I > current_threshold
    discharge_mask = I < -current_threshold
    if int(charge_mask.sum()) < min_steps_per_side or int(discharge_mask.sum()) < min_steps_per_side:
        return []
    v_charge = float(V[charge_mask].mean())
    v_discharge = float(V[discharge_mask].mean())
    delta = v_charge - v_discharge
    if abs(delta) < dv_threshold:
        return []
    severity = (
        "high" if abs(delta) > 4 * dv_threshold
        else "medium" if abs(delta) > 2 * dv_threshold
        else "low"
    )
    signal = (
        f"mean(V|charge) = {v_charge:.4f} V over "
        f"{int(charge_mask.sum())} steps, mean(V|discharge) = "
        f"{v_discharge:.4f} V over {int(discharge_mask.sum())} steps, "
        f"|delta| = {abs(delta):.4f} V (threshold "
        f"{dv_threshold:.4f} V)"
    )
    narrative = (
        f"The window contains both charge ({int(charge_mask.sum())} "
        f"steps, mean V = {v_charge:.3f} V) and discharge "
        f"({int(discharge_mask.sum())} steps, mean V = "
        f"{v_discharge:.3f} V) segments separated by "
        f"{abs(delta):.3f} V. A V -> SOC inversion is multi-valued: "
        f"the same voltage maps to different SOCs depending on the "
        f"direction of travel."
    )
    return [_episode(
        "SOCVoltageHysteresisEpisode",
        "Voltage Hysteresis (Charge vs Discharge)",
        narrative,
        0, len(I) - 1, abs(delta), "V", severity,
        ["Phenomenon_SOC_VoltageHysteresis"],
        extra={
            "detector_id": "soc_voltage_hysteresis",
            "observed_signal": signal,
        },
    )]


# --- SOC-3: Polarization Overpotential / IR Drop ---------------------
def detector_soc_polarization(
    query_phys: np.ndarray, datasheet,
    *, dv_threshold: float = 0.05, current_floor: float = 1.0,
    min_load_steps: int = 8,
) -> List[dict]:
    """Two complementary signals:

    (a) **Step-onset sag**: at any current step where |dI| > current_floor,
        the terminal voltage shifts immediately by approximately R*dI plus
        the polarization overpotential. Magnitude = |dV| at the transition.

    (b) **Sustained-load drift**: across any sustained-load window
        (|I| > current_floor for >= min_load_steps), the voltage range
        (V_max - V_min) under near-constant current is the polarization
        + diffusion drift. Magnitude = V range.
    """
    arr = np.asarray(query_phys, dtype=float)
    I, V = arr[:, 0], arr[:, 1]
    out: List[dict] = []

    # (a) Step-onset polarization sag.
    if len(I) >= 2:
        dI = np.diff(I)
        dV = np.diff(V)
        transitions = np.where(np.abs(dI) > current_floor)[0]
        for idx in transitions:
            if abs(dV[idx]) < dv_threshold:
                continue
            severity = (
                "high" if abs(dV[idx]) > 4 * dv_threshold
                else "medium" if abs(dV[idx]) > 2 * dv_threshold
                else "low"
            )
            signal = (
                f"At step {idx}->{idx + 1}: dI = {dI[idx]:+.3f} A, "
                f"dV = {dV[idx]:+.4f} V (|dV| threshold "
                f"{dv_threshold:.4f} V)"
            )
            narrative = (
                f"At step {idx}->{idx + 1} the current shifted by "
                f"{dI[idx]:+.3f} A and the terminal voltage immediately "
                f"jumped by {dV[idx]:+.4f} V. That instantaneous "
                f"V-shift is the IR + polarization overpotential; any "
                f"voltage-based SOC estimate will skip during this "
                f"transient."
            )
            out.append(_episode(
                "SOCPolarizationOverpotentialEpisode",
                "Polarization Overpotential / IR Drop (step-onset)",
                narrative,
                int(idx), int(idx + 1), float(abs(dV[idx])), "V", severity,
                ["Phenomenon_SOC_PolarizationOverpotential"],
                extra={
                    "detector_id": "soc_polarization",
                    "observed_signal": signal,
                },
            ))

    # (b) Sustained-load voltage drift (catches windows with no
    # current-step transitions but a constant heavy load).
    sustained = np.abs(I) > current_floor
    runs = _sustained_runs(sustained, min_load_steps)
    for start, end in runs:
        v_seg = V[start:end + 1]
        if len(v_seg) < 2:
            continue
        v_range = float(v_seg.max() - v_seg.min())
        if v_range < dv_threshold:
            continue
        i_mean = float(np.abs(I[start:end + 1]).mean())
        severity = (
            "high" if v_range > 4 * dv_threshold
            else "medium" if v_range > 2 * dv_threshold
            else "low"
        )
        signal = (
            f"Sustained |I| ~ {i_mean:.3f} A over {end - start + 1} "
            f"steps; V drifted across {v_range:.4f} V range (threshold "
            f"{dv_threshold:.4f} V)"
        )
        narrative = (
            f"Across {end - start + 1} steps of sustained load "
            f"(|I| ~ {i_mean:.3f} A), the terminal voltage drifted "
            f"across a {v_range:.4f} V range. Under near-constant "
            f"current, that drift is dominated by IR + polarization "
            f"overpotential build-up; a V-based SOC estimator that "
            f"ignores eta accumulates error proportional to it."
        )
        out.append(_episode(
            "SOCPolarizationOverpotentialEpisode",
            "Polarization Overpotential / IR Drop (sustained)",
            narrative,
            start, end, v_range, "V", severity,
            ["Phenomenon_SOC_PolarizationOverpotential",
             ],
            extra={
                "detector_id": "soc_polarization",
                "observed_signal": signal,
            },
        ))
    return out


DETECTOR_REGISTRY = {
    "soh_polarization": detector_soh_polarization,
    "soh_resistance": detector_soh_resistance,
    "soh_short_cc": detector_soh_short_cc,
    "soh_temp_rise": detector_soh_temp_rise,
    "soc_temperature_effect": detector_soc_temperature_effect,
    "soc_voltage_hysteresis": detector_soc_voltage_hysteresis,
    "soc_polarization": detector_soc_polarization,
}


def detect_query_episodes(
    query_phys: np.ndarray,
    datasheet,
    target_kind: str,
    **_unused,
) -> List[dict]:
    """Detect focused observable phenomena in the query window.

    Dispatches to the SOH or SOC detector set based on `target_kind`.
    Each detected event is returned as an `_episode(...)` dict that
    also carries `detector_id` (so `cf_resolves_episode` knows which
    detector to re-run on the CF) and `observed_signal` (a short
    string of the actual numeric value(s) that fired the rule).

    `_unused` swallows the legacy keyword arguments that older callers
    may still pass (`cold_temp_threshold_c`, `min_run_steps`, ...).
    """
    if query_phys is None or query_phys.ndim != 2 or query_phys.shape[1] < 3:
        return []
    catalogue = OBSERVABLE_PHENOMENA.get(target_kind)
    if not catalogue:
        return []
    episodes: List[dict] = []
    for spec in catalogue:
        detector = DETECTOR_REGISTRY.get(spec["detector_id"])
        if detector is None:
            continue
        try:
            episodes.extend(detector(query_phys, datasheet))
        except Exception as exc:
            # Detectors are best-effort; keep going if one trips.
            print(f"  [phenomenon_mapping] {spec['detector_id']} "
                  f"detector failed: {exc}")
    return episodes
# --------------------------------------------------------------- injection

def inject_episodes(
    onto,
    cell_ind,
    query_ind,
    episodes: List[dict],
    phenomena_inds: Dict[str, object],
    run_id: str,
) -> List[dict]:
    """Materialise each episode as an ontology individual, link it to
    the cell and to its triggered phenomena, and return the episodes
    augmented with the created individual handles."""
    if not episodes:
        return episodes
    bootstrap_episode_schema(onto)

    cell_existing = list(getattr(cell_ind, "experiencedEpisode", []) or [])
    for idx, ep in enumerate(episodes):
        cls = getattr(onto, ep["class"], None) or onto.OperatingEpisode
        ind_name = f"{ep['class']}_{run_id}_{idx}"
        ep_ind = cls(ind_name)
        ep_ind.hasEpisodeStartStep = [float(ep["start_step"])]
        ep_ind.hasEpisodeEndStep = [float(ep["end_step"])]
        ep_ind.hasEpisodeDurationSteps = [float(ep["duration_steps"])]
        ep_ind.hasEpisodeMagnitude = [float(ep["magnitude"])]
        ep_ind.hasEpisodeMagnitudeUnit = [ep["magnitude_unit"]]
        ep_ind.hasEpisodeNarrative = [ep["narrative"]]
        ep_ind.hasEpisodeSeverity = [ep["severity"]]
        observed = ep.get("observed_signal")
        if observed is not None and getattr(onto, "hasObservedSignal", None) is not None:
            ep_ind.hasObservedSignal = [str(observed)]
        if query_ind is not None:
            ep_ind.episodeOfQuery = [query_ind]

        # Link episode -> phenomena (skip any phenomenon individuals
        # absent from this ontology build).
        ph_inds = []
        for ph_name in ep["phenomena"]:
            ph_ind = phenomena_inds.get(ph_name)
            if ph_ind is not None:
                ph_inds.append(ph_ind)
        if ph_inds:
            ep_ind.triggersPhenomenon = ph_inds

        cell_existing.append(ep_ind)
        ep["individual"] = ind_name
        ep["ind"] = ep_ind
    if cell_ind is not None:
        cell_ind.experiencedEpisode = cell_existing
    return episodes


def inject_cf_episodes(
    onto,
    cf_ind,
    episodes: List[dict],
    phenomena_inds: Dict[str, object],
    run_id: str,
    cf_id: str,
) -> List[dict]:
    """Materialise each CF episode as an ontology individual, link it
    to the triggering phenomena and to the CF via `episodeOfCF`."""
    if not episodes:
        return episodes
    bootstrap_episode_schema(onto)

    for idx, ep in enumerate(episodes):
        cls = getattr(onto, ep["class"], None) or onto.OperatingEpisode
        ind_name = f"{ep['class']}_{run_id}_{cf_id}_{idx}"
        ep_ind = cls(ind_name)
        ep_ind.hasEpisodeStartStep = [float(ep["start_step"])]
        ep_ind.hasEpisodeEndStep = [float(ep["end_step"])]
        ep_ind.hasEpisodeDurationSteps = [float(ep["duration_steps"])]
        ep_ind.hasEpisodeMagnitude = [float(ep["magnitude"])]
        ep_ind.hasEpisodeMagnitudeUnit = [ep["magnitude_unit"]]
        ep_ind.hasEpisodeNarrative = [ep["narrative"]]
        ep_ind.hasEpisodeSeverity = [ep["severity"]]
        observed = ep.get("observed_signal")
        if observed is not None and getattr(onto, "hasObservedSignal", None) is not None:
            ep_ind.hasObservedSignal = [str(observed)]
        if cf_ind is not None and getattr(onto, "episodeOfCF", None) is not None:
            ep_ind.episodeOfCF = [cf_ind]

        ph_inds = []
        for ph_name in ep["phenomena"]:
            ph_ind = phenomena_inds.get(ph_name)
            if ph_ind is not None:
                ph_inds.append(ph_ind)
        if ph_inds:
            ep_ind.triggersPhenomenon = ph_inds

        ep["individual"] = ind_name
        ep["ind"] = ep_ind
    return episodes


def cf_resolves_episode(cf_phys: np.ndarray, episode: dict, datasheet) -> bool:
    """Check whether the CF time series no longer triggers the same
    detector that produced this episode. Used to wire
    `cfResolvesEpisode` triples and to tell the user "this CF
    eliminates event X".

    The check re-runs the detector on the CF: if the CF produces zero
    matching events, we say the CF resolved the original episode.
    """
    if cf_phys is None or cf_phys.ndim != 2 or cf_phys.shape[1] < 3:
        return False
    detector_id = episode.get("detector_id")
    if not detector_id:
        return False
    detector = DETECTOR_REGISTRY.get(detector_id)
    if detector is None:
        return False
    try:
        cf_events = detector(cf_phys, datasheet)
    except Exception:
        return False
    return len(cf_events) == 0


def link_cf_resolved_episodes(
    onto,
    cf_ind,
    cf_phys: np.ndarray,
    episodes: List[dict],
    datasheet,
) -> List[dict]:
    """For each query episode the CF resolves, add the
    cfResolvesEpisode triple and tag the episode dict so the report can
    explain *which* CF mitigates *which* event."""
    resolved: List[dict] = []
    if not episodes or cf_ind is None:
        return resolved
    cf_existing = list(getattr(cf_ind, "cfResolvesEpisode", []) or [])
    for ep in episodes:
        if not cf_resolves_episode(cf_phys, ep, datasheet):
            continue
        ep_ind = ep.get("ind")
        if ep_ind is None:
            continue
        cf_existing.append(ep_ind)
        resolved.append(ep)
    if resolved:
        cf_ind.cfResolvesEpisode = cf_existing
    return resolved
