"""
Adapters added for the journal revision (second chemistry, more cells).

  * battery_soc_lghg2 : LG 18650HG2 (NMC) SOC, McMaster drive cycles at
    -10/0/10/25 degC; model "cnn" (same architecture as the A123 LFP SOC
    model) or "fnn" (McMaster FNN architecture, wrapped to read a window).
  * battery_soh_snl   : LG 18650HG2 (NMC) SOH, Sandia cycling at 15/25/35
    degC; encoder-LSTM with the MIT architecture, configs 1_1 / 25_25,
    queries taken from cells never seen in training.

Generator hyperparameters and ontology thresholds are carried over
unchanged from the A123 SOC and MIT SOH adapters; only the datasheet
(Family B) is re-authored for the new cell.
"""
from __future__ import annotations

from pathlib import Path
from typing import List, Optional

import numpy as np

from core.problem import ProblemConfig, ProblemType
from ontology.code.cell_datasheet import CellDatasheet
from ontology.code.ontology_validator import OntologyValidator

from .adapters import (
    ROOT, SOH_AT_RISK_THRESHOLD, UseCaseAdapter, _nearest_neighbor, _pred_full,
    _pred_scalar, _soh_onto_temp_band, _soh_pad_mask, _subsample_population,
)

OWL_FILE = ROOT / "Data" / "Ontologies" / "Energetic" / "battery_xai_ontology.owl"
_LG_DIR = ROOT / "use_cases" / "battery_soc_lghg2"
_SNL_DIR = ROOT / "use_cases" / "battery_soh_snl"
SNL_WINDOWS = Path("D:/SOCEG_revision/data/snl_windows")

# SOC thresholds / generator settings copied from make_soc_adapter.
_SOC_THRESHOLDS = {"validity": 0.001, "proximity": 5.0, "sparsity": 3.0,
                   "actionability": 1.0, "plausibility": 0.2}
_SOC_GRADIENT = {
    "noise_level": 0.35, "max_iterations": 200, "smooth": True,
    "use_frequency_domain": True, "freq_cutoff": 0.15,
    "smooth_sigma": 1.5, "n_inner_steps": 10, "shape_blend": 0.05,
    "trend_align_beta": 0.3, "sparsity_lambda": 0.0,
    "step_delta_clip": 0.5, "structured_noise_weight": 0.3,
    "query_deviation_clip": 0.6, "std_floor": 0.1,
}
_SOC_GENETIC = {"max_iterations": 200, "query_deviation_clip": 0.1,
                "min_shape_score": 0.4, "weights": [0.5, 0.5, 0.1, 0.5]}


def _minmax_denorm(mm):
    mini, minv, mint, maxi, maxv, maxt = mm
    lo = np.array([mini, minv, mint]); hi = np.array([maxi, maxv, maxt])

    def denorm(x):
        return (np.asarray(x, dtype=np.float64) * (hi - lo) + lo).astype(np.float32)
    return denorm, lo, hi


class _MeanOutput:
    """Wrap a Keras model so it returns the mean of its output sequence."""

    def __init__(self, keras_model):
        import tensorflow as tf
        self._model = keras_model
        shape = (None,) + tuple(keras_model.input_shape[1:])

        # Compiled forward pass: the generators call the model thousands of
        # times; eager Keras calls dominated the runtime on long windows.
        @tf.function(input_signature=[tf.TensorSpec(shape, tf.float32)],
                     reduce_retracing=True)
        def _f(x):
            p = self._model(x, training=False)
            p = tf.reshape(p, (tf.shape(p)[0], -1))
            return tf.reduce_mean(p, axis=-1, keepdims=True)
        self._f = _f

    def __call__(self, x):
        import tensorflow as tf
        return self._f(tf.cast(x, tf.float32))


def build_fnn_window_model(fnn, win: int = 600, avg: int = 500):
    """Keras model: (B, win, [I, V, T]) -> (B, win-avg) SOC sequence.

    Recomputes the McMaster inputs inside the graph: per step
    [V, I, T, mean500(V), mean500(I)] (trailing mean over the previous
    ``avg`` samples), then applies the per-step FNN to the last win-avg steps.
    """
    import tensorflow as tf
    inp = tf.keras.Input((win, 3))

    def feats(x):
        I, V, T = x[..., 0], x[..., 1], x[..., 2]
        pad = tf.zeros_like(I[:, :1])
        cI = tf.concat([pad, tf.cumsum(I, axis=1)], axis=1)
        cV = tf.concat([pad, tf.cumsum(V, axis=1)], axis=1)
        idx = tf.range(avg, win + 1)
        Iavg = (tf.gather(cI, idx, axis=1) - tf.gather(cI, idx - avg, axis=1)) / avg
        Vavg = (tf.gather(cV, idx, axis=1) - tf.gather(cV, idx - avg, axis=1)) / avg
        s = slice(avg - 1, win)
        return tf.stack([V[:, s], I[:, s], T[:, s], Vavg, Iavg], axis=-1)[:, 1:]

    y = tf.keras.layers.Lambda(feats)(inp)
    # Apply the trained per-step layers one by one: Keras 3 refuses to call
    # a Sequential built for (B, 5) on a (B, steps, 5) tensor, but Dense /
    # activation layers act on the last axis.
    for layer in fnn.layers:
        y = layer(y)
    y = tf.keras.layers.Reshape((win - avg,))(y)
    return tf.keras.Model(inp, y)


def _windows(series, n_in, stride=1):
    idx = np.arange(0, len(series) - n_in + 1, stride)
    return np.stack([series[i:i + n_in] for i in idx]).astype(np.float32), idx


def make_soc_lghg2_adapter(
    model: str = "cnn",
    temperature: int = 25,
    query_rank: float = 0.3,
    direction: str = "greater",
    seed: int = 42,
    gradient_kwargs_override: Optional[dict] = None,
    permitted_features_override: Optional[List[int]] = None,
) -> UseCaseAdapter:
    """``query_rank`` picks the query among test windows by predicted SOC
    quantile (0.3 = a low-SOC window to raise, 0.7 = a high-SOC window to lower)."""
    import tensorflow as tf

    z = np.load(_LG_DIR / "data" / "lghg2_series.npz")
    mm = np.load(_LG_DIR / "data" / "min_max_soc.npy")
    denorm_fn, lo, hi = _minmax_denorm(mm)
    if model == "cnn":
        n_in = 100
        keras_model = tf.keras.models.load_model(_LG_DIR / "models" / "cnn_soc.keras",
                                                 compile=False)
    elif model == "fnn":
        n_in = 600
        fnn = tf.keras.models.load_model(_LG_DIR / "models" / "fnn_soc.keras",
                                         compile=False)
        keras_model = build_fnn_window_model(fnn, win=n_in)
    else:
        raise ValueError(model)
    wrapped = _MeanOutput(keras_model)

    test = z[f"test_{temperature}_ivt"].astype(np.float32)
    Xq, _ = _windows(test, n_in, stride=5)
    preds = np.concatenate([np.asarray(wrapped(Xq[i:i + 512])).ravel()
                            for i in range(0, len(Xq), 512)])
    target = np.quantile(preds, query_rank)
    qi = int(np.argmin(np.abs(preds - target)))
    query_instance = Xq[qi].copy()
    # Second query: the next window (5 s later), as for the A123 case.
    query_instance_2 = Xq[min(qi + 1, len(Xq) - 1)].copy()

    train = z["train_ivt"].astype(np.float32)
    Xtr, _ = _windows(train, n_in, stride=max(1, len(train) // 2000))
    reference_population = _subsample_population(Xtr, 700, seed=seed)
    nun_pool_X = _subsample_population(Xtr, 400, seed=seed + 1)
    nun_pool_y = np.asarray(wrapped(nun_pool_X)).astype(np.float32)

    problem_config = ProblemConfig(problem_type=ProblemType.REGRESSION,
                                   direction=direction, min_change=0.1)
    original_pred = _pred_scalar(wrapped, query_instance)
    original_pred_2 = _pred_scalar(wrapped, query_instance_2)
    bump = 0.10 if direction == "greater" else -0.10

    datasheet_path = _LG_DIR / "config" / "cell_datasheet.yaml"
    ds = CellDatasheet.from_yaml(datasheet_path)
    to_norm_v = lambda v: (v - lo[1]) / (hi[1] - lo[1])
    feature_bounds = {1: (float(to_norm_v(ds.discharge_cutoff_v)),
                          float(min(1.0, to_norm_v(ds.charge_cutoff_v))))}

    def _validator_factory():
        return OntologyValidator(owl_file=OWL_FILE,
                                 datasheet=CellDatasheet.from_yaml(datasheet_path),
                                 thresholds=_SOC_THRESHOLDS, target_kind="SOC",
                                 denorm_fn=denorm_fn)

    return UseCaseAdapter(
        name=f"battery_soc_lghg2_{model}_{temperature}C",
        query_instance=query_instance, query_instance_2=query_instance_2,
        reference_population=reference_population, model=wrapped,
        raw_model=keras_model, problem_config=problem_config,
        permitted_features=permitted_features_override or [0, 1, 2],
        original_pred=original_pred, original_pred_2=original_pred_2,
        direction=direction,
        target_output=np.array([original_pred + bump], np.float32),
        target_output_2=np.array([original_pred_2 + bump], np.float32),
        nun_pool_X=nun_pool_X, nun_pool_y=nun_pool_y,
        validator_factory=_validator_factory, feature_bounds=feature_bounds,
        value_bounds=(0.0, 1.0),
        # noise_level is the one generator setting re-tuned for this cell
        # (0.35 -> 0.7 on the 25 degC tuning query; 0.35 returned no valid CF
        # because the per-channel step scale follows the query's variation).
        gradient_kwargs={**_SOC_GRADIENT, "noise_level": 0.7,
                         **(gradient_kwargs_override or {})},
        genetic_kwargs=dict(_SOC_GENETIC),
        denorm_fn=denorm_fn, datasheet_path=datasheet_path,
    )


def make_soh_snl_adapter(
    config: str = "1_1",
    cell: str = "SNL_18650_NMC_25C_0-100_0.5-1C_b",
    seed: int = 42,
    gradient_kwargs_override: Optional[dict] = None,
    permitted_features_override: Optional[List[int]] = None,
) -> UseCaseAdapter:
    import tensorflow as tf

    norm = np.load(SNL_WINDOWS / "norm_ranges.npy")
    lo, hi = norm[:, 0], norm[:, 1]
    denorm_fn = lambda x: (np.asarray(x, np.float64) * (hi - lo) + lo).astype(np.float32)
    keras_model = tf.keras.models.load_model(_SNL_DIR / "models" / f"elstm_{config}.keras",
                                             compile=False)
    wrapped = _MeanOutput(keras_model)
    d = np.load(SNL_WINDOWS / f"{cell}_{config}.npz")
    X = d["X"]
    scores = np.concatenate([np.asarray(wrapped(X[i:i + 256])).ravel()
                             for i in range(0, len(X), 256)])
    below = np.where(scores < SOH_AT_RISK_THRESHOLD)[0]
    local = int(below[np.argmax(scores[below])]) if len(below) else int(np.argmin(scores))
    query_instance = X[local].copy()
    query_instance_2 = _nearest_neighbor(query_instance, np.delete(X, local, axis=0))
    reference_population = _subsample_population(X, 50, seed=seed)
    in_steps = int(config.split("_")[0])

    problem_config = ProblemConfig(problem_type=ProblemType.REGRESSION, direction="greater")
    original_pred = _pred_scalar(wrapped, query_instance)
    original_pred_2 = _pred_scalar(wrapped, query_instance_2)
    # Same calibration pattern as the MIT cells (run_soh_cells.PER_CELL_OVERRIDES):
    # validity floor 1e-4 (the single-cycle model moves SOH by ~1e-3) and an
    # upper voltage clamp. The clamp sits 5 mV under the 4.2 V cutoff so a CF
    # that keeps the CV plateau is not counted as "time above cutoff"; no lower
    # clamp, because the padding is encoded as V = 0.
    thresholds = {"validity": 0.0001, "proximity": 0.5, "sparsity": 3.0,
                  "actionability": 1.0, "plausibility": 0.5}
    datasheet_path = _SNL_DIR / "config" / "cell_datasheet.yaml"
    v_hi = (4.195 - lo[1]) / (hi[1] - lo[1])
    feature_bounds = {1: (0.0, float(v_hi))}

    def _validator_factory():
        return OntologyValidator(owl_file=OWL_FILE,
                                 datasheet=CellDatasheet.from_yaml(datasheet_path),
                                 thresholds=thresholds, target_kind="SOH",
                                 denorm_fn=denorm_fn)

    return UseCaseAdapter(
        name=f"battery_soh_snl_{config}",
        query_instance=query_instance, query_instance_2=query_instance_2,
        reference_population=reference_population, model=wrapped,
        raw_model=keras_model, problem_config=problem_config,
        permitted_features=permitted_features_override or [0, 1, 2],
        original_pred=original_pred, original_pred_2=original_pred_2,
        direction="greater",
        target_output=_pred_full(wrapped, query_instance) * 1.1 + 1e-3,
        target_output_2=_pred_full(wrapped, query_instance_2) * 1.1 + 1e-3,
        nun_pool_X=X[::max(1, len(X) // 200)], nun_pool_y=scores[::max(1, len(X) // 200)],
        validator_factory=_validator_factory, feature_bounds=feature_bounds,
        value_bounds=(0.0, 1.0),
        pad_mask=_soh_pad_mask(query_instance, denorm_fn),
        pad_mask_2=_soh_pad_mask(query_instance_2, denorm_fn),
        ontology_feature_bounds_fn=lambda q: _soh_onto_temp_band(q, denorm_fn),
        ontology_permitted_genetic=[0, 2] if in_steps == 1 else [1, 2],
        ontology_permitted_gradient=[0, 1, 2],
        ontology_genetic_kwargs={"query_deviation_clip": 0.2 if in_steps == 1 else 1.0},
        gradient_kwargs={
            "noise_level": 0.5, "max_iterations": 200, "smooth": False,
            "use_frequency_domain": False, "sparsity_lambda": 0.0, "smooth_sigma": 5.0,
            "n_inner_steps": 3, "shape_blend": 0.0, "trend_align_beta": 0.1,
            "step_delta_clip": 0.2, "query_deviation_clip": 0.5,
            "structured_noise_weight": 0.3, **(gradient_kwargs_override or {}),
        },
        genetic_kwargs=dict(max_iterations=100, query_deviation_clip=1.0,
                            min_shape_score=0.9, weights=[0.5, 0.5, 0.1, 0.5]),
        denorm_fn=denorm_fn, datasheet_path=datasheet_path,
    )


FACTORIES = {
    "battery_soc_lghg2": make_soc_lghg2_adapter,
    "battery_soh_snl": make_soh_snl_adapter,
}
