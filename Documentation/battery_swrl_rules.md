# Battery Ontology SWRL Rules

This document lists the SWRL rules used for Battery counterfactual realism reasoning.
Each rule section has:
- a short description (what violation it detects),
- the rule itself exactly as encoded in the ontology code.

Source of truth: ontology/code/battery_xai_ontology_builder.py.

The rules are organised into three families. Together they answer the
question *"is this counterfactual realistic?"*:

| Family | Concern | Conclusion class |
|---|---|---|
| **A — CF properties** | Quality of the explanation as a counterfactual | `NotRespectingCFProperties` |
| **B — Datasheet limits** | Physical operating envelope of the cell | `NotConformToDatasheet` |
| **C — Physical laws** | Direction-of-cause coherence between (I, V, T) and (SOC, SOH) | `ViolatesPhysicalLaw` |

A CF that fires no rule is post-classified `RealisticCounterfactual` by
[ontology_injector.py](ontology_injector.py) (SWRL + OWA cannot express
"no rule fired").

---

## Family A — Counterfactual property thresholds

Five rules — one per CF property the framework computes:
`Validity`, `Proximity`, `Sparsity`, `Actionability`, `Plausibility`.
Polarity differs:
- `Validity / Actionability / Plausibility` are **higher-is-better** —
  fail when score < threshold.
- `Proximity / Sparsity` are **lower-is-better** — fail when score >
  threshold.

### A_Validity
Description: Marks a counterfactual as not respecting CF properties when its validity score is below the configured threshold.

Rule:
```swrl
CounterfactualExplanation(?cf) ^ hasCounterfactualProperty(?cf, ?p) ^ Validity(?p) ^ hasValidityScore(?p, ?v) ^ hasCFPropertyThreshold(?cf, ?t) ^ hasValidityThreshold(?t, ?th) ^ lessThan(?v, ?th) -> isValidityRespected(?cf, false) ^ NotRespectingCFProperties(?cf)
```

### A_Proximity
Description: Marks a counterfactual as not respecting CF properties when its proximity score (distance to the query) exceeds the configured threshold.

Rule:
```swrl
CounterfactualExplanation(?cf) ^ hasCounterfactualProperty(?cf, ?p) ^ Proximity(?p) ^ hasProximityScore(?p, ?v) ^ hasCFPropertyThreshold(?cf, ?t) ^ hasProximityThreshold(?t, ?th) ^ greaterThan(?v, ?th) -> isProximityRespected(?cf, false) ^ NotRespectingCFProperties(?cf)
```

### A_Sparsity
Description: Marks a counterfactual as not respecting CF properties when its sparsity score (number of changed features) exceeds the configured threshold.

Rule:
```swrl
CounterfactualExplanation(?cf) ^ hasCounterfactualProperty(?cf, ?p) ^ Sparsity(?p) ^ hasSparsityScore(?p, ?v) ^ hasCFPropertyThreshold(?cf, ?t) ^ hasSparsityThreshold(?t, ?th) ^ greaterThan(?v, ?th) -> isSparsityRespected(?cf, false) ^ NotRespectingCFProperties(?cf)
```

### A_Actionability
Description: Marks a counterfactual as not respecting CF properties when its actionability score is below the configured threshold.

Rule:
```swrl
CounterfactualExplanation(?cf) ^ hasCounterfactualProperty(?cf, ?p) ^ Actionability(?p) ^ hasActionabilityScore(?p, ?v) ^ hasCFPropertyThreshold(?cf, ?t) ^ hasActionabilityThreshold(?t, ?th) ^ lessThan(?v, ?th) -> isActionabilityRespected(?cf, false) ^ NotRespectingCFProperties(?cf)
```

### A_Plausibility
Description: Marks a counterfactual as not respecting CF properties when its plausibility score is below the configured threshold.

Rule:
```swrl
CounterfactualExplanation(?cf) ^ hasCounterfactualProperty(?cf, ?p) ^ Plausibility(?p) ^ hasPlausibilityScore(?p, ?v) ^ hasCFPropertyThreshold(?cf, ?t) ^ hasPlausibilityThreshold(?t, ?th) ^ lessThan(?v, ?th) -> isPlausibilityRespected(?cf, false) ^ NotRespectingCFProperties(?cf)
```

---

## Family B — Datasheet conformance limits

### B_VoltageUpper
Description: Flags a CF when its maximum voltage exceeds the cell charge cutoff voltage.

Rule:
```swrl
CounterfactualExplanation(?cf) ^ hasCounterfactualTimeSeries(?cf, ?cfts) ^ explainsQueryInstance(?cf, ?qi) ^ referencesCellSpecification(?qi, ?spec) ^ hasChargeCutoffVoltage(?spec, ?vmax) ^ hasMaxVoltage(?cfts, ?vcf) ^ greaterThan(?vcf, ?vmax) -> isVoltageUpperLimitRespected(?cf, false) ^ NotConformToDatasheet(?cf)
```

### B_VoltageLower
Description: Flags a CF when its minimum voltage goes below the cell discharge cutoff voltage.

Rule:
```swrl
CounterfactualExplanation(?cf) ^ hasCounterfactualTimeSeries(?cf, ?cfts) ^ explainsQueryInstance(?cf, ?qi) ^ referencesCellSpecification(?qi, ?spec) ^ hasDischargeCutoffVoltage(?spec, ?vmin) ^ hasMinVoltage(?cfts, ?vcf) ^ lessThan(?vcf, ?vmin) -> isVoltageLowerLimitRespected(?cf, false) ^ NotConformToDatasheet(?cf)
```

### B_MaxTemperature
Description: Flags a CF when its maximum temperature exceeds the datasheet maximum operating temperature.

Rule:
```swrl
CounterfactualExplanation(?cf) ^ hasCounterfactualTimeSeries(?cf, ?cfts) ^ explainsQueryInstance(?cf, ?qi) ^ referencesCellSpecification(?qi, ?spec) ^ hasMaxOperatingTemperature(?spec, ?tmax) ^ hasMaxTemperature(?cfts, ?tcf) ^ greaterThan(?tcf, ?tmax) -> isMaxTemperatureRespected(?cf, false) ^ NotConformToDatasheet(?cf)
```

### B_MinTemperature
Description: Flags a CF when its minimum temperature goes below the datasheet minimum operating temperature.

Rule:
```swrl
CounterfactualExplanation(?cf) ^ hasCounterfactualTimeSeries(?cf, ?cfts) ^ explainsQueryInstance(?cf, ?qi) ^ referencesCellSpecification(?qi, ?spec) ^ hasMinOperatingTemperature(?spec, ?tmin) ^ hasMinTemperature(?cfts, ?tcf) ^ lessThan(?tcf, ?tmin) -> isMinTemperatureRespected(?cf, false) ^ NotConformToDatasheet(?cf)
```

### B_ContinuousDischargeCurrent
Description: Flags a CF when its mean discharge current exceeds datasheet maximum continuous current.

Rule:
```swrl
CounterfactualExplanation(?cf) ^ hasCounterfactualTimeSeries(?cf, ?cfts) ^ explainsQueryInstance(?cf, ?qi) ^ referencesCellSpecification(?qi, ?spec) ^ hasMaxContinuousCurrent(?spec, ?imax) ^ hasMeanDischargeCurrent(?cfts, ?icf) ^ greaterThan(?icf, ?imax) -> isContinuousDischargeCurrentRespected(?cf, false) ^ NotConformToDatasheet(?cf)
```

### B_PeakDischargeCurrent
Description: Flags a CF when its maximum discharge current exceeds datasheet maximum peak discharge current.

Rule:
```swrl
CounterfactualExplanation(?cf) ^ hasCounterfactualTimeSeries(?cf, ?cfts) ^ explainsQueryInstance(?cf, ?qi) ^ referencesCellSpecification(?qi, ?spec) ^ hasMaxPeakDischargeCurrent(?spec, ?ipeak) ^ hasMaxDischargeCurrent(?cfts, ?icf) ^ greaterThan(?icf, ?ipeak) -> isPeakDischargeCurrentRespected(?cf, false) ^ NotConformToDatasheet(?cf)
```

### B_ChargeCurrentLimit
Description: Flags a CF when its maximum charge current exceeds datasheet maximum charge current.

Rule:
```swrl
CounterfactualExplanation(?cf) ^ hasCounterfactualTimeSeries(?cf, ?cfts) ^ explainsQueryInstance(?cf, ?qi) ^ referencesCellSpecification(?qi, ?spec) ^ hasMaxChargeCurrent(?spec, ?imax) ^ hasMaxChargeCurrentInSeries(?cfts, ?icf) ^ greaterThan(?icf, ?imax) -> isChargeCurrentLimitRespected(?cf, false) ^ NotConformToDatasheet(?cf)
```

---

## Family C — Physical-law consistency

Each rule has the form:
*target-kind gate ∧ direction gate (target vs. original) ∧ aggregate
comparison + tolerance band → `is<Law>Respected(?cf, false) ∧
ViolatesPhysicalLaw(?cf)`*.

The CF's aggregate is compared against the **query's** aggregate (same
property on `hasQueryTimeSeries`). Tolerance bands absorb sub-resolution
generator noise.

### SOC laws (target = "SOC")

#### C_CoulombCounting_Up
Description: For SOC↑ targets, flags a CF when its net signed mean current is *lower* than the query's beyond tolerance — i.e., the CF discharges more (or charges less) than the query, contradicting Coulomb counting.

Rule:
```swrl
CounterfactualExplanation(?cf) ^ hasPredictedTarget(?cf, "SOC") ^ hasOriginalValue(?cf, ?orig) ^ hasTargetValue(?cf, ?target) ^ greaterThan(?target, ?orig) ^ hasCounterfactualTimeSeries(?cf, ?cfts) ^ hasMeanCurrentSigned(?cfts, ?icf) ^ explainsQueryInstance(?cf, ?qi) ^ hasQueryTimeSeries(?qi, ?qts) ^ hasMeanCurrentSigned(?qts, ?iq) ^ subtract(?diff, ?iq, ?icf) ^ greaterThan(?diff, 0.02) -> isCoulombCountingLawRespected(?cf, false) ^ ViolatesPhysicalLaw(?cf)
```

#### C_CoulombCounting_Down
Description: For SOC↓ targets, flags a CF when its net signed mean current is *higher* than the query's beyond tolerance — the CF charges more than the query while claiming SOC drops.

Rule:
```swrl
CounterfactualExplanation(?cf) ^ hasPredictedTarget(?cf, "SOC") ^ hasOriginalValue(?cf, ?orig) ^ hasTargetValue(?cf, ?target) ^ lessThan(?target, ?orig) ^ hasCounterfactualTimeSeries(?cf, ?cfts) ^ hasMeanCurrentSigned(?cfts, ?icf) ^ explainsQueryInstance(?cf, ?qi) ^ hasQueryTimeSeries(?qi, ?qts) ^ hasMeanCurrentSigned(?qts, ?iq) ^ subtract(?diff, ?icf, ?iq) ^ greaterThan(?diff, 0.02) -> isCoulombCountingLawRespected(?cf, false) ^ ViolatesPhysicalLaw(?cf)
```

#### C_OCVSOC_Endpoint_Up
Description: For SOC↑ targets, flags a CF when its end-of-charge max voltage is *lower* than the query's beyond tolerance. On LFP cells the OCV plateau makes mean voltage a poor SOC proxy; max voltage at the end of a charge step tracks SOC much better.

Rule:
```swrl
CounterfactualExplanation(?cf) ^ hasPredictedTarget(?cf, "SOC") ^ hasOriginalValue(?cf, ?orig) ^ hasTargetValue(?cf, ?target) ^ greaterThan(?target, ?orig) ^ hasCounterfactualTimeSeries(?cf, ?cfts) ^ hasMaxVoltage(?cfts, ?vcf) ^ explainsQueryInstance(?cf, ?qi) ^ hasQueryTimeSeries(?qi, ?qts) ^ hasMaxVoltage(?qts, ?vq) ^ subtract(?diff, ?vq, ?vcf) ^ greaterThan(?diff, 0.01) -> isOCVSOCEndpointLawRespected(?cf, false) ^ ViolatesPhysicalLaw(?cf)
```

#### C_OCVSOC_Endpoint_Down
Description: For SOC↓ targets, flags a CF when its end-of-charge max voltage is *higher* than the query's beyond tolerance.

Rule:
```swrl
CounterfactualExplanation(?cf) ^ hasPredictedTarget(?cf, "SOC") ^ hasOriginalValue(?cf, ?orig) ^ hasTargetValue(?cf, ?target) ^ lessThan(?target, ?orig) ^ hasCounterfactualTimeSeries(?cf, ?cfts) ^ hasMaxVoltage(?cfts, ?vcf) ^ explainsQueryInstance(?cf, ?qi) ^ hasQueryTimeSeries(?qi, ?qts) ^ hasMaxVoltage(?qts, ?vq) ^ subtract(?diff, ?vcf, ?vq) ^ greaterThan(?diff, 0.01) -> isOCVSOCEndpointLawRespected(?cf, false) ^ ViolatesPhysicalLaw(?cf)
```

### SOH laws (target = "SOH")

All SOH laws gate on **target SOH > original SOH** — a CF asking for
better health must not crank up an aging-driving stress factor.

#### C_Arrhenius_SOH
Description: For SOH↑ targets, flags a CF when its mean temperature increases beyond tolerance. Calendar + cycle aging rate scales as exp(-Ea/RT) and is strictly monotone in T.

Rule:
```swrl
CounterfactualExplanation(?cf) ^ hasPredictedTarget(?cf, "SOH") ^ hasOriginalValue(?cf, ?orig) ^ hasTargetValue(?cf, ?target) ^ greaterThan(?target, ?orig) ^ hasCounterfactualTimeSeries(?cf, ?cfts) ^ hasMeanTemperature(?cfts, ?tcf) ^ explainsQueryInstance(?cf, ?qi) ^ hasQueryTimeSeries(?qi, ?qts) ^ hasMeanTemperature(?qts, ?tq) ^ subtract(?diff, ?tcf, ?tq) ^ greaterThan(?diff, 0.5) -> isArrheniusSOHLawRespected(?cf, false) ^ ViolatesPhysicalLaw(?cf)
```

#### C_ChargeCRate_SOH
Description: For SOH↑ targets, flags a CF when its peak charge current increases beyond tolerance. High C-rate charging drives lithium plating on the graphite anode → permanent capacity loss.

Rule:
```swrl
CounterfactualExplanation(?cf) ^ hasPredictedTarget(?cf, "SOH") ^ hasOriginalValue(?cf, ?orig) ^ hasTargetValue(?cf, ?target) ^ greaterThan(?target, ?orig) ^ hasCounterfactualTimeSeries(?cf, ?cfts) ^ hasMaxChargeCurrentInSeries(?cfts, ?icf) ^ explainsQueryInstance(?cf, ?qi) ^ hasQueryTimeSeries(?qi, ?qts) ^ hasMaxChargeCurrentInSeries(?qts, ?iq) ^ subtract(?diff, ?icf, ?iq) ^ greaterThan(?diff, 0.1) -> isChargeCRateSOHLawRespected(?cf, false) ^ ViolatesPhysicalLaw(?cf)
```

#### C_DischargeCurrent_SOH
Description: For SOH↑ targets, flags a CF when its mean discharge current increases beyond tolerance — sustained high-magnitude discharge drives particle cracking and impedance growth.

Rule:
```swrl
CounterfactualExplanation(?cf) ^ hasPredictedTarget(?cf, "SOH") ^ hasOriginalValue(?cf, ?orig) ^ hasTargetValue(?cf, ?target) ^ greaterThan(?target, ?orig) ^ hasCounterfactualTimeSeries(?cf, ?cfts) ^ hasMeanDischargeCurrent(?cfts, ?icf) ^ explainsQueryInstance(?cf, ?qi) ^ hasQueryTimeSeries(?qi, ?qts) ^ hasMeanDischargeCurrent(?qts, ?iq) ^ subtract(?diff, ?icf, ?iq) ^ greaterThan(?diff, 0.05) -> isDischargeCurrentSOHLawRespected(?cf, false) ^ ViolatesPhysicalLaw(?cf)
```

#### C_VoltageStress_SOH
Description: For SOH↑ targets, flags a CF when the time spent above charge-cutoff voltage increases beyond tolerance — dwell at high SOC drives SEI growth and cathode dissolution.

Rule:
```swrl
CounterfactualExplanation(?cf) ^ hasPredictedTarget(?cf, "SOH") ^ hasOriginalValue(?cf, ?orig) ^ hasTargetValue(?cf, ?target) ^ greaterThan(?target, ?orig) ^ hasCounterfactualTimeSeries(?cf, ?cfts) ^ hasTimeAboveChargeCutoff(?cfts, ?scf) ^ explainsQueryInstance(?cf, ?qi) ^ hasQueryTimeSeries(?qi, ?qts) ^ hasTimeAboveChargeCutoff(?qts, ?sq) ^ subtract(?diff, ?scf, ?sq) ^ greaterThan(?diff, 5) -> isVoltageStressSOHLawRespected(?cf, false) ^ ViolatesPhysicalLaw(?cf)
```

#### C_LowTempCharging_SOH
Description: For SOH↑ targets, flags a CF when its minimum temperature drops beyond tolerance. Charging below ~5 °C drives lithium plating even at moderate currents (the diffusion barrier rises faster than the kinetics).

Rule:
```swrl
CounterfactualExplanation(?cf) ^ hasPredictedTarget(?cf, "SOH") ^ hasOriginalValue(?cf, ?orig) ^ hasTargetValue(?cf, ?target) ^ greaterThan(?target, ?orig) ^ hasCounterfactualTimeSeries(?cf, ?cfts) ^ hasMinTemperature(?cfts, ?tcf) ^ explainsQueryInstance(?cf, ?qi) ^ hasQueryTimeSeries(?qi, ?qts) ^ hasMinTemperature(?qts, ?tq) ^ subtract(?diff, ?tq, ?tcf) ^ greaterThan(?diff, 0.5) -> isLowTempChargingSOHLawRespected(?cf, false) ^ ViolatesPhysicalLaw(?cf)
```

#### C_VoltageWindow_SOH
Description: For SOH↑ targets, flags a CF when its voltage window (max V − min V) widens beyond tolerance versus the query's. A wider voltage window over a window proxies a deeper depth-of-discharge, which correlates with cycle-life loss.

Rule:
```swrl
CounterfactualExplanation(?cf) ^ hasPredictedTarget(?cf, "SOH") ^ hasOriginalValue(?cf, ?orig) ^ hasTargetValue(?cf, ?target) ^ greaterThan(?target, ?orig) ^ hasCounterfactualTimeSeries(?cf, ?cfts) ^ hasMaxVoltage(?cfts, ?vmax_cf) ^ hasMinVoltage(?cfts, ?vmin_cf) ^ subtract(?win_cf, ?vmax_cf, ?vmin_cf) ^ explainsQueryInstance(?cf, ?qi) ^ hasQueryTimeSeries(?qi, ?qts) ^ hasMaxVoltage(?qts, ?vmax_q) ^ hasMinVoltage(?qts, ?vmin_q) ^ subtract(?win_q, ?vmax_q, ?vmin_q) ^ subtract(?diff, ?win_cf, ?win_q) ^ greaterThan(?diff, 0.05) -> isVoltageWindowSOHLawRespected(?cf, false) ^ ViolatesPhysicalLaw(?cf)
```

---

## Aggregates referenced by Family B and Family C

Defined as data properties on `TimeSeriesInput`, populated by
[ontology_injector.py](ontology_injector.py)'s `_compute_aggregates`:

| Property | Channel | Aggregate |
|---|---|---|
| `hasMaxVoltage` / `hasMinVoltage` / `hasMeanVoltage` | V | max / min / mean |
| `hasMaxTemperature` / `hasMinTemperature` / `hasMeanTemperature` | T | max / min / mean |
| `hasMaxChargeCurrentInSeries` | I (positive) | max(I[I>0]) |
| `hasMaxDischargeCurrent` | I (negative) | max(\|I[I<0]\|) |
| `hasMeanDischargeCurrent` | I (negative) | mean(\|I[I<0]\|) |
| `hasMeanCurrentSigned` | I | mean(I) — signed: + = net charge, − = net discharge |
| `hasTimeAboveChargeCutoff` | V | count of timesteps with V ≥ charge cutoff |
