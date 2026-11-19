"""
Sandia LG 18650HG2 (NMC) state-of-health use case: windows and training.

Data: Preger et al., "Degradation of Commercial Lithium-Ion Cells as a
Function of Chemistry and Cycling Conditions", J. Electrochem. Soc. 167
(2020) 120532, in the BatteryLife processed release (Tan et al., 2025,
Zenodo 10.5281/zenodo.18646655, CC BY 4.0). 21 NMC cells, ambient 15/25/35
degC, 0-100 % DOD, 0.5C charge, 0.5C-3C discharge, 120 s sampling.

Per cycle we keep the full charge+discharge profile [I, V, T], truncated or
padded with physical zeros to L=100 samples (the validator's active-step
mask V>0.5 V ignores the padding). SOH is the
cycle discharge capacity over the 3.0 Ah nominal, after a 5-cycle rolling
median (the processed release repeats capacity values between updates).
Duplicated cycles (byte-identical gap fills) are dropped.

Split by cell: the cells listed in TEST_CELLS are never seen in training.

Model: the same encoder-LSTM architecture as the MIT SOH estimator
(Flatten -> Dense 256/128/100 relu -> Dense 64*k_in sigmoid -> Reshape
(k_in, 64) -> LSTM 64 -> LSTM 32 -> Dense k_out sigmoid, MAE loss, Adam).
Built in Keras so the gradient engine gets analytic gradients.
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
SRC = Path(os.environ.get("SNL_NPZ", "D:/SOCEG_revision/data/snl_npz"))
OUT = Path(os.environ.get("SNL_OUT", "D:/SOCEG_revision/data/snl_windows"))
L = 100
NOMINAL_AH = 3.0
SEED = int(os.environ.get("SEED", "42"))
# Normalisation ranges (physical) for [I, V, T]; fixed, not fitted, so the
# datasheet clamp maps to known normalised values.
# Padding is written as physical zeros (0 A, 0 V, 0 degC), which these ranges
# keep inside [0, 1]; V = 0 is then masked out by the validator.
NORM = np.array([[-10.0, 10.0], [0.0, 4.3], [0.0, 50.0]], dtype=np.float64)
TEST_CELLS = [
    "SNL_18650_NMC_15C_0-100_0.5-2C_b",
    "SNL_18650_NMC_25C_0-100_0.5-1C_b",
    "SNL_18650_NMC_25C_0-100_0.5-3C_d",
    "SNL_18650_NMC_35C_0-100_0.5-1C_d",
    "SNL_18650_NMC_35C_0-100_0.5-2C_b",
]


def norm(x):
    lo, hi = NORM[:, 0], NORM[:, 1]
    return ((x - lo) / (hi - lo)).astype(np.float32)


def denorm(x):
    lo, hi = NORM[:, 0], NORM[:, 1]
    return (np.asarray(x, dtype=np.float64) * (hi - lo) + lo).astype(np.float32)


def load_cell(path: Path):
    z = np.load(path)
    n = int(z["n"])
    qd = z["qd"].astype(np.float64)
    seen, cycles, caps = set(), [], []
    for k in range(n):
        a = z[f"c{k}_IVT"].astype(np.float64)
        h = hash(a.tobytes())
        if (h in seen or len(a) < 10 or not np.isfinite(qd[k])
                or not np.isfinite(a).all()):
            continue
        seen.add(h)
        phys = np.zeros((L, 3), dtype=np.float64)
        m = min(L, len(a))
        phys[:m] = a[:m]
        pad = norm(phys)
        cycles.append(pad)
        caps.append(qd[k])
    caps = np.asarray(caps)
    med = np.array([np.median(caps[max(0, i - 2):i + 3]) for i in range(len(caps))])
    soh = np.clip(med / NOMINAL_AH, 0.0, 1.0).astype(np.float32)
    return np.stack(cycles), soh


def windows(cycles, soh, k_in, k_out, stride):
    xs, ys = [], []
    for i in range(0, len(cycles) - k_in - k_out + 1, stride):
        xs.append(cycles[i:i + k_in].reshape(k_in * L, 3))
        ys.append(soh[i + k_in:i + k_in + k_out])
    return np.asarray(xs, np.float32), np.asarray(ys, np.float32)


def build_model(k_in, k_out):
    import tensorflow as tf
    inp = tf.keras.Input((k_in * L, 3))
    h = tf.keras.layers.Flatten()(inp)
    h = tf.keras.layers.Dense(256, activation="relu")(h)
    h = tf.keras.layers.Dense(128, activation="relu")(h)
    h = tf.keras.layers.Dense(100, activation="relu")(h)
    h = tf.keras.layers.Dense(64 * k_in, activation="sigmoid")(h)
    h = tf.keras.layers.Reshape((k_in, 64))(h)
    h = tf.keras.layers.LSTM(64, activation="relu", return_sequences=True)(h)
    h = tf.keras.layers.LSTM(32, activation="relu")(h)
    out = tf.keras.layers.Dense(k_out, activation="sigmoid")(h)
    m = tf.keras.Model(inp, out)
    # clipnorm + lr 3e-4: with lr 1e-3 the ReLU-LSTM died after one epoch and
    # the network returned a constant (caught by the spread check below).
    m.compile(optimizer=tf.keras.optimizers.Adam(3e-4, clipnorm=1.0), loss="mae")
    return m


def main(configs=("1_1", "25_25")):
    import tensorflow as tf
    tf.keras.utils.set_random_seed(SEED)
    OUT.mkdir(parents=True, exist_ok=True)
    (ROOT / "models").mkdir(exist_ok=True)
    cells = {p.stem: load_cell(p) for p in sorted(SRC.glob("SNL_18650_NMC_*.npz"))}
    np.save(OUT / "norm_ranges.npy", NORM)
    metrics = {"seed": SEED, "test_cells": TEST_CELLS,
               "n_cycles": {k: int(len(v[0])) for k, v in cells.items()}}
    for cfg in configs:
        k_in, k_out = (int(x) for x in cfg.split("_"))
        stride = 1 if k_in == 1 else 2
        tr = [windows(*cells[c], k_in, k_out, stride) for c in cells if c not in TEST_CELLS]
        Xtr = np.concatenate([t[0] for t in tr]); Ytr = np.concatenate([t[1] for t in tr])
        model = build_model(k_in, k_out)
        model.fit(Xtr, Ytr, validation_split=0.1, shuffle=True,
                  epochs=int(os.environ.get("EPOCHS", "60")), batch_size=128, verbose=2,
                  callbacks=[tf.keras.callbacks.EarlyStopping(
                      patience=8, restore_best_weights=True)])
        model.save(ROOT / "models" / f"elstm_{cfg}.keras")
        metrics[cfg] = {}
        for c in TEST_CELLS:
            X, Y = windows(*cells[c], k_in, k_out, 1)
            np.savez_compressed(OUT / f"{c}_{cfg}.npz", X=X, Y=Y)
            P = model.predict(X, batch_size=256, verbose=0)
            metrics[cfg][c] = {"rmse": float(np.sqrt(np.mean((P - Y) ** 2))),
                               "mae": float(np.mean(np.abs(P - Y))),
                               "pred_std": float(P.std()),
                               "pearson_r": float(np.corrcoef(P.mean(1), Y.mean(1))[0, 1]),
                               "n_windows": int(len(X))}
            # direct-call check (the gradient engine calls the model eagerly)
            assert np.isfinite(np.asarray(model(X[:8]))).all(), "NaN in eager call"
            assert P.std() > 1e-3, f"collapsed model on {c}"
        print(cfg, json.dumps(metrics[cfg], indent=1))
    (ROOT / "models" / "metrics.json").write_text(json.dumps(metrics, indent=2))


if __name__ == "__main__":
    sys.exit(main(tuple(sys.argv[1:]) or ("1_1", "25_25")))
