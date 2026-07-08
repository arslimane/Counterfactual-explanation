"""
Dataset-specific loaders for datasets that cannot be handled by the generic
``DataProcessor`` (CSV/JSON) interface.

Loaders
-------
``load_battery_soc``       — Battery State-of-Charge from .npy files
``load_power_consumption`` — Electrical power consumption from CSV with
                             daily aggregation and sliding-window creation
``load_adult``             — Adult income classification from the census
                             .data file (space-after-comma format)
``load_drilling``          — XAI drilling dataset with label encoding
                             and multi-label target handling
"""

from __future__ import annotations

from pathlib import Path
from typing import Optional, Tuple

import numpy as np
import pandas as pd

from .time_utils import repair_time_array


# ---------------------------------------------------------------------------
# Battery State-of-Charge
# ---------------------------------------------------------------------------

def load_battery_soc(
    battery_dir: str | Path,
    n_steps_in: int = 100,
    n_steps_out: int = 25,
    test_fraction: float = 0.2,
    stride: int = 1,
) -> dict:
    """
    Load and prepare the battery SOC dataset from .npy files.

    The raw data contains 144 experiments, each of variable length.  They
    are concatenated into a single time-series then sliced into overlapping
    windows.

    Parameters
    ----------
    battery_dir : path
        Directory containing ``Im.npy``, ``Vm.npy``, ``Tm.npy``,
        ``SOCm.npy``, and ``min_max_soc.npy``.
    n_steps_in : int
        Input window length (default 100 — matches original notebook).
    n_steps_out : int
        Prediction horizon (default 25).
    test_fraction : float
        Fraction of windows held out for testing.
    stride : int
        Sliding window stride (1 = maximum overlap).

    Returns
    -------
    dict with keys:
        ``x_train``, ``x_test`` : shape ``(N, n_steps_in, 3)`` — normalised [I,V,T]
        ``y_train``, ``y_test`` : shape ``(N, n_steps_out)`` — normalised SOC
        ``time_train``, ``time_test`` : shape ``(N, n_steps_in)`` — input-window
            time stamps in fractional hours, when ``timem.npy`` is available;
            otherwise omitted.
        ``min_max``             : array of 6 floats [mini,minv,mint,maxi,maxv,maxt]
        ``feature_names``       : ``["Current", "Voltage", "Temperature"]``
        ``denorm_fn``           : callable (norm_array → original scale, inputs only)
    """
    battery_dir = Path(battery_dir)

    # Load raw arrays (object arrays of variable-length experiments)
    Im = np.load(battery_dir / "Im.npy", allow_pickle=True)
    Vm = np.load(battery_dir / "Vm.npy", allow_pickle=True)
    Tm = np.load(battery_dir / "Tm.npy", allow_pickle=True)
    SOCm = np.load(battery_dir / "SOCm.npy", allow_pickle=True)
    min_max = np.load(battery_dir / "min_max_soc.npy")
    # min_max = [mini, minv, mint, maxi, maxv, maxt]
    mini, minv, mint, maxi, maxv, maxt = min_max

    # Optional: per-timestep time stamps (fractional hours) per experiment
    time_path = battery_dir / "timem.npy"
    if time_path.exists():
        Time_m = np.load(time_path, allow_pickle=True)
        time_sanitized = [repair_time_array(exp) for exp in Time_m]
        time_all = np.concatenate(time_sanitized).astype(np.float32)
        # Guard against cross-experiment boundaries that can re-introduce resets.
        time_all = repair_time_array(time_all)
    else:
        time_all = None

    # Concatenate all experiments into one long series
    I_all = np.concatenate([exp for exp in Im]).astype(np.float32)
    V_all = np.concatenate([exp for exp in Vm]).astype(np.float32)
    T_all = np.concatenate([exp for exp in Tm]).astype(np.float32)
    SOC_all = np.concatenate([exp for exp in SOCm]).astype(np.float32)

    # Normalise to [0, 1] using stored min/max
    I_norm = (I_all - mini) / (maxi - mini)
    V_norm = (V_all - minv) / (maxv - minv)
    T_norm = (T_all - mint) / (maxt - mint)
    # SOC is already roughly in [0, 1]; clip for safety
    SOC_norm = np.clip(SOC_all, 0.0, 1.0)

    # Stack features: (N_total, 3)
    X_all = np.stack([I_norm, V_norm, T_norm], axis=1)

    # Build sliding windows
    X_windows, y_windows, t_in_windows, t_out_windows = [], [], [], []
    total = len(X_all)
    for start in range(0, total - n_steps_in - n_steps_out + 1, stride):
        X_windows.append(X_all[start : start + n_steps_in])           # (n_steps_in, 3)
        y_windows.append(SOC_norm[start + n_steps_in : start + n_steps_in + n_steps_out])
        if time_all is not None:
            t_in_windows.append(time_all[start : start + n_steps_in])
            t_out_windows.append(
                time_all[start + n_steps_in : start + n_steps_in + n_steps_out]
            )

    X = np.array(X_windows, dtype=np.float32)   # (N, n_steps_in, 3)
    y = np.array(y_windows, dtype=np.float32)   # (N, n_steps_out)

    if time_all is not None:
        T_in = np.array(t_in_windows, dtype=np.float32)   # (N, n_steps_in)
        T_out = np.array(t_out_windows, dtype=np.float32) # (N, n_steps_out)
    else:
        T_in = T_out = None

    # Train / test split
    split = int(len(X) * (1 - test_fraction))
    x_train, x_test = X[:split], X[split:]
    y_train, y_test = y[:split], y[split:]
    if T_in is not None:
        time_train, time_test = T_in[:split], T_in[split:]
        time_out_train, time_out_test = T_out[:split], T_out[split:]
    else:
        time_train = time_test = time_out_train = time_out_test = None

    def denorm_fn(data_norm: np.ndarray) -> np.ndarray:
        """Denormalise a (T, 3) or (N, T, 3) array back to physical units."""
        out = data_norm.copy().astype(np.float64)
        # Feature order: I, V, T
        mins = np.array([mini, minv, mint])
        maxs = np.array([maxi, maxv, maxt])
        out = out * (maxs - mins) + mins
        return out.astype(np.float32)

    out = {
        "x_train": x_train,
        "x_test": x_test,
        "y_train": y_train,
        "y_test": y_test,
        "min_max": min_max,
        "feature_names": ["Current", "Voltage", "Temperature"],
        "denorm_fn": denorm_fn,
        "n_steps_in": n_steps_in,
        "n_steps_out": n_steps_out,
    }
    if time_train is not None:
        out["time_train"] = time_train
        out["time_test"] = time_test
        out["time_out_train"] = time_out_train
        out["time_out_test"] = time_out_test
    return out


# ---------------------------------------------------------------------------
# Power consumption (daily aggregation + sliding window)
# ---------------------------------------------------------------------------

def load_power_consumption(
    csv_path: str | Path,
    n_steps_in: int = 16,
    n_steps_out: int = 1,
    test_fraction: float = 0.2,
    target_col: str = "PowerConsumption_Zone2",
) -> dict:
    """
    Load, normalise, and window the power consumption dataset.

    The saved model (Models/power_consumption.keras) is a univariate GRU
    trained on daily Zone2 power consumption: input (N, 16, 1) → output (N, 1).

    Parameters
    ----------
    csv_path : path
        Path to ``powerconsumption.csv``.
    n_steps_in : int
        Input window length (default 16 — matches the saved model).
    n_steps_out : int
        Prediction horizon (default 1 — matches the saved model).
    test_fraction : float
    target_col : str
        Power column to use (default ``PowerConsumption_Zone2``).

    Returns
    -------
    dict with keys:
        ``x_train``, ``x_test``, ``y_train``, ``y_test``
            x shape: ``(N, n_steps_in, 1)``
        ``feature_names``
        ``y_min``, ``y_max``
        ``denorm_fn``           — for CF visualisation
    """
    df = pd.read_csv(csv_path)
    df["Datetime"] = pd.to_datetime(df["Datetime"], format="%m/%d/%Y %H:%M")
    df = df.set_index("Datetime")

    # Aggregate to daily sums for the power column
    daily = df[target_col].resample("D").sum().dropna().values.astype(np.float32)

    # Min-max normalise
    y_min = float(daily.min())
    y_max = float(daily.max())
    y_range = y_max - y_min if y_max != y_min else 1.0
    norm = ((daily - y_min) / y_range).astype(np.float32)

    # Build sliding windows: (N, n_steps_in, 1) and (N, n_steps_out)
    X_wins, y_wins = [], []
    N = len(norm)
    for i in range(N - n_steps_in - n_steps_out + 1):
        X_wins.append(norm[i : i + n_steps_in].reshape(-1, 1))
        y_wins.append(norm[i + n_steps_in : i + n_steps_in + n_steps_out])

    X = np.array(X_wins, dtype=np.float32)   # (N, n_steps_in, 1)
    y = np.array(y_wins, dtype=np.float32)   # (N, n_steps_out)

    split = int(len(X) * (1 - test_fraction))
    x_train, x_test = X[:split], X[split:]
    y_train, y_test = y[:split], y[split:]

    def denorm_fn(data_norm: np.ndarray) -> np.ndarray:
        """Scale (T, 1) or (N, T, 1) normalised array back to original scale."""
        return (data_norm * y_range + y_min).astype(np.float32)

    return {
        "x_train": x_train,
        "x_test": x_test,
        "y_train": y_train,
        "y_test": y_test,
        "feature_names": [target_col],
        "y_min": y_min,
        "y_max": y_max,
        "denorm_fn": denorm_fn,
        "n_steps_in": n_steps_in,
        "n_steps_out": n_steps_out,
    }


# ---------------------------------------------------------------------------
# Adult income dataset
# ---------------------------------------------------------------------------

_ADULT_COLUMNS = [
    "age", "workclass", "fnlwgt", "education", "educational-num",
    "marital-status", "occupation", "relationship", "race", "gender",
    "capital-gain", "capital-loss", "hours-per-week", "native-country", "income",
]

_ADULT_CATEGORICAL = [
    "workclass", "education", "marital-status", "occupation",
    "relationship", "race", "gender", "native-country",
]

# Features the domain allows to change (from the original notebook)
ADULT_PERMITTED_FEATURES = [1, 2, 4, 6, 7, 10, 11, 12]

def load_adult(
    data_path: str | Path,
    test_fraction: float = 0.2,
) -> dict:
    """
    Load and preprocess the Adult Income dataset.

    The raw file uses comma-space separation and string categorical values.
    Returns normalised (N, 1, 14) arrays ready for the model.

    Returns
    -------
    dict with keys:
        ``x_train``, ``x_test``, ``y_train``, ``y_test``
        ``feature_names``
        ``encoders``         — {column: LabelEncoder} for categorical features
        ``x_min``, ``x_max`` — for denormalisation
        ``denorm_fn``
        ``permitted_features`` — [1,2,4,6,7,10,11,12]
    """
    from sklearn.preprocessing import LabelEncoder, MinMaxScaler  # type: ignore

    df = pd.read_csv(
        data_path,
        names=_ADULT_COLUMNS,
        sep=",",
        skipinitialspace=True,
        na_values="?",
    ).dropna().reset_index(drop=True)

    # Encode target
    df["income"] = (df["income"].str.strip().str.replace(".", "", regex=False) == ">50K").astype(int)

    # Encode categoricals
    encoders = {}
    for col in _ADULT_CATEGORICAL:
        enc = LabelEncoder()
        df[col] = enc.fit_transform(df[col].astype(str))
        encoders[col] = enc

    feature_cols = _ADULT_COLUMNS[:-1]  # all except income
    X_raw = df[feature_cols].values.astype(np.float32)
    y_raw = df["income"].values.astype(np.float32)

    scaler = MinMaxScaler()
    X_norm = scaler.fit_transform(X_raw).astype(np.float32)

    # Reshape to (N, 1, 14) — tabular treated as 1-step time series
    X_3d = X_norm.reshape(len(X_norm), 1, X_norm.shape[1])

    split = int(len(X_3d) * (1 - test_fraction))
    x_train, x_test = X_3d[:split], X_3d[split:]
    y_train, y_test = y_raw[:split], y_raw[split:]

    x_min = scaler.data_min_
    x_max = scaler.data_max_

    def denorm_fn(data_norm: np.ndarray) -> np.ndarray:
        flat = data_norm.reshape(-1, len(feature_cols))
        return scaler.inverse_transform(flat).reshape(data_norm.shape).astype(np.float32)

    return {
        "x_train": x_train,
        "x_test": x_test,
        "y_train": y_train,
        "y_test": y_test,
        "feature_names": feature_cols,
        "encoders": encoders,
        "x_min": x_min,
        "x_max": x_max,
        "denorm_fn": denorm_fn,
        "permitted_features": ADULT_PERMITTED_FEATURES,
        "scaler": scaler,
    }


# ---------------------------------------------------------------------------
# Drilling dataset
# ---------------------------------------------------------------------------

_DRILLING_INPUT_COLS = [
    "Cutting speed vc [m/min]", "Spindle speed n [1/min]", "Feed f [mm/rev]",
    "Feed rate vf [mm/min]", "Power Pc [kW]", "Cooling [%]",
    "Material", "Drill Bit Type", "Process Time [sec]",
]

_DRILLING_MATERIAL_MAP = {"N": 0, "P": 1, "K": 2}
_DRILLING_BIT_MAP = {"N": 0, "W": 1, "H": 2}

# Domain allows all input features to change (no fixed-feature constraint)
DRILLING_PERMITTED_FEATURES = list(range(9))

def load_drilling(
    csv_path: str | Path,
    test_fraction: float = 0.2,
    target: str = "Main Failure",
) -> dict:
    """
    Load and preprocess the XAI Drilling dataset.

    The dataset has 4 binary output columns (BEF, CCF, FWF, WDF) and one
    summarising column ``Main Failure``.  By default we use ``Main Failure``
    as the binary classification target (failure vs. no-failure).

    Returns
    -------
    dict with keys:
        ``x_train``, ``x_test``, ``y_train``, ``y_test``
        ``feature_names``
        ``x_min``, ``x_max``, ``denorm_fn``
        ``permitted_features``
    """
    from sklearn.preprocessing import MinMaxScaler  # type: ignore

    df = pd.read_csv(csv_path)

    # Encode categoricals
    df["Material"] = df["Material"].map(_DRILLING_MATERIAL_MAP)
    df["Drill Bit Type"] = df["Drill Bit Type"].map(_DRILLING_BIT_MAP)

    X_raw = df[_DRILLING_INPUT_COLS].values.astype(np.float32)
    y_raw = df[target].values.astype(np.float32)

    scaler = MinMaxScaler()
    X_norm = scaler.fit_transform(X_raw).astype(np.float32)

    # Reshape to (N, 1, 9)
    X_3d = X_norm.reshape(len(X_norm), 1, X_norm.shape[1])

    split = int(len(X_3d) * (1 - test_fraction))
    x_train, x_test = X_3d[:split], X_3d[split:]
    y_train, y_test = y_raw[:split], y_raw[split:]

    def denorm_fn(data_norm: np.ndarray) -> np.ndarray:
        flat = data_norm.reshape(-1, len(_DRILLING_INPUT_COLS))
        return scaler.inverse_transform(flat).reshape(data_norm.shape).astype(np.float32)

    return {
        "x_train": x_train,
        "x_test": x_test,
        "y_train": y_train,
        "y_test": y_test,
        "feature_names": _DRILLING_INPUT_COLS,
        "x_min": scaler.data_min_,
        "x_max": scaler.data_max_,
        "denorm_fn": denorm_fn,
        "permitted_features": DRILLING_PERMITTED_FEATURES,
        "scaler": scaler,
    }
