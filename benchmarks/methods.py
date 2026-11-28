"""
Method dispatcher for the cross-method CF benchmark.

Single entry point ``run_method(name, adapter, total_cf, use_ontology, query_idx)``
returns a uniform :class:`RunResult` regardless of the underlying generator
(GENO-TOPSIS / NSGA-II / Gradient / Native Guide / Comte GA).

Competitor outputs (raw ``list[np.ndarray]``) are wrapped into a
``CounterfactualSet`` so :class:`CFEvaluator` works on them identically.
"""

from __future__ import annotations

import random
import time
import warnings
from dataclasses import dataclass, field
from typing import Any, List, Optional, Tuple

import numpy as np

from core.counterfactual import Counterfactual, CounterfactualSet
from generation.genetic import GeneticCFGenerator
from generation.gradient import GradientCFGenerator
from ontology.code.ontology_refiner import OntologyRefiner

from .adapters import UseCaseAdapter

METHODS = ["geno-topsis", "nsga-ii", "gradient", "ab-cf", "comte-ga"]


@dataclass
class RunResult:
    cf_set: CounterfactualSet
    elapsed_seconds: float
    n_returned: int
    status: str
    run_metrics: Any = None
    extra: dict = field(default_factory=dict)


# ---------------------------------------------------------------------------


def frozen_steps_for(adapter: UseCaseAdapter, query_idx: int) -> Optional[np.ndarray]:
    """Boolean (T,) mask of the padded steps of query 1 or 2, or None."""
    query = adapter.query_instance_2 if query_idx == 2 else adapter.query_instance
    real = adapter.pad_mask_2 if query_idx == 2 else adapter.pad_mask
    if real is None or len(real) != query.shape[-2] or np.all(real):
        return None
    return ~np.asarray(real, bool)


def _reset_frozen(x: np.ndarray, query: np.ndarray, frozen: Optional[np.ndarray]) -> np.ndarray:
    """Copy of *x* (T,F) or (B,T,F) with the frozen steps set to the query."""
    if frozen is None:
        return x
    out = np.array(x, dtype=np.float32, copy=True)
    out[..., frozen, :] = query[frozen, :]
    return out


def _frozen_model(model, query: np.ndarray, frozen: Optional[np.ndarray]):
    """Model that ignores edits of the frozen steps (used for the competitors)."""
    if frozen is None:
        return model

    def _f(X):
        return model(_reset_frozen(np.asarray(X), query, frozen))
    return _f


def _wrap_arrays_as_cf_set(
    arrays: List[np.ndarray],
    adapter: UseCaseAdapter,
    query_instance: np.ndarray,
) -> CounterfactualSet:
    """Wrap raw competitor outputs into a CounterfactualSet, so CFEvaluator works."""
    cfs: List[Counterfactual] = []
    for arr in arrays:
        if arr is None:
            continue
        try:
            cf = Counterfactual(
                data=np.asarray(arr, dtype=np.float32),
                query_instance=query_instance,
                model=adapter.model,
                problem_config=adapter.problem_config,
                population=cfs,
            )
        except Exception as exc:  # pragma: no cover — defensive
            warnings.warn(f"Skipping malformed competitor CF: {exc}")
            continue
        cfs.append(cf)
    return CounterfactualSet(cfs, query_instance, adapter.model)


def _choose_query(adapter: UseCaseAdapter, query_idx: int) -> tuple[np.ndarray, float, np.ndarray]:
    if query_idx == 1:
        return adapter.query_instance, adapter.original_pred, adapter.target_output
    if query_idx == 2:
        return adapter.query_instance_2, adapter.original_pred_2, adapter.target_output_2
    raise ValueError(f"query_idx must be 1 or 2, got {query_idx}")


def _ontology_generation_config(
    adapter: UseCaseAdapter, query: Optional[np.ndarray], family: str,
) -> Tuple[List[int], Optional[dict], dict]:
    """Per-method ontology-mode overrides (permitted features, feature bounds,
    extra generator kwargs). Falls back to the plain-mode config for any field
    the adapter leaves unset, so use cases without ontology calibration (SOC,
    xquality) are unaffected.
    """
    feature_bounds = dict(adapter.feature_bounds or {})
    if adapter.ontology_feature_bounds_fn is not None and query is not None:
        try:
            feature_bounds.update(adapter.ontology_feature_bounds_fn(query) or {})
        except Exception:
            pass
    if family == "genetic":
        permitted = adapter.ontology_permitted_genetic or adapter.permitted_features
        extra = dict(adapter.ontology_genetic_kwargs or {})
    else:
        permitted = adapter.ontology_permitted_gradient or adapter.permitted_features
        extra = dict(adapter.ontology_gradient_kwargs or {})
    return permitted, (feature_bounds or None), extra


def _build_genetic(adapter: UseCaseAdapter, selection: str, total_cf: int,
                   query: Optional[np.ndarray] = None,
                   use_ontology: bool = False) -> GeneticCFGenerator:
    kw = dict(adapter.genetic_kwargs)
    permitted = adapter.permitted_features
    feature_bounds = adapter.feature_bounds
    if use_ontology:
        permitted, feature_bounds, extra = _ontology_generation_config(
            adapter, query, "genetic")
        kw.update(extra)
    return GeneticCFGenerator(
        model=adapter.model,
        problem_config=adapter.problem_config,
        total_cfs=total_cf,
        permitted_features=permitted,
        selection_method=selection,
        value_bounds=adapter.value_bounds,
        feature_bounds=feature_bounds,
        **kw,
    )


def _build_gradient(adapter: UseCaseAdapter, total_cf: int,
                    query: Optional[np.ndarray] = None,
                    use_ontology: bool = False) -> GradientCFGenerator:
    kw = dict(adapter.gradient_kwargs)
    gen_cls = adapter.gradient_class or GradientCFGenerator
    permitted = adapter.permitted_features
    feature_bounds = adapter.feature_bounds
    if use_ontology:
        permitted, feature_bounds, extra = _ontology_generation_config(
            adapter, query, "gradient")
        kw.update(extra)
    return gen_cls(
        model=adapter.model,
        problem_config=adapter.problem_config,
        total_cfs=total_cf,
        permitted_features=permitted,
        value_bounds=adapter.value_bounds,
        feature_bounds=feature_bounds,
        **kw,
    )


# ---------------------------------------------------------------------------


def run_method(
    name: str,
    adapter: UseCaseAdapter,
    total_cf: int,
    use_ontology: bool,
    query_idx: int = 1,
    seed: int = 42,
    teach: bool = True,
) -> RunResult:
    """Dispatch ``name`` and time its top-level call.

    ``teach`` only matters when ``use_ontology`` is True: True is the
    published filter-plus-feedback loop, False keeps the same refiner and
    round budget but never feeds hints back (filter-only ablation).

    Returns a :class:`RunResult` with status:
      - ``"ok"``        — at least one CF returned
      - ``"empty"``     — generator/refiner returned zero CFs
      - ``"n/a"``       — competitor invoked with ``use_ontology=True``
      - ``"error"``     — generator raised; extra["error"] holds the message
    """
    if name not in METHODS:
        raise ValueError(f"Unknown method '{name}'. Choose from {METHODS}")

    random.seed(seed)
    np.random.seed(seed)

    query, original_pred, target_output = _choose_query(adapter, query_idx)
    # Padded steps of the chosen query are frozen for every method.
    frozen = frozen_steps_for(adapter, query_idx)

    # Competitors don't support ontology mode.
    if name in ("ab-cf", "comte-ga") and use_ontology:
        return RunResult(
            cf_set=CounterfactualSet([], query, adapter.model),
            elapsed_seconds=0.0,
            n_returned=0,
            status="n/a",
        )

    t_start = time.perf_counter()
    run_metrics = None
    extra: dict = {}

    try:
        if name in ("geno-topsis", "nsga-ii"):
            selection = "GENO-TOPSIS" if name == "geno-topsis" else "NSGA-II"
            generator = _build_genetic(adapter, selection, total_cf,
                                       query=query, use_ontology=use_ontology)
            generator.frozen_steps = frozen
            cf_set = _invoke_our_generator(
                generator, adapter, query, original_pred, use_ontology,
                uses_initial_pop=True, total_cf=total_cf, teach=teach,
            )
        elif name == "gradient":
            generator = _build_gradient(adapter, total_cf,
                                        query=query, use_ontology=use_ontology)
            generator.frozen_steps = frozen
            cf_set = _invoke_our_generator(
                generator, adapter, query, original_pred, use_ontology,
                uses_initial_pop=False, total_cf=total_cf, teach=teach,
            )
        elif name == "ab-cf":
            from competitors.ab_cf import generate as ng_generate
            # Validity bar the CF must reach (so ab-cf doesn't stop at a
            # sub-min_change nudge): absolute target for target-crossing
            # problems (xquality), orig ± min_change for min-change problems
            # (SOC), else None (plain direction-flip, e.g. SOH).
            pc = adapter.problem_config
            if getattr(pc, "target", None) is not None:
                abcf_target = float(pc.target)
            elif getattr(pc, "min_change", None) is not None:
                abcf_target = float(
                    original_pred + pc.min_change if adapter.direction == "greater"
                    else original_pred - pc.min_change
                )
            else:
                abcf_target = None
            arrays = ng_generate(
                query_instance=query,
                X_train=adapter.nun_pool_X,
                y_train=adapter.nun_pool_y,
                model=_frozen_model(adapter.model, query, frozen),
                direction=adapter.direction,
                total_cf=total_cf,
                target=abcf_target,
            )
            arrays = [None if a is None else _reset_frozen(a, query, frozen) for a in arrays]
            cf_set = _wrap_arrays_as_cf_set(arrays, adapter, query)
        elif name == "comte-ga":
            from competitors.comte_ga import generate as ga_generate
            arrays = ga_generate(
                query_instance=query,
                X_train=adapter.nun_pool_X,
                model=_frozen_model(adapter.model, query, frozen),
                direction=adapter.direction,
                total_cf=total_cf,
                target_output=target_output,
            )
            arrays = [None if a is None else _reset_frozen(a, query, frozen) for a in arrays]
            cf_set = _wrap_arrays_as_cf_set(arrays, adapter, query)
        else:  # pragma: no cover
            raise AssertionError(f"unreachable: {name}")

        # The refiner attaches its run_metrics to the generator instance; capture it.
        if use_ontology and hasattr(generator, "_last_refiner"):
            refiner = getattr(generator, "_last_refiner")
            run_metrics = refiner.run_metrics
            # Rejected candidates with the rules they violated (revision
            # scripts: rule replay, Pellet-agreement check).
            extra["rejected"] = [
                (np.asarray(cf.data, np.float32), list(getattr(cf, "violations", []) or []),
                 float(np.squeeze(cf.prediction)))
                for cf in refiner.rejected_pool
            ]

    except Exception as exc:
        elapsed = time.perf_counter() - t_start
        return RunResult(
            cf_set=CounterfactualSet([], query, adapter.model),
            elapsed_seconds=elapsed,
            n_returned=0,
            status="error",
            extra={"error": f"{type(exc).__name__}: {exc}"},
        )

    elapsed = time.perf_counter() - t_start
    n_returned = len(cf_set)
    status = "ok" if n_returned > 0 else "empty"
    return RunResult(
        cf_set=cf_set,
        elapsed_seconds=elapsed,
        n_returned=n_returned,
        status=status,
        run_metrics=run_metrics,
        extra=extra,
    )


# ---------------------------------------------------------------------------


def _invoke_our_generator(
    generator,
    adapter: UseCaseAdapter,
    query: np.ndarray,
    original_pred: float,
    use_ontology: bool,
    uses_initial_pop: bool,
    total_cf: int,
    teach: bool = True,
) -> CounterfactualSet:
    """Run one of our generators, with or without the ontology refiner."""
    init_pop = adapter.reference_population if uses_initial_pop else None
    if use_ontology and adapter.validator_factory is not None:
        validator = adapter.validator_factory()
        refiner = OntologyRefiner(
            generator=generator,
            validator=validator,
            max_outer_iter=5,
            stall_patience=3,
            verbose=False,
            teach=teach,
            target_cfs=total_cf,
        )
        cf_set = refiner.refine(
            query_instance=query,
            initial_population=init_pop,
            original_pred=original_pred,
        )
        # Stash the refiner so run_method can read run_metrics.
        generator._last_refiner = refiner  # type: ignore[attr-defined]
        return cf_set
    return generator.generate(
        query_instance=query,
        initial_population=init_pop,
    )
