"""
Ontology-guided outer refinement loop — teaching edition.

Each outer iteration:
  1. Run the generator, passing the `ConstraintHints` built from the
     previous iteration's violations (identity on the first iteration).
  2. Filter the resulting CFs through `OntologyValidator` (one Pellet call).
  3. Merge newly-realistic CFs into a run-wide dedup'd pool.
  4. Build the next iteration's `ConstraintHints` from the validator's
     metrics — this is the "teaching signal": which knobs to dial up or
     down, which features to clamp, etc.
  5. Re-seed the next iteration's initial population from the accumulated
     pool (genetic augments; gradient replaces).

Termination:
  - `reached_target` when `len(pool) >= target`.
  - `stalled` when both (a) `stall_patience` iterations have added zero new
    CFs and (b) the hints have materially converged (two consecutive
    iterations with identical `ConstraintHints`) — i.e. further teaching
    would be a no-op.
  - `max_outer_iter` safety ceiling (default 50).

Visualization contract: when ontology mode is active and the pool is empty
at the end, we return an empty `CounterfactualSet` rather than leaking
unrealistic CFs back to the caller.
"""
from __future__ import annotations

import time
from typing import List, Optional

import numpy as np

from core.counterfactual import Counterfactual, CounterfactualSet
from generation.base import CFGenerator
from generation.genetic import GeneticCFGenerator
from generation.gradient import GradientCFGenerator

from .constraint_feedback import (
    ConstraintHints, datasheet_bounds_from_violations, hints_from_metrics,
)
from .ontology_validator import OntologyValidator
from .run_metrics import IterationMetrics, RunMetrics


class OntologyRefiner:
    """Outer loop that refines a generator's output via the ontology."""

    def __init__(
        self,
        generator: CFGenerator,
        validator: OntologyValidator,
        max_outer_iter: int = 50,
        stall_patience: int = 3,
        verbose: bool = True,
        teach: bool = True,
        target_cfs: Optional[int] = None,
    ):
        """
        Parameters
        ----------
        max_outer_iter
            Safety ceiling. Default 50 so the teaching loop can run long
            enough to reach the target on hard queries.
        stall_patience
            Iterations with zero new CFs *and* converged hints before
            declaring the run stalled.
        teach
            When True (default), translate validation metrics into
            ``ConstraintHints`` and feed them to the generator each
            iteration. When False, behave like a pure filter loop.
        target_cfs
            Override for ``generator.total_cfs`` — number of realistic CFs
            to collect before stopping. Defaults to the generator's value.
        """
        self.generator = generator
        self.validator = validator
        self.max_outer_iter = max_outer_iter
        self.stall_patience = stall_patience
        self.verbose = verbose
        self.teach = teach
        self.target_cfs = target_cfs
        self.n_iter_run: int = 0
        self.run_metrics: RunMetrics = RunMetrics()
        # Deduplicated unrealistic CFs seen across all outer iterations.
        # The refiner never returns these to the visualiser, but a caller
        # can append them to the KG export for traceability.
        self.rejected_pool: List[Counterfactual] = []

    # ------------------------------------------------------------------

    def refine(
        self,
        query_instance: np.ndarray,
        initial_population: Optional[np.ndarray],
        original_pred: float,
    ) -> CounterfactualSet:
        self.run_metrics = RunMetrics(
            target_kind=self.validator.target_kind,
            datasheet_name=self.validator.datasheet.name,
            thresholds=dict(self.validator.thresholds),
            original_pred=float(original_pred),
        )
        run_start = time.perf_counter()

        target = int(self.target_cfs if self.target_cfs is not None
                     else getattr(self.generator, "total_cfs", 5))
        pool: List[Counterfactual] = []
        pool_keys: set = set()
        # Run-wide, deduplicated set of unrealistic CFs (kept for KG
        # traceability; never returned to the visualiser).
        rejected: List[Counterfactual] = []
        rejected_keys: set = set()
        self.rejected_pool = rejected
        population = initial_population
        last_cf_set: Optional[CounterfactualSet] = None
        stop_reason = "max_iter"
        stall_count = 0
        # Hints fed INTO the current iteration (None on the very first).
        current_hints: Optional[ConstraintHints] = None
        # Family-B feedback: per-channel datasheet clamps learned so far
        # (intersected over iterations, never relaxed within a run).
        learned_bounds: dict = {}
        # Hints built FROM the current iteration — used for stall check.
        prev_built_hints: Optional[ConstraintHints] = None

        for outer in range(self.max_outer_iter):
            self.n_iter_run = outer + 1

            gen_start = time.perf_counter()
            cf_set = self.generator.generate(
                query_instance=query_instance,
                initial_population=population,
                constraint_hints=current_hints,
            )
            gen_seconds = time.perf_counter() - gen_start
            last_cf_set = cf_set
            valid = cf_set.filter_valid()
            realistic = self.validator.filter_realistic(
                list(valid), query_instance, original_pred,
            )
            val_metrics = self.validator.last_metrics

            added = 0
            for cf in realistic:
                key = cf.data.tobytes()
                if key not in pool_keys:
                    pool_keys.add(key)
                    pool.append(cf)
                    added += 1

            # Accumulate unrealistic CFs for traceability (dedup by data,
            # and never duplicate one already accepted as realistic).
            for cf in self.validator.last_unrealistic:
                key = cf.data.tobytes()
                if key not in rejected_keys and key not in pool_keys:
                    rejected_keys.add(key)
                    rejected.append(cf)

            converged = (added == 0) and (len(realistic) > 0)

            self.run_metrics.iterations.append(IterationMetrics(
                iteration=outer + 1,
                generator_seconds=gen_seconds,
                n_generated=len(cf_set),
                n_valid=len(valid),
                n_realistic=len(realistic),
                converged=converged,
                validation=val_metrics,
                applied_hints=(
                    current_hints.to_dict() if current_hints is not None else None
                ),
            ))

            if self.verbose:
                hint_tag = ""
                if current_hints is not None and not current_hints.is_identity():
                    hint_tag = f" hints={current_hints.to_dict()['reason']}"
                print(f"  [ontology] outer iter {outer + 1}: "
                      f"{len(valid)} valid -> {len(realistic)} realistic "
                      f"(+{added} new, pool={len(pool)}/{target}, "
                      f"gen {gen_seconds:.2f}s, "
                      f"pellet {val_metrics.reasoner_seconds:.2f}s){hint_tag}")

            if len(pool) >= target:
                stop_reason = "reached_target"
                break

            # Build the teaching signal for the NEXT iteration.
            built_hints = (
                hints_from_metrics(val_metrics)
                if self.teach else ConstraintHints()
            )
            if self.teach:
                new_b = datasheet_bounds_from_violations(
                    val_metrics, self.validator.datasheet,
                    getattr(self.validator, "denorm_fn", None), query_instance)
                for ch, (lo, hi) in new_b.items():
                    olo, ohi = learned_bounds.get(ch, (-np.inf, np.inf))
                    learned_bounds[ch] = (max(olo, lo), min(ohi, hi))
                if learned_bounds:
                    fixed = dict(getattr(self.generator, "_fixed_feature_bounds", None) or {})
                    merged = {}
                    for ch, (lo, hi) in learned_bounds.items():
                        flo, fhi = fixed.get(ch, (0.0, 1.0))
                        lo2, hi2 = max(flo, lo), min(fhi, hi)
                        if lo2 < hi2:
                            merged[ch] = (float(lo2), float(hi2))
                    built_hints.feature_bounds = merged
            hints_converged = (
                prev_built_hints is not None
                and built_hints.approx_equal(prev_built_hints)
            )

            if added == 0:
                # Only increment the stall counter when teaching has
                # nothing new to say — otherwise the next iteration may
                # well break through the plateau.
                if hints_converged or not self.teach:
                    stall_count += 1
                if stall_count >= self.stall_patience:
                    stop_reason = "no_realistic" if not pool else "stalled"
                    if self.verbose:
                        print(f"  [ontology] stalled "
                              f"({stall_count} iters, hints converged) — stopping.")
                    break
            else:
                stall_count = 0

            # Re-seed next iteration from the accumulated pool.
            pool_stack = np.stack(
                [cf.data for cf in pool], axis=0
            ).astype(np.float32) if pool else None

            if isinstance(self.generator, GeneticCFGenerator):
                if pool_stack is None:
                    population = initial_population
                elif initial_population is None:
                    population = pool_stack
                else:
                    population = np.concatenate(
                        [initial_population, pool_stack], axis=0
                    )
            elif isinstance(self.generator, GradientCFGenerator):
                population = pool_stack if pool_stack is not None else initial_population
            else:
                population = pool_stack if pool_stack is not None else initial_population

            current_hints = built_hints
            prev_built_hints = built_hints

        self.run_metrics.n_iter_run = self.n_iter_run
        self.run_metrics.total_seconds = time.perf_counter() - run_start
        self.run_metrics.converged = any(
            it.converged for it in self.run_metrics.iterations
        )
        self.run_metrics.topup_stopped_reason = stop_reason

        # Truncate to the requested count, ranking by fitness (lowest first).
        pool.sort(key=lambda c: c.fitness)
        selected = pool[:target]
        self.run_metrics.final_realistic_count = len(selected)

        if selected:
            return CounterfactualSet(
                selected, query_instance, self.generator.model
            )
        # Ontology mode: never leak unrealistic CFs downstream. Return an
        # empty set so the visualiser/serialiser drop them.
        return CounterfactualSet([], query_instance, self.generator.model)
