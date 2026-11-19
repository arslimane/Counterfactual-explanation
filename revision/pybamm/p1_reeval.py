"""
Realised validity: re-evaluate the estimator on the physically simulated
window [I_cf, V_sim, T_sim] written by p1_resimulate.py (CF current applied to
the query's own initial state). A counterfactual is *realised* when the
estimator's mean SOC still moves by >= 0.10 in the requested direction.

    python revision/pybamm/p1_reeval.py "<glob of CF npz>" out.csv
"""
from __future__ import annotations

import csv
import glob
import os
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))


def _models():
    import tensorflow as tf
    import keras

    @keras.saving.register_keras_serializable(package="keras.metrics")
    def mae(y_true, y_pred):
        return tf.keras.losses.MAE(y_true, y_pred)

    from benchmarks.adapters_revision import build_fnn_window_model
    a123 = tf.keras.models.load_model(ROOT / "use_cases/battery_soc/models/soc_simple_prediction1.h5",
                                      custom_objects={"mae": mae}, compile=False)
    lg_cnn = tf.keras.models.load_model(ROOT / "use_cases/battery_soc_lghg2/models/cnn_soc.keras",
                                        compile=False)
    fnn = tf.keras.models.load_model(ROOT / "use_cases/battery_soc_lghg2/models/fnn_soc.keras",
                                     compile=False)
    lg_fnn = build_fnn_window_model(fnn)
    mean = lambda m, x: np.asarray(m(np.asarray(x, np.float32))).reshape(len(x), -1).mean(1)
    return {"a123": lambda x: mean(a123, x), "lg_cnn": lambda x: mean(lg_cnn, x),
            "lg_fnn": lambda x: mean(lg_fnn, x)}


def _which(name):
    if "soc_a123" in name:
        return "a123"
    if "soc_lg_cnn" in name:
        return "lg_cnn"
    if "soc_lg_fnn" in name:
        return "lg_fnn"
    return None


def main(pattern, out):
    M = _models()
    rows = []
    for f in sorted(glob.glob(pattern)):
        key = _which(os.path.basename(f))
        if key is None:
            continue
        z = np.load(f, allow_pickle=False)
        direction = -1.0 if ("_q477_" in f or "_q690_" in f or "_less_" in f) else 1.0
        for tag in ("q1", "q2"):
            rp = Path(f).with_suffix("").as_posix() + f"_{tag}_realised.npy"
            if not os.path.exists(rp):
                continue
            R = np.load(rp)
            ok = np.isfinite(R).all(axis=(1, 2))
            if not ok.any():
                continue
            pr = M[key](R[ok])
            # baseline: the estimator on the simulated query window (same
            # simulator, same initial state), not on the measured query
            sq = Path(f).with_suffix("").as_posix() + f"_{tag}_simquery.npy"
            if not os.path.exists(sq):
                continue
            orig = float(M[key](np.load(sq))[0])
            cfp = z[f"{tag}_cf_pred"][: len(R)][ok]; meas = float(z[f"{tag}_orig_pred"])
            for p, c in zip(pr, cfp):
                rows.append({"file": os.path.basename(f), "q": tag, "model": key,
                             "orig": orig, "orig_measured": meas, "cf_pred": float(c), "realised_pred": float(p),
                             "realised_change": direction * (float(p) - orig),
                             "requested_change": direction * (float(c) - meas),
                             "realised_valid": bool(direction * (float(p) - orig) >= 0.10)})
    with open(out, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print("written", out, len(rows))


if __name__ == "__main__":
    main(*sys.argv[1:3])
