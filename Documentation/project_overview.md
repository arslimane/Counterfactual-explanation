---
name: Project Overview — Counterfactual Explanation Framework
description: Full picture of the repo: what each top-level folder contains, what each generator method does, per-use-case status, ontology pipeline flow
type: project
originSessionId: 4d705374-92d6-44e5-a55c-2b9f4d7aacae
---
# Counterfactual Explanation Framework — State Snapshot

Framework for generating, validating, and explaining counterfactual
examples on tabular, time-series, and image data. Six use cases share one
core engine, one CF data model, and (for some) an ontology-guided
refinement loop.

## Top-level layout

```
Counterfactual-explanation/
├── core/           CF data model + metrics + problem config
├── generation/     Generators: genetic, NSGA-II, gradient
├── validation/     Generic CEVO validator (non-ontology)
├── visualization/  CFVisualizer (plots + comparison tables)
├── ontology/       OWL ontologies + Pellet-backed validator/refiner
├── use_cases/      Six per-use-case projects (see below)
├── app/            Streamlit/FastAPI entry point (app.py)
├── tests/          Per-use-case smoke tests
└── data/           Shared small datasets (mostly empty; data lives under use_cases/)
```

## Per-folder contents

### `core/`
- `counterfactual.py` — `Counterfactual` dataclass (data, prediction,
  validity/proximity/diversity/sparsity/shape_score, `realistic` flag)
  and `CounterfactualSet` (filter_valid, dedup, etc.).
- `problem.py` — `ProblemConfig` (REGRESSION vs CLASSIFICATION, direction
  "greater"/"less"/"target-class").
- `metrics.py` — `CFMetrics` (static helpers) + `CFEvaluator` (aggregates
  over a set, stability analysis across queries).

### `generation/`
- `base.py` — `CFGenerator` abstract base (defines `.generate(...)` API
  and a `.validator` hook that refiners plug into).
- `genetic.py` — `GeneticCFGenerator`, shape-aware genetic search with
  two selection strategies:
  - **GENO-TOPSIS** — TOPSIS multi-criteria ranking on
    (validity, proximity, diversity, sparsity, shape_score).
  - **NSGA-II** — Pareto-front ranking on the same 5 objectives.
  Enhancements: Hann-window smooth crossover, frequency-domain mutation,
  L1 soft-threshold on mutation delta, DTW-based shape score.
- `gradient.py` — `GradientCFGenerator`, gradient-descent CF search with:
  query-anchored start, n inner steps per outer iteration, RMSProp-style
  per-feature gradient normalisation, low-pass FFT filter + Gaussian
  smoothing, trend alignment (amplify grad components that agree with
  query slope), L1 soft-threshold, shape-blend anchor, Savitzky-Golay
  final polish.
- `shape_utils.py` — shared shape primitives (cosine blend,
  soft_threshold, shape_preservation_score, frequency filter, etc.).
- `xquality_wrapper.py` — image-specific wrapper (xquality use case).

### `validation/` — **legacy, app-only**
- `base.py` — validator base class (defines `OntologyValidator` ABC).
- `cevo.py` — `CEVOValidator`, generic Pellet-backed validator against
  `ontology/CounterfactualValidationOntology.owl`.
- **Usage:** only imported by `app/app.py:479` (Streamlit/FastAPI entry
  point). **No use case under `use_cases/` imports `validation/`.** The
  battery/SOH/SOC/drilling pipelines use `ontology/code/ontology_validator.py`
  instead. Two parallel validators coexist — if you're adding a new use
  case, follow the `ontology/code/` path, not this one.

### `visualization/`
- `visualizer.py` — `CFVisualizer`: print_comparison, plot_time_series,
  plot_feature_changes, plot_predictions, plot_comparison_table,
  plot_prediction_curves. Takes optional `denorm_fn` and `decode_fn` so
  it can plot in physical units (for SOH) or decoded embeddings (EOL).

### `ontology/`
- `owlFiles/` — **shared OWL files** (hosts `battery_xai_ontology.owl`
  etc. — also duplicated under `Data/Ontologies/Energetic/` which is
  what the SOH use case loads).
- `code/`
  - `battery_xai_ontology_builder.py` — programmatically constructs the
    battery ontology (classes, properties, SWRL rules).
  - `mqpom_ontology_builder.py` — MQPOM (Manufacturing Quality) ontology
    builder used by xquality/drilling.
  - `cell_datasheet.py` — `CellDatasheet` dataclass; loads
    `cell_datasheet.yaml` and attaches it as a `BatteryCellSpecification`
    individual.
  - `ontology_injector.py` — builds TimeSeriesInput individuals with
    aggregate data properties (hasMax/MinVoltage, hasMax/MeanTemperature,
    hasMaxCharge/DischargeCurrent, hasTimeAboveChargeCutoff) and runs
    Pellet. Supports `detailed=False` (skip per-timestep Measurement
    individuals — crucial for 37500-step SOH windows).
  - `ontology_validator.py` — `OntologyValidator`: injects CF candidates,
    runs Pellet, keeps only those classified `RealisticCounterfactual`.
    Tracks per-rule violation breakdown in `ValidationMetrics`.
  - `ontology_refiner.py` — `OntologyRefiner`: outer loop that feeds
    validator metrics back as `ConstraintHints` into the next generator
    iteration (the "teaching" signal). Terminates on `reached_target`,
    `stalled` (hints converged + no new CFs), or `max_outer_iter`.
  - `constraint_feedback.py` — `ConstraintHints` + `hints_from_metrics`:
    translates validator violations into generator knobs (per-feature
    clamps, direction bias, weight adjustments).
  - `run_logger.py` — `RunLogger` context manager (log_block, etc.).
  - `run_metrics.py` — `ValidationMetrics`, `CFClassification`,
    `IterationMetrics`, `RunMetrics` dataclasses + summary_line/save_json.
  - `tests/` — unit tests for the ontology pipeline.

### `tests/`
Per-use-case smoke tests (`test_<usecase>.py`) plus `run_all.py`.

## Use cases — status matrix

| Use case | Data shape | Model arch | Approach | Ontology support | Notes |
|---|---|---|---|---|---|
| **adult** | tabular | classifier | CF on income prediction | No | Minimal, UCI Adult dataset |
| **drilling** | time-series | — | Drilling-process anomaly | Yes (MQPOM) | |
| **power_consumption** | time-series | — | Household power CF | No | |
| **battery_soc** | time-series (3-ch) | — | SOC estimation CF | Yes (battery ontology) | |
| **battery_soh** | time-series (T=37500, 3-ch) | CNNLSTM / EncoderLSTM / GRU / SNN / Transformer | `fixed` (predict Y future SOH from X input cycles) **or** `eol` (full degradation curve) | Yes (Family A/B/C SWRL rules) | Main focus; see battery_soh_fixes.md + battery_soh_ontology_validation.md |
| **xquality** | images | — | Defect detection CF | Yes (MQPOM) | Data + code live under `E:\Xquality`, shared with other projects |

## Battery SOH — the most developed use case

### Entry point
```
python use_cases/battery_soh/code/test.py \
    --approach {fixed,eol} \
    --arch {cnnlstm,encoderlstm,gru,snn,transformer,transformer2} \
    --config {1_1,10_5,20_10,25_25,25_50,25_100,25_200} \
    --method {all,genetic,nsga2,gradient} \
    --top N \
    [--cell PATH ...] \
    [--use-ontology] \
    [--cell-spec YAML] \
    [--max-outer-iter N]
```

### Five-phase pipeline (fixed approach)
1. **Load data** — read cell H5 files, slice into (N, 37500, 3) windows.
2. **Load model** — Keras SavedModel (CNNLSTM/EncoderLSTM) or PyTorch
   (GRU/SNN); wrap in `FixedWindowSOHModel` adapter.
3. **Score test windows** — score `SCORE_LIMIT` windows (currently 200
   after earlier reduction from 2000 for speed), pick the `top` lowest-
   SOH windows as queries. This is still the wall-clock bottleneck on
   CPU.
4. **Generate CFs** — for each query, run the selected generator(s)
   seeded with `x_test[:POP_SEED_SIZE]` (= 50) as the initial population.
   Goal: find a profile that would yield *higher* predicted SOH.
5. **Visualize + save** — plots, comparison tables, `.npz` arrays,
   optional metrics JSON.

### Ontology mode (`--use-ontology`)
Wraps the generator in `OntologyRefiner`, which runs up to
`max_outer_iter=5` iterations of (generate → Pellet validate → build
hints → re-seed). Pellet is invoked via owlready2 as an external Java
process (~1.2s per call).

SWRL rule families:
- **Family A** — CF-quality thresholds (validity/proximity/sparsity/
  diversity/plausibility/actionability/physical_consistency).
- **Family B** — datasheet limits (voltage cutoffs, current ratings,
  temperature range). **Currently over-strict for fast-charge data —
  see battery_soh_ontology_validation.md.**
- **Family C** — physical-law rules (Arrhenius, OCV-SOC, discharge
  current SOH, voltage stress SOH). Compares CF aggregates against the
  query's.

### Key paths
- **Models in repo**: `use_cases/battery_soh/models/{fixed_window/{arch},eol/}`
- **Raw data on D:**: `D:/INSA_DATA/Data/LFP/ResultTheo/All/cell*-*_charge.h5`
- **Ontology OWL**: `Data/Ontologies/Energetic/battery_xai_ontology.owl`
- **Datasheet YAML**: `use_cases/battery_soh/config/cell_datasheet.yaml`
- **Results**: `use_cases/battery_soh/results/{genetic,nsga2,gradient}/` and
  `.log` files at `use_cases/battery_soh/results/soh_*.log`

## Two parallel validator stacks (watch out)

The repo has **two separate ontology-validation code paths** that do
similar things but are not interchangeable:

| Stack | Code | OWL file | Used by |
|---|---|---|---|
| CEVO (legacy) | `validation/cevo.py` (`CEVOValidator`) | `ontology/CounterfactualValidationOntology.owl` | `app/app.py` only |
| Battery XAI (active) | `ontology/code/ontology_validator.py` (`OntologyValidator`) + `ontology_refiner.py` | `Data/Ontologies/Energetic/battery_xai_ontology.owl` | `use_cases/battery_soh/code/test.py` (and battery_soc, drilling by design) |

Use the Battery XAI stack for new work. `validation/` is kept for the
Streamlit app's backward compatibility but is not the canonical path.

## Open issues (as of 2026-04-22)

1. **SWRL validation rejects 100% of CFs** for `encoderlstm_25_25 + genetic
   + --use-ontology` — the query itself violates Family B because the
   fast-charge protocol exceeds rated datasheet values (V max 3.6003 vs
   cutoff 3.6, I max 9.38 A vs `max_charge_current = 4 A`). Fix options
   captured in `battery_soh_ontology_validation.md`.
2. **Scoring phase slow** — 2000 × (37500, 3) CNN-LSTM inferences on CPU
   take many minutes. `SCORE_LIMIT=200` is now in use; could still add a
   `--score-limit` CLI flag.
3. **EOL Transformer loading** — previously fixed by rebuilding the
   Keras 3 architecture and loading weights from H5 directly
   (`_build_eol_transformer_from_weights` in `soh_loader.py`).

## Prior cleanup / migrations
- 2026-04-21: flattened repo — deleted legacy top-level `DataSets/`,
  `Models/`, `Results/`, `Ontologies/` in favour of per-use-case folders.
- Path split: models in-repo, raw cells on external D: drive (too large).
- Xquality: data + code stay outside the repo under `E:\Xquality`.

## Where to start next time

- **Add a new use case** → copy the battery_soc/battery_soh layout.
- **Fix the "0 realistic CFs" issue** → start with the diagnostic in
  `battery_soh_ontology_validation.md`, then pick fix (a), (b), or (c).
- **Speed up scoring** → add `--score-limit` flag or switch to GPU.
- **Understand a generator** → read the module docstring; each one
  (`genetic.py`, `gradient.py`) opens with an algorithm summary.
