"""
SNN (SpikeSOH) counterfactual sweep on cell9-45, same protocol as the E-LSTM
thesis sweep (run_soh_cells.py + _run_soh_one.py): same cell, configs, methods,
ontology modes, total_cf values, seed and per-cell overrides; only arch="snn".

    .myvenvUp/Scripts/python.exe benchmarks/_run_soh_snn.py --config 25_25
"""

from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from benchmarks.methods import METHODS                       # noqa: E402
from benchmarks.plot_results import plot_all                 # noqa: E402
from benchmarks.run_sweep import run_sweep_for_use_case      # noqa: E402
from benchmarks.run_soh_cells import PER_CELL_OVERRIDES, SOH_DATA_DIR  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True, choices=["1_1", "25_25"])
    ap.add_argument("--total-cf-values", default="1,5,10,20,30")
    args = ap.parse_args()

    ov = PER_CELL_OVERRIDES[("9-45", args.config)]
    out_dir = ROOT / "benchmarks" / "results" / "battery_soh_snn" / f"cell9-45_{args.config}"
    t0 = time.perf_counter()
    csv_path = run_sweep_for_use_case(
        use_case="battery_soh",
        methods=METHODS,
        total_cf_values=[int(x) for x in args.total_cf_values.split(",")],
        ontology_modes=[False, True],
        seed=42,
        out_dir=out_dir,
        overwrite=True,
        verbose=True,
        adapter_kwargs={
            "arch": "snn",
            "config": args.config,
            "cell_paths": [SOH_DATA_DIR / "cell9-45_charge.h5"],
            "gradient_kwargs_override": ov.get("gradient_kwargs"),
            "feature_bounds_override": ov.get("feature_bounds"),
            "ontology_thresholds_override": ov.get("ontology_thresholds"),
            "datasheet_overrides": ov.get("datasheet"),
            "permitted_features_override": ov.get("permitted_features"),
        },
    )
    plot_all(csv_path, out_dir / "plots")
    print(f"[done] snn {args.config} in {(time.perf_counter() - t0) / 60:.1f} min -> {csv_path}")


if __name__ == "__main__":
    main()
