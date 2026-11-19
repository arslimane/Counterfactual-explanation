"""
LG 18650HG2 (NMC) state-of-charge use case: data preparation and training.

Data: Kollmeyer, Vidal, Naguib, Skells (2020), "LG 18650HG2 Li-ion Battery
Data and Example Deep Neural Network xEV SOC Estimator Script", Mendeley
Data, doi:10.17632/cp3473x7xv.3 (CC BY 4.0). We use the authors' prepared
1 Hz, min-max normalised set (train: -10, 0, 10, 25 degC drive cycles; one
test file per temperature).

Prepared rows: [V, I, T, V_avg500, I_avg500] normalised, Y = SOC.
The 500-sample trailing moving average was recovered from the data (mean
absolute reconstruction error 6e-5 on the 25 degC test file).

Two estimators are trained:
  * cnn : the same 1-D CNN architecture as the A123 LFP SOC model
          (Conv1D 16x3 -> MaxPool 2 -> Dense 512/128/64 -> Dense 25 sigmoid),
          input 100 x [I, V, T], output the next 25 SOC values.
  * fnn : the McMaster FNN architecture (5 -> 55 tanh -> 55 LeakyReLU(0.3)
          -> 1 clipped ReLU), trained per time step on the five prepared
          inputs. For counterfactual generation it is wrapped so it reads a
          600 x [I, V, T] window, recomputes the 500-step averages inside the
          graph, and returns the SOC over the last 100 steps.

Outputs (in use_cases/battery_soc_lghg2):
  data/lghg2_series.npz   per-temperature normalised [I, V, T] series + SOC
  data/min_max_soc.npy    [mini, minv, mint, maxi, maxv, maxt]
  models/cnn_soc.keras, models/fnn_soc.keras
  models/metrics.json     test RMSE / MAE per temperature
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

import numpy as np
import scipy.io as sio

ROOT = Path(__file__).resolve().parents[1]
RAW = Path(os.environ.get(
    "LGHG2_PREPARED",
    "D:/SOCEG_revision/data/raw/lg_hg2/cp3/LG 18650HG2 Li-ion Battery Data and "
    "Example Deep Neural Network xEV SOC Estimator Script/"
    "LG_HG2_Prepared_Dataset_McMasterUniversity_Jan_2020/prepared",
))
SEED = int(os.environ.get("SEED", "42"))
N_IN, N_OUT = 100, 25
AVG_W = 500
FNN_WIN, FNN_OUT = 600, 100

TEST_FILES = {
    -10: "Test/01_TEST_LGHG2@n10degC_Norm_(05_Inputs).mat",
    0: "Test/02_TEST_LGHG2@0degC_Norm_(05_Inputs).mat",
    10: "Test/03_TEST_LGHG2@10degC_Norm_(05_Inputs).mat",
    25: "Test/04_TEST_LGHG2@25degC_Norm_(05_Inputs).mat",
}
TRAIN_FILE = "Train/TRAIN_LGHG2@n10degC_to_25degC_Norm_5Inputs.mat"
MINMAX_FILE = "Other_Files/LGHG2_Min_Max_25degC_to_n10degC.mat"


def _load(rel):
    d = sio.loadmat(RAW / rel)
    return d["X"].astype(np.float32), d["Y"].ravel().astype(np.float32)


def _ivt(X):
    """Prepared rows are [V, I, T, ...]; the framework expects [I, V, T]."""
    return np.stack([X[1], X[0], X[2]], axis=1)


def windows(series, soc, stride):
    idx = np.arange(0, len(series) - N_IN - N_OUT + 1, stride)
    Xw = np.stack([series[i:i + N_IN] for i in idx]).astype(np.float32)
    Yw = np.stack([soc[i + N_IN:i + N_IN + N_OUT] for i in idx]).astype(np.float32)
    return Xw, Yw


def build_cnn():
    import tensorflow as tf
    m = tf.keras.Sequential([
        tf.keras.Input((N_IN, 3)),
        tf.keras.layers.Conv1D(16, 3, activation="relu"),
        tf.keras.layers.MaxPooling1D(2),
        tf.keras.layers.Flatten(),
        tf.keras.layers.Dense(512, activation="relu"),
        tf.keras.layers.Dense(128, activation="relu"),
        tf.keras.layers.Dense(64, activation="relu"),
        tf.keras.layers.Dense(N_OUT, activation="sigmoid"),
    ])
    m.compile(optimizer=tf.keras.optimizers.Adam(1e-3), loss="mse", metrics=["mae"])
    return m


def build_fnn():
    import tensorflow as tf
    reg = tf.keras.regularizers.l2(1e-5)
    m = tf.keras.Sequential([
        tf.keras.Input((5,)),
        tf.keras.layers.Dense(55, activation="tanh", kernel_regularizer=reg),
        tf.keras.layers.Dense(55, kernel_regularizer=reg),
        tf.keras.layers.LeakyReLU(negative_slope=0.3),
        tf.keras.layers.Dense(1),
        tf.keras.layers.ReLU(max_value=1.0),
    ])
    m.compile(optimizer=tf.keras.optimizers.Adam(1e-2, clipnorm=1.0), loss="mse",
              metrics=["mae"])
    return m


def main():
    import tensorflow as tf
    tf.keras.utils.set_random_seed(SEED)
    (ROOT / "data").mkdir(exist_ok=True)
    (ROOT / "models").mkdir(exist_ok=True)

    mm = sio.loadmat(RAW / MINMAX_FILE)
    vmin, imin, tmin = mm["Min"].ravel()
    vmax, imax, tmax = mm["Max"].ravel()
    np.save(ROOT / "data" / "min_max_soc.npy",
            np.array([imin, vmin, tmin, imax, vmax, tmax], dtype=np.float64))

    Xtr5, Ytr = _load(TRAIN_FILE)
    tests = {t: _load(f) for t, f in TEST_FILES.items()}

    save = {"train_ivt": _ivt(Xtr5), "train_soc": Ytr}
    for t, (X5, Y) in tests.items():
        save[f"test_{t}_ivt"] = _ivt(X5)
        save[f"test_{t}_soc"] = Y
    np.savez_compressed(ROOT / "data" / "lghg2_series.npz", **save)

    metrics = {"seed": SEED}

    # ---- CNN -------------------------------------------------------------
    Xw, Yw = windows(save["train_ivt"], Ytr, stride=3)
    n_val = int(0.1 * len(Xw))
    cnn = build_cnn()
    cnn.fit(Xw[:-n_val], Yw[:-n_val], validation_data=(Xw[-n_val:], Yw[-n_val:]),
            epochs=int(os.environ.get("CNN_EPOCHS", "30")), batch_size=256, verbose=2,
            callbacks=[tf.keras.callbacks.EarlyStopping(patience=5,
                                                        restore_best_weights=True)])
    cnn.save(ROOT / "models" / "cnn_soc.keras")
    metrics["cnn"] = {}
    for t in TEST_FILES:
        Xt, Yt = windows(save[f"test_{t}_ivt"], save[f"test_{t}_soc"], stride=5)
        p = cnn.predict(Xt, batch_size=1024, verbose=0)
        metrics["cnn"][str(t)] = {
            "rmse": float(np.sqrt(np.mean((p - Yt) ** 2))),
            "mae": float(np.mean(np.abs(p - Yt))),
        }

    # ---- FNN (McMaster architecture) --------------------------------------
    fnn = build_fnn()
    sched = tf.keras.callbacks.LearningRateScheduler(
        lambda ep, lr: 1e-2 if ep < 40 else (1e-3 if ep < 70 else 1e-4))
    Xv5, Yv = tests[-10]
    fnn.fit(Xtr5.T, Ytr, validation_data=(Xv5.T, Yv),
            epochs=int(os.environ.get("FNN_EPOCHS", "90")), batch_size=4096,
            verbose=2, shuffle=True, callbacks=[sched])
    fnn.save(ROOT / "models" / "fnn_soc.keras")
    metrics["fnn"] = {}
    for t, (X5, Y) in tests.items():
        p = fnn.predict(X5.T, batch_size=8192, verbose=0).ravel()
        s = slice(50, len(Y) - 50)  # same edge trim as the McMaster script
        metrics["fnn"][str(t)] = {
            "rmse": float(np.sqrt(np.mean((p[s] - Y[s]) ** 2))),
            "mae": float(np.mean(np.abs(p[s] - Y[s]))),
        }

    (ROOT / "models" / "metrics.json").write_text(json.dumps(metrics, indent=2))
    print(json.dumps(metrics, indent=2))


if __name__ == "__main__":
    sys.exit(main())
