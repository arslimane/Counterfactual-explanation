"""
Worker invoked once per (cell, config) by ``run_soh_cells.py``.

Builds a SOH adapter for a single cell file at a given config and runs the
full sweep (5 methods × {plain, onto} × user-supplied total_cf values × two
queries) into a per-(cell, config) results folder.

Not meant to be invoked directly — call via ``run_soh_cells.py``.
"""

from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path
from typing import List

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from benchmarks.adapters import make_soh_adapter   # noqa: E402
from benchmarks.methods import METHODS              # noqa: E402
from benchmarks.plot_results import plot_all        # noqa: E402
from benchmarks.run_sweep import run_sweep_for_use_case  # noqa: E402


def _coerce_int_keys(obj):
    """JSON keys are always strings — re-cast to int for feature_bounds dicts."""
    if not obj:
        return obj
    return {int(k): tuple(v) for k, v in obj.items()}


def main(argv: List[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Run SOH benchmark for one cell × config.")
    parser.add_argument("--c-rate", required=True)
    parser.add_argument("--cell-path", required=True, type=Path)
    parser.add_argument("--config", required=True)
    parser.add_argument(
        "--total-cf-values", default="1,5,10,20,30",
        help="Comma-separated total_cf values.",
    )
    parser.add_argument("--ontology", choices=["both", "on", "off"], default="both")
    parser.add_argument("--overwrite", action="store_true")
    parser.add_argument(
        "--overrides-json", default="{}",
        help="JSON dict with keys gradient_kwargs/feature_bounds/"
             "ontology_thresholds/datasheet, forwarded to make_soh_adapter.",
    )
    args = parser.parse_args(argv)
    import json
    overrides = json.loads(args.overrides_json)

    total_cf_values = [int(x) for x in args.total_cf_values.split(",") if x.strip()]
    if args.ontology == "on":
        ontology_modes = [True]
    elif args.ontology == "off":
        ontology_modes = [False]
    else:
        ontology_modes = [False, True]

    tag = f"cell{args.c_rate}_{args.config}"
    out_dir = ROOT / "benchmarks" / "results" / "battery_soh" / tag
    print(f"\n{'#' * 70}")
    print(f"#  SOH sweep — {tag}")
    print(f"#  cell : {args.cell_path}")
    print(f"#  total_cf values: {total_cf_values}")
    print(f"#  ontology modes : {ontology_modes}")
    print(f"{'#' * 70}\n")

    t_start = time.perf_counter()
    csv_path = run_sweep_for_use_case(
        use_case="battery_soh",
        methods=METHODS,
        total_cf_values=total_cf_values,
        ontology_modes=ontology_modes,
        seed=42,
        out_dir=out_dir,
        overwrite=args.overwrite,
        verbose=True,
        adapter_kwargs={
            "arch":       "encoderlstm",
            "config":     args.config,
            "cell_paths": [args.cell_path],
            "gradient_kwargs_override":     overrides.get("gradient_kwargs"),
            "feature_bounds_override":      _coerce_int_keys(overrides.get("feature_bounds")),
            "ontology_thresholds_override": overrides.get("ontology_thresholds"),
            "datasheet_overrides":          overrides.get("datasheet"),
            "permitted_features_override":  overrides.get("permitted_features"),
        },
    )
    plot_all(csv_path, out_dir / "plots")
    elapsed = time.perf_counter() - t_start
    print(f"\n[done] {tag} in {elapsed/60:.1f} min")


if __name__ == "__main__":
    main()
