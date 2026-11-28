"""Re-render counterfactual figures from the cached ``*_cf_data.npz`` files.

Why this exists
---------------
The figures that go into the manuscript were saved as low-resolution PNGs with
small axis, tick and legend text. Re-running ``use_cases/*/code/test.py`` would
fix the fonts but would also recompute the counterfactuals, and a fresh genetic
or gradient search can land on different ones. The counterfactuals are already
cached next to those PNGs, so this script only *displays* what was computed
then: it loads the saved ``query_instance`` and ``cf_data`` arrays and re-plots
them as vector PDFs with the enlarged typography configured in
``visualization/visualizer.py``.

No model is loaded, no search is run and no ontology reasoning takes place. The
plotted values are therefore identical to the archived figures by construction.

``CFVisualizer.plot_time_series`` and ``plot_feature_changes`` only ever read
``cf.data``, ``cf.is_valid()`` and ``cf.realistic``, so ``_CachedCF`` below is a
sufficient stand-in for a full ``Counterfactual`` (which would require the
Keras model and a ProblemConfig).

CLI
---
    python benchmarks/replot_from_npz.py --use-case battery_soc --out-dir /tmp/figs
"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Sequence

import numpy as np
import numpy

ROOT = Path(__file__).resolve().parent.parent
import sys
sys.path.insert(0, str(ROOT))

from data.loaders import load_battery_soc            # noqa: E402
from visualization.visualizer import CFVisualizer    # noqa: E402


class _CachedCF:
    """Minimal stand-in exposing only what the two plot methods read."""

    def __init__(self, data: np.ndarray):
        self.data = data
        self.realistic = True

    def is_valid(self) -> bool:
        return True


# Which cached runs back which manuscript figure. The method directory was
# established by checksum-matching the archived PNGs against the per-method
# outputs: every one of them came from the gradient generator.
SOC_TARGETS = [
    # (ontology mode dir, npz stem, query index, output stem)
    # Q1 appears in the manuscript both without and with the ontology;
    # Q2-Q4 appear with the ontology only.
    ("WithoutOnto", "qi0_greater",   0,   "soc_qi0_greater"),
    ("WithOnto",    "qi0_greater",   0,   "soc_qi0_greater"),
    ("WithOnto",    "qi130_greater", 130, "soc_qi130_greater"),
    ("WithOnto",    "qi477_less",    477, "soc_qi477_less"),
    ("WithOnto",    "qi690_less",    690, "soc_qi690_less"),
]

N_STEPS_IN = 100
N_STEPS_OUT = 25


def replot_battery_soc(out_dir: Path) -> None:
    use_case_dir = ROOT / "use_cases" / "battery_soc"
    gradient_dir = use_case_dir / "results" / "gradient"

    data = load_battery_soc(use_case_dir / "data",
                            n_steps_in=N_STEPS_IN, n_steps_out=N_STEPS_OUT)

    # Same time axis the original run used (see use_cases/battery_soc/code/test.py).
    if data.get("time_train") is not None and data.get("time_test") is not None:
        t_in_all = np.concatenate([data["time_train"], data["time_test"]], axis=0)
    else:
        t_in_all = None

    out_dir.mkdir(parents=True, exist_ok=True)

    for mode, stem, qi_idx, out_stem in SOC_TARGETS:
        suffix = "with_onto" if mode == "WithOnto" else "without_onto"
        npz_path = gradient_dir / mode / f"{stem}_cf_data.npz"
        if not npz_path.exists():
            print(f"  [replot] {npz_path} missing, skipping.")
            continue

        cached = np.load(npz_path, allow_pickle=True)
        query_instance = cached["query_instance"]
        cfs = [_CachedCF(row) for row in cached["cf_data"]]

        qi_time = t_in_all[qi_idx] if t_in_all is not None else None
        vis = CFVisualizer(
            cf_set=cfs,
            query_instance=query_instance,
            feature_names=data["feature_names"],
            denorm_fn=data["denorm_fn"],
            time_axis=qi_time,
            time_label="Time [s]",
        )

        fig_ts = vis.plot_time_series()
        fig_ts.savefig(out_dir / f"{out_stem}_ts_{suffix}.pdf", bbox_inches="tight")

        fig_fc = vis.plot_feature_changes()
        fig_fc.savefig(out_dir / f"{out_stem}_feature_changes_{suffix}.pdf",
                       bbox_inches="tight")

        print(f"  [replot] {out_stem} ({suffix}): {len(cfs)} cached CFs -> PDF")

    print(f"  [replot] written to {out_dir}")


def _match_query_index(x_test: np.ndarray, query_instance: np.ndarray) -> int:
    """Recover which row of *x_test* the cached query came from.

    The original run picked query indices by ranking SOH scores over a sampled
    subset, which is awkward to reproduce. Matching the saved window back
    against the test set is exact and avoids replicating that selection.
    """
    diffs = np.abs(x_test - query_instance[None, ...]).sum(axis=(1, 2))
    return int(np.argmin(diffs))


def replot_battery_soh(out_dir: Path) -> None:
    """Figure 6.16: SOH input-window counterfactual, configs 1_1 and 25_25."""
    # The cell H5 files hold pickles written under numpy >= 2.0, where the
    # internals moved from ``numpy.core`` to ``numpy._core``. This environment
    # runs numpy 1.26, so alias the new names onto the old modules; it only
    # affects unpickling and leaves the loader untouched.
    import numpy.core  # noqa: F401
    for _new, _old in (("numpy._core", numpy.core),
                       ("numpy._core.numeric", numpy.core.numeric),
                       ("numpy._core.multiarray", numpy.core.multiarray)):
        sys.modules.setdefault(_new, _old)

    sys.path.insert(0, str(ROOT / "use_cases" / "battery_soh" / "code"))
    from soh_loader import load_fixed_window_data   # noqa: E402

    soh_dir = ROOT / "use_cases" / "battery_soh" / "results" / "gradient"
    cell = Path("D:/Models/AI Models/Models/SOH estimation/"
                "SOH estimation for fixed output window/Data/cell9-45_charge.h5")

    out_dir.mkdir(parents=True, exist_ok=True)

    for config in ("1_1", "25_25"):
        data = load_fixed_window_data(config, cell_paths=[cell])
        x_test = data["x_test"]
        feature_names = data["feature_names"]
        volt_idx = (feature_names.index("Voltage")
                    if "Voltage" in feature_names else None)
        in_steps = int(config.split("_")[0])

        for mode, suffix in (("WithoutOnto", "without_onto"), ("WithOnto", "with_onto")):
            npz_path = (soh_dir / mode / f"config{config}" /
                        f"encoderlstm_{config}_qi0_cf_data.npz")
            if not npz_path.exists():
                print(f"  [replot] {npz_path} missing, skipping.")
                continue

            cached = np.load(npz_path, allow_pickle=True)
            query_instance = cached["query_instance"]
            cfs = [_CachedCF(row) for row in cached["cf_data"]]

            qi_idx = _match_query_index(x_test, query_instance)
            qi_time = (data["time_test"][qi_idx]
                       if data.get("time_test") is not None else None)
            cyc_len = (query_instance.shape[0] // in_steps) if in_steps else None

            vis = CFVisualizer(
                cf_set=cfs,
                query_instance=query_instance,
                feature_names=feature_names,
                denorm_fn=data["denorm_fn"],
                time_axis=qi_time,
                time_label="Time [h]",
                pad_mask_feature=volt_idx,
                pad_mask_threshold=0.05,
                cycle_length=cyc_len,
            )
            fig = vis.plot_time_series()
            fig.savefig(out_dir / f"soh_{config}_qi0_ts_{suffix}.pdf",
                        bbox_inches="tight")

            # Per-channel mean absolute change, the SOH sibling of the SOC
            # feature-change figures, so it gets the same typography.
            fig_fc = vis.plot_feature_changes()
            fig_fc.savefig(out_dir / f"soh_{config}_qi0_feature_changes_{suffix}.pdf",
                           bbox_inches="tight")

            print(f"  [replot] soh_{config}_qi0_{{ts,feature_changes}}_{suffix}: "
                  f"{len(cfs)} cached CFs, matched qi={qi_idx} -> PDF")

    print(f"  [replot] written to {out_dir}")


def replot_xquality(out_dir: Path) -> None:
    """Figure 6.27: XQuality OP160 Part_062 counterfactual on the sensor window."""
    code_dir = ROOT / "use_cases" / "xquality" / "code"
    sys.path.insert(0, str(code_dir))
    sys.path.insert(0, str(Path("E:/Xquality/Code")))
    from xquality_loader import load_xquality_model, make_denorm_fn   # noqa: E402

    model_data = load_xquality_model(Path("E:/Xquality/Models"), "OP160",
                                     Path("E:/Xquality/Code"))
    feature_names = model_data["feature_names"]
    denorm_fn = make_denorm_fn(model_data["preprocessor"], feature_names)

    xq_dir = ROOT / "use_cases" / "xquality" / "results" / "gradient"
    out_dir.mkdir(parents=True, exist_ok=True)

    for mode, suffix in (("WithoutOnto", "without_onto"), ("WithOnto", "with_onto")):
        npz_path = xq_dir / mode / "OP160_Part_062_qi0_cf_data.npz"
        if not npz_path.exists():
            print(f"  [replot] {npz_path} missing, skipping.")
            continue

        cached = np.load(npz_path, allow_pickle=True)
        cfs = [_CachedCF(row) for row in cached["cf_data"]]

        vis = CFVisualizer(
            cf_set=cfs,
            query_instance=cached["query_instance"],
            feature_names=feature_names,
            denorm_fn=denorm_fn,
        )
        fig = vis.plot_time_series()
        fig.savefig(out_dir / f"xquality_op160_part062_qi0_ts_{suffix}.pdf",
                    bbox_inches="tight")
        print(f"  [replot] xquality ... {suffix}: {len(cfs)} cached CFs -> PDF")

    print(f"  [replot] written to {out_dir}")


def main(argv: Sequence[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        description="Re-render figures from cached counterfactuals")
    parser.add_argument("--use-case", default="battery_soc",
                        choices=["battery_soc", "battery_soh", "xquality"])
    parser.add_argument("--out-dir", type=Path, required=True)
    args = parser.parse_args(argv)
    {
        "battery_soc": replot_battery_soc,
        "battery_soh": replot_battery_soh,
        "xquality":    replot_xquality,
    }[args.use_case](args.out_dir)


if __name__ == "__main__":
    main()
