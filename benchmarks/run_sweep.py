"""
Cross-method CF benchmark sweep.

For each use case, drives 5 methods (GENO-TOPSIS, NSGA-II, Gradient, Native
Guide, Comte GA) across with/without ontology, and a Total_cf range. For each
cell the runner generates CFs for two nearby query instances so we can also
report **instability**, then writes one CSV row aggregating both query runs.

Headline metrics per row:
- generation_time
- dissimilarity (= CFEvaluator.distance)
- implausibility
- actionability
- instability  (CFEvaluator.instability(query2, cf_set_1, cf_set_2))

CLI
---
    python benchmarks/run_sweep.py --use-case battery_soc --total-cf-range 1-30
    python benchmarks/run_sweep.py --use-case all --quick
"""

from __future__ import annotations

import argparse
import csv
import math
import sys
import time
import traceback
from pathlib import Path
from typing import List, Optional, Sequence, Tuple

import numpy as np

# Ensure the repo root is on sys.path when this script is run directly.
ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from core.metrics import CFEvaluator  # noqa: E402

from benchmarks.adapters import UseCaseAdapter, make_adapter  # noqa: E402
from benchmarks.methods import METHODS, RunResult, run_method  # noqa: E402


CSV_COLUMNS = [
    "use_case", "method", "with_ontology", "total_cf", "seed", "status",
    "generation_time",
    "generation_time_q1", "generation_time_q2",
    "dissimilarity",
    "dissimilarity_q1", "dissimilarity_q2",
    "implausibility",
    "implausibility_q1", "implausibility_q2",
    "actionability",
    "actionability_q1", "actionability_q2",
    "instability",
    "n_returned_q1", "n_returned_q2",
    "n_valid_q1", "n_valid_q2",
    # ontology-only
    "n_outer_iter_q1", "n_outer_iter_q2",
    "generator_seconds_sum_q1", "generator_seconds_sum_q2",
    "reasoner_seconds_sum_q1", "reasoner_seconds_sum_q2",
    "injection_seconds_sum_q1", "injection_seconds_sum_q2",
    "stop_reason_q1", "stop_reason_q2",
    "error",
]


# ---------------------------------------------------------------------------


def _finite_or_nan(x) -> float:
    try:
        v = float(x)
        return v if math.isfinite(v) else float("nan")
    except Exception:
        return float("nan")


def _evaluate_metrics(
    adapter: UseCaseAdapter,
    query: np.ndarray,
    cf_set,
    step_mask=None,
) -> dict:
    """Compute CFEvaluator metrics for one query run; return NaN dict when empty.

    ``step_mask`` (when given) restricts the distance metrics to the real
    (non-zero-padded) timesteps — see CFEvaluator.step_mask.
    """
    if cf_set is None or len(cf_set) == 0:
        return {"distance": float("nan"), "implausibility": float("nan"),
                "actionability": 0, "n_valid": 0}
    evaluator = CFEvaluator(
        query_instance=query,
        population=list(adapter.reference_population),
        permitted_features=adapter.permitted_features,
        step_mask=step_mask,
    )
    # Pass the valid subset so distance averages over CFs that actually flipped.
    valid = cf_set.filter_valid()
    if len(valid) == 0:
        return {"distance": float("nan"), "implausibility": float("nan"),
                "actionability": 0, "n_valid": 0}
    metrics = evaluator.get_metrics(valid)
    return {
        "distance":       _finite_or_nan(metrics.get("distance")),
        "implausibility": _finite_or_nan(metrics.get("implausibility")),
        "actionability":  int(metrics.get("actionability", 0) or 0),
        "n_valid":        int(len(valid)),
    }


def _instability(
    adapter: UseCaseAdapter,
    cf_set_q1,
    cf_set_q2,
    step_mask=None,
) -> float:
    """Pair-level instability between two CF sets."""
    if cf_set_q1 is None or cf_set_q2 is None:
        return float("nan")
    valid1 = cf_set_q1.filter_valid()
    valid2 = cf_set_q2.filter_valid()
    if len(valid1) == 0 or len(valid2) == 0:
        return float("nan")
    evaluator = CFEvaluator(
        query_instance=adapter.query_instance,
        population=list(adapter.reference_population),
        permitted_features=adapter.permitted_features,
        step_mask=step_mask,
    )
    return _finite_or_nan(evaluator.instability(
        adapter.query_instance_2, valid1, valid2,
    ))


def _row_from_runs(
    use_case: str,
    method: str,
    with_ontology: bool,
    total_cf: int,
    seed: int,
    res_q1: RunResult,
    res_q2: RunResult,
    metrics_q1: dict,
    metrics_q2: dict,
    instability_val: float,
) -> dict:
    """Build a CSV row aggregating both query runs."""
    # Status precedence: n/a > error > empty > partial > ok
    if res_q1.status == "n/a" or res_q2.status == "n/a":
        status = "n/a"
    elif res_q1.status == "error" or res_q2.status == "error":
        status = "error"
    elif res_q1.status == "empty" and res_q2.status == "empty":
        status = "empty"
    elif res_q1.status == "empty" or res_q2.status == "empty":
        status = "partial"
    else:
        status = "ok"

    def _avg(a, b):
        a = _finite_or_nan(a)
        b = _finite_or_nan(b)
        if math.isnan(a) and math.isnan(b):
            return float("nan")
        if math.isnan(a):
            return b
        if math.isnan(b):
            return a
        return 0.5 * (a + b)

    # A row's aggregate quality metrics are only meaningful when BOTH query
    # runs produced at least one valid CF. If either query yielded none, the
    # method failed for this (method, config) pair, so dissimilarity /
    # implausibility / actionability / instability all go n/a together —
    # rather than silently reporting the surviving query's value (which made a
    # half-failed row look healthy). The per-query _q1/_q2 columns below keep
    # their real values so the failure stays diagnosable.
    both_valid = (
        int(metrics_q1.get("n_valid", 0) or 0) > 0
        and int(metrics_q2.get("n_valid", 0) or 0) > 0
    )

    def _agg(a, b):
        return _avg(a, b) if both_valid else float("nan")

    def _onto_field(res: RunResult, attr: str):
        rm = res.run_metrics
        if rm is None:
            return float("nan")
        # Some RunMetrics fields have nested objects (e.g. .iterations).
        if attr == "n_outer_iter":
            return int(getattr(rm, "n_iter_run", float("nan")) or 0)
        if attr == "stop_reason":
            return getattr(rm, "topup_stopped_reason", "")
        iters = getattr(rm, "iterations", []) or []
        if not iters:
            return float("nan")
        if attr == "generator_seconds_sum":
            return float(sum(getattr(it, "generator_seconds", 0.0) or 0.0 for it in iters))
        if attr == "reasoner_seconds_sum":
            return float(sum(
                getattr(getattr(it, "validation", None), "reasoner_seconds", 0.0) or 0.0
                for it in iters
            ))
        if attr == "injection_seconds_sum":
            return float(sum(
                getattr(getattr(it, "validation", None), "injection_seconds", 0.0) or 0.0
                for it in iters
            ))
        return float("nan")

    err_msgs = []
    for r in (res_q1, res_q2):
        if r.status == "error" and r.extra.get("error"):
            err_msgs.append(r.extra["error"])

    return {
        "use_case":      use_case,
        "method":        method,
        "with_ontology": int(with_ontology),
        "total_cf":      total_cf,
        "seed":          seed,
        "status":        status,
        "generation_time":     _avg(res_q1.elapsed_seconds, res_q2.elapsed_seconds),
        "generation_time_q1":  _finite_or_nan(res_q1.elapsed_seconds),
        "generation_time_q2":  _finite_or_nan(res_q2.elapsed_seconds),
        "dissimilarity":       _agg(metrics_q1["distance"], metrics_q2["distance"]),
        "dissimilarity_q1":    metrics_q1["distance"],
        "dissimilarity_q2":    metrics_q2["distance"],
        "implausibility":      _agg(metrics_q1["implausibility"], metrics_q2["implausibility"]),
        "implausibility_q1":   metrics_q1["implausibility"],
        "implausibility_q2":   metrics_q2["implausibility"],
        "actionability":       (int((metrics_q1["actionability"] or 0)
                                    + (metrics_q2["actionability"] or 0))
                                if both_valid else float("nan")),
        "actionability_q1":    metrics_q1["actionability"],
        "actionability_q2":    metrics_q2["actionability"],
        "instability":         _finite_or_nan(instability_val),
        "n_returned_q1":       int(res_q1.n_returned),
        "n_returned_q2":       int(res_q2.n_returned),
        "n_valid_q1":          int(metrics_q1["n_valid"]),
        "n_valid_q2":          int(metrics_q2["n_valid"]),
        "n_outer_iter_q1":           _onto_field(res_q1, "n_outer_iter"),
        "n_outer_iter_q2":           _onto_field(res_q2, "n_outer_iter"),
        "generator_seconds_sum_q1":  _onto_field(res_q1, "generator_seconds_sum"),
        "generator_seconds_sum_q2":  _onto_field(res_q2, "generator_seconds_sum"),
        "reasoner_seconds_sum_q1":   _onto_field(res_q1, "reasoner_seconds_sum"),
        "reasoner_seconds_sum_q2":   _onto_field(res_q2, "reasoner_seconds_sum"),
        "injection_seconds_sum_q1":  _onto_field(res_q1, "injection_seconds_sum"),
        "injection_seconds_sum_q2":  _onto_field(res_q2, "injection_seconds_sum"),
        "stop_reason_q1":            _onto_field(res_q1, "stop_reason"),
        "stop_reason_q2":            _onto_field(res_q2, "stop_reason"),
        "error":                     " | ".join(err_msgs) if err_msgs else "",
    }


# ---------------------------------------------------------------------------


def _parse_cf_range(spec: str) -> List[int]:
    """Parse a ``"1-30"`` or ``"1,2,5,10"`` style range spec into a sorted list of ints."""
    spec = spec.strip()
    if "-" in spec:
        a, b = spec.split("-", 1)
        return list(range(int(a), int(b) + 1))
    return [int(x) for x in spec.split(",") if x.strip()]


def _open_csv(path: Path, columns: Sequence[str]):
    """Open a CSV in append mode, writing header if the file is new/empty."""
    path.parent.mkdir(parents=True, exist_ok=True)
    file_exists = path.exists() and path.stat().st_size > 0
    f = open(path, "a", newline="", encoding="utf-8")
    writer = csv.DictWriter(f, fieldnames=list(columns), extrasaction="ignore")
    if not file_exists:
        writer.writeheader()
    return f, writer


def _filter_csv_remove_matching(
    path: Path,
    columns: Sequence[str],
    keep_predicate,
) -> None:
    """Rewrite ``path`` keeping only rows where ``keep_predicate(row)`` returns True."""
    if not path.exists():
        return
    with open(path, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = [row for row in reader if keep_predicate(row)]
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(columns), extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            writer.writerow(row)


# ---------------------------------------------------------------------------


def run_sweep_for_use_case(
    use_case: str,
    methods: Sequence[str],
    total_cf_values: Sequence[int],
    ontology_modes: Sequence[bool],
    seed: int = 42,
    out_dir: Optional[Path] = None,
    overwrite: bool = False,
    verbose: bool = True,
    adapter_kwargs: Optional[dict] = None,
) -> Path:
    """Run the full sweep for one use case and append results to a CSV."""
    out_dir = out_dir or (ROOT / "benchmarks" / "results" / use_case)
    csv_path = out_dir / "results.csv"

    if overwrite and csv_path.exists():
        csv_path.unlink()

    print(f"\n{'=' * 60}\n  USE CASE: {use_case}\n{'=' * 60}")
    print(f"  methods         = {list(methods)}")
    print(f"  ontology modes  = {[bool(o) for o in ontology_modes]}")
    print(f"  total_cf values = {list(total_cf_values)}")
    print(f"  results CSV     = {csv_path}")

    print("\n  Building adapter...")
    adapter = make_adapter(use_case, **(adapter_kwargs or {}))
    print(f"  query_instance: {adapter.query_instance.shape}  "
          f"pred={adapter.original_pred:.4f}  direction={adapter.direction}")
    print(f"  query_instance_2: pred={adapter.original_pred_2:.4f}")
    print(f"  reference_population: {adapter.reference_population.shape}")

    f, writer = _open_csv(csv_path, CSV_COLUMNS)
    try:
        for method in methods:
            for use_ontology in ontology_modes:
                if method in ("ab-cf", "comte-ga") and use_ontology:
                    continue  # not applicable, skip silently
                for total_cf in total_cf_values:
                    label = (
                        f"{use_case:>12}  {method:>13}  "
                        f"{'onto' if use_ontology else 'plain'}  total_cf={total_cf:>2}"
                    )
                    if verbose:
                        print(f"  • {label}", flush=True)
                    t_cell = time.perf_counter()
                    res_q1 = run_method(method, adapter, total_cf, use_ontology,
                                        query_idx=1, seed=seed)
                    res_q2 = run_method(method, adapter, total_cf, use_ontology,
                                        query_idx=2, seed=seed)
                    pad_mask = getattr(adapter, "pad_mask", None)
                    pad_mask_2 = getattr(adapter, "pad_mask_2", None)
                    metrics_q1 = _evaluate_metrics(adapter, adapter.query_instance,
                                                   res_q1.cf_set, step_mask=pad_mask)
                    metrics_q2 = _evaluate_metrics(adapter, adapter.query_instance_2,
                                                   res_q2.cf_set, step_mask=pad_mask_2)
                    instability_val = _instability(adapter, res_q1.cf_set, res_q2.cf_set,
                                                   step_mask=pad_mask)

                    row = _row_from_runs(
                        use_case=use_case,
                        method=method,
                        with_ontology=use_ontology,
                        total_cf=total_cf,
                        seed=seed,
                        res_q1=res_q1,
                        res_q2=res_q2,
                        metrics_q1=metrics_q1,
                        metrics_q2=metrics_q2,
                        instability_val=instability_val,
                    )
                    writer.writerow(row)
                    f.flush()
                    if verbose:
                        elapsed = time.perf_counter() - t_cell
                        print(
                            f"      {row['status']:>7}  "
                            f"q1:{row['n_returned_q1']:>2}/{total_cf}  "
                            f"q2:{row['n_returned_q2']:>2}/{total_cf}  "
                            f"diss={row['dissimilarity']:.4f}  "
                            f"impl={row['implausibility']:.4f}  "
                            f"act={row['actionability']}  "
                            f"inst={row['instability']:.4f}  "
                            f"t={row['generation_time']:.2f}s  "
                            f"({elapsed:.1f}s wall)",
                            flush=True,
                        )
    finally:
        f.close()
    print(f"\n  [OK] CSV written: {csv_path}")
    return csv_path


# ---------------------------------------------------------------------------
# Plotting
# ---------------------------------------------------------------------------


def _plot_results(csv_path: Path, plots_dir: Path) -> None:
    """Delegate to ``benchmarks.plot_results`` — produces bar charts, box
    plots, log-y line plots, heatmap, radar, and ontology overhead/delta."""
    from benchmarks.plot_results import plot_all
    plot_all(csv_path, plots_dir)


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------


def main(argv: Optional[Sequence[str]] = None) -> None:
    parser = argparse.ArgumentParser(
        description="Cross-method CF benchmark sweep.",
    )
    parser.add_argument(
        "--use-case", default="all",
        choices=["all", "battery_soc", "battery_soh", "xquality"],
    )
    parser.add_argument(
        "--methods", nargs="+", default=METHODS,
        choices=METHODS,
    )
    parser.add_argument(
        "--total-cf-range", default="1-30",
        help="e.g. '1-30' or '1,2,5,10,20,30' (default: 1-30)",
    )
    parser.add_argument(
        "--ontology", choices=["both", "on", "off"], default="both",
    )
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument(
        "--overwrite", action="store_true",
        help="Replace any existing results.csv at the output path.",
    )
    parser.add_argument(
        "--quick", action="store_true",
        help="Restrict to total_cf=1..3, methods={geno-topsis,gradient} for smoke testing.",
    )
    parser.add_argument(
        "--no-plots", action="store_true",
        help="Skip plot generation.",
    )
    args = parser.parse_args(argv)

    if args.quick:
        total_cf_values = [1, 2, 3]
        methods = [m for m in args.methods if m in ("geno-topsis", "gradient")]
        if not methods:
            methods = ["geno-topsis", "gradient"]
    else:
        total_cf_values = _parse_cf_range(args.total_cf_range)
        methods = args.methods

    if args.ontology == "on":
        ontology_modes: List[bool] = [True]
    elif args.ontology == "off":
        ontology_modes = [False]
    else:
        ontology_modes = [False, True]

    use_cases = (
        ["battery_soc", "battery_soh", "xquality"]
        if args.use_case == "all" else [args.use_case]
    )

    for uc in use_cases:
        try:
            csv_path = run_sweep_for_use_case(
                use_case=uc,
                methods=methods,
                total_cf_values=total_cf_values,
                ontology_modes=ontology_modes,
                seed=args.seed,
                overwrite=args.overwrite,
                verbose=True,
            )
            if not args.no_plots:
                _plot_results(csv_path, csv_path.parent / "plots")
        except Exception as exc:
            print(f"\n  [ERROR] use case '{uc}' failed: {exc}")
            traceback.print_exc()


if __name__ == "__main__":
    main()
