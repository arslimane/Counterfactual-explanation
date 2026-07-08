"""
Use Case: Battery State-of-Charge -- Time Series Regression
===========================================================

Dataset    : use_cases/battery_soc/data/  (Im.npy, Vm.npy, Tm.npy, SOCm.npy, ...)
Model      : use_cases/battery_soc/models/soc_simple_prediction1.h5
Task       : Regression -- predict 25 future SOC values from 100 time steps
Data shape : (N, 100, 3) -> (N, 25)
Features   : Current (I), Voltage (V), Temperature (T)
Direction  : "greater" (find CFs that predict higher SOC = better charge)

Usage
-----
    python use_cases/battery_soc/code/test.py
    python use_cases/battery_soc/code/test.py --method genetic
    python use_cases/battery_soc/code/test.py --method nsga2
    python use_cases/battery_soc/code/test.py --method gradient
"""

import argparse
import sys
import time
from pathlib import Path

ROOT         = Path(__file__).resolve().parent.parent.parent.parent
USE_CASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import numpy as np
import tensorflow as tf  # type: ignore

from core.counterfactual import CounterfactualSet
from core.problem import ProblemConfig, ProblemType
from core.metrics import CFEvaluator
from data.loaders import load_battery_soc
from generation.genetic import GeneticCFGenerator
from generation.gradient import GradientCFGenerator
from ontology.code.run_logger import RunLogger
from visualization.visualizer import CFVisualizer


# -- Configuration -------------------------------------------------------

BATTERY_DIR = USE_CASE_DIR / "data"
MODEL_PATH  = USE_CASE_DIR / "models" / "soc_simple_prediction1.h5"

N_STEPS_IN  = 100
N_STEPS_OUT = 25

# Query indices; direction varies per notebook
QUERY_INDICES = [0, 130, 477, 690]
_DIRECTION_MAP = {0: "greater", 130: "greater", 477: "less", 690: "less"}


#QUERY_INDICES = [130]
#_DIRECTION_MAP = {130: "greater"}

TOTAL_CFS      = 20
MAX_ITER_GEN   = 500
MAX_ITER_GRAD  = 200
DEFAULT_METHOD = "all"
QUERY_DEVIATION_CLIP = 0.1
MIN_SHAPE_SCORE = 0.4

# Top-up loop: keep generating until we have TOTAL_CFS realistic/valid CFs.
MAX_TOPUP_ITER = 50   # hard cap on outer retries (both ontology and plain)
STALL_PATIENCE = 10    # stop if this many consecutive iters add zero new CFs

# Thresholds applied by SWRL Family-A rules (via OntologyValidator).
# validity / actionability / plausibility are floors (higher = better);
# proximity / sparsity are ceilings (lower = better) — "lenient" raises the
# ceilings and lowers the floors, "strict" tightens both.
DEFAULT_CF_THRESHOLDS = {
    "validity":      0.5,
    "proximity":     2.0,
    "sparsity":      3.0,
    "actionability": 0.5,
    "plausibility":  0.5,
}

LENIENT_CF_THRESHOLDS = {
    "validity":      0.01,
    "proximity":     5.0,
    "sparsity":      3.0,
    "actionability": 1.0,
    "plausibility":  0.2,
}

THRESHOLD_PRESETS = {
    "lenient": LENIENT_CF_THRESHOLDS,
    "strict":  DEFAULT_CF_THRESHOLDS,
}


# -- Mean SOC wrapper ----------------------------------------------------

class MeanSOCModel:
    """Wraps the LSTM SOC model (output: 25 steps) to return mean SOC scalar."""

    def __init__(self, keras_model):
        self._model = keras_model

    def __call__(self, x):
        preds = self._model(x)
        preds = tf.reshape(preds, (tf.shape(preds)[0], -1))
        return tf.reduce_mean(preds, axis=-1, keepdims=True)   # (N, 1)

    @property
    def input_shape(self):
        return self._model.input_shape

    @property
    def output_shape(self):
        return (None, 1)


# -- Generator factories -------------------------------------------------

def make_genetic_geno(model, problem_config):
    # Current (feature 0) is the dominant lever for SOC. Freezing it
    # (permitted_features=[1, 2]) made some queries unsolvable — e.g. query
    # 690 (direction "less") cannot drop mean SOC by min_change=0.10 from V/T
    # alone, so genetic returned 0 CFs while NSGA-II (which moves [0,1,2])
    # found 20. Permit all three channels so the search has the needed DOF.
    return ("genetic", GeneticCFGenerator(
        model=model, problem_config=problem_config, total_cfs=TOTAL_CFS,
        permitted_features=[0, 1, 2],
        query_deviation_clip=QUERY_DEVIATION_CLIP,
        min_shape_score=MIN_SHAPE_SCORE,
        selection_method="GENO-TOPSIS", weights=[0.5, 0.5, 0.1, 0.5],
        max_iterations=MAX_ITER_GEN,
    ))


def make_nsga2(model, problem_config):
    return ("nsga2", GeneticCFGenerator(
        model=model, problem_config=problem_config, total_cfs=TOTAL_CFS,
        permitted_features=[0, 1, 2],
        query_deviation_clip=QUERY_DEVIATION_CLIP,
        min_shape_score=MIN_SHAPE_SCORE,
        selection_method="NSGA-II", weights=[0.5, 0.5, 0.1, 0.5],
        max_iterations=MAX_ITER_GEN,
    ))


# Per-feature clip applied to the GRADIENT generator only, in normalised space.
# Set by `_compute_gradient_feature_bounds` once the datasheet + denorm_fn are
# loaded. Keeps the gradient's voltage channel inside the datasheet window so its
# CFs don't trip the ontology Family-B voltage rules (see make_gradient comment).
GRADIENT_FEATURE_BOUNDS = None


def _norm_from_physical(denorm_fn, feature_idx, n_features, phys_value,
                        n_steps=N_STEPS_IN):
    """Invert a linear (min-max) per-feature denorm_fn at one physical value.

    denorm_fn maps normalised (T, F) -> physical (T, F) linearly per feature,
    so two probe points (all-0 and all-1) recover the per-feature line.
    """
    z0 = np.zeros((n_steps, n_features), dtype=np.float32)
    z1 = np.ones((n_steps, n_features), dtype=np.float32)
    lo = float(np.asarray(denorm_fn(z0))[:, feature_idx].mean())
    hi = float(np.asarray(denorm_fn(z1))[:, feature_idx].mean())
    return (float(phys_value) - lo) / (hi - lo)


def _compute_gradient_feature_bounds(denorm_fn, feature_names, datasheet):
    """Normalised voltage window [discharge_cutoff, charge_cutoff] for gradient.

    Query 477 is a fully-charged cell sitting at the 3.6 V charge cutoff, so the
    std_floor=0.1 fix (large kicks on the near-flat voltage channel) pushed CF
    voltage above 3.6 V — every CF tripped `isVoltageUpperLimitRespected`
    (NotConformToDatasheet) and the ontology returned 0 realistic CFs. Clipping
    the voltage channel to the datasheet window lets the gradient lower voltage
    (consistent with decreasing SOC) without ever exceeding the charge cutoff.
    """
    if "Voltage" not in feature_names:
        return None
    vi = feature_names.index("Voltage")
    n = len(feature_names)
    v_hi = _norm_from_physical(denorm_fn, vi, n, datasheet.charge_cutoff_v)
    v_lo = _norm_from_physical(denorm_fn, vi, n, datasheet.discharge_cutoff_v)
    return {vi: (v_lo, v_hi)}


def make_gradient(model, problem_config):
    # The previous envelope (noise_level=0.05, smooth_sigma=4.0, freq_cutoff=0.05,
    # query_deviation_clip=0.20, step_delta_clip=0.10) suppressed the descent step
    # to ~0.0002 of mean SOC for every query — far below the min_change=0.10 needed
    # for validity — so gradient returned 0 CFs across the whole use case (query 690
    # was just where it was noticed). The dominant cause was an under-powered step:
    # heavy Gaussian smoothing + an aggressive low-pass FFT + a tight query clip all
    # stacked on a tiny noise_level. Each coherence knob is individually tolerable;
    # what matters is keeping the step magnitude high. noise_level=0.35 with a
    # 10-step inner loop reaches the 0.10 move on queries 0/130/690.
    #
    # std_floor + structured_noise_weight fix query 477 (mean SOC ~0.998, "less").
    # Its input window is nearly constant on every channel (Voltage std ~2.6e-5 — a
    # fully-charged cell holding voltage). The step is delta ~ noise_scale * std * grad,
    # so the tiny per-feature std collapsed it to ~0 regardless of noise_level, AND the
    # near-saturated model gives a ~0 gradient. std_floor=0.1 keeps the perturbation
    # alive on flat channels; structured_noise_weight=0.3 supplies the exploration the
    # dead gradient can't. With both, all four queries reach 20 valid CFs (shape 0.73
    # for 477, ~0.84 for the rest). std_floor=0.05 is too low for 477's voltage channel.
    return ("gradient", GradientCFGenerator(
        model=model, problem_config=problem_config, total_cfs=TOTAL_CFS,
        permitted_features=[0, 1, 2],
        noise_level=0.35,
        max_iterations=MAX_ITER_GRAD,
        smooth=True,
        use_frequency_domain=True,
        freq_cutoff=0.15,
        smooth_sigma=1.5,
        n_inner_steps=10,
        shape_blend=0.05,
        trend_align_beta=0.3,
        sparsity_lambda=0.0,
        step_delta_clip=0.5,
        structured_noise_weight=0.3,
        query_deviation_clip=0.6,
        std_floor=0.1,
        # Keep the voltage channel inside the datasheet [discharge, charge] window
        # so std_floor's large kicks can't push CF voltage past the 3.6 V charge
        # cutoff (fixes query 477 under --use-ontology). None when unset (plain runs
        # before bounds are computed behave exactly as before).
        feature_bounds=GRADIENT_FEATURE_BOUNDS,
    ))


def build_generators(method: str, model, problem_config) -> list:
    factories = {
        "genetic":  [make_genetic_geno],
        "nsga2":    [make_nsga2],
        "gradient": [make_gradient],
        "all":      [make_genetic_geno, make_nsga2, make_gradient],
    }
    if method not in factories:
        raise ValueError(f"Unknown method '{method}'. Choose from: {list(factories)}")
    return [f(model, problem_config) for f in factories[method]]


# -- Plain-path top-up helpers ------------------------------------------
# Mirror the OntologyRefiner logic: genetic augments, gradient replaces.

def _next_population(generator, initial_population, pool_stack):
    """Return the seed population for the next generate() call."""
    if pool_stack is None:
        return initial_population
    if isinstance(generator, GradientCFGenerator):
        return pool_stack
    # GeneticCFGenerator (GENO-TOPSIS / NSGA-II): augment.
    if initial_population is None:
        return pool_stack
    return np.concatenate([initial_population, pool_stack], axis=0)


def _topup_generate_plain(generator, query_instance, initial_population,
                          target, max_iter, stall_patience, uses_pop):
    """Call generator.generate() repeatedly until `target` valid CFs are
    collected, max_iter is reached, or no new CFs are added for
    `stall_patience` consecutive iterations.

    Returns (pool_list, n_iter, stop_reason, total_gen_seconds).
    """
    pool: list = []
    pool_keys: set = set()
    population = initial_population if uses_pop else None
    stop_reason = "max_iter"
    stall_count = 0
    total_gen_seconds = 0.0
    n_iter = 0

    for outer in range(max_iter):
        n_iter = outer + 1
        gen_start = time.perf_counter()
        cf_set = generator.generate(
            query_instance=query_instance,
            initial_population=population if uses_pop else None,
        )
        total_gen_seconds += time.perf_counter() - gen_start

        valid = cf_set.filter_valid()
        added = 0
        for cf in valid:
            key = cf.data.tobytes()
            if key not in pool_keys:
                pool_keys.add(key)
                pool.append(cf)
                added += 1

        print(f"    [topup] iter {n_iter}: {len(valid)} valid, "
              f"+{added} new, pool={len(pool)}/{target}")

        if len(pool) >= target:
            stop_reason = "reached_target"
            break

        if added == 0:
            stall_count += 1
            if stall_count >= stall_patience:
                stop_reason = "no_valid" if not pool else "stalled"
                print(f"    [topup] stalled ({stall_count} iters "
                      f"with no new CFs) — stopping.")
                break
        else:
            stall_count = 0

        pool_stack = (
            np.stack([cf.data for cf in pool], axis=0).astype(np.float32)
            if pool else None
        )
        if uses_pop:
            population = _next_population(generator, initial_population, pool_stack)

    pool.sort(key=lambda c: c.fitness)
    return pool[:target], n_iter, stop_reason, total_gen_seconds


# -- Main ----------------------------------------------------------------

def main(
    method: str = DEFAULT_METHOD,
    use_ontology: bool = False,
    cell_spec: Path = None,
    max_outer_iter: int = MAX_TOPUP_ITER,
    thresholds_preset: str = "lenient",
):
    log_tag = f"soc_{method}_{'onto' if use_ontology else 'plain'}"
    results_root = USE_CASE_DIR / "results"
    with RunLogger(results_root, tag=log_tag) as log:
        _main_body(method, use_ontology, cell_spec, max_outer_iter, thresholds_preset, log)


def _main_body(method, use_ontology, cell_spec, max_outer_iter, thresholds_preset, log):
    print("=" * 60)
    print("USE CASE: Battery SOC -- Time Series Regression")
    print(f"          Method: {method}  Ontology: {use_ontology}")
    print("=" * 60)

    active_thresholds = THRESHOLD_PRESETS[thresholds_preset]
    print(f"  Thresholds preset: {thresholds_preset}")
    print(f"  Top-up loop: max_iter={max_outer_iter}  stall_patience={STALL_PATIENCE}")

    # Always load datasheet + OWL — the KG export (PoC) runs on every
    # invocation so we have a queryable graph regardless of --use-ontology.
    from ontology.code.cell_datasheet import CellDatasheet
    spec_path = cell_spec or (USE_CASE_DIR / "config" / "cell_datasheet.yaml")
    if not Path(spec_path).exists():
        raise FileNotFoundError(
            f"Cell datasheet not found: {spec_path}. "
            "Provide --cell-spec or create the YAML."
        )
    datasheet = CellDatasheet.from_yaml(Path(spec_path))
    owl_file = (
        ROOT / "Data" / "Ontologies" / "Energetic"
        / "battery_xai_ontology.owl"
    )
    print(f"  [datasheet] {datasheet.name}")
    print(f"  [OWL file]  {owl_file}")
    log.log_block("run_config", {
        "use_case": "battery_soc",
        "method": method,
        "use_ontology": use_ontology,
        "max_outer_iter": max_outer_iter,
        "stall_patience": STALL_PATIENCE,
        "total_cfs": TOTAL_CFS,
        "cell_spec_path": str(spec_path),
        "owl_file": str(owl_file),
        "thresholds_preset": thresholds_preset,
        "thresholds": active_thresholds,
        "datasheet": datasheet.__dict__,
    })

    np.random.seed(42)

    print("\n[1/3] Loading dataset and model...")
    data = load_battery_soc(BATTERY_DIR, n_steps_in=N_STEPS_IN, n_steps_out=N_STEPS_OUT)
    x_train, x_test = data["x_train"], data["x_test"]
    print(f"  x_train: {x_train.shape}  x_test: {x_test.shape}")
    X1 = np.concatenate([x_train, x_test], axis=0)
    print(f"  Total windows: {X1.shape[0]}")

    # Bound the gradient's voltage channel to the datasheet window so its CFs
    # stay datasheet-conformant under --use-ontology (see make_gradient).
    global GRADIENT_FEATURE_BOUNDS
    GRADIENT_FEATURE_BOUNDS = _compute_gradient_feature_bounds(
        data["denorm_fn"], data["feature_names"], datasheet,
    )
    print(f"  Gradient feature bounds (normalised): {GRADIENT_FEATURE_BOUNDS}")

    if "time_train" in data and "time_test" in data:
        T_in_all = np.concatenate([data["time_train"], data["time_test"]], axis=0)
        T_out_all = np.concatenate(
            [data["time_out_train"], data["time_out_test"]], axis=0
        )
        print(f"  time axis loaded: {T_in_all.shape} (input)  "
              f"{T_out_all.shape} (output)")
    else:
        T_in_all = T_out_all = None
        print("  [warn] timem.npy missing — visualisations will use step indices.")

    # Register 'mae' before loading so Keras 3 can resolve it during
    # compile-config deserialization (happens even with compile=False).
    import keras
    @keras.saving.register_keras_serializable(package="keras.metrics")
    def mae(y_true, y_pred):
        return tf.keras.losses.MAE(y_true, y_pred)

    keras_model = tf.keras.models.load_model(
        MODEL_PATH,
        custom_objects={"mae": mae},
        compile=False,
    )
    model = MeanSOCModel(keras_model)
    print(f"  Keras model: {keras_model.input_shape} -> {keras_model.output_shape}")

    population_seed = X1[0:min(700, len(X1))]

    print("\n[2/3] Generating counterfactuals...")
    for qi_idx in QUERY_INDICES:
        
        if qi_idx >= len(X1):
            print(f"\n  Skipping {qi_idx} (out of range).")
            continue

        direction = _DIRECTION_MAP.get(qi_idx, "greater")
        problem_config = ProblemConfig(
            problem_type=ProblemType.REGRESSION,
            direction=direction,
            # Require a meaningful shift in mean SOC (>= 0.10) for a CF to count
            # as valid — otherwise the optimizer settles for a trivial nudge.
            min_change=0.1,
        )

        query_instance = X1[qi_idx]
        raw_pred = keras_model(np.expand_dims(query_instance, 0)).numpy().squeeze()
        mean_soc = float(raw_pred.mean())
        print(f"\n  Query {qi_idx}: mean_SOC={mean_soc:.4f}  direction={direction}")

        generators = build_generators(method, model, problem_config)

        for method_slug, generator in generators:
            print(f"\n  [{method_slug.upper()}]")
            uses_pop = not isinstance(generator, GradientCFGenerator)
            if use_ontology:
                from ontology.code.ontology_validator import OntologyValidator
                from ontology.code.ontology_refiner import OntologyRefiner
                validator = OntologyValidator(
                    owl_file=owl_file,
                    datasheet=datasheet,
                    thresholds=active_thresholds,
                    target_kind="SOC",
                    denorm_fn=data["denorm_fn"],
                )
                refiner = OntologyRefiner(
                    generator=generator,
                    validator=validator,
                    max_outer_iter=max_outer_iter,
                    stall_patience=STALL_PATIENCE,
                )
                cf_set = refiner.refine(
                    query_instance=query_instance,
                    initial_population=population_seed if uses_pop else None,
                    original_pred=mean_soc,
                )
                refiner.run_metrics.query_id = f"qi{qi_idx}_{direction}"
                refiner.run_metrics.method = method_slug
                print(" ", refiner.run_metrics.summary_line())
                log.log_block(
                    f"metrics qi{qi_idx}_{direction}_{method_slug}",
                    refiner.run_metrics,
                )
                valid = cf_set.filter_valid()
            else:
                pool, n_iter, stop_reason, gen_seconds = _topup_generate_plain(
                    generator=generator,
                    query_instance=query_instance,
                    initial_population=population_seed if uses_pop else None,
                    target=TOTAL_CFS,
                    max_iter=max_outer_iter,
                    stall_patience=STALL_PATIENCE,
                    uses_pop=uses_pop,
                )
                cf_set = CounterfactualSet(pool, query_instance, model)
                valid = cf_set  # already filter_valid()'d inside _topup_generate_plain
                print(f"  [timing] generator: {gen_seconds:.2f}s  "
                      f"iters={n_iter}  stop={stop_reason}  "
                      f"valid={len(pool)}/{TOTAL_CFS}")
                log.log_block(
                    f"plain_run qi{qi_idx}_{direction}_{method_slug}",
                    {
                        "query_id":          f"qi{qi_idx}_{direction}",
                        "method":            method_slug,
                        "generator_seconds": gen_seconds,
                        "n_generated":       len(pool),
                        "topup_n_iter":      n_iter,
                        "topup_stopped_reason": stop_reason,
                        "target_cfs":        TOTAL_CFS,
                        "original_pred":     mean_soc,
                    },
                )
            print(f"  Valid CFs: {len(valid)}")

            if not valid:
                print("  No valid CFs found.")
                continue

            evaluator = CFEvaluator(query_instance, list(cf_set), [0, 1, 2])
            metrics = evaluator.get_metrics(valid)
            print(f"  Distance: {metrics['distance']:.4f}  "
                  f"Actionability: {metrics['actionability']}/{len(valid)}")

            qi_time_in = T_in_all[qi_idx] if T_in_all is not None else None
            qi_time_out = T_out_all[qi_idx] if T_out_all is not None else None
            vis = CFVisualizer(
                cf_set=valid,
                query_instance=query_instance,
                feature_names=data["feature_names"],
                denorm_fn=data["denorm_fn"],
                time_axis=qi_time_in,
                pred_time_axis=qi_time_out,
                time_label="Time [s]",
            )
            vis.print_comparison()

            results_dir = USE_CASE_DIR / "results" / method_slug
            results_dir.mkdir(parents=True, exist_ok=True)
            tag = f"qi{qi_idx}_{direction}"

            fig_ts = vis.plot_time_series()
            fig_ts.savefig(results_dir / f"{tag}_ts.png", dpi=80)

            fig_fc = vis.plot_feature_changes()
            fig_fc.savefig(results_dir / f"{tag}_feature_changes.png", dpi=80)

            fig_pred = vis.plot_predictions()
            fig_pred.savefig(results_dir / f"{tag}_predictions.png", dpi=80)

            # Raw 25-step SOC curves from the underlying Keras model
            # (vis.model returns the scalar mean; use keras_model directly)
            raw_pred_arrays = {
                "Query": raw_pred,
                **{f"CF {i}": keras_model(
                    np.expand_dims(cf.data, 0)).numpy().squeeze()
                   for i, cf in enumerate(valid)}
            }
            fig_curves = vis.plot_prediction_curves(
                pred_arrays=raw_pred_arrays,
                ylabel="SOC",
                title="Predicted SOC Trajectory — Query vs Counterfactuals",
            )
            fig_curves.savefig(results_dir / f"{tag}_pred_curves.png", dpi=80)

            fig_tbl = vis.plot_comparison_table()
            fig_tbl.savefig(results_dir / f"{tag}_comparison_table.png", dpi=80)

            np.savez(
                results_dir / f"{tag}_cf_data.npz",
                query_instance=query_instance,
                cf_data=np.stack([cf.data for cf in valid]),
            )

            if use_ontology:
                refiner.run_metrics.save_json(
                    results_dir / f"{tag}_metrics.json"
                )

            # Always export the KG (PoC: data -> model -> CF -> ontology
            # -> phenomena -> SPARQL summary).
            # Retain unrealistic CFs in the KG for traceability (ontology
            # mode only); visualisation and .npz arrays stay realistic-only.
            kg_cfs = list(valid)
            if use_ontology:
                kg_cfs += list(refiner.rejected_pool)

            from ontology.code.kg_export import export_battery_kg
            kg_result = export_battery_kg(
                use_case="battery_soc",
                valid_cfs=kg_cfs,
                datasheet=datasheet,
                owl_file=Path(owl_file),
                output_dir=USE_CASE_DIR / "kg_result",
                target_kind="SOC",
                query_instance=query_instance,
                original_pred=mean_soc,
                denorm_fn=data.get("denorm_fn"),
                feature_names=data.get(
                    "feature_names", ["Current", "Voltage", "Temperature"]
                ),
                model_name=f"SOC LSTM Model ({MODEL_PATH.name})",
                method=method_slug,
                run_tag=tag,
                direction=direction,
                cf_thresholds=active_thresholds,
            )
            print(f"  [KG] Generated: {kg_result['summary_file'].name}")

            import matplotlib.pyplot as plt
            plt.close("all")
            print(f"  Saved: use_cases/battery_soc/results/{method_slug}/{tag}_*")

    print("\n[OK] Battery SOC use case complete.")


# -- CLI -----------------------------------------------------------------

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Battery SOC CF explanation")
    parser.add_argument(
        "--method", default=DEFAULT_METHOD,
        choices=["all", "genetic", "nsga2", "gradient"],
    )
    parser.add_argument(
        "--use-ontology", action="store_true",
        help="Filter CFs through the XAI ontology via Pellet after each "
             "outer iteration (realistic CFs seed the next round).",
    )
    parser.add_argument(
        "--cell-spec", type=Path, default=None,
        help="Cell-datasheet YAML (default: use_cases/battery_soc/config/cell_datasheet.yaml).",
    )
    parser.add_argument(
        "--max-outer-iter", type=int, default=MAX_TOPUP_ITER,
        help=f"Max outer top-up iterations for both ontology and plain paths "
             f"(default: {MAX_TOPUP_ITER}).",
    )
    parser.add_argument(
        "--thresholds", choices=list(THRESHOLD_PRESETS), default="lenient",
        help="CF-property threshold preset used by the ontology path "
             "(default: lenient).",
    )
    args = parser.parse_args()
    main(
        method=args.method,
        use_ontology=args.use_ontology,
        cell_spec=args.cell_spec,
        max_outer_iter=args.max_outer_iter,
        thresholds_preset=args.thresholds,
    )
