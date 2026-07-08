"""
Model wrappers for Battery SOH CF generation.

FixedWindowSOHModel
    Wraps any fixed-window SOH model (Keras SavedModel or PyTorch) to return
    mean predicted SOH as a scalar compatible with any CFGenerator.
    Input:  (N, n_cycles*1500, 3) numpy  →  Output: (N, 1) numpy

EOLModel
    Wraps Encoder + Transformer to return EOL scalar (cycles before SOH=0.8).
    Input:  (N, 25, 64) embedding numpy  →  Output: (N, 1) numpy
"""

from __future__ import annotations

from typing import Optional

import numpy as np


# ---------------------------------------------------------------------------
# Fixed-Window SOH wrapper
# ---------------------------------------------------------------------------

class FixedWindowSOHModel:
    """
    Unified wrapper for fixed-window SOH models.

    Supported backends:
    - Keras SavedModel (CNN-LSTM, EncoderLSTM) — output is a dict
    - PyTorch nn.Module (GRU_CNN) — output is a Tensor
    - PyTorch nn.Module (SNN/Net) — output is (spk2_rec, mem2_rec) tuple

    The scalar output is the mean of predicted SOH values across the
    output horizon (useful for single or multi-step outputs).

    Parameters
    ----------
    model : Keras Model or PyTorch nn.Module
    output_key : str
        For Keras SavedModels, the key in the output dict.
        "dense_2" for CNN-LSTM; "sequential" for EncoderLSTM.
    is_pytorch : bool
        True for GRU_CNN and SNN models.
    is_snn : bool
        True if the model returns (spk2_rec, mem2_rec) — SNN architecture.
    input_shape_3d : tuple
        Expected 3-D shape (T, F) of a single instance.  For 1_1 config: (1500, 3).
    """

    def __init__(
        self,
        model,
        output_key: str = "dense_2",
        is_pytorch: bool = False,
        is_snn: bool = False,
        input_shape_3d: tuple = (1500, 3),
    ):
        self._model        = model
        self._output_key   = output_key
        self._is_pytorch   = is_pytorch
        self._is_snn       = is_snn
        self._input_shape  = input_shape_3d   # (T, F)

        if is_pytorch:
            self._model.eval()

    # ------------------------------------------------------------------

    def __call__(self, x_batch):
        """
        Parameters
        ----------
        x_batch : array-like or tf.Tensor/tf.Variable of shape (N, T, F) or (T, F)

        Returns
        -------
        np.ndarray of shape (N, 1) — mean predicted SOH
        When called with a tf.Tensor/tf.Variable (e.g. from GradientTape),
        returns a tf.Tensor so the gradient graph is preserved.
        """
        # If called with a TF tensor (e.g. inside GradientTape), stay in TF
        # domain so the gradient tape can track the computation.
        try:
            import tensorflow as tf
            if isinstance(x_batch, (tf.Tensor, tf.Variable)):
                return self._call_keras_tf(x_batch)
        except ImportError:
            pass

        x_np = np.asarray(x_batch, dtype=np.float32)
        if x_np.ndim == 2:
            x_np = x_np[np.newaxis]   # (1, T, F)

        if self._is_pytorch:
            return self._call_pytorch(x_np)
        return self._call_keras(x_np)

    def _call_keras_tf(self, x_t):
        """
        Keras forward pass that stays entirely in TF — no numpy conversion.
        Used by GradientTape so gradients flow back through the computation.
        Returns a tf.Tensor of shape (N, 1).
        """
        import tensorflow as tf
        if x_t.shape.ndims == 2:
            x_t = tf.expand_dims(x_t, 0)
        raw = self._model(x_t)
        if isinstance(raw, dict):
            raw = raw[self._output_key]
        raw = tf.reshape(raw, (tf.shape(raw)[0], -1))
        return tf.reduce_mean(raw, axis=-1, keepdims=True)

    def _call_keras(self, x_np: np.ndarray) -> np.ndarray:
        import tensorflow as tf
        x_t = tf.constant(x_np, dtype=tf.float32)
        raw = self._model(x_t)
        if isinstance(raw, dict):
            raw = raw[self._output_key]
        raw_np = raw.numpy() if hasattr(raw, "numpy") else np.array(raw)
        # raw_np: (N, Y) or (N, 1) → mean over Y → (N, 1)
        raw_np = raw_np.reshape(len(x_np), -1)
        return raw_np.mean(axis=-1, keepdims=True).astype(np.float32)

    def _call_pytorch(self, x_np: np.ndarray) -> np.ndarray:
        import torch
        with torch.no_grad():
            x_t = torch.tensor(x_np, dtype=torch.float32)
            if self._is_snn:
                out, _ = self._model(x_t)   # out: (1, N, Y)
                out = out.squeeze(0)          # (N, Y)
            else:
                out = self._model(x_t)        # (N, Y)
        out_np = out.cpu().numpy().reshape(len(x_np), -1)
        return out_np.mean(axis=-1, keepdims=True).astype(np.float32)

    def predict_raw(self, x_single: np.ndarray) -> np.ndarray:
        """
        Return the full multi-step prediction vector for a single instance
        without reducing to a scalar mean.  Shape: (Y,).

        Used for visualising the predicted SOH trajectory.
        """
        x_np = np.asarray(x_single, dtype=np.float32)
        if x_np.ndim == 2:
            x_np = x_np[np.newaxis]   # (1, T, F)

        if self._is_pytorch:
            import torch
            with torch.no_grad():
                x_t = torch.tensor(x_np, dtype=torch.float32)
                if self._is_snn:
                    out, _ = self._model(x_t)
                    out = out.squeeze(0)
                else:
                    out = self._model(x_t)
            return out.cpu().numpy().reshape(-1).astype(np.float32)
        else:
            import tensorflow as tf
            x_t = tf.constant(x_np, dtype=tf.float32)
            raw = self._model(x_t)
            if isinstance(raw, dict):
                raw = raw[self._output_key]
            raw_np = raw.numpy() if hasattr(raw, "numpy") else np.array(raw)
            return raw_np.reshape(-1).astype(np.float32)

    # ------------------------------------------------------------------

    @property
    def input_shape(self) -> tuple:
        return (None,) + self._input_shape

    @property
    def output_shape(self) -> tuple:
        return (None, 1)


# ---------------------------------------------------------------------------
# Until-EOL wrapper
# ---------------------------------------------------------------------------

def _remove_padding(soh_seq: np.ndarray, limits: float = 0.001) -> list:
    """
    Extract the non-padded portion of a predicted SOH sequence.

    Uses Savitzky-Golay smoothing then detects where the sequence
    flattens (plateau = padding region).

    Parameters
    ----------
    soh_seq : 1-D array of shape (2000,)
    limits  : max absolute step between consecutive values before plateau

    Returns
    -------
    list of float — valid SOH values before the padding plateau
    """
    from scipy.signal import savgol_filter

    if len(soh_seq) < 52:
        return list(soh_seq)

    smoothed = savgol_filter(soh_seq.astype(float), window_length=50, polyorder=2)
    result = [float(smoothed[0])]
    for i in range(1, len(smoothed)):
        if abs(smoothed[i] - smoothed[i - 1]) <= limits:
            result.append(float(smoothed[i]))
        else:
            break
    return result


class EOLModel:
    """
    Wraps an Encoder + Transformer pair to return a scalar End-of-Life
    (EOL) estimate: the number of predicted cycles before SOH drops below 0.8.

    CF direction: "greater" — find embedding sequences that lead to a
    later EOL (battery lives longer).

    Parameters
    ----------
    transformer_model : Keras Model
        Loaded Transformer1 or Transformer2 model.
        Input: (N, 25, 64)  →  Output: (N, 2000) padded SOH sequence.
    last_soh : float
        Last known actual SOH value (used as EOL reference, from loader).
    padding_limits : float
        Tolerance for detecting the padding plateau in predicted SOH curves.
    """

    def __init__(
        self,
        transformer_model,
        last_soh: float = 0.0,
        padding_limits: float = 0.001,
    ):
        self._model         = transformer_model
        self._last_soh      = last_soh
        self._padding_limits = padding_limits

    # ------------------------------------------------------------------

    def __call__(self, x_batch) -> np.ndarray:
        """
        Parameters
        ----------
        x_batch : array-like of shape (N, 25, 64) or (25, 64)

        Returns
        -------
        np.ndarray of shape (N, 1) — EOL cycle count (higher = better)
        """
        import tensorflow as tf

        x_np = np.asarray(x_batch, dtype=np.float32)
        if x_np.ndim == 2:
            x_np = x_np[np.newaxis]   # (1, 25, 64)

        x_t   = tf.constant(x_np, dtype=tf.float32)
        soh_pred = self._model(x_t).numpy()   # (N, 2000)

        eol_scores = np.array(
            [float(len(_remove_padding(soh_pred[i], self._padding_limits)))
             for i in range(len(x_np))],
            dtype=np.float32,
        )
        return eol_scores.reshape(-1, 1)

    def predict_raw(self, x_single: np.ndarray) -> np.ndarray:
        """
        Return the full 2000-step padded SOH degradation curve for a single
        embedding sequence, without reducing to the EOL count scalar.  Shape: (2000,).

        Used for visualising the predicted SOH trajectory.
        """
        import tensorflow as tf
        x_np = np.asarray(x_single, dtype=np.float32)
        if x_np.ndim == 2:
            x_np = x_np[np.newaxis]   # (1, 25, 64)
        x_t = tf.constant(x_np, dtype=tf.float32)
        return self._model(x_t).numpy()[0].astype(np.float32)   # (2000,)

    # ------------------------------------------------------------------

    @property
    def input_shape(self) -> tuple:
        return (None, 25, 64)

    @property
    def output_shape(self) -> tuple:
        return (None, 1)
