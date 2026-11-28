"""
Use-case adapters for the cross-method CF benchmark.

Each factory returns a :class:`UseCaseAdapter` holding everything the runner
needs to call any of the 5 methods on that use case:

* primary query + a nearby second query (for instability)
* reference population (pre-subsampled so CFEvaluator stays fast)
* wrapped scalar-output model + raw model (Native Guide uses the raw one)
* problem config + permitted features + direction
* validator factory for the ontology path (or None when not supported)
* target_output / nun_pool for the two competitors

Loaders, model wrappers, and validators are imported from each use case's
existing ``use_cases/<uc>/code/...`` so no duplication.
"""

from __future__ import annotations

import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, List, Optional

import numpy as np

from core.problem import ProblemConfig, ProblemType
from ontology.code.cell_datasheet import CellDatasheet
from ontology.code.ontology_validator import OntologyValidator


ROOT = Path(__file__).resolve().parent.parent


# ---------------------------------------------------------------------------
# UseCaseAdapter dataclass
# ---------------------------------------------------------------------------


@dataclass
class UseCaseAdapter:
    """Everything the benchmark runner needs for one use case."""

    name: str
    query_instance: np.ndarray              # (T, F)
    query_instance_2: np.ndarray            # (T, F) — nearby second query
    reference_population: np.ndarray        # (N, T, F), N <= 200
    model: Callable                         # scalar-output wrapped model
    raw_model: Any                          # original keras/torch model (Native Guide)
    problem_config: ProblemConfig
    permitted_features: List[int]
    original_pred: float
    original_pred_2: float
    direction: str
    target_output: np.ndarray               # for Comte GA's prediction-loss term
    target_output_2: np.ndarray
    nun_pool_X: np.ndarray                  # X_train for Native Guide
    nun_pool_y: np.ndarray                  # y_train for Native Guide
    validator_factory: Optional[Callable[[], Any]] = None
    feature_bounds: Optional[dict] = None
    value_bounds: Optional[tuple] = (0.0, 1.0)
    gradient_kwargs: dict = field(default_factory=dict)
    genetic_kwargs: dict = field(default_factory=dict)
    gradient_class: Optional[type] = None   # XqualityGradientCFGenerator for xquality
    # Real-steps masks (T,) for the two queries — set only when the use case
    # zero-pads its windows (SOH). Distance metrics are computed on these real
    # steps so the generators' edits to the padded region don't inflate them.
    pad_mask: Optional[np.ndarray] = None
    pad_mask_2: Optional[np.ndarray] = None
    # --- ontology-mode-only generation calibration ----------------------
    # Applied by methods.py ONLY when use_ontology=True; left None means the
    # plain-mode config is reused. Ports the use_cases/battery_soh calibration
    # that makes ontology mode yield realistic CFs:
    #   * ontology_feature_bounds_fn(query) -> {feat: (lo, hi)} merged on top
    #     of feature_bounds — e.g. the per-query Temperature band that keeps a
    #     SOH-improving CF inside the Arrhenius + low-temp-charging ±5 °C laws.
    #   * method-specific permitted features — Voltage frozen for the genetic
    #     methods (so the voltage-window rule isn't tripped), all channels for
    #     gradient (it can't lift SOH without Voltage and its small moves don't
    #     trip that rule).
    #   * config-aware genetic query_deviation_clip (tight on the single cycle,
    #     loose on long multi-cycle windows).
    ontology_feature_bounds_fn: Optional[Callable[[np.ndarray], dict]] = None
    ontology_permitted_genetic: Optional[List[int]] = None
    ontology_permitted_gradient: Optional[List[int]] = None
    ontology_genetic_kwargs: Optional[dict] = None
    ontology_gradient_kwargs: Optional[dict] = None
    # normalised -> physical [I, V, T]; used by the revision scripts
    # (rule replay, PyBaMM re-simulation).
    denorm_fn: Optional[Callable] = None
    datasheet_path: Optional[Path] = None


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _subsample_population(pop: np.ndarray, n_max: int = 200, seed: int = 42) -> np.ndarray:
    """Deterministic subsample so CFEvaluator's O(N*T*F) implausibility stays bounded."""
    if len(pop) <= n_max:
        return np.asarray(pop, dtype=np.float32)
    rng = np.random.default_rng(seed)
    idx = rng.choice(len(pop), size=n_max, replace=False)
    return np.asarray(pop[idx], dtype=np.float32)


def _nearest_neighbor(query: np.ndarray, pool: np.ndarray) -> np.ndarray:
    """Return the entry in ``pool`` closest to ``query`` (L2, flattened)."""
    diffs = pool.reshape(len(pool), -1) - query.reshape(1, -1)
    idx = int(np.argmin(np.linalg.norm(diffs, axis=1)))
    return np.asarray(pool[idx], dtype=np.float32).copy()


def _pred_scalar(model: Callable, x: np.ndarray) -> float:
    """Compute a single scalar prediction (the model's first output element)."""
    out = np.asarray(model(np.expand_dims(x, 0)))
    return float(np.atleast_1d(np.squeeze(out))[0])


def _pred_full(model: Callable, x: np.ndarray) -> np.ndarray:
    """Full model output vector for one instance."""
    out = np.asarray(model(np.expand_dims(x, 0)))
    return np.atleast_1d(np.squeeze(out)).astype(np.float32)


def _soh_pad_mask(query: np.ndarray, denorm_fn: Callable,
                  volt_idx: int = 1, thr: float = 0.05):
    """Boolean (T,) mask of REAL (non-zero-padded) steps for an SOH window.

    Voltage is never physically 0, so a denormalised |V| <= thr marks the
    injected cycle-tail padding. Returns None if it can't be computed.
    """
    try:
        v = np.asarray(denorm_fn(query))[:, volt_idx]
        mask = np.abs(v) > thr
        return mask if mask.any() else None
    except Exception:
        return None


def _soh_onto_temp_band(query: np.ndarray, denorm_fn: Callable,
                        margin: float = 4.5) -> dict:
    """Per-query Temperature feature bound for SOH ontology mode.

    Keeps a SOH-improving CF inside the two contradictory temperature
    physical-law margins (each ±5 °C):
      * Arrhenius         — mean temp must not RISE > 5 °C vs the query.
      * Low-temp-charging — min  temp must not DROP > 5 °C vs the query.

    So the CF temperature is clamped to
    ``[query_active_min - margin, query_active_mean + margin]`` (margin 4.5 °C,
    just inside the strict 5 °C rule), aggregated over the active-charge (real)
    steps to mirror the validator. Ported verbatim from
    use_cases/battery_soh/code/test.py::_onto_temp_band. Returns
    ``{2: (lo_norm, hi_norm)}`` (or ``{}`` if it can't be computed).
    """
    try:
        from ontology.code.ontology_injector import _active_charge_mask
        qp = np.asarray(denorm_fn(query))
        mask = _active_charge_mask(qp)
        qmin = float(qp[mask, 2].min())
        qmean = float(qp[mask, 2].mean())
        lo_t = float(denorm_fn(np.zeros((1, 3)))[0, 2])
        hi_t = float(denorm_fn(np.ones((1, 3)))[0, 2])
        to_norm = lambda t: (t - lo_t) / (hi_t - lo_t)
        return {2: (to_norm(qmin - margin), to_norm(qmean + margin))}
    except Exception:
        return {}


# ---------------------------------------------------------------------------
# battery_soc
# ---------------------------------------------------------------------------


_SOC_USE_CASE_DIR = ROOT / "use_cases" / "battery_soc"
_SOC_CODE_DIR = _SOC_USE_CASE_DIR / "code"


def make_soc_adapter(
    query_idx: int = 0,
    direction: str = "greater",
    seed: int = 42,
    gradient_kwargs_override: Optional[dict] = None,
    genetic_kwargs_override: Optional[dict] = None,
    feature_bounds_override: Optional[dict] = None,
) -> UseCaseAdapter:
    """Build the adapter for the battery_soc use case.

    Parameters
    ----------
    query_idx : int
        Index into ``X1 = concat(x_train, x_test)`` for the primary query.
    direction : {"greater", "less"}
        Desired prediction-change direction for this query.
    gradient_kwargs_override, genetic_kwargs_override : dict, optional
        Per-query hyperparameter overrides merged on top of the SOC
        defaults. Lets the multi-query driver tune e.g. ``noise_level`` or
        ``query_deviation_clip`` for harder queries.
    """
    sys.path.insert(0, str(_SOC_CODE_DIR))
    import tensorflow as tf  # type: ignore
    import keras

    from data.loaders import load_battery_soc

    @keras.saving.register_keras_serializable(package="keras.metrics")
    def mae(y_true, y_pred):
        return tf.keras.losses.MAE(y_true, y_pred)

    # MeanSOCModel is defined inline in use_cases/battery_soc/code/test.py.
    # Re-defining it here is cheaper than importing test.py (which has heavy
    # side effects via the KG export module). The wrapper is tiny.
    class MeanSOCModel:
        def __init__(self, keras_model):
            self._model = keras_model

        def __call__(self, x):
            preds = self._model(x)
            preds = tf.reshape(preds, (tf.shape(preds)[0], -1))
            return tf.reduce_mean(preds, axis=-1, keepdims=True)

    data = load_battery_soc(
        _SOC_USE_CASE_DIR / "data",
        n_steps_in=100,
        n_steps_out=25,
    )
    x_train, x_test = data["x_train"], data["x_test"]
    X1 = np.concatenate([x_train, x_test], axis=0).astype(np.float32)

    model_path = _SOC_USE_CASE_DIR / "models" / "soc_simple_prediction1.h5"
    keras_model = tf.keras.models.load_model(
        model_path, custom_objects={"mae": mae}, compile=False,
    )
    model = MeanSOCModel(keras_model)

    if query_idx >= len(X1):
        raise IndexError(f"query_idx={query_idx} out of range for X1 (size {len(X1)})")
    query_instance = X1[query_idx].astype(np.float32)

    # Reference population — use the full first-700 windows, matching the use
    # case (use_cases/battery_soc/code/test.py population_seed = X1[:700]).
    # Subsampling to 200 stripped out too many low-SOC seed windows, collapsing
    # the population-based genetic/NSGA-II to ~1 CF on "less" queries like qi690
    # (only ~90/700 windows sit below its target). SOC sequences are short
    # (T=100, F=3), so CFEvaluator stays cheap even at N=700; the 200 cap is only
    # needed for SOH's T=37500 sequences.
    reference_population = _subsample_population(X1[: min(700, len(X1))], 700, seed=seed)

    # Second query: nearest neighbour to query_instance, excluding itself.
    pool_without_q = np.delete(X1, query_idx, axis=0)
    query_instance_2 = _nearest_neighbor(query_instance, pool_without_q)

    problem_config = ProblemConfig(
        problem_type=ProblemType.REGRESSION, direction=direction,
        # Valid only when mean SOC shifts by >= 0.10 in the desired direction —
        # same "meaningful change" criterion as the use-case run (otherwise a
        # trivial ~0.002 nudge would count as valid).
        min_change=0.1,
    )

    original_pred = _pred_scalar(model, query_instance)
    original_pred_2 = _pred_scalar(model, query_instance_2)

    # Native Guide pool — use a smaller slice for speed; reuse cached predictions.
    nun_pool_X = X1[: min(400, len(X1))]
    nun_pool_y = np.asarray(model(nun_pool_X)).astype(np.float32)

    # Comte target_output must be a scalar matching MeanSOCModel's output
    # AND clearly past the query in the desired direction; otherwise the GA
    # pushes the mean SOC in the wrong direction and 0 CFs are valid.
    _bump = 0.10 if direction == "greater" else -0.10
    target_output = np.array([float(original_pred) + _bump], dtype=np.float32)
    target_output_2 = np.array([float(original_pred_2) + _bump], dtype=np.float32)

    # Validator factory — recreated per call so the underlying owlready World stays clean.
    datasheet_path = _SOC_USE_CASE_DIR / "config" / "cell_datasheet.yaml"
    owl_file = ROOT / "Data" / "Ontologies" / "Energetic" / "battery_xai_ontology.owl"
    denorm_fn = data["denorm_fn"]

    # Default gradient voltage clamp — mirrors use_cases/battery_soc/code/test.py
    # (_compute_gradient_feature_bounds). Query 477 is a fully-charged cell at the
    # 3.6 V charge cutoff, so the std_floor kicks pushed CF voltage above it and
    # tripped the ontology Family-B voltage rule. Clamping the Voltage channel to
    # the datasheet [discharge, charge] window keeps every CF datasheet-conformant.
    _ds_for_bounds = CellDatasheet.from_yaml(datasheet_path)
    _vz0 = np.zeros((100, 3), dtype=np.float32)
    _vz1 = np.ones((100, 3), dtype=np.float32)
    _v_lo_phys = float(np.asarray(denorm_fn(_vz0))[:, 1].mean())
    _v_hi_phys = float(np.asarray(denorm_fn(_vz1))[:, 1].mean())
    def _to_norm_v(phys):
        return (float(phys) - _v_lo_phys) / (_v_hi_phys - _v_lo_phys)
    _voltage_bounds = {
        1: (_to_norm_v(_ds_for_bounds.discharge_cutoff_v),
            _to_norm_v(_ds_for_bounds.charge_cutoff_v)),
    }
    # Per-query override (if any) wins per feature key.
    merged_feature_bounds = dict(_voltage_bounds)
    if feature_bounds_override:
        merged_feature_bounds.update(feature_bounds_override)
    # CFs must now move mean SOC by >= 0.10 (problem_config.min_change) to be
    # valid, so a valid CF's validity score (the prediction delta) is >= 0.10
    # and clears the Family-A floor comfortably; the low 0.001 floor is kept
    # only as a harmless safety net.
    thresholds = {
        "validity": 0.001, "proximity": 5.0, "sparsity": 3.0,
        "actionability": 1.0, "plausibility": 0.2,
    }

    def _validator_factory():
        ds = CellDatasheet.from_yaml(datasheet_path)
        return OntologyValidator(
            owl_file=owl_file,
            datasheet=ds,
            thresholds=thresholds,
            target_kind="SOC",
            denorm_fn=denorm_fn,
        )

    return UseCaseAdapter(
        name="battery_soc",
        denorm_fn=denorm_fn,
        datasheet_path=datasheet_path,
        query_instance=query_instance,
        query_instance_2=query_instance_2,
        reference_population=reference_population,
        model=model,
        raw_model=keras_model,
        problem_config=problem_config,
        permitted_features=[0, 1, 2],
        original_pred=original_pred,
        original_pred_2=original_pred_2,
        direction=direction,
        target_output=target_output,
        target_output_2=target_output_2,
        nun_pool_X=nun_pool_X,
        nun_pool_y=nun_pool_y,
        validator_factory=_validator_factory,
        feature_bounds=merged_feature_bounds,
        value_bounds=(0.0, 1.0),
        gradient_kwargs={
            # Default gradient kwargs for SOC — mirror use_cases/battery_soc/code/
            # test.py make_gradient. The old config (noise 0.05, smooth_sigma 4.0,
            # freq_cutoff 0.05, no std_floor) suppressed the step to ~0.0002 mean
            # SOC so every query returned 0 valid CFs; this config reaches the
            # min_change=0.10 move on all four queries (std_floor=0.1 revives flat
            # channels like 477's near-constant voltage). Per-query overrides (via
            # ``gradient_kwargs_override``) still merge on top.
            "noise_level": 0.35, "max_iterations": 200, "smooth": True,
            "use_frequency_domain": True, "freq_cutoff": 0.15,
            "smooth_sigma": 1.5, "n_inner_steps": 10, "shape_blend": 0.05,
            "trend_align_beta": 0.3, "sparsity_lambda": 0.0,
            "step_delta_clip": 0.5, "structured_noise_weight": 0.3,
            "query_deviation_clip": 0.6, "std_floor": 0.1,
            **(gradient_kwargs_override or {}),
        },
        genetic_kwargs={
            "max_iterations": 200, "query_deviation_clip": 0.1,
            "min_shape_score": 0.4, "weights": [0.5, 0.5, 0.1, 0.5],
            **(genetic_kwargs_override or {}),
        },
    )


# ---------------------------------------------------------------------------
# battery_soh
# ---------------------------------------------------------------------------


_SOH_USE_CASE_DIR = ROOT / "use_cases" / "battery_soh"
_SOH_CODE_DIR = _SOH_USE_CASE_DIR / "code"
# SOH fraction below which a battery window is "at-risk" — the benchmark picks
# its query just below this (recoverable band). Mirrors use_cases/battery_soh.
SOH_AT_RISK_THRESHOLD = 0.88
# Minimum share of recorded (non-padded) steps for a window to be a query.
MIN_REAL_FRACTION = 0.5


def make_soh_adapter(
    arch: str = "encoderlstm",
    config: str = "1_1",
    cell_paths: Optional[List[Path]] = None,
    seed: int = 42,
    gradient_kwargs_override: Optional[dict] = None,
    feature_bounds_override: Optional[dict] = None,
    ontology_thresholds_override: Optional[dict] = None,
    datasheet_overrides: Optional[dict] = None,
    permitted_features_override: Optional[List[int]] = None,
) -> UseCaseAdapter:
    """Build the adapter for the battery_soh use case (encoderlstm + 1_1 by default).

    Parameters
    ----------
    arch : str
        Model architecture (default ``"encoderlstm"``).
    config : {"1_1", "25_25", ...}
        Input/output cycle config; selects the matching model in
        ``use_cases/battery_soh/models/<Arch>/<arch>_<config>/``.
    cell_paths : list[Path], optional
        H5 cell files to load. When ``None`` the loader auto-discovers all
        cells; pass a single-cell list to target one specific cell.
    gradient_kwargs_override : dict, optional
        Per-call gradient hyperparameter overrides (e.g. ``std_floor``,
        ``noise_level``) merged on top of the SOH defaults.
    feature_bounds_override : dict, optional
        Per-feature normalised-space clamps, e.g. ``{1: (0.0, 0.99)}`` to keep
        voltage below the 3.6 V datasheet cutoff.
    ontology_thresholds_override : dict, optional
        Family-A threshold overrides (e.g. ``{"validity": 0.001}``).
    datasheet_overrides : dict, optional
        Fields to mutate on the loaded ``CellDatasheet`` (e.g.
        ``{"charge_cutoff_v": 3.65, "max_charge_current": 12.0}``). Used to
        widen the ontology Family-B envelope on fast-charge cells whose
        protocol exceeds the rated datasheet values.
    """
    sys.path.insert(0, str(_SOH_CODE_DIR))

    from soh_loader import load_fixed_window_data, load_fixed_window_model
    from soh_wrapper import FixedWindowSOHModel

    data = load_fixed_window_data(config, cell_paths=cell_paths)
    x_test = data["x_test"]

    raw_model, output_key = load_fixed_window_model(arch, config)
    is_pytorch = arch.lower() in ("gru", "snn")
    is_snn = arch.lower() == "snn"
    in_steps, _ = (int(x) for x in config.split("_"))
    input_shape = (in_steps * 1500, 3)
    model = FixedWindowSOHModel(
        model=raw_model,
        output_key=output_key or "dense_2",
        is_pytorch=is_pytorch,
        is_snn=is_snn,
        input_shape_3d=input_shape,
    )

    # Windows are chronological: the FIRST windows are early-life (healthy,
    # SOH ~0.99) and the degraded at-risk windows appear LATER. Scoring a
    # contiguous prefix (x_test[:200]) lands the query on a near-ceiling
    # window with NO headroom to improve — the methods then can't raise SOH at
    # all (especially ontology, which forbids large changes). Instead sample
    # evenly across the whole dataset so late-life low-SOH windows are scored.
    # Mirrors use_cases/battery_soh/code/test.py.
    SCORE_LIMIT = min(200, len(x_test))
    if SCORE_LIMIT < len(x_test):
        score_idx = np.unique(
            np.linspace(0, len(x_test) - 1, SCORE_LIMIT).round().astype(int))
    else:
        score_idx = np.arange(len(x_test))
    x_score = x_test[score_idx]
    scores = []
    for i in range(0, len(x_score), 64):
        scores.append(np.asarray(model(x_score[i : i + 64])).flatten())
    scores = np.concatenate(scores)   # aligned with score_idx / x_score

    # Pick the query from the "recoverable band": the window with the highest
    # SOH that is still below the at-risk threshold. It has real headroom to
    # improve yet needs only a small, physically-plausible change, so a CF can
    # satisfy the ontology's proximity + physical-law rules. Falls back to the
    # lowest-SOH scored window when this cell never drops below the threshold.
    # Only windows whose charge segment is mostly recorded are eligible: a
    # window that is mostly zero padding (an empty or truncated charge record)
    # has nothing to explain, and a counterfactual on it can only edit padding.
    real_frac = np.zeros(len(x_score))
    for i_w, w in enumerate(x_score):
        m_w = _soh_pad_mask(w, data["denorm_fn"])
        real_frac[i_w] = float(m_w.mean()) if m_w is not None else 0.0
    eligible = real_frac >= MIN_REAL_FRACTION
    if not eligible.any():
        raise ValueError("no SOH window with enough recorded charge steps")
    below = np.where((scores < SOH_AT_RISK_THRESHOLD) & eligible)[0]
    if len(below):
        local = int(below[np.argmax(scores[below])])
    else:
        cand = np.where(eligible)[0]
        local = int(cand[np.argmin(scores[cand])])
    qi_idx = int(score_idx[local])
    query_instance = x_test[qi_idx].astype(np.float32).copy()

    # Reference pool — subsample of the life-spanning scored windows (so it
    # includes degraded windows near the query, not only healthy early-life
    # ones). CFEvaluator on 37500-step sequences is heavy, so cap at 50.
    reference_population = _subsample_population(x_score, 50, seed=seed)

    # Second query: nearest neighbour among scored windows excluding the chosen one.
    keep = eligible.copy()
    keep[local] = False
    pool_without_q = x_score[keep]
    query_instance_2 = _nearest_neighbor(query_instance, pool_without_q)

    direction = "greater"
    problem_config = ProblemConfig(
        problem_type=ProblemType.REGRESSION, direction=direction,
    )
    original_pred = _pred_scalar(model, query_instance)
    original_pred_2 = _pred_scalar(model, query_instance_2)

    # Native-Guide pool = the life-spanning scored windows (so ab-cf / comte-ga
    # can graft from windows with varied SOH, including ones healthier than the
    # degraded query). Reuse the predictions already computed above.
    nun_pool_X = x_score
    nun_pool_y = scores.astype(np.float32)

    full_pred_q = _pred_full(model, query_instance)
    full_pred_q2 = _pred_full(model, query_instance_2)
    target_output = full_pred_q * 1.1 + 1e-3
    target_output_2 = full_pred_q2 * 1.1 + 1e-3

    datasheet_path = _SOH_USE_CASE_DIR / "config" / "cell_datasheet.yaml"
    owl_file = ROOT / "Data" / "Ontologies" / "Energetic" / "battery_xai_ontology.owl"
    denorm_fn = data["denorm_fn"]
    # Ontology validator thresholds. Mirrors use_cases/battery_soh
    # ONTOLOGY_CF_THRESHOLDS: a loose proximity (0.5) so a physically realistic
    # CF isn't rejected for moving, and a low validity floor (0.005) so the
    # tiny SOH flips on near-ceiling cells still register. Per-cell overrides
    # (run_soh_cells PER_CELL_OVERRIDES) may push validity lower still.
    thresholds = {
        "validity": 0.005, "proximity": 0.5, "sparsity": 3.0,
        "actionability": 1.0, "plausibility": 0.5,
        **(ontology_thresholds_override or {}),
    }

    def _validator_factory():
        ds = CellDatasheet.from_yaml(datasheet_path)
        # Apply per-cell datasheet field overrides so the Family-B envelope
        # can be widened on cells whose actual protocol exceeds the rated
        # datasheet values (e.g. fast-charge cells with current up to 9.3 A).
        if datasheet_overrides:
            for field, value in datasheet_overrides.items():
                if hasattr(ds, field):
                    setattr(ds, field, value)
        return OntologyValidator(
            owl_file=owl_file,
            datasheet=ds,
            thresholds=thresholds,
            target_kind="SOH",
            denorm_fn=denorm_fn,
        )

    return UseCaseAdapter(
        name="battery_soh",
        denorm_fn=denorm_fn,
        datasheet_path=datasheet_path,
        query_instance=query_instance,
        query_instance_2=query_instance_2,
        reference_population=reference_population,
        model=model,
        raw_model=raw_model,
        problem_config=problem_config,
        permitted_features=permitted_features_override or [0, 1, 2],
        original_pred=original_pred,
        original_pred_2=original_pred_2,
        direction=direction,
        target_output=target_output,
        target_output_2=target_output_2,
        nun_pool_X=nun_pool_X,
        nun_pool_y=nun_pool_y,
        validator_factory=_validator_factory,
        feature_bounds=feature_bounds_override,
        value_bounds=(0.0, 1.0),
        # Real-steps masks (Voltage>0.05 V) so the benchmark distance metrics
        # ignore the zero-padded region the generators may write into.
        pad_mask=_soh_pad_mask(query_instance, denorm_fn),
        pad_mask_2=_soh_pad_mask(query_instance_2, denorm_fn),
        # Ontology-mode calibration ported from use_cases/battery_soh/code/test.py
        # (applied by methods.py only when use_ontology=True). The temperature
        # band is recomputed per query so q2 gets its own bound.
        ontology_feature_bounds_fn=lambda q: _soh_onto_temp_band(q, denorm_fn),
        # Config-aware permitted features for the genetic methods. The single
        # cycle trips the Voltage-window law when Voltage moves, so freeze
        # Voltage there ([Current, Temp]). The long multi-cycle window instead
        # trips the discharge-current law when Current moves, so freeze Current
        # there ([Voltage, Temp]). Gradient always keeps all channels (it can't
        # lift SOH without Voltage and its small moves don't trip those rules).
        ontology_permitted_genetic=[0, 2] if in_steps == 1 else [1, 2],
        ontology_permitted_gradient=[0, 1, 2],
        ontology_genetic_kwargs={
            "query_deviation_clip": 0.2 if in_steps == 1 else 1.0,
        },
        gradient_kwargs={
            # The SOH SavedModel can't be backpropped => numerical (per-feature,
            # broadcast) gradient. The old FFT+heavy-smoothing+shape-anchor
            # pipeline cancelled that gradient and produced 0 valid CFs; this
            # config (frequency domain OFF, light smoothing, no sparsity/shape
            # anchor, roomier clips) actually moves SOH in the desired direction.
            # Mirrors use_cases/battery_soh/code/test.py make_gradient.
            # max_iterations=200 matches use_cases/battery_soh/code/test.py
            # MAX_ITER_GRAD. Per-cell long-sequence overrides may lower this for
            # the heavy T=37500 cells (see run_soh_cells.py _long_seq_gradient).
            "noise_level": 0.5, "max_iterations": 200,
            "smooth": False, "use_frequency_domain": False,
            "sparsity_lambda": 0.0, "smooth_sigma": 5.0,
            "n_inner_steps": 3, "shape_blend": 0.0,
            "trend_align_beta": 0.1, "step_delta_clip": 0.2,
            "query_deviation_clip": 0.5, "structured_noise_weight": 0.3,
            **(gradient_kwargs_override or {}),
        },
        genetic_kwargs=dict(
            max_iterations=100, query_deviation_clip=1.0, min_shape_score=0.9,
            weights=[0.5, 0.5, 0.1, 0.5],
        ),
    )


# ---------------------------------------------------------------------------
# xquality
# ---------------------------------------------------------------------------


_XQ_USE_CASE_DIR = ROOT / "use_cases" / "xquality"
_XQ_CODE_DIR = _XQ_USE_CASE_DIR / "code"


def make_xquality_adapter(
    op_name: str = "OP120",
    seed: int = 42,
    gradient_kwargs_override: Optional[dict] = None,
    genetic_kwargs_override: Optional[dict] = None,
    feature_bounds_override: Optional[dict] = None,
    ontology_thresholds_override: Optional[dict] = None,
    permitted_features_override: Optional[List[int]] = None,
    op_spec_overrides: Optional[dict] = None,
) -> UseCaseAdapter:
    """Build the adapter for the xquality use case.

    Per-op overrides allow the multi-op driver to tune individual operations
    whose ontology constraints (anomaly-threshold, raw-vibration bounds,
    power-trend) are too tight for the default thresholds.
    """
    sys.path.insert(0, str(_XQ_CODE_DIR))

    from xquality_loader import (
        load_xquality_model,
        load_test_windows,
        make_denorm_fn,
        make_feature_bounds,
        windows_to_flat,
    )
    from xquality_wrapper import XqualityAnomalyModel, XqualityGradientCFGenerator
    from ontology.code.xquality_operation_spec import XqualityOperationSpec
    from ontology.code.xquality_ontology_validator import XqualityOntologyValidator

    XQUALITY_CODE = Path("E:/Xquality/Code")
    XQUALITY_MODELS = Path("E:/Xquality/Models")
    TEST_DATA_DIR = Path("D:/Xquality/Data/TestData")
    KNOWN_ANOMALOUS = ["Part 062", "Part 063"]
    MQPOM_OWL = ROOT / "ontology" / "owlFiles" / "mqpom.owl"
    DEFAULT_SPEC_FILE = _XQ_USE_CASE_DIR / "config" / "ontology_rules.yaml"

    model_data = load_xquality_model(XQUALITY_MODELS, op_name, XQUALITY_CODE)
    pytorch_model = model_data["pytorch_model"]
    preprocessor = model_data["preprocessor"]
    threshold = model_data["threshold"]
    feature_order = model_data["feature_order"]
    feature_names = model_data["feature_names"]

    model = XqualityAnomalyModel(pytorch_model, feature_order)
    denorm_fn = make_denorm_fn(preprocessor, feature_names)
    feature_bounds = make_feature_bounds(preprocessor, feature_names, feature_order)

    available = sorted(p for p in TEST_DATA_DIR.iterdir() if p.is_dir())
    available_names = {p.name for p in available}
    target_names = [n for n in KNOWN_ANOMALOUS if n in available_names]
    if not target_names:
        target_names = [p.name for p in available[:10]]
    target_dirs = [TEST_DATA_DIR / n for n in target_names]

    part_windows = load_test_windows(TEST_DATA_DIR, op_name, target_dirs, XQUALITY_CODE)
    if not part_windows:
        raise RuntimeError(f"No {op_name} data found in target parts")

    query_candidates = []
    all_flat_list = []
    for part_name, windows in part_windows.items():
        flat = windows_to_flat(windows, preprocessor, feature_order)
        scores = np.asarray(model(flat)).flatten()
        best_i = int(np.argmax(scores))
        all_flat_list.append(flat)
        query_candidates.append((float(scores[best_i]), flat[best_i]))

    query_candidates.sort(key=lambda x: x[0], reverse=True)
    orig_score, query_instance = query_candidates[0]
    query_instance = np.asarray(query_instance, dtype=np.float32)

    full_pool = np.concatenate(all_flat_list, axis=0).astype(np.float32)
    reference_population = _subsample_population(full_pool, 200, seed=seed)

    # Second query: second-highest-anomaly window if available, else nearest neighbour.
    if len(query_candidates) >= 2:
        query_instance_2 = np.asarray(query_candidates[1][1], dtype=np.float32)
    else:
        query_instance_2 = _nearest_neighbor(query_instance, full_pool)

    direction = "less"  # reduce reconstruction error
    problem_config = ProblemConfig(
        problem_type=ProblemType.REGRESSION, direction=direction,
        # Valid only when the anomaly score crosses BELOW the model threshold
        # (window flips ANOMALY->NORMAL) — same criterion as the use-case run.
        target=threshold,
    )
    original_pred = _pred_scalar(model, query_instance)
    original_pred_2 = _pred_scalar(model, query_instance_2)

    nun_pool_X = _subsample_population(full_pool, 200, seed=seed + 1)
    nun_pool_y = np.asarray(model(nun_pool_X)).astype(np.float32)

    # For "less" direction the Comte GA's target output is the query prediction scaled DOWN.
    full_pred_q = _pred_full(model, query_instance)
    full_pred_q2 = _pred_full(model, query_instance_2)
    target_output = (full_pred_q * 0.5).astype(np.float32)
    target_output_2 = (full_pred_q2 * 0.5).astype(np.float32)

    XQ_THRESHOLDS = {
        "validity": 0.01, "proximity": 8.0, "sparsity": 8.0,
        "actionability": 0.5, "plausibility": 0.35,
        **(ontology_thresholds_override or {}),
    }

    # Merge any per-op feature_bounds overrides on top of the RMS-non-negative
    # bounds derived from the preprocessor (keys are feature indices in the
    # flat (256, F) array).
    merged_feature_bounds = dict(feature_bounds or {})
    if feature_bounds_override:
        merged_feature_bounds.update(feature_bounds_override)

    def _validator_factory():
        if DEFAULT_SPEC_FILE.exists():
            op_spec = XqualityOperationSpec.from_yaml(
                path=DEFAULT_SPEC_FILE,
                op_name=op_name,
                fallback_threshold=threshold,
            )
        else:
            op_spec = XqualityOperationSpec.default(
                op_name=op_name, anomaly_threshold=threshold,
            )
        # Widen Family-B / anomaly-threshold envelopes per-op so the
        # ontology accepts CFs that would otherwise trip those rules.
        if op_spec_overrides:
            for field, value in op_spec_overrides.items():
                if hasattr(op_spec, field):
                    setattr(op_spec, field, value)
        return XqualityOntologyValidator(
            owl_file=MQPOM_OWL,
            operation_spec=op_spec,
            thresholds=XQ_THRESHOLDS,
            feature_order=feature_order,
            denorm_fn=denorm_fn,
        )

    return UseCaseAdapter(
        name="xquality",
        query_instance=query_instance,
        query_instance_2=query_instance_2,
        reference_population=reference_population,
        model=model,
        raw_model=pytorch_model,
        problem_config=problem_config,
        permitted_features=permitted_features_override or list(range(len(feature_names))),
        original_pred=original_pred,
        original_pred_2=original_pred_2,
        direction=direction,
        target_output=target_output,
        target_output_2=target_output_2,
        nun_pool_X=nun_pool_X,
        nun_pool_y=nun_pool_y,
        validator_factory=_validator_factory,
        feature_bounds=merged_feature_bounds or None,
        value_bounds=None,
        gradient_kwargs={
            # Directed-descent config that actually crosses the anomaly
            # threshold (mirrors use_cases/xquality/code/test.py make_gradient):
            # many inner steps per outer iteration, no query-deviation clip, and
            # the shape-smoothing machinery off so the descent isn't throttled.
            "noise_level": 0.3, "max_iterations": 200,
            "smooth": False, "use_frequency_domain": False,
            "smooth_sigma": 0.5, "sparsity_lambda": 0.0,
            "n_inner_steps": 150, "step_delta_clip": 0.5,
            "query_deviation_clip": 0.0, "structured_noise_weight": 0.15,
            # Use-case make_gradient sets shape_blend=0.0 (the shape anchor
            # throttles the directed descent that crosses the anomaly threshold).
            # Omitting it here would fall back to the generator default 0.1.
            "shape_blend": 0.0,
            **(gradient_kwargs_override or {}),
        },
        genetic_kwargs={
            "max_iterations": 500, "weights": [0.5, 0.5, 0.1, 0.5],
            **(genetic_kwargs_override or {}),
        },
        gradient_class=XqualityGradientCFGenerator,
    )


# ---------------------------------------------------------------------------
# Dispatch
# ---------------------------------------------------------------------------


_ADAPTER_FACTORIES = {
    "battery_soc": make_soc_adapter,
    "battery_soh": make_soh_adapter,
    "xquality":    make_xquality_adapter,
}


def make_adapter(use_case: str, **kwargs) -> UseCaseAdapter:
    if use_case not in _ADAPTER_FACTORIES:
        from benchmarks.adapters_revision import FACTORIES as _REV
        _ADAPTER_FACTORIES.update(_REV)
    if use_case not in _ADAPTER_FACTORIES:
        raise ValueError(
            f"Unknown use case '{use_case}'. Choose from: {list(_ADAPTER_FACTORIES)}"
        )
    return _ADAPTER_FACTORIES[use_case](**kwargs)
