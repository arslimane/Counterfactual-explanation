"""
Run the cross-method CF benchmark on every query instance defined for the
battery_soc use case (matches `use_cases/battery_soc/code/test.py`).

For each (query_idx, direction) pair we build a fresh adapter and run the
full sweep — 5 methods × {plain, ontology} × total_cf 1..30, two queries
per cell for instability — then dump results + plots into a per-query
subdirectory:

    benchmarks/results/battery_soc/qi{idx}_{direction}/results.csv
                                                       /plots/*.png
                                                       /sweep.log
"""

from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path
from typing import List, Tuple

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from benchmarks.methods import METHODS
from benchmarks.plot_results import plot_all
from benchmarks.run_sweep import run_sweep_for_use_case


SOC_QUERIES: List[Tuple[int, str]] = [
    (0,   "greater"),
    (130, "greater"),
    (477, "less"),
    (690, "less"),
]


# Per-query gradient overrides. Now empty: the SOC adapter's base gradient_kwargs
# (mirroring use_cases/battery_soc/code/test.py make_gradient — noise_level=0.35,
# std_floor=0.1, structured_noise_weight=0.3, …) reaches the min_change=0.10 move
# on all four queries, including 130 (constant Current channel) and 477 (near
# saturation), so no per-query tuning is needed. Add an entry here only if a new
# query proves harder than the shared config can handle.
PER_QUERY_GRADIENT: dict = {}


# Per-query feature_bounds. Now empty: the adapter clamps the Voltage channel to
# the datasheet [discharge, charge] window by default (mirrors the use case), so
# qi477 (a fully-charged cell at the 3.6 V cutoff) no longer trips Family-B
# `isVoltageUpperLimitRespected`. Override here only for query-specific clamps.
PER_QUERY_FEATURE_BOUNDS: dict = {}


def _parse_cf_range(spec: str) -> List[int]:
    spec = spec.strip()
    if "-" in spec:
        a, b = spec.split("-", 1)
        return list(range(int(a), int(b) + 1))
    return [int(x) for x in spec.split(",") if x.strip()]


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Sweep all SOC query instances and dump per-query results."
    )
    parser.add_argument(
        "--total-cf-range", default="1-30",
        help="e.g. '1-30' or '1,2,5,10,20,30' (default: 1-30)",
    )
    parser.add_argument(
        "--methods", nargs="+", default=METHODS, choices=METHODS,
    )
    parser.add_argument(
        "--ontology", choices=["both", "on", "off"], default="both",
    )
    parser.add_argument(
        "--overwrite", action="store_true",
        help="Replace any existing per-query CSVs.",
    )
    parser.add_argument(
        "--queries", nargs="+", type=int, default=[idx for idx, _ in SOC_QUERIES],
        help="Subset of query indices to run (default: all 4).",
    )
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    total_cf_values = _parse_cf_range(args.total_cf_range)
    if args.ontology == "on":
        ontology_modes = [True]
    elif args.ontology == "off":
        ontology_modes = [False]
    else:
        ontology_modes = [False, True]

    selected = [(idx, direction) for idx, direction in SOC_QUERIES if idx in args.queries]
    if not selected:
        raise SystemExit(f"No query indices match {args.queries}; choices: "
                         f"{[idx for idx, _ in SOC_QUERIES]}")

    base_dir = ROOT / "benchmarks" / "results" / "battery_soc"
    print(f"\nRunning {len(selected)} SOC queries × {len(args.methods)} methods × "
          f"{len(ontology_modes)} ontology modes × {len(total_cf_values)} total_cf values")

    overall_start = time.perf_counter()
    for qi_idx, direction in selected:
        tag = f"qi{qi_idx}_{direction}"
        out_dir = base_dir / tag
        print(f"\n{'#' * 70}\n#  Query {tag}\n{'#' * 70}")
        t_start = time.perf_counter()
        adapter_kwargs = {"query_idx": qi_idx, "direction": direction}
        if qi_idx in PER_QUERY_GRADIENT:
            adapter_kwargs["gradient_kwargs_override"] = PER_QUERY_GRADIENT[qi_idx]
            print(f"  [tune] gradient overrides for qi{qi_idx}: "
                  f"{PER_QUERY_GRADIENT[qi_idx]}")
        if qi_idx in PER_QUERY_FEATURE_BOUNDS:
            adapter_kwargs["feature_bounds_override"] = PER_QUERY_FEATURE_BOUNDS[qi_idx]
            print(f"  [tune] feature_bounds for qi{qi_idx}: "
                  f"{PER_QUERY_FEATURE_BOUNDS[qi_idx]}")
        csv_path = run_sweep_for_use_case(
            use_case="battery_soc",
            methods=args.methods,
            total_cf_values=total_cf_values,
            ontology_modes=ontology_modes,
            seed=args.seed,
            out_dir=out_dir,
            overwrite=args.overwrite,
            verbose=True,
            adapter_kwargs=adapter_kwargs,
        )
        plot_all(csv_path, out_dir / "plots")
        elapsed = time.perf_counter() - t_start
        print(f"\n  [done] {tag} in {elapsed/60:.1f} min")

    total = time.perf_counter() - overall_start
    print(f"\n{'#' * 70}\nAll queries finished in {total/60:.1f} min "
          f"({total/3600:.2f} h)\nResults under {base_dir}\n{'#' * 70}")


if __name__ == "__main__":
    main()
