"""
Test: Battery State-of-Charge — Time Series Regression
=======================================================

Dataset    : DataSets/Battery/ (Im.npy, Vm.npy, Tm.npy, SOCm.npy, min_max_soc.npy)
Model      : Models/soc_simple_prediction1.h5
Task       : Regression — predict 25 future SOC values from 100 time steps
Data shape : (N, 100, 3) → (N, 25)
Features   : Current (I), Voltage (V), Temperature (T)
Direction  : "greater" (find CFs that predict higher SOC, i.e. better charge)

This dataset uses the CEVO ontology for semantic validation in the
``with_ontology`` variant.  Without an ontology, the standard validity
criteria (proximity, validity, sparsity, diversity) apply.

min_max_soc = [mini, minv, mint, maxi, maxv, maxt]
  = [-15.0006, 0.4556, 16.4348,  8.0096, 3.6772, 38.1469]
  meaning Current range ≈ [-15, 8] A, Voltage ≈ [0.46, 3.68] V, Temp ≈ [16, 38] °C
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import numpy as np
import tensorflow as tf  # type: ignore

from core.problem import ProblemConfig, ProblemType
from core.metrics import CFEvaluator
from data.loaders import load_battery_soc
from generation.genetic import GeneticCFGenerator
from generation.gradient import GradientCFGenerator
from visualization.visualizer import CFVisualizer


# ── Configuration ─────────────────────────────────────────────────────────────

BATTERY_DIR = ROOT / "DataSets" / "Battery"
MODEL_PATH  = ROOT / "Models" / "soc_simple_prediction1.h5"

N_STEPS_IN  = 100
N_STEPS_OUT = 25

# Query indices from original notebook: 0, 130, 477, 690
QUERY_INDICES = [0, 130, 477, 690]

# Original notebook uses "less" for indices 477 and 690
_DIRECTION_MAP = {0: "greater", 130: "greater", 477: "less", 690: "less"}

TOTAL_CFS      = 5
MAX_ITERATIONS = 500   # kept low for test speed; increase for production runs


# ── Multi-step regression wrapper ─────────────────────────────────────────────

class MeanSOCModel:
    """
    Wraps the LSTM SOC model (output: 25 time steps) to return the mean
    predicted SOC as a scalar for the CF generator.
    """

    def __init__(self, keras_model):
        self._model = keras_model

    def __call__(self, x):
        preds = self._model(x)   # (N, 25) or (N, 25, 1)
        preds = tf.reshape(preds, (tf.shape(preds)[0], -1))
        return tf.reduce_mean(preds, axis=-1, keepdims=True)   # (N, 1)

    @property
    def input_shape(self):
        return self._model.input_shape

    @property
    def output_shape(self):
        return (None, 1)


# ── Main ──────────────────────────────────────────────────────────────────────

def main():
    print("=" * 60)
    print("TEST: Battery SOC — Time Series Regression")
    print("=" * 60)

    # 1. Load data
    print("\n[1/5] Loading battery dataset...")
    data = load_battery_soc(BATTERY_DIR, n_steps_in=N_STEPS_IN, n_steps_out=N_STEPS_OUT)
    x_train = data["x_train"]   # (N, 100, 3)
    x_test  = data["x_test"]
    print(f"  x_train: {x_train.shape}  x_test: {x_test.shape}")
    print(f"  Features: {data['feature_names']}")
    print(f"  min_max: {data['min_max']}")

    # All windows combined (as in the original notebook: X1[0:100] and X1[100:700])
    X1 = np.concatenate([x_train, x_test], axis=0)
    print(f"  Total windows: {X1.shape[0]}")

    # 2. Load model
    print("\n[2/5] Loading model...")
    keras_model = tf.keras.models.load_model(
        MODEL_PATH,
        custom_objects={"mae": tf.keras.losses.MeanAbsoluteError()},
        compile=False,
    )
    model = MeanSOCModel(keras_model)
    print(f"  Keras model input: {keras_model.input_shape}  output: {keras_model.output_shape}")

    # 3. Generate CFs for each query instance
    population_seed = X1[100:min(700, len(X1))]   # matches original notebook

    for qi_idx in QUERY_INDICES:
        if qi_idx >= len(X1):
            print(f"\n  Skipping index {qi_idx} — out of range ({len(X1)} windows available).")
            continue

        direction = _DIRECTION_MAP.get(qi_idx, "greater")
        problem_config = ProblemConfig(
            problem_type=ProblemType.REGRESSION,
            direction=direction,
        )

        query_instance = X1[qi_idx]   # shape (100, 3)
        raw_pred = keras_model(np.expand_dims(query_instance, 0)).numpy().squeeze()
        mean_soc = float(raw_pred.mean())
        print(f"\n{'-'*50}")
        print(f"  Query index {qi_idx}  direction={direction}")
        print(f"  Mean predicted SOC: {mean_soc:.4f} (normalised)")
        print(f"  SOC prediction (first 5 steps): {np.round(raw_pred[:5], 4)}")

        print(f"\n[3/5] Genetic (GENO-TOPSIS)  target: {direction} SOC...")
        generator = GeneticCFGenerator(
            model=model,
            problem_config=problem_config,
            total_cfs=TOTAL_CFS,
            permitted_features=[0, 1, 2],   # all 3 features allowed to change
            selection_method="GENO-TOPSIS",
            weights=[0.5, 0.5, 0.1, 0.5],
            max_iterations=MAX_ITERATIONS,
        )

        cf_set = generator.generate(
            query_instance=query_instance,
            initial_population=population_seed,
        )

        valid = cf_set.filter_valid()
        print(f"  Valid CFs: {len(valid)}")

        if valid:
            evaluator = CFEvaluator(
                query_instance=query_instance,
                population=list(cf_set),
                permitted_features=[0, 1, 2],
            )
            metrics = evaluator.get_metrics(valid)
            print(f"  Distance:       {metrics['distance']:.4f}")
            print(f"  Implausibility: {metrics['implausibility']:.4f}")
            print(f"  Actionability:  {metrics['actionability']} / {len(valid)}")

            # Visualise
            vis = CFVisualizer(
                cf_set=valid,
                query_instance=query_instance,
                feature_names=data["feature_names"],
                denorm_fn=data["denorm_fn"],
            )

            tag = f"battery_qi{qi_idx}_{direction}"
            fig_ts = vis.plot_time_series()
            fig_ts.savefig(ROOT / "Results" / f"{tag}_timeseries.png", dpi=100)

            fig_dist = vis.plot_distribution()
            fig_dist.savefig(ROOT / "Results" / f"{tag}_distribution.png", dpi=100)

            fig_changes = vis.plot_feature_changes()
            fig_changes.savefig(ROOT / "Results" / f"{tag}_feature_changes.png", dpi=100)

            print(f"  Plots saved to Results/{tag}_*.png")

            vis.print_comparison()

            import matplotlib.pyplot as plt
            plt.close("all")

        # Also test gradient method for the first query index
        if qi_idx == QUERY_INDICES[0]:
            print(f"\n[4/5] Gradient method  same query, direction={direction}...")
            grad_generator = GradientCFGenerator(
                model=model,
                problem_config=problem_config,
                total_cfs=TOTAL_CFS,
                permitted_features=[0, 1, 2],
                noise_level=0.1,
                max_iterations=200,
                smooth=True,
            )
            cf_grad = grad_generator.generate(query_instance=query_instance)
            valid_grad = cf_grad.filter_valid()
            print(f"  Valid CFs (gradient): {len(valid_grad)}")

            if valid_grad:
                vis_grad = CFVisualizer(
                    cf_set=valid_grad,
                    query_instance=query_instance,
                    feature_names=data["feature_names"],
                    denorm_fn=data["denorm_fn"],
                )
                fig_grad = vis_grad.plot_time_series()
                fig_grad.savefig(ROOT / "Results" / f"battery_qi{qi_idx}_gradient_timeseries.png", dpi=100)
                print(f"  Gradient plot saved to Results/battery_qi{qi_idx}_gradient_timeseries.png")
                import matplotlib.pyplot as plt
                plt.close("all")

    print("\n[OK] Battery SOC test complete.")


if __name__ == "__main__":
    main()
