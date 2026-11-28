"""
TOPS-SoH (Encoder + Transformer, MIT cell0) counterfactual sweep.

Counterfactuals are searched on the RAW signals, not in the embedding space:
a query is 25 consecutive cycles x 1000 steps x (Current, Voltage, Temperature),
normalised with the training min_max.npy and laid out as a (25000, 3) series.
The composite model encodes it (encoder.h5), predicts the 2000-step SOH
trajectory (Transformer1.h5) and returns the predicted remaining life in cycles
(trajectory length before the padding plateau, as in UsingTransformers.py).
Target: a LONGER predicted life ("greater"). The SOH adapter, engines, ontology
validator (A123 LFP datasheet, target_kind="SOH") and sweep are reused unchanged;
only the data and model loaders are swapped.

    .myvenvUp/Scripts/python.exe benchmarks/_run_tops_soh.py [--smoke]
"""

from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
for p in (ROOT, ROOT / "use_cases" / "battery_soh" / "code"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

import soh_loader                      # noqa: E402
from soh_wrapper import _remove_padding  # noqa: E402

EOL_DIR = soh_loader.EOL_BASE
MINMAX = np.load(EOL_DIR / "Data" / "min_max.npy")          # [mini, maxi, minv, maxv, mint, maxt]
LO = np.array([MINMAX[0], MINMAX[2], MINMAX[4]], dtype=np.float32)
HI = np.array([MINMAX[1], MINMAX[3], MINMAX[5]], dtype=np.float32)
N_CYC, STEPS = 25, 1000


def _denorm(x: np.ndarray) -> np.ndarray:
    return (np.asarray(x, dtype=np.float32) * (HI - LO) + LO).astype(np.float32)


def load_tops_windows():
    import pandas as pd
    cell = pd.read_parquet(EOL_DIR / "Data" / "cell0.parquet")
    cols = [c for c in cell.columns if c not in ["SOH", "charge_policy", "QC", "QD"]]
    raw = cell[cols].to_numpy()
    soh = cell["SOH"].to_numpy()
    n = len(raw)
    t = np.zeros((n, 3, STEPS), dtype=np.float32)        # raw zeros padding, as in training
    for j in range(n):
        for k in range(3):
            v = np.asarray(raw[j][k], dtype=np.float32).ravel()
            m = min(STEPS, len(v))
            t[j, k, :m] = v[:m]
    for k in range(3):                                   # normalise AFTER padding (normalization2)
        t[:, k, :] = (t[:, k, :] - LO[k]) / (HI[k] - LO[k])
    xs, ys = [], []
    s, e = 0, N_CYC
    while e < n:                                         # split_sequence2: non-overlapping 25-cycle windows
        if len(soh[e:]) >= 10:
            xs.append(t[s:e])                            # (25, 3, 1000)
            ys.append(float(len(soh[e:])))               # true remaining cycles in the file
        s += N_CYC
        e += N_CYC
    xs = np.stack(xs)                                    # (W, 25, 3, 1000)
    x_series = xs.transpose(0, 1, 3, 2).reshape(len(xs), N_CYC * STEPS, 3)
    return x_series.astype(np.float32), np.asarray(ys, dtype=np.float32), cols


class TopsRUL:
    """(N, 25000, 3) normalised raw signals -> (N, 1) predicted remaining cycles."""

    def __init__(self, transformer_idx: int = 1):
        self.encoder = soh_loader.load_eol_encoder()
        self.transformer = soh_loader.load_eol_transformer(transformer_idx)

    def trajectory(self, x):
        x = np.asarray(x, dtype=np.float32)
        if x.ndim == 2:
            x = x[None]
        cyc = x.reshape(len(x), N_CYC, STEPS, 3).transpose(0, 1, 3, 2)   # (N, 25, 3, 1000)
        emb = np.asarray(self.encoder.predict(cyc, verbose=0)).reshape(len(x), N_CYC, 64)
        return np.asarray(self.transformer(emb.astype(np.float32)))       # (N, 2000)

    def __call__(self, x):
        try:
            import tensorflow as tf
            if isinstance(x, (tf.Tensor, tf.Variable)):
                return tf.constant(self(x.numpy()))
        except ImportError:
            pass
        traj = self.trajectory(x)
        rul = [float(len(_remove_padding(traj[i], 0.001))) for i in range(len(traj))]
        return np.asarray(rul, dtype=np.float32).reshape(-1, 1)


def install(transformer_idx: int = 1):
    """Swap the SOH loaders so make_soh_adapter builds the TOPS-SoH use case."""
    x, y, _ = load_tops_windows()
    # TOPS-SoH forecasts from EARLY life: on cell0 the first 6 windows (cycles
    # 0-150) give 558-776 predicted vs 515-640 true remaining cycles; later
    # windows are out of its regime (e.g. 1314 vs 390). Restrict to them.
    x, y = x[:6], y[:6]
    model = TopsRUL(transformer_idx)

    def _data(config, cell_paths=None, **_):
        return {"x_test": x, "y_test": y.reshape(-1, 1), "denorm_fn": _denorm,
                "config": config, "feature_names": np.array(soh_loader.FEATURE_NAMES)}

    def _model(arch="tops", config="25_25"):
        return model, None

    soh_loader.load_fixed_window_data = _data
    soh_loader.load_fixed_window_model = _model
    return x, y, model


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--total-cf-values", default="1,5,10,20,30")
    args = ap.parse_args()

    x, y, model = install()
    if args.smoke:
        t0 = time.perf_counter()
        pred = model(x).ravel()
        dt = (time.perf_counter() - t0) / len(x)
        phys = _denorm(x[0])
        print("windows", x.shape, f"{dt*1000:.0f} ms/window")
        print("pred RUL", np.round(pred).astype(int).tolist())
        print("true RUL", y.astype(int).tolist())
        print("phys ranges I/V/T", phys.min(0).round(2).tolist(), phys.max(0).round(2).tolist())
        return

    from benchmarks.methods import METHODS
    from benchmarks.plot_results import plot_all
    from benchmarks.run_sweep import run_sweep_for_use_case
    out_dir = ROOT / "benchmarks" / "results" / "battery_soh_tops" / "mit_cell0"
    t0 = time.perf_counter()
    csv_path = run_sweep_for_use_case(
        use_case="battery_soh", methods=METHODS,
        total_cf_values=[int(v) for v in args.total_cf_values.split(",")],
        ontology_modes=[False, True], seed=42, out_dir=out_dir,
        overwrite=True, verbose=True,
        adapter_kwargs={
            "arch": "tops", "config": "25_25", "cell_paths": None,
            # Same safeguard as the E-LSTM sweep (run_soh_cells._common_voltage_clamp):
            # keep the voltage channel at or below the 3.6 V cutoff, here in the MIT
            # min_max normalisation (3.6 V -> 0.964).
            "feature_bounds_override": {1: (0.0, float((3.6 - MINMAX[2]) / (MINMAX[3] - MINMAX[2])))},
        },
    )
    plot_all(csv_path, out_dir / "plots")
    print(f"[done] tops in {(time.perf_counter() - t0) / 60:.1f} min -> {csv_path}")


if __name__ == "__main__":
    main()
