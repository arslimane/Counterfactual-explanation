"""
End-to-end test: inject canonical counterfactual fixtures, run Pellet,
and assert the CF gets classified into the expected subclass of
RealisticCounterfactual / UnrealisticCounterfactual.

Runs once — all nine fixtures share a single ontology and a single
reasoner call.
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

import numpy as np
import pytest
from owlready2 import get_ontology

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from ontology_injector import inject_cf, run_reasoner_and_tag_realistic


OWL_FILE = (
    Path(__file__).resolve().parents[3]
    / "Data" / "Ontologies" / "Energetic" / "battery_xai_ontology.owl"
)

# Datasheet limits chosen so the fixtures below exercise each Family-B rule.
SPEC_LIMITS = {
    "hasChargeCutoffVoltage": 4.2,
    "hasDischargeCutoffVoltage": 2.5,
    "hasMaxOperatingTemperature": 60.0,
    "hasMinOperatingTemperature": -20.0,
    "hasMaxContinuousCurrent": 10.0,
    "hasMaxPeakDischargeCurrent": 20.0,
    "hasMaxChargeCurrent": 8.0,
}

DEFAULT_THRESHOLDS = {
    "validity": 0.9,
    "proximity": 0.5,
    "sparsity": 0.5,
    "diversity": 0.5,
    "plausibility": 0.8,
    "actionability": 0.8,
    "physical_consistency": 0.9,
}

PASSING_SCORES = {
    "validity": 0.95,
    "proximity": 0.3,
    "sparsity": 0.3,
    "diversity": 0.9,
    "plausibility": 0.9,
    "actionability": 0.9,
    "physical_consistency": 0.95,
}


def _nominal_series(T: int = 30) -> np.ndarray:
    """Safe base signal: discharge at ~2A, voltage mid-range, room temperature."""
    current = np.full(T, -2.0)
    voltage = np.linspace(3.7, 3.4, T)
    temperature = np.full(T, 25.0)
    return np.stack([current, voltage, temperature], axis=1)


def _build_spec(onto, iri_suffix: str):
    spec = onto.BatteryCellSpecification(iri_suffix)
    for prop, value in SPEC_LIMITS.items():
        setattr(spec, prop, [value])
    return spec


@pytest.fixture(scope="module")
def prepared_onto(tmp_path_factory):
    assert OWL_FILE.exists(), (
        f"Ontology not built yet at {OWL_FILE}. "
        "Run battery_xai_ontology_builder.py first."
    )
    onto = get_ontology(str(OWL_FILE)).load()
    spec = _build_spec(onto, "TestCell_Spec")

    cfs: dict[str, object] = {}

    # ---- CF-R0: passes everything -------------------------------------
    cfs["CF_R0"] = inject_cf(
        onto,
        cf_id="CF_R0",
        cf_array=_nominal_series(),
        query_array=_nominal_series(),
        original_pred=0.5,
        target_pred=0.55,
        target_kind="SOC",
        cell_spec_iri=spec.iri,
        thresholds=DEFAULT_THRESHOLDS,
        property_scores=PASSING_SCORES,
        charge_cutoff_voltage=SPEC_LIMITS["hasChargeCutoffVoltage"],
    )

    # ---- CF-U1a: proximity score too high ----------------------------
    bad_prox = dict(PASSING_SCORES)
    bad_prox["proximity"] = 0.95
    cfs["CF_U1a"] = inject_cf(
        onto, cf_id="CF_U1a",
        cf_array=_nominal_series(), query_array=_nominal_series(),
        original_pred=0.5, target_pred=0.55, target_kind="SOC",
        cell_spec_iri=spec.iri,
        thresholds=DEFAULT_THRESHOLDS, property_scores=bad_prox,
        charge_cutoff_voltage=SPEC_LIMITS["hasChargeCutoffVoltage"],
    )

    # ---- CF-U1b: validity score too low ------------------------------
    bad_val = dict(PASSING_SCORES)
    bad_val["validity"] = 0.2
    cfs["CF_U1b"] = inject_cf(
        onto, cf_id="CF_U1b",
        cf_array=_nominal_series(), query_array=_nominal_series(),
        original_pred=0.5, target_pred=0.55, target_kind="SOC",
        cell_spec_iri=spec.iri,
        thresholds=DEFAULT_THRESHOLDS, property_scores=bad_val,
        charge_cutoff_voltage=SPEC_LIMITS["hasChargeCutoffVoltage"],
    )

    # ---- CF-U2a: max voltage above charge-cutoff ---------------------
    over_v = _nominal_series()
    over_v[5, 1] = 4.5  # > 4.2
    cfs["CF_U2a"] = inject_cf(
        onto, cf_id="CF_U2a",
        cf_array=over_v, query_array=_nominal_series(),
        original_pred=0.5, target_pred=0.55, target_kind="SOC",
        cell_spec_iri=spec.iri,
        thresholds=DEFAULT_THRESHOLDS, property_scores=PASSING_SCORES,
        charge_cutoff_voltage=SPEC_LIMITS["hasChargeCutoffVoltage"],
    )

    # ---- CF-U2b: min temperature below operating min ----------------
    cold = _nominal_series()
    cold[:, 2] = -30.0  # < -20
    cfs["CF_U2b"] = inject_cf(
        onto, cf_id="CF_U2b",
        cf_array=cold, query_array=_nominal_series(),
        original_pred=0.5, target_pred=0.55, target_kind="SOC",
        cell_spec_iri=spec.iri,
        thresholds=DEFAULT_THRESHOLDS, property_scores=PASSING_SCORES,
        charge_cutoff_voltage=SPEC_LIMITS["hasChargeCutoffVoltage"],
    )

    # ---- CF-U2c: max discharge current > continuous limit -----------
    over_i = _nominal_series()
    over_i[:, 0] = -15.0  # |I| = 15 > continuous 10
    cfs["CF_U2c"] = inject_cf(
        onto, cf_id="CF_U2c",
        cf_array=over_i, query_array=_nominal_series(),
        original_pred=0.5, target_pred=0.55, target_kind="SOC",
        cell_spec_iri=spec.iri,
        thresholds=DEFAULT_THRESHOLDS, property_scores=PASSING_SCORES,
        charge_cutoff_voltage=SPEC_LIMITS["hasChargeCutoffVoltage"],
    )

    # ---- CF-U3a: SOC target up while mean voltage down (OCV-SOC direct)
    query_hi_v = _nominal_series()
    query_hi_v[:, 1] = 3.9
    cf_lo_v = _nominal_series()
    cf_lo_v[:, 1] = 3.3  # lower mean V but target SOC up => violation
    cfs["CF_U3a"] = inject_cf(
        onto, cf_id="CF_U3a",
        cf_array=cf_lo_v, query_array=query_hi_v,
        original_pred=0.5, target_pred=0.7, target_kind="SOC",
        cell_spec_iri=spec.iri,
        thresholds=DEFAULT_THRESHOLDS, property_scores=PASSING_SCORES,
        charge_cutoff_voltage=SPEC_LIMITS["hasChargeCutoffVoltage"],
    )

    # ---- CF-U3b: SOH target up while mean temperature up (Arrhenius) -
    query_cool = _nominal_series()
    query_cool[:, 2] = 20.0
    cf_hot = _nominal_series()
    cf_hot[:, 2] = 45.0  # hotter but claiming SOH up => violation
    cfs["CF_U3b"] = inject_cf(
        onto, cf_id="CF_U3b",
        cf_array=cf_hot, query_array=query_cool,
        original_pred=0.8, target_pred=0.9, target_kind="SOH",
        cell_spec_iri=spec.iri,
        thresholds=DEFAULT_THRESHOLDS, property_scores=PASSING_SCORES,
        charge_cutoff_voltage=SPEC_LIMITS["hasChargeCutoffVoltage"],
    )

    # ---- CF-U-multi: proximity AND datasheet violation simultaneously
    multi_cf_array = _nominal_series()
    multi_cf_array[5, 1] = 4.5  # over voltage (datasheet)
    bad_prox2 = dict(PASSING_SCORES)
    bad_prox2["proximity"] = 0.95  # over proximity threshold
    cfs["CF_U_multi"] = inject_cf(
        onto, cf_id="CF_U_multi",
        cf_array=multi_cf_array, query_array=_nominal_series(),
        original_pred=0.5, target_pred=0.55, target_kind="SOC",
        cell_spec_iri=spec.iri,
        thresholds=DEFAULT_THRESHOLDS, property_scores=bad_prox2,
        charge_cutoff_voltage=SPEC_LIMITS["hasChargeCutoffVoltage"],
    )

    run_reasoner_and_tag_realistic(onto)

    out = tmp_path_factory.mktemp("reasoned") / "battery_xai_reasoned.owl"
    onto.save(file=str(out), format="rdfxml")

    return onto, cfs


def _class_names(ind) -> set[str]:
    return {c.name for c in ind.is_a if hasattr(c, "name")}


def test_cf_r0_classified_realistic(prepared_onto):
    _, cfs = prepared_onto
    names = _class_names(cfs["CF_R0"])
    assert "RealisticCounterfactual" in names
    assert "UnrealisticCounterfactual" not in names


@pytest.mark.parametrize(
    "cf_key,expected_subclass",
    [
        ("CF_U1a", "NotRespectingCFProperties"),
        ("CF_U1b", "NotRespectingCFProperties"),
        ("CF_U2a", "NotConformToDatasheet"),
        ("CF_U2b", "NotConformToDatasheet"),
        ("CF_U2c", "NotConformToDatasheet"),
        ("CF_U3a", "ViolatesPhysicalLaw"),
        ("CF_U3b", "ViolatesPhysicalLaw"),
    ],
)
def test_cf_single_violation(prepared_onto, cf_key, expected_subclass):
    _, cfs = prepared_onto
    names = _class_names(cfs[cf_key])
    assert expected_subclass in names, (
        f"{cf_key} expected {expected_subclass}, got {names}"
    )
    assert "RealisticCounterfactual" not in names


def test_cf_multi_violation(prepared_onto):
    _, cfs = prepared_onto
    names = _class_names(cfs["CF_U_multi"])
    assert "NotRespectingCFProperties" in names
    assert "NotConformToDatasheet" in names
    assert "RealisticCounterfactual" not in names


if __name__ == "__main__":
    sys.exit(pytest.main([__file__, "-v"]))
