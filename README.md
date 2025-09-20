# Sensitivity and Ontology-Guided Counterfactual Explanation Generation for battery state of charge estimation

## Abstract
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


## Citation
```latex
If you use this approach in your work, please cite the following paper:
@inproceedings{slimane2025,
  title={Sensitivity and Ontology-Guided Counterfactual Explanation Generation for battery state of charge estimation},
  author={Slimane Arbaoui, Ali Ayadi, Ahmed Samet, Tedjani Mesbahi and Romuald Boné},
  booktitle={International Conference on Agents and Artificial Intelligence (ICAART)},
  
  year={2025}
}
```
