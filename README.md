# Sensitivity and Ontology-Guided Counterfactual Explanation Generation for Battery State Estimation (SOC & SOH)

Extended version of the ICAART 2025 SOC paper: the framework now covers both
**State of Charge (SOC)** and **State of Health (SOH)** estimation for Lithium
Iron Phosphate (LFP) cells, with an ontology-guided refinement loop, a
semantic-explanation layer, and a full benchmark against competing
counterfactual methods.

## Abstract (original SOC paper)
Deep learning models have demonstrated exceptional performance in estimating battery parameters such as
State Of Charge (SOC) and State Of Health (SOH) in electric vehicles. However, their black-box nature hin-
ders interpretability, which is critical in safety-sensitive applications. In this work, we introduce a Sensitivity
and Ontology-Guided Counterfactual Explanation method (SOCEG) for generating counterfactual explana-
tions in multivariate time series regression tasks. SOCEG combines a gradient-based technique to identify key
data segments for modification with an ontology-driven validator to enforce domain constraints and preserve
feature correlations, ensuring plausibility and realism. Unlike conventional methods, it does not require an
initial population and progressively refines counterfactual quality across iterations. We evaluate SOCEG on
SOC estimation for Lithium Iron Phosphate (LFP) cells and benchmark it against four baselines, including
GENO-TOPSIS and NSGA-II. Results demonstrate that SOCEG consistently surpasses existing approaches
in dissimilarity, implausibility, instability, and runtime, while providing actionable insights into feature modi-
fications, thereby enhancing the model interpretability.

## What the extended version adds
- **SOH use case** (`use_cases/battery_soh/`): counterfactuals on fixed-window
  SOH prediction (CNN-LSTM, Encoder-LSTM, GRU, SNN, Transformer) over
  (37500, 3) charge profiles (Voltage, Current, Temperature), across input
  configurations `1_1` … `25_25`.
- **Ontology-guided refinement** (`ontology/`): a battery XAI ontology
  (OWL + SWRL, Pellet reasoner) validates candidate counterfactuals against
  CF-quality thresholds, cell-datasheet limits, and physical laws
  (Arrhenius, OCV–SOC, voltage-stress). Violations are fed back to the
  generators as constraint hints (`ontology/code/ontology_refiner.py`).
- **Semantic explanations** (`use_cases/battery_soh/kg_result/`): a knowledge
  graph linking each realistic counterfactual to the physical phenomenon
  (temperature / current intervention) that explains the predicted SOH gain.
- **Benchmark suite** (`benchmarks/`, `competitors/`): SOCEG (gradient),
  GENO-TOPSIS (genetic), NSGA-II, AB-CF and CoMTE-GA compared on validity,
  proximity, sparsity, plausibility, and runtime for both SOC and SOH.

## Repository layout
```
core/            Counterfactual data model, problem config, metrics
generation/      Generators: genetic (GENO-TOPSIS), NSGA-II, gradient (SOCEG)
ontology/        OWL ontologies, SWRL rules, Pellet validator + refiner loop
validation/      Generic (non-ontology) CF validator
visualization/   Plots and comparison tables
data/            Shared loaders, preprocessing, ontology files
use_cases/
  battery_soc/   SOC estimation: code, config, data, models, results
  battery_soh/   SOH prediction: code, config, results, semantic KG results
benchmarks/      Benchmark runners + per-method results (SOC and SOH)
competitors/     AB-CF and CoMTE-GA baseline implementations
Documentation/   SOC/SOH docs, SWRL rule reference, framework overview
tests/           Smoke tests
```

## Running
```bash
pip install -r requirements.txt

# SOC counterfactuals
python use_cases/battery_soc/code/test.py

# SOH counterfactuals (example: Encoder-LSTM, 25_25 config, all methods, with ontology)
python use_cases/battery_soh/code/test.py \
    --approach fixed --arch encoderlstm --config 25_25 \
    --method all --use-ontology
```
The ontology validator requires Java (Pellet is invoked through owlready2).

**Note on large artifacts:** trained SOH model weights (~3 GB) and raw cell
H5 files are not tracked in this repository; contact the authors to obtain
them. Result plots, metrics (JSON/NPZ), run summaries, and the exported
ontologies for every experiment are included under
`use_cases/*/results/` and `benchmarks/results/`.

## Citation
If you use this approach in your work, please cite the following paper:
```latex
@inproceedings{slimane2025,
  title={Sensitivity and Ontology-Guided Counterfactual Explanation Generation for battery state of charge estimation},
  author={Slimane Arbaoui, Ali Ayadi, Ahmed Samet, Tedjani Mesbahi and Romuald Boné},
  booktitle={International Conference on Agents and Artificial Intelligence (ICAART)},
  year={2025}
}
```
