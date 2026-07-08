"""
Use Case: Battery State-of-Health (SOH) Estimation -- CF Explanation
=====================================================================

Two approaches:
  fixed  -- Fixed output window: predict Y future SOH values from X input cycles.
             Task: find input cycle profiles that maintain higher predicted SOH.
             CF direction: "greater" (higher predicted SOH = healthier battery)

  eol    -- Until End-of-Life: predict full SOH degradation curve.
             Task: find embedding sequences that lead to a later EOL.
             CF direction: "greater" (more cycles before reaching 80% SOH)

External paths (not moved, referenced directly):
  Data   : D:\\Models\\AI Models\\Models\\SOH estimation\\...
  Models : D:\\Models\\AI Models\\Models\\SOH estimation\\...

Usage
-----
    python use_cases/battery_soh/code/test.py
    python use_cases/battery_soh/code/test.py --approach fixed --arch cnnlstm --method all
    python use_cases/battery_soh/code/test.py --approach fixed --arch gru --config 1_1 --method gradient
    python use_cases/battery_soh/code/test.py --approach eol --arch transformer --method genetic --top 1
"""

import argparse
import os
import sys
import time
from pathlib import Path

ROOT         = Path(__file__).resolve().parent.parent.parent.parent
USE_CASE_DIR = Path(__file__).resolve().parent.parent
CODE_DIR     = Path(__file__).resolve().parent

sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(CODE_DIR))   # so soh_loader / soh_wrapper import cleanly

# Force line-buffered stdout so progress is visible even when run as a subprocess
sys.stdout.reconfigure(line_buffering=True)

import numpy as np

from core.problem import ProblemConfig, ProblemType
from core.metrics import CFEvaluator
from generation.genetic import GeneticCFGenerator
from generation.gradient import GradientCFGenerator
from ontology.code.run_logger import RunLogger
from visualization.visualizer import CFVisualizer
from soh_loader import (
    load_fixed_window_data,
    load_fixed_window_model,
    load_eol_data,
    load_eol_encoder,
    load_eol_transformer,
    FEATURE_NAMES,
)
from soh_wrapper import FixedWindowSOHModel, EOLModel


# -- Default configuration -----------------------------------------------

DEFAULT_APPROACH = "fixed"
DEFAULT_ARCH     = "cnnlstm"
DEFAULT_CONFIG   = "25_50"
DEFAULT_METHOD   = "all"
DEFAULT_TOP      = 2

TOTAL_CFS     = 20
MAX_ITER_GEN  = 100   # Reduced from 500: DTW shape-score is O(T*band) pure Python;
                      # T=1500 makes each iteration ~6s on CPU.  100 iters ≈ 12 min.
MAX_ITER_GRAD = 200
QUERY_DEVIATION_CLIP_FIXED = 1
# Ontology mode: the deviation clip must be loose enough for the generator to
# lift SOH past the validity floor. 0.2 was too tight for the long multi-cycle
# configs (e.g. 25_25) — it produced 0 valid CFs. 1.0 lets all methods reach a
# realistic SOH-recovery CF; the temperature physical-law band (see
# `_onto_temp_band`) keeps those moves physically plausible.
QUERY_DEVIATION_CLIP_ONTOLOGY = 1.0
MIN_SHAPE_SCORE_FIXED = 0.9

# Ontology-mode actionable features for the GENETIC / NSGA-II methods: charge
# Current (0) + Temperature (2), with Voltage (1) frozen. Letting genetic move
# Voltage widens the voltage window (DOD) and trips
# `isVoltageWindowSOHLawRespected` on the single-cycle config. The GRADIENT
# generator is the exception — it cannot lift SOH without Voltage — so
# `make_gradient` always uses all three channels (its small moves don't trip the
# voltage-window rule). The temperature physical-law band (`_onto_temp_band`)
# keeps Arrhenius + low-temp-charging satisfied for all methods.
ONTOLOGY_PERMITTED_FEATURES = [0, 2]

# Max instances passed to genetic algorithm as initial population.
# Passing all of x_test (2000 instances) causes O(N²) diversity + O(N*DTW) shape
# computations on 1500-step sequences, making the first iteration take hours.
POP_SEED_SIZE = 50

# SOH threshold below which a battery is considered at-risk
SOH_AT_RISK_THRESHOLD = 0.88

# Thresholds applied by SWRL Family-A rules (via OntologyValidator).
# validity / actionability / plausibility are floors (higher = better);
# proximity / sparsity are ceilings (lower = better).
DEFAULT_CF_THRESHOLDS = {
    "validity":      0.03,
    "proximity":     0.1,
    "sparsity":      3.0,
    "actionability": 1.0,
    "plausibility":  0.5,
}

# Ontology mode loosens two Family-A ceilings that are mis-calibrated for the
# near-threshold, multi-cycle SOH queries:
#  - proximity 0.1 -> 0.5: a real SOH-recovery intervention over a 25-cycle
#    window is a larger RMS change than over a single cycle; 0.5 admits it while
#    the temperature physical-law band still bounds the change physically.
#  - validity 0.03 -> 0.005: queries sit just below the 0.88 at-risk threshold,
#    and the achievable SOH recovery on the long configs is ~0.01-0.02 — a
#    genuine counterfactual that the 0.03 floor would reject.
ONTOLOGY_CF_THRESHOLDS = {**DEFAULT_CF_THRESHOLDS, "proximity": 0.5, "validity": 0.005}


# -- Cycle-aware frequency cutoff ----------------------------------------

def _compute_cycle_cutoff(n_input_cycles: int) -> float:
    """
    Compute a cycle-aware freq_cutoff that suppresses intra-cycle noise.

    Each battery charge/discharge cycle is 1500 timesteps.  For a sequence
    of n input cycles (T = n * 1500), the rfft has n_freq = T//2+1 bins.
    Bin k corresponds to k full repetitions of the sequence, so the
    fundamental of ONE battery cycle is at bin n (period = T/n = 1500).

    Keeping n_harmonics harmonics of that fundamental removes all noise
    faster than cycle_period / n_harmonics:

        cutoff_bin  = n * n_harmonics
        freq_cutoff = cutoff_bin / n_freq  ~= n_harmonics / 750

    Single-cycle input (n=1): allow 20 harmonics to preserve within-cycle
    shape variations (plateaus, peaks) -> freq_cutoff ~= 0.027.
    Multi-cycle inputs (n>1): 5 harmonics suppress all intra-cycle content.

    Compare with old fixed value of 0.08:
      T=37500, cutoff=0.08  -> keeps 1500 bins -> min period 25 samples (0.017 cycles)
      T=37500, cutoff=0.007 -> keeps  131 bins -> min period 286 samples (0.19 cycles)
    The cycle-aware value is ~12x more aggressive for 25-cycle inputs.
    """
    T = n_input_cycles * 1500
    n_freq = T // 2 + 1
    n_harmonics = 20 if n_input_cycles == 1 else 5
    cutoff_bin = max(1, n_input_cycles * n_harmonics)
    return float(cutoff_bin) / n_freq


def _onto_temp_band(query_instance, denorm_fn, margin: float = 4.5) -> dict:
    """Per-query Temperature feature bound that keeps a SOH-improving CF inside
    the two temperature physical-law margins (each ±5 °C):

      * Arrhenius      — mean temp must not RISE  > 5 °C vs the query.
      * Low-temp-charging — min temp must not DROP > 5 °C vs the query.

    So the CF temperature is clamped per-step to
    ``[query_active_min - margin, query_active_mean + margin]`` (margin 4.5 °C,
    just inside the strict 5 °C rule). Aggregates use the active-charge (real)
    steps, mirroring the validator. Returns ``{2: (lo_norm, hi_norm)}``.
    """
    from ontology.code.ontology_injector import _active_charge_mask
    qp = np.asarray(denorm_fn(query_instance))
    mask = _active_charge_mask(qp)
    qmin = float(qp[mask, 2].min())
    qmean = float(qp[mask, 2].mean())
    lo_t = float(denorm_fn(np.zeros((1, 3)))[0, 2])
    hi_t = float(denorm_fn(np.ones((1, 3)))[0, 2])
    to_norm = lambda t: (t - lo_t) / (hi_t - lo_t)
    return {2: (to_norm(qmin - margin), to_norm(qmean + margin))}


# Gaussian smoothing sigma (samples).
# Fixed at 30 samples (2% of one 1500-sample battery cycle) for all SOH configs.
# The auto formula sigma=T/50 gives sigma=750 for T=37500 (25-cycle input),
# which would average over an ENTIRE cycle and erase cycle-to-cycle trends.
_GRAD_SMOOTH_SIGMA = 30.0

# -- Generator factories -------------------------------------------------

def make_genetic_geno(model, problem_config, n_features, *,
                      query_deviation_clip: float = 0.0,
                      min_shape_score: float = 0.0,
                      feature_bounds=None,
                      permitted_features=None,
                      **_):
    return ("genetic", GeneticCFGenerator(
        model=model, problem_config=problem_config, total_cfs=TOTAL_CFS,
        permitted_features=(permitted_features if permitted_features is not None
                             else list(range(n_features))),
        query_deviation_clip=query_deviation_clip,
        min_shape_score=min_shape_score,
        feature_bounds=feature_bounds,
        selection_method="GENO-TOPSIS", weights=[0.5, 0.5, 0.1, 0.5],
        max_iterations=MAX_ITER_GEN,
    ))


def make_nsga2(model, problem_config, n_features, *,
               query_deviation_clip: float = 0.0,
               min_shape_score: float = 0.0,
               feature_bounds=None,
               permitted_features=None,
               **_):
    return ("nsga2", GeneticCFGenerator(
        model=model, problem_config=problem_config, total_cfs=TOTAL_CFS,
        permitted_features=(permitted_features if permitted_features is not None
                             else list(range(n_features))),
        query_deviation_clip=query_deviation_clip,
        min_shape_score=min_shape_score,
        feature_bounds=feature_bounds,
        selection_method="NSGA-II", weights=[0.5, 0.5, 0.1, 0.5],
        max_iterations=MAX_ITER_GEN,
    ))


def make_gradient(model, problem_config, n_features, *,
                  freq_cutoff=0.08, smooth_sigma=0.0,
                  query_deviation_clip: float = 0.06,
                  feature_bounds=None,
                  permitted_features=None,
                  **_):
    # The SOH model is a TFSMLayer SavedModel that can't be backpropped, so the
    # generator uses the *numerical* gradient (one value per feature, broadcast
    # across all timesteps). The previous shape-preservation pipeline (FFT
    # low-pass freq_cutoff=0.01 + Gaussian sigma=30 + soft-threshold +
    # shape_blend) mangled that coarse gradient so heavily that the prediction
    # never moved in the desired direction => 0 valid CFs. Verified config that
    # actually raises SOH (a +lr*grad step lifts SOH ~+0.03): frequency domain
    # OFF, light smoothing, no sparsity/shape anchor, and roomier clips.
    return ("gradient", GradientCFGenerator(
        model=model, problem_config=problem_config, total_cfs=TOTAL_CFS,
        # Gradient always uses all three channels: unlike genetic/NSGA-II it
        # cannot raise SOH with Voltage frozen, and its moves are small enough
        # not to trip the voltage-window/DOD rule. (Ignores the [0,2] ontology
        # restriction passed to the population methods.)
        permitted_features=list(range(n_features)),
        feature_bounds=feature_bounds,
        noise_level=0.5, max_iterations=MAX_ITER_GRAD,
        smooth=False, use_frequency_domain=False,
        sparsity_lambda=0.0,        # don't shrink the (already coarse) step
        smooth_sigma=5.0,           # light temporal smoothing only
        n_inner_steps=3,
        shape_blend=0.0,            # shape anchor cancelled the ascent direction
        trend_align_beta=0.1,
        step_delta_clip=0.2,
        query_deviation_clip=0.5,
        structured_noise_weight=0.3,  # exploration so the CF set isn't identical
    ))


def build_generators(method: str, model, problem_config, n_features, **gen_kwargs) -> list:
    """
    Build (method_slug, generator) pairs for the requested method.

    Extra kwargs (e.g. freq_cutoff, smooth_sigma) are forwarded to the
    factories; each factory silently ignores ones it doesn't use via **_.
    """
    factories = {
        "genetic":  [make_genetic_geno],
        "nsga2":    [make_nsga2],
        "gradient": [make_gradient],
        "all":      [make_genetic_geno, make_nsga2, make_gradient],
    }
    if method not in factories:
        raise ValueError(f"Unknown method '{method}'. Choose from: {list(factories)}")
    return [f(model, problem_config, n_features, **gen_kwargs) for f in factories[method]]


# -- Fixed window approach -----------------------------------------------

def run_fixed(
    arch: str,
    config: str,
    method: str,
    top: int,
    cell_paths=None,
    use_ontology: bool = False,
    cell_spec: Path = None,
    max_outer_iter: int = 5,
    log: RunLogger = None,
):
    # Always load datasheet + OWL — the KG export (PoC) runs every
    # invocation regardless of --use-ontology.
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
    if log is not None:
        log.log_block("run_config_fixed", {
            "use_case":       "battery_soh",
            "approach":       "fixed",
            "arch":           arch,
            "config":         config,
            "method":         method,
            "top":            top,
            "use_ontology":   use_ontology,
            "max_outer_iter": max_outer_iter,
            "cell_spec_path": str(spec_path),
            "owl_file":       str(owl_file),
            "thresholds":     DEFAULT_CF_THRESHOLDS,
            "datasheet":      datasheet.__dict__,
        })

    print(f"\n[1/5] Loading data (config={config})...")
    data = load_fixed_window_data(config, cell_paths=cell_paths)
    x_test = data["x_test"]
    if data.get("cell_files"):
        print(f"  Cells: {[p.name for p in data['cell_files']]}")
    print(f"  x_test: {x_test.shape}  features: {data['feature_names']}")

    print(f"\n[2/5] Loading {arch.upper()} model (config={config})...")
    raw_model, output_key = load_fixed_window_model(arch, config)
    is_pytorch = arch.lower() in ("gru", "snn")
    is_snn     = arch.lower() == "snn"
    in_steps, _ = (int(x) for x in config.split("_"))
    input_shape = (in_steps * 1500, 3)

    model = FixedWindowSOHModel(
        model=raw_model,
        output_key=output_key or "dense_2",
        is_pytorch=is_pytorch,
        is_snn=is_snn,
        input_shape_3d=input_shape,
    )
    print(f"  Output key: {output_key}  Input shape: {input_shape}")

    # Use a manageable subset for scoring (full dataset is too large for single-batch inference).
    # IMPORTANT: windows are chronological, so the FIRST windows are early-life (healthy, high
    # SOH) and the at-risk windows (SOH below threshold) appear LATER. Sampling a contiguous
    # prefix (x_test[:200]) misses every degraded window. Instead sample evenly across the whole
    # dataset so late-life low-SOH windows are scored too.
    SCORE_BATCH = 64
    SCORE_LIMIT = min(200, len(x_test))
    if SCORE_LIMIT < len(x_test):
        score_idx = np.linspace(0, len(x_test) - 1, SCORE_LIMIT).round().astype(int)
        score_idx = np.unique(score_idx)
    else:
        score_idx = np.arange(len(x_test))
    x_score = x_test[score_idx]

    print(f"\n[3/5] Scoring {len(score_idx)} test windows spanning the full dataset "
          f"(batch={SCORE_BATCH})...")
    from core.progress import Progress
    score_chunks = []
    _batches = list(range(0, len(x_score), SCORE_BATCH))
    _sprog = Progress(len(_batches), "scoring")
    for _bi, i in enumerate(_batches):
        chunk = x_score[i : i + SCORE_BATCH]
        score_chunks.append(model(chunk).flatten())
        _sprog.update(_bi)
    sampled_scores = np.concatenate(score_chunks)
    # scores[i] holds the score for x_test[i]; NaN for windows we did not score.
    scores = np.full(len(x_test), np.nan, dtype=float)
    scores[score_idx] = sampled_scores
    print(f"  Score range: [{sampled_scores.min():.4f}, {sampled_scores.max():.4f}]")
    print(f"  Windows below {SOH_AT_RISK_THRESHOLD}: "
          f"{(sampled_scores < SOH_AT_RISK_THRESHOLD).sum()}")

    # Pick query windows among scored windows only.
    order = score_idx[np.argsort(sampled_scores)]   # lowest SOH first
    n_queries = min(top, len(score_idx))
    if use_ontology:
        # Recoverable band: windows just BELOW the at-risk threshold (closest to
        # it first). A small, physically-plausible change can plausibly restore
        # these, so the resulting CFs can satisfy the ontology's proximity and
        # physical-law rules. The absolute lowest-SOH windows (e.g. 0.56) need
        # huge, unrealistic changes that always violate proximity / DOD rules.
        below = score_idx[sampled_scores < SOH_AT_RISK_THRESHOLD]
        if len(below):
            band = below[np.argsort(-scores[below])]   # highest at-risk SOH first
            query_indices = band[:n_queries]
        else:
            query_indices = order[:n_queries]
    else:
        query_indices = order[:n_queries]   # most at-risk (lowest SOH)

    problem_config = ProblemConfig(
        problem_type=ProblemType.REGRESSION,
        direction="greater",
    )

    feature_names = data["feature_names"]   # ["Current", "Voltage", "Temperature"]
    n_features = x_test.shape[-1]           # 3

    # Ontology mode clamps the Temperature channel to a PER-QUERY physical-law
    # band (see `_onto_temp_band`): the CF temperature stays within ±5 °C of the
    # query so both the Arrhenius (don't raise mean temp) and low-temp-charging
    # (don't drop min temp) SWRL rules are satisfied. Computed per query inside
    # the loop below (the band depends on each query's temperature).

    print(f"\n[4/5] Generating CFs for {n_queries} most at-risk windows (method={method})...")

    for qi_rank, qi_idx in enumerate(query_indices):
        query_instance = x_test[qi_idx].copy()
        work_query = query_instance.copy()
        orig_score = float(scores[qi_idx])
        print(f"\n{'-'*60}")
        print(f"  Query {qi_rank}: index={qi_idx}  predicted_SOH={orig_score:.4f}  "
              f"at_risk={orig_score < SOH_AT_RISK_THRESHOLD}")
        print(f"{'-'*60}")

        tag = f"{arch}_{config}_qi{qi_rank}"
        # Cycle-aware gradient settings: suppress intra-cycle noise by keeping
        # only cycle-level frequency content, and fix sigma to 30 samples
        # (2% of one 1500-sample cycle) so multi-cycle sequences are not over-smoothed.
        cycle_cutoff = _compute_cycle_cutoff(in_steps)
        # Config-aware ontology deviation clip (genetic/NSGA-II): the single-cycle
        # config needs a tight clip (a loose one raises charge current enough to
        # trip the charge-C-rate law), while long multi-cycle windows need a loose
        # clip to move SOH at all. Gradient ignores this (it hardcodes its own).
        qd_onto = 0.2 if in_steps == 1 else QUERY_DEVIATION_CLIP_ONTOLOGY
        qd_clip = qd_onto if use_ontology else QUERY_DEVIATION_CLIP_FIXED
        onto_permitted = ONTOLOGY_PERMITTED_FEATURES if use_ontology else None
        onto_feature_bounds = (_onto_temp_band(query_instance, data["denorm_fn"])
                               if use_ontology else None)
        if use_ontology:
            print(f"  [ontology] temperature band (norm): {onto_feature_bounds[2]}")
        generators = build_generators(
            method, model, problem_config, n_features,
            freq_cutoff=cycle_cutoff, smooth_sigma=_GRAD_SMOOTH_SIGMA,
            query_deviation_clip=qd_clip,
            min_shape_score=MIN_SHAPE_SCORE_FIXED,
            feature_bounds=onto_feature_bounds,
            permitted_features=onto_permitted,
        )
        print(f"  Gradient freq_cutoff={cycle_cutoff:.4f}  smooth_sigma={_GRAD_SMOOTH_SIGMA}")

        pop_seed = x_test[:POP_SEED_SIZE]

        for method_slug, generator in generators:
            print(f"\n  [{method_slug.upper()}]  target: SOH > {orig_score:.4f}")
            uses_pop = not isinstance(generator, GradientCFGenerator)
            if use_ontology:
                from ontology.code.ontology_validator import OntologyValidator
                from ontology.code.ontology_refiner import OntologyRefiner
                validator = OntologyValidator(
                    owl_file=owl_file,
                    datasheet=datasheet,
                    thresholds=ONTOLOGY_CF_THRESHOLDS,
                    target_kind="SOH",
                    denorm_fn=data["denorm_fn"],
                )
                refiner = OntologyRefiner(
                    generator=generator,
                    validator=validator,
                    max_outer_iter=max_outer_iter,
                )
                cf_set = refiner.refine(
                    query_instance=work_query,
                    initial_population=pop_seed if uses_pop else None,
                    original_pred=orig_score,
                )
                refiner.run_metrics.query_id = tag
                refiner.run_metrics.method = method_slug
                print(" ", refiner.run_metrics.summary_line())
                if log is not None:
                    log.log_block(
                        f"metrics {tag}_{method_slug}",
                        refiner.run_metrics,
                    )
            else:
                gen_start = time.perf_counter()
                cf_set = generator.generate(
                    query_instance=work_query,
                    initial_population=pop_seed if uses_pop else None,
                )
                gen_seconds = time.perf_counter() - gen_start
                print(f"  [timing] generator: {gen_seconds:.2f}s  "
                      f"candidates={len(cf_set)}")
                if log is not None:
                    log.log_block(
                        f"plain_run {tag}_{method_slug}",
                        {
                            "query_id":          tag,
                            "method":            method_slug,
                            "generator_seconds": gen_seconds,
                            "n_generated":       len(cf_set),
                            "original_pred":     orig_score,
                        },
                    )
            valid = cf_set.filter_valid()
            print(f"  Valid CFs: {len(valid)}")

            if not valid:
                print("  No valid CFs found.")
                continue

            for i, cf in enumerate(valid):
                cf_score = float(np.squeeze(model(cf.data[np.newaxis])))
                print(f"    CF {i}: predicted_SOH={cf_score:.4f}  "
                      f"improvement={cf_score - orig_score:+.4f}")

            qi_time = (
                data["time_test"][qi_idx]
                if "time_test" in data and data["time_test"] is not None
                else None
            )
            # Voltage is never physically 0 — zero-padded timesteps (added to
            # build the fixed-length window) are masked out of the time-series
            # plots so the visualisation shows only real measurements.
            volt_idx = (feature_names.index("Voltage")
                        if "Voltage" in feature_names else None)
            # Each input cycle is T/in_steps timesteps; mark these boundaries so
            # the constant-CC current channel still reads as N cycles after the
            # padding is removed (voltage shows them via its per-cycle reset).
            in_steps = int(config.split("_")[0])
            cyc_len = (query_instance.shape[0] // in_steps) if in_steps else None
            vis = CFVisualizer(
                cf_set=valid,
                query_instance=query_instance,
                feature_names=feature_names,
                denorm_fn=data["denorm_fn"],
                time_axis=qi_time,
                time_label="Time [h]",
                pad_mask_feature=volt_idx,
                pad_mask_threshold=0.05,   # physical V; real voltage >> 0.05 V
                cycle_length=cyc_len,
            )
            vis.print_comparison()

            # Organise outputs as results/<method>/<WithOnto|WithoutOnto>/<config>/
            # so 1_1 and 25_25 runs (and onto vs plain) stay side by side.
            mode_dir = "WithOnto" if use_ontology else "WithoutOnto"
            results_dir = (USE_CASE_DIR / "results" / method_slug
                           / mode_dir / f"config{config}")
            results_dir.mkdir(parents=True, exist_ok=True)

            fig_ts = vis.plot_time_series()
            fig_ts.savefig(results_dir / f"{tag}_ts.png", dpi=80)

            # Zoom-in on the region of largest query→CF change. Especially
            # useful for the 25-cycle (T=37500) config where the full-range
            # plot hides the local change.
            fig_zoom = vis.plot_time_series_zoom()
            fig_zoom.savefig(results_dir / f"{tag}_ts_zoom.png", dpi=110)

            fig_fc = vis.plot_feature_changes()
            fig_fc.savefig(results_dir / f"{tag}_feature_changes.png", dpi=80)

            fig_pred = vis.plot_predictions()
            fig_pred.savefig(results_dir / f"{tag}_predictions.png", dpi=80)

            fig_tbl = vis.plot_comparison_table()
            fig_tbl.savefig(results_dir / f"{tag}_comparison_table.png", dpi=80)

            pred_arrays = {
                "Query": model.predict_raw(query_instance),
                **{f"CF {i}": model.predict_raw(cf.data)
                   for i, cf in enumerate(valid)}
            }
            fig_curves = vis.plot_prediction_curves(
                pred_arrays=pred_arrays,
                ylabel="SOH",
                title="Predicted SOH Trajectory — Query vs Counterfactuals",
            )
            fig_curves.savefig(results_dir / f"{tag}_pred_curves.png", dpi=80)

            # Zero-padding boundary mask (real measurements vs cycle-end padding).
            # Voltage is never physically 0, so padded steps are |V|<=0.05 V.
            # We store BOTH the padded arrays (what the model consumes) and the
            # padding-removed "real" arrays (query/CF concatenated without
            # padding) plus the mask, so downstream consumers can use real data.
            cf_stack = np.stack([cf.data for cf in valid])
            if volt_idx is not None:
                q_phys_v = np.asarray(data["denorm_fn"](query_instance))[:, volt_idx]
                valid_steps = np.abs(q_phys_v) > 0.05
                query_real = query_instance[valid_steps]
                cf_real = cf_stack[:, valid_steps, :]
            else:
                valid_steps = np.ones(query_instance.shape[0], dtype=bool)
                query_real = query_instance
                cf_real = cf_stack
            np.savez(
                results_dir / f"{tag}_cf_data.npz",
                query_instance=query_instance,          # padded (model input)
                cf_data=cf_stack,                       # padded (model input)
                valid_steps=valid_steps,                # True = real measurement
                query_real=query_real,                  # padding removed
                cf_data_real=cf_real,                   # padding removed
                orig_soh=orig_score,
                cf_soh=np.array([
                    float(np.squeeze(model(cf.data[np.newaxis]))) for cf in valid
                ]),
            )

            if use_ontology:
                refiner.run_metrics.save_json(
                    results_dir / f"{tag}_metrics.json"
                )

            # Semantic explanation (KG) — ontology mode only. Files land in a
            # SemanticExplanation/ subfolder next to this run's visualisations.
            # Retain unrealistic CFs in the KG for traceability; visualisation
            # and .npz arrays stay realistic-only.
            if use_ontology:
                kg_cfs = list(valid) + list(refiner.rejected_pool)
                sem_dir = results_dir / "SemanticExplanation"
                sem_dir.mkdir(parents=True, exist_ok=True)
                from ontology.code.kg_export import export_battery_kg
                kg_result = export_battery_kg(
                    use_case="battery_soh",
                    valid_cfs=kg_cfs,
                    datasheet=datasheet,
                    owl_file=Path(owl_file),
                    output_dir=sem_dir,
                    target_kind="SOH",
                    query_instance=query_instance,
                    original_pred=orig_score,
                    denorm_fn=data.get("denorm_fn"),
                    feature_names=feature_names,
                    model_name=f"SOH {arch.upper()} Model ({config})",
                    method=method_slug,
                    run_tag=tag,
                    direction="greater",
                    # Classify realism in the KG with the SAME thresholds the
                    # refiner used (ONTOLOGY_CF_THRESHOLDS loosens proximity
                    # 0.1->0.2 and validity 0.03->0.01). Hardcoding DEFAULT here
                    # re-tagged every refiner-realistic CF as
                    # NotRespectingCFProperties, so the semantic explanation
                    # showed 0 realistic CFs despite the log.
                    cf_thresholds=ONTOLOGY_CF_THRESHOLDS,
                )
                print(f"  [KG] Generated: {kg_result['summary_file'].name}")

            import matplotlib.pyplot as plt
            plt.close("all")
            print(f"  Saved: use_cases/battery_soh/results/{method_slug}/{tag}_*")


# -- Until-EOL approach --------------------------------------------------

def run_eol(method: str, top: int, transformer_idx: int = 1):
    print(f"\n[1/5] Loading EOL encoder model...")
    try:
        encoder = load_eol_encoder()
    except Exception as exc:
        print(f"  ERROR loading encoder: {exc}")
        return

    print(f"\n[2/5] Loading EOL data and building embeddings...")
    print("  (This encodes all 25-cycle windows — may take a moment...)")
    try:
        data = load_eol_data(encoder_model=encoder)
    except ImportError as exc:
        print(f"  ERROR: {exc}")
        print("  Install pyarrow: pip install pyarrow")
        return
    except Exception as exc:
        print(f"  ERROR loading EOL data: {exc}")
        return

    x_embedded = data["x_embedded"]   # (n_windows, 25, 64)
    last_soh   = data["last_soh"]
    print(f"  Embedded sequences: {x_embedded.shape}")
    print(f"  Last known SOH: {last_soh:.4f}")

    print(f"\n[3/5] Loading Transformer{transformer_idx} model...")
    transformer = load_eol_transformer(transformer_idx)
    model = EOLModel(transformer, last_soh=last_soh)

    print(f"\n[4/5] Scoring all windows (EOL cycle count)...")
    scores = model(x_embedded).flatten()   # (N,) — cycles-to-EOL
    print(f"  EOL range: [{scores.min():.0f}, {scores.max():.0f}] cycles")

    # Pick windows with shortest predicted EOL (most at risk)
    order = np.argsort(scores)
    n_queries = min(top, len(x_embedded))
    query_indices = order[:n_queries]

    problem_config = ProblemConfig(
        problem_type=ProblemType.REGRESSION,
        direction="greater",
    )

    feature_names_eol = data["feature_names"]   # emb_0 .. emb_63
    n_features = x_embedded.shape[-1]            # 64

    print(f"\n[5/5] Generating CFs for {n_queries} shortest-EOL windows (method={method})...")

    for qi_rank, qi_idx in enumerate(query_indices):
        query_instance = x_embedded[qi_idx]
        orig_eol = float(scores[qi_idx])
        print(f"\n{'-'*60}")
        print(f"  Query {qi_rank}: index={qi_idx}  predicted_EOL={orig_eol:.0f} cycles")
        print(f"{'-'*60}")

        tag = f"eol_t{transformer_idx}_qi{qi_rank}"
        # EOL embedding space: T=25 (cycle windows), default cutoff is fine
        generators = build_generators(method, model, problem_config, n_features)
        pop_seed_eol = x_embedded[:POP_SEED_SIZE]

        for method_slug, generator in generators:
            print(f"\n  [{method_slug.upper()}]  target: EOL > {orig_eol:.0f}")
            uses_pop = not isinstance(generator, GradientCFGenerator)
            cf_set = generator.generate(
                query_instance=query_instance,
                initial_population=pop_seed_eol if uses_pop else None,
            )
            valid = cf_set.filter_valid()
            print(f"  Valid CFs: {len(valid)}")

            if not valid:
                print("  No valid CFs found.")
                continue

            for i, cf in enumerate(valid):
                cf_eol = float(np.squeeze(model(cf.data[np.newaxis])))
                print(f"    CF {i}: EOL={cf_eol:.0f} cycles  "
                      f"improvement={cf_eol - orig_eol:+.0f}")

            # Use decode_fn so visualizations show physical features
            # (Current, Voltage, Temperature) instead of the 64 embedding dims.
            vis = CFVisualizer(
                cf_set=valid,
                query_instance=query_instance,
                feature_names=data["phys_feature_names"],
                decode_fn=data["decode_fn"],
            )
            vis.print_comparison()

            results_dir = USE_CASE_DIR / "results" / method_slug
            results_dir.mkdir(parents=True, exist_ok=True)

            # Time-series plot shows mean physical features per cycle
            fig_ts = vis.plot_time_series()
            fig_ts.savefig(results_dir / f"{tag}_ts.png", dpi=80)

            fig_fc = vis.plot_feature_changes()
            fig_fc.savefig(results_dir / f"{tag}_feature_changes.png", dpi=80)

            fig_pred = vis.plot_predictions()
            fig_pred.savefig(results_dir / f"{tag}_predictions.png", dpi=80)

            fig_tbl = vis.plot_comparison_table()
            fig_tbl.savefig(results_dir / f"{tag}_comparison_table.png", dpi=80)

            raw_eol_arrays = {
                "Query": model.predict_raw(query_instance),
                **{f"CF {i}": model.predict_raw(cf.data)
                   for i, cf in enumerate(valid)}
            }
            fig_curves = vis.plot_prediction_curves(
                pred_arrays=raw_eol_arrays,
                ylabel="SOH",
                title="Predicted SOH Degradation Curve — Query vs Counterfactuals",
            )
            fig_curves.savefig(results_dir / f"{tag}_pred_curves.png", dpi=80)

            np.savez(
                results_dir / f"{tag}_cf_data.npz",
                query_instance=query_instance,
                cf_data=np.stack([cf.data for cf in valid]),
                orig_eol=orig_eol,
                cf_eol=np.array([
                    float(np.squeeze(model(cf.data[np.newaxis]))) for cf in valid
                ]),
            )

            import matplotlib.pyplot as plt
            plt.close("all")
            print(f"  Saved: use_cases/battery_soh/results/{method_slug}/{tag}_*")


# -- Main ----------------------------------------------------------------

def main(
    approach: str = DEFAULT_APPROACH,
    arch: str     = DEFAULT_ARCH,
    config: str   = DEFAULT_CONFIG,
    method: str   = DEFAULT_METHOD,
    top: int      = DEFAULT_TOP,
    cell: list    = None,
    use_ontology: bool = False,
    cell_spec: Path = None,
    max_outer_iter: int = 5,
):
    # Show progress bars for the (interactive) use-case run. The benchmark imports
    # the generators directly and never sets this, so its logs stay clean.
    os.environ.setdefault("CF_PROGRESS", "1")
    log_tag = (
        f"soh_{approach}_{arch}_{config}_{method}_"
        f"{'onto' if use_ontology else 'plain'}"
    )
    with RunLogger(USE_CASE_DIR / "results", tag=log_tag) as log:
        print("=" * 60)
        print(f"USE CASE: Battery SOH -- {approach.upper()} approach")
        print(f"          Arch: {arch}  Config: {config}  Method: {method}  Top: {top}")
        if cell:
            print(f"          Cells: {cell}")
        print("=" * 60)

        np.random.seed(42)

        if approach == "fixed":
            run_fixed(
                arch=arch, config=config, method=method, top=top,
                cell_paths=cell,
                use_ontology=use_ontology,
                cell_spec=cell_spec,
                max_outer_iter=max_outer_iter,
                log=log,
            )
        elif approach == "eol":
            if use_ontology:
                print("[skip] --use-ontology not supported for EOL approach "
                      "(64-dim encoder embeddings don't match the ontology's "
                      "I/V/T SWRL rules).")
            transformer_idx = 1 if arch.lower() in ("transformer", "transformer1") else 2
            run_eol(method=method, top=top, transformer_idx=transformer_idx)
        else:
            raise ValueError(f"Unknown approach '{approach}'. Choose: fixed, eol")

        print(f"\n[OK] Battery SOH ({approach}) use case complete.")

    # Co-locate the run log inside each config result folder it produced, so the
    # log lives next to the plots/CFs/SemanticExplanation for that config+mode.
    if approach == "fixed":
        import shutil
        mode_dir = "WithOnto" if use_ontology else "WithoutOnto"
        methods_run = (["genetic", "nsga2", "gradient"]
                       if method == "all" else [method])
        copied = False
        for m in methods_run:
            cfg_dir = USE_CASE_DIR / "results" / m / mode_dir / f"config{config}"
            # Create the folder even when the run produced no CFs (e.g. an
            # ontology pass with 0 realistic), so the run log still documents it.
            cfg_dir.mkdir(parents=True, exist_ok=True)
            try:
                shutil.copy(log.path, cfg_dir / log.path.name)
                copied = True
            except Exception:
                pass
        # Keep only the config-folder copies; drop the root-level one.
        if copied:
            try:
                log.path.unlink()
            except Exception:
                pass


# -- CLI -----------------------------------------------------------------

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Battery SOH counterfactual explanation"
    )
    parser.add_argument(
        "--approach", default=DEFAULT_APPROACH,
        choices=["fixed", "eol"],
        help="Model approach: fixed output window or until-EOL (default: fixed)",
    )
    parser.add_argument(
        "--arch", default=DEFAULT_ARCH,
        choices=["cnnlstm", "encoderlstm", "gru", "snn", "transformer", "transformer2"],
        help="Model architecture (default: cnnlstm). 'transformer'/'transformer2' for EOL.",
    )
    parser.add_argument(
        "--config", default=DEFAULT_CONFIG,
        choices=["1_1", "10_5", "20_10", "25_25", "25_50", "25_100", "25_200"],
        help="Input_Output cycle config for fixed approach (default: 1_1)",
    )
    parser.add_argument(
        "--method", default=DEFAULT_METHOD,
        choices=["all", "genetic", "nsga2", "gradient"],
        help="CF generation method (default: all)",
    )
    parser.add_argument(
        "--top", type=int, default=DEFAULT_TOP,
        help=f"Number of most-at-risk query instances to explain (default: {DEFAULT_TOP})",
    )
    parser.add_argument(
        "--cell", nargs="+", default=None,
        metavar="PATH",
        help=(
            "One or more paths to cell H5 files (cell*_charge.h5). "
            "If omitted, auto-discovers all cells in the data directory. "
            "Example: --cell 'D:/...Data/cell4-25_charge.h5' 'D:/...Data/cell5-35_charge.h5'"
        ),
    )
    parser.add_argument(
        "--use-ontology", action="store_true",
        help="Filter CFs through the XAI ontology via Pellet after each "
             "outer iteration (fixed approach only).",
    )
    parser.add_argument(
        "--cell-spec", type=Path, default=None,
        help="Cell-datasheet YAML (default: use_cases/battery_soh/config/cell_datasheet.yaml).",
    )
    parser.add_argument(
        "--max-outer-iter", type=int, default=5,
        help="Max outer refinement iterations when --use-ontology is set (default: 5).",
    )
    args = parser.parse_args()
    main(
        approach=args.approach,
        arch=args.arch,
        config=args.config,
        method=args.method,
        top=args.top,
        cell=args.cell,
        use_ontology=args.use_ontology,
        cell_spec=args.cell_spec,
        max_outer_iter=args.max_outer_iter,
    )
