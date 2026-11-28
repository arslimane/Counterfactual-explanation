"""
Loader for Battery SOH (State-of-Health) estimation models and data.

Two approaches:
  fixed    -- Fixed output window: predict Y future SOH values from X input cycles.
              Data: cell H5 files (Data/cell*_charge.h5) or pre-computed .npz (1_1 only)
              Models: CNN-LSTM / EncoderLSTM (Keras SavedModel) or GRU_CNN / SNN (PyTorch)
  eol      -- Until End-of-Life: predict full SOH degradation curve up to EOL.
              Data: cell0.parquet (requires pyarrow), min_max.npy
              Pipeline: raw cycles -> Encoder -> (N, 25, 64) -> Transformer -> (N, 2000) SOH

Config strings (fixed approach): "1_1", "10_5", "20_10", "25_25", "25_50", "25_100", "25_200"

Normalization constants (from TestModels.ipynb):
  maxI=9.381874, minI=-20.00478
  maxV=3.600254, minV=1.989369
  maxT=57.09709, minT=18.68196
"""

from __future__ import annotations

from pathlib import Path
from typing import Optional, List, Union

import numpy as np

from data.time_utils import repair_time_array


# ---------------------------------------------------------------------------
# External paths
#   - Raw cell H5 data and cell0.parquet stay on D:\ (too large for the repo).
#   - Trained models have been copied into the repo so the use case is portable.
# ---------------------------------------------------------------------------

SOH_BASE   = Path("D:/Models/AI Models/Models/SOH estimation")   # data only
FIXED_BASE = SOH_BASE / "SOH estimation for fixed output window"
EOL_BASE   = SOH_BASE / "SOH estimation untill EOL"

# In-repo models: use_cases/battery_soh/models/{fixed_window,eol}/
_USE_CASE_DIR     = Path(__file__).resolve().parent.parent
REPO_MODELS_BASE  = _USE_CASE_DIR / "models"
FIXED_MODELS_BASE = REPO_MODELS_BASE / "fixed_window"
EOL_MODELS_BASE   = REPO_MODELS_BASE / "eol"

FEATURE_NAMES = ["Current", "Voltage", "Temperature"]

# Normalization constants from TestModels.ipynb
# Each signal normalized as: x_norm = (x - x_min) / (x_max - x_min)
_NORM_RANGES = [
    (-20.00478, 9.381874),   # Current [A]:      min, max
    (1.989369,  3.600254),   # Voltage [V]:      min, max
    (18.68196,  57.09709),   # Temperature [°C]: min, max
]

# Timesteps per cycle after resampling (model input resolution)
_TIMESTEPS_PER_CYCLE = 1500


def _make_denorm_fn():
    """Return a denormalizer for (…, 3) arrays using the notebook constants."""
    ranges = _NORM_RANGES

    def denorm_fn(x_norm: np.ndarray) -> np.ndarray:
        out = x_norm.copy().astype(np.float64)
        for f_idx, (lo, hi) in enumerate(ranges):
            out[..., f_idx] = out[..., f_idx] * (hi - lo) + lo
        return out.astype(np.float32)

    return denorm_fn


# ---------------------------------------------------------------------------
# Cell H5 reader (raw cycle signals)
# ---------------------------------------------------------------------------

def _read_cell_h5(h5_path: Path) -> dict:
    """
    Read one cell H5 file (pandas HDF5 format written by the original notebook).

    Returns
    -------
    dict with:
        cycles_IVT  : list of (T_i, 3) float32 arrays — one per charge cycle
                      columns order: [Ic, Vc, Tc] (the charge-phase channels)
        cycles_time : list of (T_i,) float32 arrays — Time[h] (fractional hours)
                      for each cycle, parallel to ``cycles_IVT``
        soh         : (n_cycles,) float32 — SOH value per cycle

    IMPORTANT: the models were trained on the charge-phase channels Ic/Vc/Tc,
    NOT the raw I[A]/U[V]/T1[°C] columns — the latter are explicitly dropped in
    the training pipeline (Sequence_Split_SOH in E:\\SNN\\Jobs\\Compare_Models_tf.py).
    Feeding I[A]/U[V]/T1 instead makes the model emit a near-constant prediction.
    """
    import pickle
    import h5py

    with h5py.File(h5_path, "r") as f:
        # block0: (n_cycles, 3) — QC, Qd, SOH
        b0_items = [c.decode() for c in f["df/block0_items"][()]]
        b0_vals  = f["df/block0_values"][()]
        soh_idx  = b0_items.index("SOH")
        soh      = b0_vals[:, soh_idx].astype(np.float32)

        # block2: (1,) object dtype → pickle(protocol 5) → (n_cycles, 8) object
        # columns: Time[h], I[A], U[V], T1[°C], SOC, Ic, Vc, Tc
        raw_bytes = bytes(f["df/block2_values"][()][0].tobytes())
        b2_arr   = pickle.loads(raw_bytes)          # (n_cycles, 8) object
        b2_items = [c.decode() for c in f["df/block2_items"][()]]

    time_col = b2_items.index("Time[h]") if "Time[h]" in b2_items else 0
    # Charge-phase channels — these are what the models were trained on.
    i_col = b2_items.index("Ic")
    u_col = b2_items.index("Vc")
    t_col = b2_items.index("Tc")

    n_cycles = b2_arr.shape[0]
    cycles_IVT: list = []
    cycles_time: list = []
    for r in range(n_cycles):
        I = np.asarray(b2_arr[r, i_col], dtype=np.float32)
        V = np.asarray(b2_arr[r, u_col], dtype=np.float32)
        T = np.asarray(b2_arr[r, t_col], dtype=np.float32)
        Th = np.asarray(b2_arr[r, time_col], dtype=np.float32)
        cycles_IVT.append(np.stack([I, V, T], axis=-1))  # (t_i, 3)
        cycles_time.append(Th)                            # (t_i,)

    return {"cycles_IVT": cycles_IVT, "cycles_time": cycles_time, "soh": soh}


def _resample_cycle(cycle: np.ndarray, n_out: int = _TIMESTEPS_PER_CYCLE) -> np.ndarray:
    """
    Resample a (T_i, 3) cycle array to exactly (n_out, 3) using linear interpolation.
    """
    T = len(cycle)
    if T == n_out:
        return cycle.astype(np.float32)
    t_in  = np.linspace(0.0, 1.0, T)
    t_out = np.linspace(0.0, 1.0, n_out)
    result = np.empty((n_out, cycle.shape[1]), dtype=np.float32)
    for f in range(cycle.shape[1]):
        result[:, f] = np.interp(t_out, t_in, cycle[:, f].astype(np.float64))
    return result


def _build_windows_from_cycles(
    cycles_IVT: list,
    soh: np.ndarray,
    in_steps: int,
    out_steps: int,
    stride: int = 1,
    cycles_time: Optional[list] = None,
) -> tuple:
    """
    Normalise cycles, resample to _TIMESTEPS_PER_CYCLE, build sliding windows.

    Returns
    -------
    x_windows : (N, in_steps * _TIMESTEPS_PER_CYCLE, 3) float32
    y_windows : (N, out_steps) float32 — SOH targets for the following out_steps cycles
    t_windows : (N, in_steps * _TIMESTEPS_PER_CYCLE) float32 or None
                Per-step time stamps in fractional hours (when ``cycles_time``
                is provided), aligned with ``x_windows`` along the time axis.
    """
    n_cycles = len(cycles_IVT)
    n_steps  = _TIMESTEPS_PER_CYCLE

    # Normalise then truncate/zero-pad every cycle to exactly n_steps samples.
    # This mirrors the training pipeline (NormalizationGPU2 in
    # E:\\SNN\\Jobs\\Compare_Models_tf.py): normalize the raw charge signal, then
    # keep the FIRST n_steps samples (zero-padding cycles shorter than n_steps).
    # NO interpolation/resampling and NO clipping — both silently corrupted the
    # model input and collapsed predictions to a near-constant value.
    norm_cycles = []
    time_cycles: list = []
    for idx, c in enumerate(cycles_IVT):
        padded = np.zeros((n_steps, c.shape[1]), dtype=np.float32)
        n = min(n_steps, len(c))
        for f_idx, (lo, hi) in enumerate(_NORM_RANGES):
            padded[:n, f_idx] = (c[:n, f_idx].astype(np.float64) - lo) / (hi - lo)
        norm_cycles.append(padded)

        if cycles_time is not None:
            th = repair_time_array(cycles_time[idx])
            t_pad = np.zeros(n_steps, dtype=np.float32)
            m = min(n_steps, len(th))
            t_pad[:m] = th[:m].astype(np.float32)
            time_cycles.append(t_pad)

    x_wins, y_wins, t_wins = [], [], []
    i = 0
    while i + in_steps + out_steps <= n_cycles:
        win_x = np.concatenate(norm_cycles[i : i + in_steps], axis=0)   # (in*1500, 3)
        win_y = soh[i + in_steps : i + in_steps + out_steps]             # (out_steps,)
        x_wins.append(win_x)
        y_wins.append(win_y)
        if cycles_time is not None:
            t_concat = np.concatenate(time_cycles[i : i + in_steps], axis=0)
            # Concatenating per-cycle time vectors can re-introduce resets;
            # repair each full window axis used by the visualizer.
            t_wins.append(repair_time_array(t_concat))
        i += stride

    if not x_wins:
        raise ValueError(
            f"Not enough cycles ({n_cycles}) to build windows "
            f"(need at least {in_steps + out_steps})."
        )

    t_arr = np.array(t_wins, dtype=np.float32) if t_wins else None
    return (
        np.array(x_wins, dtype=np.float32),
        np.array(y_wins, dtype=np.float32),
        t_arr,
    )


# ---------------------------------------------------------------------------
# Fixed-window data loader (public API)
# ---------------------------------------------------------------------------

def load_fixed_window_data(
    config: str = "1_1",
    cell_paths: Optional[Union[str, Path, List[Union[str, Path]]]] = None,
    stride: int = 1,
) -> dict:
    """
    Load fixed-window SOH data for *config*.

    Priority:
    1. If *cell_paths* is given: build windows on-the-fly from those H5 files.
    2. If the pre-computed .npz exists (only "1_1" as shipped): load it directly.
    3. Otherwise: scan ``FIXED_BASE/Data/`` for cell*.h5 files and build windows.

    Parameters
    ----------
    config : str
        Input_Output config, e.g. "1_1", "10_5", "25_50".
    cell_paths : str | Path | list, optional
        One or more paths to cell H5 files.  If None, auto-discovered.
    stride : int
        Window stride (default 1 = fully overlapping).

    Returns
    -------
    dict with keys:
        x_test        : (N, n_in*1500, 3) float32 — normalised windows
        y_test        : (N, n_out) float32 — SOH targets
        feature_names : ["Current", "Voltage", "Temperature"]
        denorm_fn     : callable (x_norm → physical-units float32)
        config        : config string
        cell_files    : list of Path objects used
    """
    in_steps, out_steps = (int(x) for x in config.split("_"))
    data_dir = FIXED_BASE / "Data"

    # ── Option 1: explicit cell_paths ────────────────────────────────────────
    if cell_paths is not None:
        if isinstance(cell_paths, (str, Path)):
            cell_paths = [cell_paths]
        paths = [Path(p) for p in cell_paths]
        return _load_from_cells(paths, in_steps, out_steps, stride, config)

    # ── Option 2: pre-computed npz (only 1_1 shipped) ────────────────────────
    x_path = data_dir / f"Xtest_normalized_{config}.npz"
    y_path = data_dir / f"Ytest_{config}.npz"
    if x_path.exists() and y_path.exists():
        x_test = np.load(x_path)["Data"].astype(np.float32)
        y_test = np.load(y_path)["y"].astype(np.float32)
        return {
            "x_test":       x_test,
            "y_test":       y_test,
            "feature_names": FEATURE_NAMES,
            "denorm_fn":    _make_denorm_fn(),
            "config":       config,
            "cell_files":   [],
        }

    # ── Option 3: auto-discover cell H5 files ────────────────────────────────
    h5_files = sorted(data_dir.glob("cell*_charge.h5"))
    if not h5_files:
        raise FileNotFoundError(
            f"No pre-computed data and no cell H5 files found in {data_dir}.\n"
            f"Pass cell_paths= explicitly or place cell*_charge.h5 files in {data_dir}."
        )
    return _load_from_cells(h5_files, in_steps, out_steps, stride, config)


def _load_from_cells(
    paths: List[Path],
    in_steps: int,
    out_steps: int,
    stride: int,
    config: str,
) -> dict:
    """Build windows from a list of cell H5 files and return the data dict."""
    all_x, all_y, all_t = [], [], []
    used = []
    for p in paths:
        p = Path(p)
        if not p.exists():
            print(f"  [WARNING] Cell file not found, skipping: {p}")
            continue
        print(f"  Reading {p.name} ...", flush=True)
        cell = _read_cell_h5(p)
        x_win, y_win, t_win = _build_windows_from_cycles(
            cell["cycles_IVT"], cell["soh"],
            in_steps, out_steps, stride,
            cycles_time=cell.get("cycles_time"),
        )
        all_x.append(x_win)
        all_y.append(y_win)
        if t_win is not None:
            all_t.append(t_win)
        used.append(p)
        print(f"    -> {len(x_win)} windows", flush=True)

    if not all_x:
        raise ValueError("No valid windows could be built from any cell file.")

    x_test = np.concatenate(all_x, axis=0)
    y_test = np.concatenate(all_y, axis=0)

    out: dict = {
        "x_test":        x_test,
        "y_test":        y_test,
        "feature_names": FEATURE_NAMES,
        "denorm_fn":     _make_denorm_fn(),
        "config":        config,
        "cell_files":    used,
    }
    if all_t and len(all_t) == len(all_x):
        out["time_test"] = np.concatenate(all_t, axis=0)
    return out


# ---------------------------------------------------------------------------
# Fixed-window model loader
# ---------------------------------------------------------------------------

def load_fixed_window_model(arch: str = "cnnlstm", config: str = "1_1"):
    """
    Load a fixed-window SOH prediction model.

    Parameters
    ----------
    arch : str
        Architecture: "cnnlstm" | "encoderlstm" | "gru" | "snn"
    config : str
        Input_Output config: "1_1" | "10_5" | "20_10" | "25_25" | ...

    Returns
    -------
    tuple (raw_model, output_key) where:
        raw_model  : Keras Model or PyTorch nn.Module
        output_key : str | None — key to extract from dict output (Keras SavedModels);
                     None for PyTorch models and plain-tensor Keras models.
    Use soh_wrapper.FixedWindowSOHModel to wrap with the returned output_key.
    """
    in_steps, out_steps = (int(x) for x in config.split("_"))
    models_dir = FIXED_MODELS_BASE

    arch_lower = arch.lower()

    if arch_lower == "cnnlstm":
        return _load_cnnlstm(models_dir, config, in_steps)     # (model, key)
    elif arch_lower == "encoderlstm":
        return _load_encoderlstm(models_dir, config, in_steps) # (model, key)
    elif arch_lower == "gru":
        return _load_gru(models_dir, config, in_steps, out_steps), None
    elif arch_lower == "snn":
        return _load_snn(models_dir, config, in_steps, out_steps), None
    else:
        raise ValueError(
            f"Unknown arch '{arch}'. Choose: cnnlstm, encoderlstm, gru, snn"
        )


def _load_keras_savedmodel(path: Path, in_steps: int) -> tuple:
    """
    Load a Keras SavedModel and return (model, output_key).

    The output key is auto-detected by running a dummy forward pass —
    different configs produce different layer names (e.g. 'dense_2',
    'dense_14') so hardcoding is fragile.
    """
    import tensorflow as tf
    import numpy as np
    from keras.layers import TFSMLayer
    from keras import Input, Model

    T = in_steps * 1500
    inputs = Input(shape=(T, 3), dtype=tf.float32)
    layer  = TFSMLayer(str(path), call_endpoint="serving_default")
    outputs = layer(inputs)
    model   = Model(inputs, outputs)

    # Auto-detect output key
    dummy = tf.constant(np.zeros((1, T, 3), dtype=np.float32))
    raw   = model(dummy)
    if isinstance(raw, dict):
        # Pick the key with the largest output (the prediction head)
        output_key = max(raw.keys(), key=lambda k: int(np.prod(raw[k].shape)))
    else:
        output_key = None   # plain tensor, no key needed

    return model, output_key


def _load_cnnlstm(models_dir: Path, config: str, in_steps: int):
    """Load CNN-LSTM Keras SavedModel.  Output key auto-detected."""
    path = models_dir / "CNNLSTM" / f"CNNLSTM_{config}"
    return _load_keras_savedmodel(path, in_steps)


def _load_encoderlstm(models_dir: Path, config: str, in_steps: int):
    """Load EncoderLSTM Keras SavedModel.  Output key auto-detected."""
    path = models_dir / "EncoderLSTM" / f"ELSTMt_{config}"
    return _load_keras_savedmodel(path, in_steps)


def _load_gru(models_dir: Path, config: str, in_steps: int, out_steps: int):
    """Load GRU_CNN PyTorch model from .pth weights file."""
    import torch
    import torch.nn as nn

    class _Reshape(nn.Module):
        def __init__(self, shape):
            super().__init__()
            self.shape = shape

        def forward(self, x):
            return x.view(x.size(0), *self.shape)

    class GRU_CNN(nn.Module):
        def __init__(self, stepin: int, stpout: int):
            super().__init__()
            self.conv_block = nn.Sequential(
                _Reshape((3, stepin * 1500)),
                nn.Conv1d(3, 64, kernel_size=32, padding="same"),
                nn.BatchNorm1d(64),
                nn.ReLU(),
                nn.MaxPool1d(kernel_size=2),
                nn.AdaptiveAvgPool1d(4),
            )
            self.flatten = nn.Flatten()
            self.dense1 = nn.Linear(64 * 4, 64)
            self.gru = nn.GRU(3, 256, batch_first=True)
            self.dense2 = nn.Linear(256, 64)
            self.concat = nn.Linear(128, stpout)

        def forward(self, x):
            x1 = self.conv_block(x)
            x1 = self.flatten(x1)
            x1 = self.dense1(x1)
            _, x2 = self.gru(x)
            x2 = x2.squeeze(0)
            x2 = self.dense2(x2)
            combined = torch.cat((x1, x2), dim=1)
            return self.concat(combined)

    weights_path = models_dir / "GRU" / f"modelGRU_weights_{config}.pth"
    model = GRU_CNN(in_steps, out_steps)
    state = torch.load(weights_path, map_location="cpu", weights_only=True)
    model.load_state_dict(state)
    model.eval()
    return model


def _load_snn(models_dir: Path, config: str, in_steps: int, out_steps: int):
    """
    Load SNN PyTorch model.  Requires: pip install snntorch

    The SNN architecture (Net) flattens the input: (N, T, 3) -> (N, T*3).
    """
    import torch
    import torch.nn as nn

    try:
        import snntorch as snn_lib
    except ImportError as exc:
        raise ImportError(
            "snntorch is required for the SNN model: pip install snntorch"
        ) from exc

    # Matches E:\SNN\Jobs\TrainSNN.py (SpikeSOH): the normalised window (T, 3) is
    # delta-encoded into T-1 binary spikes per channel (|x_t - x_{t-1}| >= 2e-4 for
    # current and voltage, >= 2e-3 for temperature), flattened, then fed to a
    # 1000-neuron LIF layer.
    num_inputs  = 3 * (in_steps * 1500 - 1)
    num_hidden  = 1000
    num_outputs = out_steps
    spike_thr   = torch.tensor([0.0002, 0.0002, 0.002])

    def _delta_encode(x):
        d = torch.abs(torch.diff(x, dim=1))          # (N, T-1, 3)
        return (d >= spike_thr.to(x.device)).float()

    class Net(nn.Module):
        def __init__(self, num_hidden, num_outputs, num_inputs):
            super().__init__()
            beta1 = torch.rand(num_hidden)
            beta2 = torch.rand(num_outputs)
            self.fc1  = nn.Linear(num_inputs, num_hidden)
            self.lif1 = snn_lib.Leaky(beta=beta1, learn_beta=True, learn_threshold=True)
            self.fc2  = nn.Linear(num_hidden, num_outputs)
            self.lif2 = snn_lib.Leaky(beta=beta2, learn_beta=True, learn_threshold=True)
            self.fc3  = nn.Linear(num_outputs, num_outputs)
            self.sigmoid = nn.Sigmoid()

        def forward(self, x):
            mem1 = self.lif1.init_leaky()
            mem2 = self.lif2.init_leaky()
            spk2_rec, mem2_rec = [], []
            for _ in range(1):
                cur1 = self.fc1(_delta_encode(x).flatten(1))
                spk1, mem1 = self.lif1(cur1, mem1)
                cur2 = self.fc2(spk1)
                spk2, mem2 = self.lif2(cur2, mem2)
                cur3 = self.fc3(spk2)
                spk2_rec.append(self.sigmoid(cur3))
                mem2_rec.append(mem2)
            return torch.stack(spk2_rec, dim=0), torch.stack(mem2_rec, dim=0)

    weights_path = models_dir / "SNN" / f"modelSNN_weights_{config}.pth"
    model = Net(num_hidden, num_outputs, num_inputs)
    state = torch.load(weights_path, map_location="cpu", weights_only=True)
    model.load_state_dict(state)
    model.eval()
    return model


# ---------------------------------------------------------------------------
# Until-EOL data loader and model
# ---------------------------------------------------------------------------

def load_eol_data(encoder_model=None) -> dict:
    """
    Load Until-EOL cell data and build (n_windows, 25, 64) embedding sequences.

    Requires: pip install pyarrow (for parquet reading)

    Parameters
    ----------
    encoder_model : Keras Model or None
        Pre-loaded Encoder model.  If None, it is loaded automatically.

    Returns
    -------
    dict with keys:
        x_embedded  : (n_windows, 25, 64) float32 — encoder embeddings
        y_soh       : (n_windows, 2000)   float32 — padded future SOH sequences
        last_soh    : float               — last known SOH value (for remove_padding)
        denorm_fn   : callable (identity — embeddings are not denormalized)
    """
    try:
        import pandas as pd
    except ImportError as exc:
        raise ImportError("pandas is required: pip install pandas") from exc
    try:
        import pandas as pd   # noqa: F811
        pd.read_parquet  # ensure parquet support
    except Exception:
        raise ImportError("pyarrow is required for parquet: pip install pyarrow")

    import tensorflow as tf
    from tensorflow.keras.preprocessing.sequence import pad_sequences

    if encoder_model is None:
        encoder_model = load_eol_encoder()

    (mini, maxi), (minv, maxv), (mint, maxt) = _NORM_RANGES

    import pandas as pd
    cell = pd.read_parquet(EOL_BASE / "Data" / "cell0.parquet")
    last_soh = float(cell["SOH"].iloc[-1])

    # Extract per-cycle raw signals
    feature_cols = [c for c in cell.columns if c not in ["SOH", "charge_policy", "QC", "QD"]]
    x_raw = cell[feature_cols].to_numpy()   # (n_cycles, n_signals)
    y_soh_raw = cell["SOH"].to_numpy()

    # Build (n_cycles, 3, 1000) array — pad/truncate to 1000 timesteps per cycle
    n_cycles = len(x_raw)
    t = np.zeros((n_cycles, 3, 1000), dtype=np.float32)
    for j in range(n_cycles):
        for k in range(3):
            size = min(1000, len(x_raw[j][k]) if hasattr(x_raw[j][k], '__len__') else 1)
            if hasattr(x_raw[j][k], '__len__'):
                t[j, k, :size] = x_raw[j][k][:size]
            else:
                t[j, k, 0] = x_raw[j][k]

    # Build windows of 25 consecutive cycles
    input_size = 25
    seq_x, seq_y = [], []
    start, end = 0, input_size
    while end < n_cycles:
        chunk_x = t[start:end]     # (25, 3, 1000)
        chunk_y = y_soh_raw[end:]  # remaining SOH values
        if len(chunk_y) >= 10:
            seq_x.append(chunk_x)
            seq_y.append(chunk_y)
        start += input_size
        end   += input_size

    if not seq_x:
        raise ValueError("Not enough cycles to build 25-cycle windows from cell0.parquet")

    seq_x = np.array(seq_x, dtype=np.float32)   # (n_windows, 25, 3, 1000)

    # Normalize each window's signals
    seq_x[:, :, 0, :] = (seq_x[:, :, 0, :] - mini) / (maxi - mini)
    seq_x[:, :, 1, :] = (seq_x[:, :, 1, :] - minv) / (maxv - minv)
    seq_x[:, :, 2, :] = (seq_x[:, :, 2, :] - mint) / (maxt - mint)

    # Encode with Encoder model
    x_enc = encoder_model.predict(seq_x, verbose=0)        # (n_windows, 25, 64)
    x_embedded = np.reshape(x_enc, (len(seq_x), 25, 64)).astype(np.float32)

    # ── Physical mean-cycle features for each window ──────────────────────
    # seq_x is (n_windows, 25, 3, 1000) normalized.  Average over the 1000
    # time-steps per cycle to get a (n_windows, 25, 3) compact representation,
    # then denormalize to physical units (A / V / °C).
    mean_norm = seq_x.mean(axis=-1)                        # (n_windows, 25, 3)
    mean_phys = mean_norm.copy()
    mean_phys[:, :, 0] = mean_norm[:, :, 0] * (maxi - mini) + mini   # Current [A]
    mean_phys[:, :, 1] = mean_norm[:, :, 1] * (maxv - minv) + minv   # Voltage [V]
    mean_phys[:, :, 2] = mean_norm[:, :, 2] * (maxt - mint) + mint   # Temp [°C]
    mean_phys = mean_phys.astype(np.float32)

    # Flat embeddings for nearest-neighbour lookup (shape: n_windows × 1600)
    emb_flat = x_embedded.reshape(len(x_embedded), -1)

    def decode_fn(emb: np.ndarray) -> np.ndarray:
        """
        Map a (25, 64) CF embedding → (25, 3) mean physical features.

        Uses nearest-neighbour lookup in the embedding space: finds the
        known window whose embedding is closest to the CF embedding, then
        returns that window's mean physical feature values (Current, Voltage,
        Temperature) as a concise physical-space representation.
        """
        flat = emb.reshape(-1).astype(np.float32)          # (1600,)
        dists = np.linalg.norm(emb_flat - flat, axis=1)    # (n_windows,)
        idx = int(np.argmin(dists))
        return mean_phys[idx]                              # (25, 3)

    def denorm_fn(x: np.ndarray) -> np.ndarray:
        """Embeddings are not in physical units — return as-is."""
        return x.copy().astype(np.float32)

    feature_names_eol = [f"emb_{i}" for i in range(64)]

    # Pad target SOH sequences
    y_padded = pad_sequences(seq_y, maxlen=2000, padding="post", dtype="float32")
    y_padded = y_padded.astype(np.float32)

    return {
        "x_embedded":    x_embedded,
        "y_soh":         y_padded,
        "last_soh":      last_soh,
        "feature_names": feature_names_eol,
        "denorm_fn":     denorm_fn,
        "decode_fn":     decode_fn,         # (25,64) → (25,3) physical features
        "phys_feature_names": FEATURE_NAMES,  # ["Current", "Voltage", "Temperature"]
    }


def _build_eol_transformer_from_weights(transformer_idx: int = 1):
    """
    Reconstruct the EOL Transformer model from its known architecture and
    load the saved weights via h5py — bypassing Keras 3 config incompatibilities.

    Architecture (from H5 inspection):
        Input (None, 25, 64)
        → 2 × [MHA(2 heads, key/value_dim=512) + residual + LN + FFN(32-relu,64) + residual + LN]
        → GlobalAveragePooling1D
        → Dropout(0.1)
        → Dense(2000)
    """
    import tensorflow as tf
    import h5py

    name = f"Transformer{transformer_idx}.h5"
    h5_path = EOL_MODELS_BASE / "Transformers" / name

    # ------------------------------------------------------------------ build
    inputs = tf.keras.Input(shape=(25, 64), name="input_9")
    # The stored TFOpLambda (tf.__operators__.add_5) adds a CONSTANT vector to every
    # time step: 0 on the first 32 embedding dims, 1 on the last 32 (read from the
    # H5 model_config). It is not an identity.
    pos_const = tf.constant([0.0] * 32 + [1.0] * 32, dtype=tf.float32)
    x = tf.keras.layers.Lambda(lambda t: t + pos_const, name="tf_operators_add_5")(inputs)

    def transformer_block(x, mha_name, ln1_name, d1_name, d2_name, ln2_name):
        attn = tf.keras.layers.MultiHeadAttention(
            num_heads=2, key_dim=512, value_dim=512,
            dropout=0.0, use_bias=True, attention_axes=[1],
            name=mha_name,
        )(x, x)
        x = tf.keras.layers.Add()([ x, attn])
        x = tf.keras.layers.LayerNormalization(epsilon=1e-6, name=ln1_name)(x)   # stored epsilon
        ffn = tf.keras.layers.Dense(32, activation="relu",  name=d1_name)(x)
        ffn = tf.keras.layers.Dense(64, activation="linear", name=d2_name)(ffn)
        x = tf.keras.layers.Add()([x, ffn])
        x = tf.keras.layers.LayerNormalization(epsilon=1e-6, name=ln2_name)(x)
        return x

    x = transformer_block(x,
        "multi_head_attention_10", "layer_normalization_20",
        "dense_33", "dense_34", "layer_normalization_21")
    x = transformer_block(x,
        "multi_head_attention_11", "layer_normalization_22",
        "dense_35", "dense_36", "layer_normalization_23")

    x = tf.keras.layers.GlobalAveragePooling1D(
        name="global_average_pooling1d_5")(x)
    x = tf.keras.layers.Dropout(0.1, name="dropout_5")(x)
    outputs = tf.keras.layers.Dense(2000, name="dense_37")(x)

    model = tf.keras.Model(inputs, outputs)

    # ------------------------------------------------------------- load weights
    def _get(wg, *path):
        """Navigate h5py groups and return numpy array at *path."""
        node = wg
        for p in path:
            node = node[p]
        return node[()]

    def _load_mha(wg, name):
        """Return MHA weights in Keras-3 order: Q,K,V kernels+biases, out kernel+bias."""
        g = wg[name][name]
        return [
            _get(g, "query",            "kernel:0"),
            _get(g, "query",            "bias:0"),
            _get(g, "key",              "kernel:0"),
            _get(g, "key",              "bias:0"),
            _get(g, "value",            "kernel:0"),
            _get(g, "value",            "bias:0"),
            _get(g, "attention_output", "kernel:0"),
            _get(g, "attention_output", "bias:0"),
        ]

    def _load_ln(wg, name):
        g = wg[name][name]
        return [_get(g, "gamma:0"), _get(g, "beta:0")]

    def _load_dense(wg, name):
        g = wg[name][name]
        return [_get(g, "kernel:0"), _get(g, "bias:0")]

    with h5py.File(h5_path, "r") as f:
        wg = f["model_weights"]
        all_weights = (
            _load_mha(wg, "multi_head_attention_10")
            + _load_ln(wg, "layer_normalization_20")
            + _load_dense(wg, "dense_33")
            + _load_dense(wg, "dense_34")
            + _load_ln(wg, "layer_normalization_21")
            + _load_mha(wg, "multi_head_attention_11")
            + _load_ln(wg, "layer_normalization_22")
            + _load_dense(wg, "dense_35")
            + _load_dense(wg, "dense_36")
            + _load_ln(wg, "layer_normalization_23")
            + _load_dense(wg, "dense_37")
        )

    model.set_weights(all_weights)
    return model


def _eol_custom_objects():
    """Build the custom_objects dict for loading EOL encoder / transformer models."""
    TFOpLambda, MultiHeadAttention = _make_legacy_compat_classes()
    return {
        "masked_mae_loss": _masked_mae_loss,
        "masked_mse_loss": _masked_mse_loss,
        "TFOpLambda": TFOpLambda,
        "MultiHeadAttention": MultiHeadAttention,
    }


def load_eol_encoder():
    """Load the Encoder Keras model (.h5) for converting raw cycles to embeddings."""
    import tensorflow as tf

    return tf.keras.models.load_model(
        EOL_MODELS_BASE / "encoder.h5",
        custom_objects=_eol_custom_objects(),
        compile=False,
    )


def load_eol_transformer(transformer_idx: int = 1):
    """
    Load Transformer1 or Transformer2 Keras model.

    The .h5 files were saved with an older TF/Keras that stored
    ``TFOpLambda``, ``query_shape``/``key_shape``/``value_shape`` MHA kwargs,
    and a legacy inbound_nodes format — all incompatible with Keras 3.

    Strategy: rebuild the architecture from scratch (inspected from config) and
    load the weights by name using h5py.
    """
    return _build_eol_transformer_from_weights(transformer_idx)


# ---------------------------------------------------------------------------
# Legacy Keras layer stub (required when loading EOL models saved with older TF)
# ---------------------------------------------------------------------------

def _make_legacy_compat_classes():
    """
    Return (TFOpLambda, MultiHeadAttention) stubs for loading EOL models
    saved with an older TF/Keras version.

    Keras 3 incompatibilities addressed:
    - ``TFOpLambda`` layer no longer exists; stub handles __operators__.add / mul.
    - ``MultiHeadAttention.from_config`` rejects ``query_shape``, ``key_shape``,
      ``value_shape`` kwargs that were stored by Keras 2.x.
    """
    import tensorflow as tf
    from keras.layers import Layer, MultiHeadAttention as _MHA

    class TFOpLambda(Layer):
        def __init__(self, function="__operators__.add", name=None, **kwargs):
            kwargs.pop("trainable", None)
            kwargs.pop("dtype", None)
            super().__init__(name=name, **kwargs)
            self._function_name = function

        def call(self, x, y=None, **kwargs):  # noqa: D401
            fn = self._function_name
            if "add" in fn:
                return tf.add(x, tf.cast(y, x.dtype)) if y is not None else x
            if "mul" in fn:
                return tf.multiply(x, tf.cast(y, x.dtype)) if y is not None else x
            return x

        def get_config(self):
            cfg = super().get_config()
            cfg["function"] = self._function_name
            return cfg

        @classmethod
        def from_config(cls, config):
            return cls(**config)

    class MultiHeadAttention(_MHA):
        """Keras-2-compatible MHA that silently drops shape-hint kwargs."""

        def __init__(self, query_shape=None, key_shape=None, value_shape=None,
                     **kwargs):
            super().__init__(**kwargs)

        @classmethod
        def from_config(cls, config):
            config.pop("query_shape", None)
            config.pop("key_shape", None)
            config.pop("value_shape", None)
            return super().from_config(config)

    return TFOpLambda, MultiHeadAttention


# ---------------------------------------------------------------------------
# Custom Keras loss functions (required when loading EOL models)
# ---------------------------------------------------------------------------

def _masked_mae_loss(y_true, y_pred):
    import tensorflow as tf
    mask = tf.cast(tf.not_equal(y_true, 0.0), tf.float32)
    y_true = tf.cast(y_true, tf.float32)
    y_pred = tf.cast(y_pred, tf.float32)
    masked_error = tf.abs(y_true - y_pred) * mask
    return tf.reduce_sum(masked_error) / (tf.reduce_sum(mask) + 1e-8)


def _masked_mse_loss(y_true, y_pred):
    import tensorflow as tf
    mask = tf.cast(tf.not_equal(y_true, 0.0), tf.float32)
    y_true = tf.cast(y_true, tf.float32)
    y_pred = tf.cast(y_pred, tf.float32)
    masked_error = tf.square(y_true - y_pred) * mask
    return tf.reduce_sum(masked_error) / (tf.reduce_sum(mask) + 1e-8)
