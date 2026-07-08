"""
Smoke test for Family D causal-relation summaries.

Each fixture injects a counterfactual that should pass Family A/B/C
(realistic) AND demonstrate a specific causal mechanism by moving the
relevant aggregate in the causally-consistent direction.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest
from owlready2 import get_ontology

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from ontology.code.ontology_injector import inject_cf, run_reasoner_and_tag_realistic
from ontology.code.ontology_validator import _collect_causal_summary, format_causal_summary


OWL_FILE = (
    Path(__file__).resolve().parents[3]
    / "Data" / "Ontologies" / "Energetic" / "battery_xai_ontology.owl"
)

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
    "validity": 0.9, "proximity": 0.5, "sparsity": 0.5,
    "diversity": 0.5, "plausibility": 0.8, "actionability": 0.8,
    "physical_consistency": 0.9,
}

PASSING_SCORES = {
    "validity": 0.95, "proximity": 0.3, "sparsity": 0.3,
    "diversity": 0.9, "plausibility": 0.9, "actionability": 0.9,
    "physical_consistency": 0.95,
}


def _series(I: float, V: float, T: float, n: int = 30) -> np.ndarray:
    return np.stack([np.full(n, I), np.full(n, V), np.full(n, T)], axis=1)


@pytest.fixture(scope="module")
def reasoned_onto():
    assert OWL_FILE.exists(), f"Build the ontology first: {OWL_FILE}"
    onto = get_ontology(str(OWL_FILE)).load()
    spec = onto.BatteryCellSpecification("CausalSummary_Spec")
    for k, v in SPEC_LIMITS.items():
        setattr(spec, k, [v])

    cfs: dict[str, object] = {}

    # SOC up via voltage up — OCV-SOC mechanism
    cfs["CF_OCVSOC"] = inject_cf(
        onto, cf_id="CF_OCVSOC",
        cf_array=_series(I=-2, V=3.8, T=25),
        query_array=_series(I=-2, V=3.5, T=25),
        original_pred=0.5, target_pred=0.7, target_kind="SOC",
        cell_spec_iri=spec.iri,
        thresholds=DEFAULT_THRESHOLDS, property_scores=PASSING_SCORES,
        charge_cutoff_voltage=SPEC_LIMITS["hasChargeCutoffVoltage"],
    )

    # SOH up via mean temperature down — Arrhenius aging mechanism
    cfs["CF_Arrhenius"] = inject_cf(
        onto, cf_id="CF_Arrhenius",
        cf_array=_series(I=-2, V=3.5, T=20),
        query_array=_series(I=-2, V=3.5, T=30),
        original_pred=0.8, target_pred=0.9, target_kind="SOH",
        cell_spec_iri=spec.iri,
        thresholds=DEFAULT_THRESHOLDS, property_scores=PASSING_SCORES,
        charge_cutoff_voltage=SPEC_LIMITS["hasChargeCutoffVoltage"],
    )

    # SOH up via min temperature up (warmer charging) — low-temp plating mechanism
    cfs["CF_LowTemp"] = inject_cf(
        onto, cf_id="CF_LowTemp",
        cf_array=_series(I=-2, V=3.5, T=15),
        query_array=_series(I=-2, V=3.5, T=5),
        original_pred=0.8, target_pred=0.9, target_kind="SOH",
        cell_spec_iri=spec.iri,
        thresholds=DEFAULT_THRESHOLDS, property_scores=PASSING_SCORES,
        charge_cutoff_voltage=SPEC_LIMITS["hasChargeCutoffVoltage"],
    )

    run_reasoner_and_tag_realistic(onto)
    return onto, cfs


def _relations(ind) -> set[str]:
    return {
        getattr(r, "name", str(r))
        for r in (getattr(ind, "revealsCausalRelationship", []) or [])
    }


def test_ocv_soc_relation_inferred(reasoned_onto):
    _, cfs = reasoned_onto
    rels = _relations(cfs["CF_OCVSOC"])
    assert "Relation_OCVSOCEndpoint" in rels, f"got {rels}"


def test_arrhenius_relation_inferred(reasoned_onto):
    _, cfs = reasoned_onto
    rels = _relations(cfs["CF_Arrhenius"])
    assert "Relation_ArrheniusAging" in rels, f"got {rels}"


def test_low_temp_relation_inferred(reasoned_onto):
    _, cfs = reasoned_onto
    rels = _relations(cfs["CF_LowTemp"])
    assert "Relation_LowTempPlating" in rels, f"got {rels}"


def test_summary_walks_to_phenomenon_and_law(reasoned_onto):
    _, cfs = reasoned_onto
    summary = _collect_causal_summary(cfs["CF_OCVSOC"])
    assert summary, "expected at least one Family D summary entry"
    ocv = next(
        (s for s in summary if s["relation"] == "Relation_OCVSOCEndpoint"),
        None,
    )
    assert ocv is not None
    assert any("OCV" in p or "Open" in p for p in ocv["phenomena"])
    assert any("OCV" in m or "Curve" in m for m in ocv["models"])
    assert any("Nernst" in lw for lw in ocv["laws"])


def test_format_causal_summary_renders(reasoned_onto):
    _, cfs = reasoned_onto
    s = format_causal_summary(_collect_causal_summary(cfs["CF_Arrhenius"]))
    assert "Arrhenius" in s or "Relation_ArrheniusAging" in s


if __name__ == "__main__":
    sys.exit(pytest.main([__file__, "-v"]))
