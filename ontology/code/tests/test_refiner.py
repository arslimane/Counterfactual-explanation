"""
Integration tests for OntologyValidator + OntologyRefiner.

Two tests:

1. `test_validator_filters_datasheet_violators` — hand-builds two CFs, one
   compliant and one with a voltage swing above the datasheet cutoff, runs
   `OntologyValidator.filter_realistic`, and checks only the compliant CF
   survives.

2. `test_refiner_runs_and_returns_set` — wires a tiny `GeneticCFGenerator`
   into `OntologyRefiner.refine` for one outer iteration and verifies the
   refiner executed at least one Pellet round and returned a valid set.

Both tests share a single OWL load via the `module`-scoped `owl_path`
fixture so Pellet only spins up twice (once per test).
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from core.counterfactual import Counterfactual
from core.problem import ProblemConfig, ProblemType
from generation.genetic import GeneticCFGenerator
from ontology.code.cell_datasheet import CellDatasheet
from ontology.code.ontology_validator import OntologyValidator
from ontology.code.ontology_refiner import OntologyRefiner


OWL_FILE = (
    ROOT / "Data" / "Ontologies" / "Energetic" / "battery_xai_ontology.owl"
)

# Thresholds loose enough that CFs are admitted on Family-A criteria, so
# Family-B (datasheet) is what actually discriminates.
THRESHOLDS = {
    "validity":             0.0,
    "proximity":            1.0,
    "sparsity":             1e9,
    "diversity":            0.0,
    "plausibility":         0.0,
    "actionability":        0.0,
    "physical_consistency": 0.0,
}


# -- Helpers -------------------------------------------------------------

def _mean_v_model(batch: np.ndarray) -> np.ndarray:
    """Tiny stub model: mean of the voltage channel (index 1)."""
    return np.asarray(batch)[..., 1].mean(axis=-1, keepdims=True)


def _build_series(T: int, current: float, voltage: float, temp: float) -> np.ndarray:
    arr = np.empty((T, 3), dtype=np.float32)
    arr[:, 0] = current
    arr[:, 1] = voltage
    arr[:, 2] = temp
    return arr


def _make_cf(data: np.ndarray, query: np.ndarray, problem_config) -> Counterfactual:
    return Counterfactual(
        data=data,
        query_instance=query,
        model=_mean_v_model,
        problem_config=problem_config,
        population=[],
    )


@pytest.fixture(scope="module")
def owl_path() -> Path:
    if not OWL_FILE.exists():
        pytest.skip(
            f"OWL file not found at {OWL_FILE}. "
            "Build it first: python ontology/code/battery_xai_ontology_builder.py"
        )
    return OWL_FILE


@pytest.fixture(scope="module")
def datasheet() -> CellDatasheet:
    """Strict-ish datasheet: voltage above 4.2 V is a violation."""
    return CellDatasheet(
        name="TestCell",
        charge_cutoff_v=4.2,
        discharge_cutoff_v=2.5,
        nominal_v=3.7,
        nominal_capacity_ah=1.2,
        max_operating_temp=60.0,
        min_operating_temp=-20.0,
        max_continuous_current=10.0,
        max_peak_discharge_current=20.0,
        max_charge_current=8.0,
    )


# -- Test 1: direct validator test --------------------------------------

def test_validator_filters_datasheet_violators(owl_path, datasheet):
    T = 30
    query = _build_series(T, current=-2.0, voltage=3.5, temp=25.0)
    problem_config = ProblemConfig(
        problem_type=ProblemType.REGRESSION, direction="greater"
    )

    # Compliant CF: mean V = 3.8, below 4.2.
    cf_ok = _make_cf(
        _build_series(T, current=-2.0, voltage=3.8, temp=25.0),
        query, problem_config,
    )
    # Violating CF: V peaks at 4.5 — above charge_cutoff 4.2.
    bad_arr = _build_series(T, current=-2.0, voltage=3.8, temp=25.0)
    bad_arr[10, 1] = 4.5
    cf_bad = _make_cf(bad_arr, query, problem_config)

    validator = OntologyValidator(
        owl_file=owl_path,
        datasheet=datasheet,
        thresholds=THRESHOLDS,
        target_kind="SOC",
        denorm_fn=None,    # arrays already in physical units
    )

    original_pred = float(np.squeeze(_mean_v_model(query[np.newaxis])))
    kept = validator.filter_realistic(
        [cf_ok, cf_bad], query, original_pred=original_pred,
    )
    kept_ids = {id(c) for c in kept}
    assert id(cf_ok) in kept_ids, "Compliant CF should survive Pellet."
    assert id(cf_bad) not in kept_ids, "Over-voltage CF must be filtered out."

    # per-CF violations should name the specific SWRL rule + numeric values.
    per_cf = {c.cf_id: c for c in validator.last_metrics.per_cf}
    assert len(per_cf) == 2
    bad_entry = next(c for c in validator.last_metrics.per_cf if not c.realistic)
    rules = [v["rule"] for v in bad_entry.violations]
    assert "isVoltageUpperLimitRespected" in rules, (
        f"Expected charge-cutoff violation; got {rules}"
    )
    v_up = next(v for v in bad_entry.violations
                if v["rule"] == "isVoltageUpperLimitRespected")
    assert v_up["family"] == "B"
    assert v_up["cf_property"] == "hasMaxVoltage"
    assert v_up["limit_property"] == "hasChargeCutoffVoltage"
    assert abs(v_up["cf_value"] - 4.5) < 1e-6
    assert abs(v_up["limit_value"] - 4.2) < 1e-6
    # Compliant CF records no violations.
    ok_entry = next(c for c in validator.last_metrics.per_cf if c.realistic)
    assert ok_entry.violations == []
    # The rule counter on ValidationMetrics aggregates the same hit.
    assert validator.last_metrics.violations_by_rule.get(
        "isVoltageUpperLimitRespected", 0
    ) >= 1


# -- Test 2: refiner integration ----------------------------------------

def test_refiner_runs_and_returns_set(owl_path, datasheet):
    T = 20
    F = 3
    query = _build_series(T, current=-2.0, voltage=3.5, temp=25.0)
    problem_config = ProblemConfig(
        problem_type=ProblemType.REGRESSION, direction="greater"
    )

    # Seed population in physical units; small generator budget for speed.
    rng = np.random.default_rng(0)
    seed = np.stack([
        _build_series(
            T,
            current=float(rng.uniform(-3, 3)),
            voltage=float(rng.uniform(3.4, 3.9)),
            temp=float(rng.uniform(20, 35)),
        )
        for _ in range(6)
    ], axis=0).astype(np.float32)

    generator = GeneticCFGenerator(
        model=_mean_v_model,
        problem_config=problem_config,
        total_cfs=2,
        permitted_features=[0, 1, 2],
        selection_method="GENO-TOPSIS",
        weights=[0.5, 0.5, 0.1, 0.5, 0.3],
        max_iterations=10,
        convergence_window=3,
    )

    validator = OntologyValidator(
        owl_file=owl_path,
        datasheet=datasheet,
        thresholds=THRESHOLDS,
        target_kind="SOC",
        denorm_fn=None,
    )

    refiner = OntologyRefiner(
        generator=generator,
        validator=validator,
        max_outer_iter=2,
        verbose=False,
    )

    original_pred = float(np.squeeze(_mean_v_model(query[np.newaxis])))
    cf_set = refiner.refine(
        query_instance=query,
        initial_population=seed,
        original_pred=original_pred,
    )

    assert refiner.n_iter_run >= 1, "Refiner must run at least one outer iteration."
    # CounterfactualSet is returned regardless of realism; only realistic
    # CFs must not exceed the datasheet charge cutoff on max voltage.
    for cf in cf_set:
        if cf.is_valid():
            assert float(cf.data[:, 1].max()) <= datasheet.charge_cutoff_v + 1e-6, (
                "Refined CF exceeds datasheet charge cutoff."
            )

    # run_metrics must be populated with per-iteration timings and per-CF tags.
    rm = refiner.run_metrics
    assert rm.n_iter_run == refiner.n_iter_run
    assert rm.total_seconds > 0.0
    assert len(rm.iterations) == refiner.n_iter_run
    for it in rm.iterations:
        assert it.generator_seconds >= 0.0
        assert it.validation.n_candidates == len(it.validation.per_cf)
        assert it.validation.reasoner_seconds >= 0.0
        # breakdown keys are always present even when zero.
        for key in ("NotRespectingCFProperties",
                    "NotConformToDatasheet",
                    "ViolatesPhysicalLaw"):
            assert key in it.validation.unrealistic_breakdown
    # to_dict / to_json are JSON-round-trippable.
    import json
    round_tripped = json.loads(rm.to_json())
    assert "iterations" in round_tripped


if __name__ == "__main__":
    sys.exit(pytest.main([__file__, "-v"]))
