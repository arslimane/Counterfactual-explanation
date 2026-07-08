# SOC Knowledge Graph Result

- **Use case**: `battery_soc`
- **Method**: `gradient`
- **Model**: SOC LSTM Model (soc_simple_prediction1.h5)
- **Direction**: greater (CF aims to increase SOC)
- **Run id**: `qi0_greater_20260602_153847`
- **Generated**: 2026-06-02T15:38:50.608732

## 1. Cell under investigation

- **Name**: A123 LFP 18650 (300749-006)
- **Part number**: 300749-006
- **Individual**: `Cell_A123_LFP_18650__300749_006__qi0_greater_20260602_153847`
- **Nominal voltage**: 3.300 V
- **Nominal capacity**: 1.200 Ah
- **Charge cutoff**: 3.600 V
- **Discharge cutoff**: 2.000 V
- **Operating temperature**: -30.0 C to 55.0 C
- **Max charge current (datasheet)**: 4.000 A
- **Max continuous current**: 30.000 A

## 2. Input time-series summary

| Feature | Unit | Min | Max | Mean | Std | P05 | P95 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | -0.0000 | 3.6011 | 2.8777 | 1.0582 | 0.6784 | 3.6005 |
| Voltage | V | 2.0264 | 3.2033 | 2.6785 | 0.3455 | 2.0942 | 3.1636 |
| Temperature | C | 31.2669 | 31.6325 | 31.5497 | 0.1018 | 31.3486 | 31.6325 |

## 3. Model prediction on the query

The model **SOC LSTM Model (soc_simple_prediction1.h5)** predicts **SOC = 0.0676** for the cell above using the input window summarised in section 2.

The counterfactual generator (`gradient`) was asked to find inputs whose predicted SOC would be **greater** than this baseline.

## 4. What happened to this cell (observable phenomena)

We track a small, scientifically-grounded set of phenomena that can be detected directly from the I / V / T traces of this single window. For **SOC** the catalogue is: temperature effect on V<->SOC, voltage hysteresis between charge and discharge, and polarization overpotential / IR drop. Each carries an observability rule, a mitigation hint and the citations that ground it.

**2 observable phenomenon event(s)** were detected. Each is materialised as an `OperatingEpisode` individual in the KG and linked to the underlying `BatteryPhenomenon` it instantiates.

- **Temperature Effect on V<->SOC** (`SOCTemperatureEffectEpisode_qi0_greater_20260602_153847_0`, severity = `low`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 31.5497 C
  - Narrative: The cell operated hot (mean T = 31.55 C, 6.55 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward.
  - **Observed signal**: mean(T) = 31.55 C, min(T) = 31.27 C, max(T) = 31.63 C; reference OCV-table window is 20-25 C, deviation = 6.55 C (hot)
  - Triggers phenomenon(a): Temperature Effect on V<->SOC
  - **Phenomenon class**: `LowTemperatureDegradation`
  - **Observability rule**: Bidirectional: emit if the window's mean temperature lies more than 5 C outside the 20-25 C reference range the OCV table was characterised against. Cold (mean T < 15 C) biases V-based SOC downward; hot (mean T > 30 C) biases it upward.
  - **Mitigation hint**: Use a temperature-dependent OCV table or a temperature-aware equivalent-circuit / Kalman model with a temperature state, as in Plett (J. Power Sources 2004 Part 2).
  - **References**: Zhang et al. 2018, Energies 11(9), 2408 - OCV and SOC characterization of high-capacity Li-ion battery under different temperatures - https://doi.org/10.3390/en11092408; Plett 2004, J. Power Sources 134(2), 262-276 - EKF for BMS, Part 2: Modeling and Identification - https://doi.org/10.1016/j.jpowsour.2004.02.032; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature-dependent ageing mechanisms (defines the 25 C regime boundary) - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Polarization Overpotential / IR Drop (sustained)** (`SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_153847_1`, severity = `high`)
  - When: timesteps 9-99 (91 steps)
  - Magnitude: 1.0566 V
  - Narrative: Across 91 steps of sustained load (|I| ~ 3.109 A), the terminal voltage drifted across a 1.0566 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it.
  - **Observed signal**: Sustained |I| ~ 3.109 A over 91 steps; V drifted across 1.0566 V range (threshold 0.0500 V)
  - Triggers phenomenon(a): Polarization Overpotential / IR Drop
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: Two complementary signals. (a) step-onset: at any current step where |dI| > 1 A, the immediate |dV| at the transition exceeds 0.05 V (= R*dI + eta). (b) sustained-load drift: across any sustained window (|I| > 1 A for >= 8 steps), the V range under near-constant current exceeds 0.05 V (polarization + diffusion build-up).
  - **Mitigation hint**: Apply a rest-period correction, use Plett's RC ECM (J. Power Sources 2004 Parts 2-3), or run a Kalman filter that carries explicit polarization states.
  - **References**: Plett 2004, J. Power Sources 134(2), 262-276 - EKF for BMS Part 2: Modeling and Identification - https://doi.org/10.1016/j.jpowsour.2004.02.032; Plett 2004, J. Power Sources 134(2), 277-292 - EKF for BMS Part 3: State and Parameter Estimation - https://doi.org/10.1016/j.jpowsour.2004.02.033; Yang et al. 2018, PNAS 115(28), 7266-7271 - Fast charging of Li-ion batteries at all temperatures (graphite anode potential vs Li/Li+ threshold) - https://doi.org/10.1073/pnas.1807115115

## 5. Counterfactual explanations (103)

### CF_qi0_greater_20260602_153847_0

- **Predicted SOC**: 0.1826 (delta = +0.1150 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.9317 | 3.6011 | 3.7800 | -0.0000 | 0.1984 | +0.0540 | + |
| Voltage | V | 2.6785 | 2.8378 | 3.2033 | 3.5342 | 2.0264 | 2.3488 | +0.1592 | + |
| Temperature | C | 31.5497 | 31.5464 | 31.6325 | 31.6425 | 31.2669 | 31.2354 | -0.0032 | - |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Temperature Effect on V<->SOC** (`SOCTemperatureEffectEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_0_0`, severity = `low`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 31.5464 C
  - Narrative: The cell operated hot (mean T = 31.55 C, 6.55 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward.
  - **Observed signal**: mean(T) = 31.55 C, min(T) = 31.24 C, max(T) = 31.64 C; reference OCV-table window is 20-25 C, deviation = 6.55 C (hot)
  - Triggers phenomenon(a): Temperature Effect on V<->SOC
- **Polarization Overpotential / IR Drop (sustained)** (`SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_0_1`, severity = `high`)
  - When: timesteps 5-99 (95 steps)
  - Magnitude: 1.1267 V
  - Narrative: Across 95 steps of sustained load (|I| ~ 3.054 A), the terminal voltage drifted across a 1.1267 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it.
  - **Observed signal**: Sustained |I| ~ 3.054 A over 95 steps; V drifted across 1.1267 V range (threshold 0.0500 V)
  - Triggers phenomenon(a): Polarization Overpotential / IR Drop

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_1

- **Predicted SOC**: 0.2708 (delta = +0.2032 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.9972 | 3.6011 | 3.9898 | -0.0000 | 0.3544 | +0.1194 | + |
| Voltage | V | 2.6785 | 2.8986 | 3.2033 | 3.5945 | 2.0264 | 2.4341 | +0.2200 | + |
| Temperature | C | 31.5497 | 31.5504 | 31.6325 | 31.6447 | 31.2669 | 31.2183 | +0.0007 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Temperature Effect on V<->SOC** (`SOCTemperatureEffectEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_1_0`, severity = `low`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 31.5504 C
  - Narrative: The cell operated hot (mean T = 31.55 C, 6.55 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward.
  - **Observed signal**: mean(T) = 31.55 C, min(T) = 31.22 C, max(T) = 31.64 C; reference OCV-table window is 20-25 C, deviation = 6.55 C (hot)
  - Triggers phenomenon(a): Temperature Effect on V<->SOC
- **Polarization Overpotential / IR Drop (sustained)** (`SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_1_1`, severity = `high`)
  - When: timesteps 4-99 (96 steps)
  - Magnitude: 1.1604 V
  - Narrative: Across 96 steps of sustained load (|I| ~ 3.094 A), the terminal voltage drifted across a 1.1604 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it.
  - **Observed signal**: Sustained |I| ~ 3.094 A over 96 steps; V drifted across 1.1604 V range (threshold 0.0500 V)
  - Triggers phenomenon(a): Polarization Overpotential / IR Drop

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_2

- **Predicted SOC**: 0.2048 (delta = +0.1372 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 3.0056 | 3.6011 | 3.9429 | -0.0000 | 0.7813 | +0.1279 | + |
| Voltage | V | 2.6785 | 2.8932 | 3.2033 | 3.5945 | 2.0264 | 2.4413 | +0.2147 | + |
| Temperature | C | 31.5497 | 31.5448 | 31.6325 | 31.6614 | 31.2669 | 31.1984 | -0.0049 | - |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Temperature Effect on V<->SOC** (`SOCTemperatureEffectEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_2_0`, severity = `low`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 31.5448 C
  - Narrative: The cell operated hot (mean T = 31.54 C, 6.54 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward.
  - **Observed signal**: mean(T) = 31.54 C, min(T) = 31.20 C, max(T) = 31.66 C; reference OCV-table window is 20-25 C, deviation = 6.54 C (hot)
  - Triggers phenomenon(a): Temperature Effect on V<->SOC
- **Polarization Overpotential / IR Drop (sustained)** (`SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_2_1`, severity = `high`)
  - When: timesteps 1-99 (99 steps)
  - Magnitude: 1.1347 V
  - Narrative: Across 99 steps of sustained load (|I| ~ 3.028 A), the terminal voltage drifted across a 1.1347 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it.
  - **Observed signal**: Sustained |I| ~ 3.028 A over 99 steps; V drifted across 1.1347 V range (threshold 0.0500 V)
  - Triggers phenomenon(a): Polarization Overpotential / IR Drop

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_3

- **Predicted SOC**: 0.1738 (delta = +0.1062 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.9383 | 3.6011 | 3.7994 | -0.0000 | 0.2022 | +0.0606 | + |
| Voltage | V | 2.6785 | 2.8298 | 3.2033 | 3.5419 | 2.0264 | 2.2868 | +0.1513 | + |
| Temperature | C | 31.5497 | 31.5523 | 31.6325 | 31.6372 | 31.2669 | 31.2712 | +0.0027 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Temperature Effect on V<->SOC** (`SOCTemperatureEffectEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_3_0`, severity = `low`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 31.5523 C
  - Narrative: The cell operated hot (mean T = 31.55 C, 6.55 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward.
  - **Observed signal**: mean(T) = 31.55 C, min(T) = 31.27 C, max(T) = 31.64 C; reference OCV-table window is 20-25 C, deviation = 6.55 C (hot)
  - Triggers phenomenon(a): Temperature Effect on V<->SOC
- **Polarization Overpotential / IR Drop (sustained)** (`SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_3_1`, severity = `high`)
  - When: timesteps 5-99 (95 steps)
  - Magnitude: 1.2321 V
  - Narrative: Across 95 steps of sustained load (|I| ~ 3.060 A), the terminal voltage drifted across a 1.2321 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it.
  - **Observed signal**: Sustained |I| ~ 3.060 A over 95 steps; V drifted across 1.2321 V range (threshold 0.0500 V)
  - Triggers phenomenon(a): Polarization Overpotential / IR Drop

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_4

- **Predicted SOC**: 0.5556 (delta = +0.4880 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.3808 | 3.6011 | 3.8884 | -0.0000 | -1.4206 | -0.4970 | - |
| Voltage | V | 2.6785 | 3.0461 | 3.2033 | 3.5945 | 2.0264 | 2.3940 | +0.3676 | + |
| Temperature | C | 31.5497 | 31.5329 | 31.6325 | 31.6635 | 31.2669 | 31.1052 | -0.0167 | - |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Temperature Effect on V<->SOC** (`SOCTemperatureEffectEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_4_0`, severity = `low`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 31.5329 C
  - Narrative: The cell operated hot (mean T = 31.53 C, 6.53 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward.
  - **Observed signal**: mean(T) = 31.53 C, min(T) = 31.11 C, max(T) = 31.66 C; reference OCV-table window is 20-25 C, deviation = 6.53 C (hot)
  - Triggers phenomenon(a): Temperature Effect on V<->SOC
- **Voltage Hysteresis (Charge vs Discharge)** (`SOCVoltageHysteresisEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_4_1`, severity = `medium`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 0.1213 V
  - Narrative: The window contains both charge (87 steps, mean V = 3.031 V) and discharge (12 steps, mean V = 3.152 V) segments separated by 0.121 V. A V -> SOC inversion is multi-valued: the same voltage maps to different SOCs depending on the direction of travel.
  - **Observed signal**: mean(V|charge) = 3.0310 V over 87 steps, mean(V|discharge) = 3.1523 V over 12 steps, |delta| = 0.1213 V (threshold 0.0500 V)
  - Triggers phenomenon(a): Voltage Hysteresis (Charge vs Discharge)
- **Polarization Overpotential / IR Drop (sustained)** (`SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_4_2`, severity = `high`)
  - When: timesteps 0-8 (9 steps)
  - Magnitude: 0.2195 V
  - Narrative: Across 9 steps of sustained load (|I| ~ 1.287 A), the terminal voltage drifted across a 0.2195 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it.
  - **Observed signal**: Sustained |I| ~ 1.287 A over 9 steps; V drifted across 0.2195 V range (threshold 0.0500 V)
  - Triggers phenomenon(a): Polarization Overpotential / IR Drop
- **Polarization Overpotential / IR Drop (sustained)** (`SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_4_3`, severity = `high`)
  - When: timesteps 16-99 (84 steps)
  - Magnitude: 1.2005 V
  - Narrative: Across 84 steps of sustained load (|I| ~ 2.977 A), the terminal voltage drifted across a 1.2005 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it.
  - **Observed signal**: Sustained |I| ~ 2.977 A over 84 steps; V drifted across 1.2005 V range (threshold 0.0500 V)
  - Triggers phenomenon(a): Polarization Overpotential / IR Drop

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_5

- **Predicted SOC**: 0.1839 (delta = +0.1163 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.9529 | 3.6011 | 3.8618 | -0.0000 | 0.2160 | +0.0752 | + |
| Voltage | V | 2.6785 | 2.8434 | 3.2033 | 3.5342 | 2.0264 | 2.2241 | +0.1649 | + |
| Temperature | C | 31.5497 | 31.5548 | 31.6325 | 31.6545 | 31.2669 | 31.2564 | +0.0051 | + |

**Modifications represent the following phenomena:**

- **Electrode Particle Cracking** (`Phenomenon_ElectrodeParticleCracking`)
  - Evidence: Voltage window widened 1.177 V -> 1.310 V, crossing the 1.280 V (= 80% of 1.600 V nominal) deep-DoD threshold associated with electrode particle cracking (Vetter et al. 2005, J. Power Sources).
  - Aggregate shift: 1.1769 -> 1.3101 (delta = +0.1331)

**CF observable episodes (detected on the CF window):**

- **Temperature Effect on V<->SOC** (`SOCTemperatureEffectEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_5_0`, severity = `low`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 31.5548 C
  - Narrative: The cell operated hot (mean T = 31.55 C, 6.55 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward.
  - **Observed signal**: mean(T) = 31.55 C, min(T) = 31.26 C, max(T) = 31.65 C; reference OCV-table window is 20-25 C, deviation = 6.55 C (hot)
  - Triggers phenomenon(a): Temperature Effect on V<->SOC
- **Polarization Overpotential / IR Drop (sustained)** (`SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_5_1`, severity = `high`)
  - When: timesteps 5-99 (95 steps)
  - Magnitude: 1.2541 V
  - Narrative: Across 95 steps of sustained load (|I| ~ 3.076 A), the terminal voltage drifted across a 1.2541 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it.
  - **Observed signal**: Sustained |I| ~ 3.076 A over 95 steps; V drifted across 1.2541 V range (threshold 0.0500 V)
  - Triggers phenomenon(a): Polarization Overpotential / IR Drop

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_6

- **Predicted SOC**: 0.1684 (delta = +0.1008 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 3.0238 | 3.6011 | 3.9623 | -0.0000 | 0.2092 | +0.1461 | + |
| Voltage | V | 2.6785 | 2.8754 | 3.2033 | 3.4055 | 2.0264 | 2.2576 | +0.1969 | + |
| Temperature | C | 31.5497 | 31.5427 | 31.6325 | 31.6438 | 31.2669 | 31.2100 | -0.0069 | - |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Temperature Effect on V<->SOC** (`SOCTemperatureEffectEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_6_0`, severity = `low`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 31.5427 C
  - Narrative: The cell operated hot (mean T = 31.54 C, 6.54 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward.
  - **Observed signal**: mean(T) = 31.54 C, min(T) = 31.21 C, max(T) = 31.64 C; reference OCV-table window is 20-25 C, deviation = 6.54 C (hot)
  - Triggers phenomenon(a): Temperature Effect on V<->SOC
- **Polarization Overpotential / IR Drop (sustained)** (`SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_6_1`, severity = `high`)
  - When: timesteps 4-99 (96 steps)
  - Magnitude: 1.0199 V
  - Narrative: Across 96 steps of sustained load (|I| ~ 3.125 A), the terminal voltage drifted across a 1.0199 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it.
  - **Observed signal**: Sustained |I| ~ 3.125 A over 96 steps; V drifted across 1.0199 V range (threshold 0.0500 V)
  - Triggers phenomenon(a): Polarization Overpotential / IR Drop

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_7

- **Predicted SOC**: 0.2590 (delta = +0.1914 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.9923 | 3.6011 | 3.9417 | -0.0000 | 0.4436 | +0.1146 | + |
| Voltage | V | 2.6785 | 2.9357 | 3.2033 | 3.5945 | 2.0264 | 2.4776 | +0.2572 | + |
| Temperature | C | 31.5497 | 31.5505 | 31.6325 | 31.6360 | 31.2669 | 31.2805 | +0.0009 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Temperature Effect on V<->SOC** (`SOCTemperatureEffectEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_7_0`, severity = `low`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 31.5505 C
  - Narrative: The cell operated hot (mean T = 31.55 C, 6.55 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward.
  - **Observed signal**: mean(T) = 31.55 C, min(T) = 31.28 C, max(T) = 31.64 C; reference OCV-table window is 20-25 C, deviation = 6.55 C (hot)
  - Triggers phenomenon(a): Temperature Effect on V<->SOC
- **Polarization Overpotential / IR Drop (sustained)** (`SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_7_1`, severity = `high`)
  - When: timesteps 3-99 (97 steps)
  - Magnitude: 1.0548 V
  - Narrative: Across 97 steps of sustained load (|I| ~ 3.063 A), the terminal voltage drifted across a 1.0548 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it.
  - **Observed signal**: Sustained |I| ~ 3.063 A over 97 steps; V drifted across 1.0548 V range (threshold 0.0500 V)
  - Triggers phenomenon(a): Polarization Overpotential / IR Drop

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_8

- **Predicted SOC**: 0.2755 (delta = +0.2079 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.9630 | 3.6011 | 3.9731 | -0.0000 | 0.2948 | +0.0853 | + |
| Voltage | V | 2.6785 | 2.9341 | 3.2033 | 3.5911 | 2.0264 | 2.3708 | +0.2556 | + |
| Temperature | C | 31.5497 | 31.5542 | 31.6325 | 31.6712 | 31.2669 | 31.2511 | +0.0045 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Temperature Effect on V<->SOC** (`SOCTemperatureEffectEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_8_0`, severity = `low`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 31.5542 C
  - Narrative: The cell operated hot (mean T = 31.55 C, 6.55 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward.
  - **Observed signal**: mean(T) = 31.55 C, min(T) = 31.25 C, max(T) = 31.67 C; reference OCV-table window is 20-25 C, deviation = 6.55 C (hot)
  - Triggers phenomenon(a): Temperature Effect on V<->SOC
- **Polarization Overpotential / IR Drop (sustained)** (`SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_8_1`, severity = `high`)
  - When: timesteps 5-99 (95 steps)
  - Magnitude: 1.1105 V
  - Narrative: Across 95 steps of sustained load (|I| ~ 3.084 A), the terminal voltage drifted across a 1.1105 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it.
  - **Observed signal**: Sustained |I| ~ 3.084 A over 95 steps; V drifted across 1.1105 V range (threshold 0.0500 V)
  - Triggers phenomenon(a): Polarization Overpotential / IR Drop

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_9

- **Predicted SOC**: 0.1689 (delta = +0.1013 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.9606 | 3.6011 | 3.7441 | -0.0000 | 0.2127 | +0.0829 | + |
| Voltage | V | 2.6785 | 2.8438 | 3.2033 | 3.4976 | 2.0264 | 2.2628 | +0.1653 | + |
| Temperature | C | 31.5497 | 31.5484 | 31.6325 | 31.6337 | 31.2669 | 31.2253 | -0.0013 | - |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Temperature Effect on V<->SOC** (`SOCTemperatureEffectEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_9_0`, severity = `low`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 31.5484 C
  - Narrative: The cell operated hot (mean T = 31.55 C, 6.55 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward.
  - **Observed signal**: mean(T) = 31.55 C, min(T) = 31.23 C, max(T) = 31.63 C; reference OCV-table window is 20-25 C, deviation = 6.55 C (hot)
  - Triggers phenomenon(a): Temperature Effect on V<->SOC
- **Polarization Overpotential / IR Drop (sustained)** (`SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_9_1`, severity = `high`)
  - When: timesteps 4-99 (96 steps)
  - Magnitude: 1.1916 V
  - Narrative: Across 96 steps of sustained load (|I| ~ 3.061 A), the terminal voltage drifted across a 1.1916 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it.
  - **Observed signal**: Sustained |I| ~ 3.061 A over 96 steps; V drifted across 1.1916 V range (threshold 0.0500 V)
  - Triggers phenomenon(a): Polarization Overpotential / IR Drop

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_10

- **Predicted SOC**: 0.1705 (delta = +0.1029 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.9614 | 3.6011 | 3.8082 | -0.0000 | 0.2287 | +0.0837 | + |
| Voltage | V | 2.6785 | 2.8515 | 3.2033 | 3.5336 | 2.0264 | 2.3755 | +0.1729 | + |
| Temperature | C | 31.5497 | 31.5506 | 31.6325 | 31.6414 | 31.2669 | 31.2656 | +0.0010 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Temperature Effect on V<->SOC** (`SOCTemperatureEffectEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_10_0`, severity = `low`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 31.5506 C
  - Narrative: The cell operated hot (mean T = 31.55 C, 6.55 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward.
  - **Observed signal**: mean(T) = 31.55 C, min(T) = 31.27 C, max(T) = 31.64 C; reference OCV-table window is 20-25 C, deviation = 6.55 C (hot)
  - Triggers phenomenon(a): Temperature Effect on V<->SOC
- **Polarization Overpotential / IR Drop (sustained)** (`SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_10_1`, severity = `high`)
  - When: timesteps 4-99 (96 steps)
  - Magnitude: 1.0885 V
  - Narrative: Across 96 steps of sustained load (|I| ~ 3.060 A), the terminal voltage drifted across a 1.0885 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it.
  - **Observed signal**: Sustained |I| ~ 3.060 A over 96 steps; V drifted across 1.0885 V range (threshold 0.0500 V)
  - Triggers phenomenon(a): Polarization Overpotential / IR Drop

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_11

- **Predicted SOC**: 0.2269 (delta = +0.1593 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 3.0770 | 3.6011 | 3.9767 | -0.0000 | 0.8886 | +0.1993 | + |
| Voltage | V | 2.6785 | 2.8871 | 3.2033 | 3.5941 | 2.0264 | 2.3172 | +0.2086 | + |
| Temperature | C | 31.5497 | 31.5513 | 31.6325 | 31.6576 | 31.2669 | 31.2622 | +0.0017 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Temperature Effect on V<->SOC** (`SOCTemperatureEffectEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_11_0`, severity = `low`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 31.5513 C
  - Narrative: The cell operated hot (mean T = 31.55 C, 6.55 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward.
  - **Observed signal**: mean(T) = 31.55 C, min(T) = 31.26 C, max(T) = 31.66 C; reference OCV-table window is 20-25 C, deviation = 6.55 C (hot)
  - Triggers phenomenon(a): Temperature Effect on V<->SOC
- **Polarization Overpotential / IR Drop (sustained)** (`SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_11_1`, severity = `high`)
  - When: timesteps 1-99 (99 steps)
  - Magnitude: 1.2769 V
  - Narrative: Across 99 steps of sustained load (|I| ~ 3.099 A), the terminal voltage drifted across a 1.2769 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it.
  - **Observed signal**: Sustained |I| ~ 3.099 A over 99 steps; V drifted across 1.2769 V range (threshold 0.0500 V)
  - Triggers phenomenon(a): Polarization Overpotential / IR Drop

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_12

- **Predicted SOC**: 0.2080 (delta = +0.1404 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 3.0029 | 3.6011 | 3.8865 | -0.0000 | 0.4597 | +0.1252 | + |
| Voltage | V | 2.6785 | 2.8946 | 3.2033 | 3.5941 | 2.0264 | 2.3579 | +0.2161 | + |
| Temperature | C | 31.5497 | 31.5509 | 31.6325 | 31.6463 | 31.2669 | 31.2360 | +0.0012 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Temperature Effect on V<->SOC** (`SOCTemperatureEffectEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_12_0`, severity = `low`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 31.5509 C
  - Narrative: The cell operated hot (mean T = 31.55 C, 6.55 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward.
  - **Observed signal**: mean(T) = 31.55 C, min(T) = 31.24 C, max(T) = 31.65 C; reference OCV-table window is 20-25 C, deviation = 6.55 C (hot)
  - Triggers phenomenon(a): Temperature Effect on V<->SOC
- **Polarization Overpotential / IR Drop (sustained)** (`SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_12_1`, severity = `high`)
  - When: timesteps 2-99 (98 steps)
  - Magnitude: 1.2320 V
  - Narrative: Across 98 steps of sustained load (|I| ~ 3.052 A), the terminal voltage drifted across a 1.2320 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it.
  - **Observed signal**: Sustained |I| ~ 3.052 A over 98 steps; V drifted across 1.2320 V range (threshold 0.0500 V)
  - Triggers phenomenon(a): Polarization Overpotential / IR Drop

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_13

- **Predicted SOC**: 0.2291 (delta = +0.1615 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.9177 | 3.6011 | 3.9274 | -0.0000 | -0.5043 | +0.0399 | + |
| Voltage | V | 2.6785 | 2.8973 | 3.2033 | 3.5932 | 2.0264 | 2.3570 | +0.2188 | + |
| Temperature | C | 31.5497 | 31.5519 | 31.6325 | 31.6515 | 31.2669 | 31.2525 | +0.0023 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Temperature Effect on V<->SOC** (`SOCTemperatureEffectEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_13_0`, severity = `low`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 31.5519 C
  - Narrative: The cell operated hot (mean T = 31.55 C, 6.55 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward.
  - **Observed signal**: mean(T) = 31.55 C, min(T) = 31.25 C, max(T) = 31.65 C; reference OCV-table window is 20-25 C, deviation = 6.55 C (hot)
  - Triggers phenomenon(a): Temperature Effect on V<->SOC
- **Polarization Overpotential / IR Drop (sustained)** (`SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_13_1`, severity = `high`)
  - When: timesteps 8-99 (92 steps)
  - Magnitude: 1.1065 V
  - Narrative: Across 92 steps of sustained load (|I| ~ 3.154 A), the terminal voltage drifted across a 1.1065 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it.
  - **Observed signal**: Sustained |I| ~ 3.154 A over 92 steps; V drifted across 1.1065 V range (threshold 0.0500 V)
  - Triggers phenomenon(a): Polarization Overpotential / IR Drop

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_14

- **Predicted SOC**: 0.1722 (delta = +0.1046 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.9692 | 3.6011 | 3.7498 | -0.0000 | 0.4830 | +0.0914 | + |
| Voltage | V | 2.6785 | 2.8286 | 3.2033 | 3.5362 | 2.0264 | 2.2898 | +0.1501 | + |
| Temperature | C | 31.5497 | 31.5562 | 31.6325 | 31.6337 | 31.2669 | 31.2744 | +0.0065 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Temperature Effect on V<->SOC** (`SOCTemperatureEffectEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_14_0`, severity = `low`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 31.5562 C
  - Narrative: The cell operated hot (mean T = 31.56 C, 6.56 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward.
  - **Observed signal**: mean(T) = 31.56 C, min(T) = 31.27 C, max(T) = 31.63 C; reference OCV-table window is 20-25 C, deviation = 6.56 C (hot)
  - Triggers phenomenon(a): Temperature Effect on V<->SOC
- **Polarization Overpotential / IR Drop (sustained)** (`SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_14_1`, severity = `high`)
  - When: timesteps 3-99 (97 steps)
  - Magnitude: 1.2271 V
  - Narrative: Across 97 steps of sustained load (|I| ~ 3.038 A), the terminal voltage drifted across a 1.2271 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it.
  - **Observed signal**: Sustained |I| ~ 3.038 A over 97 steps; V drifted across 1.2271 V range (threshold 0.0500 V)
  - Triggers phenomenon(a): Polarization Overpotential / IR Drop

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_15

- **Predicted SOC**: 0.1686 (delta = +0.1010 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.9267 | 3.6011 | 3.9730 | -0.0000 | -0.0308 | +0.0489 | + |
| Voltage | V | 2.6785 | 2.8387 | 3.2033 | 3.5082 | 2.0264 | 2.2577 | +0.1602 | + |
| Temperature | C | 31.5497 | 31.5477 | 31.6325 | 31.6362 | 31.2669 | 31.2346 | -0.0020 | - |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Temperature Effect on V<->SOC** (`SOCTemperatureEffectEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_15_0`, severity = `low`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 31.5477 C
  - Narrative: The cell operated hot (mean T = 31.55 C, 6.55 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward.
  - **Observed signal**: mean(T) = 31.55 C, min(T) = 31.23 C, max(T) = 31.64 C; reference OCV-table window is 20-25 C, deviation = 6.55 C (hot)
  - Triggers phenomenon(a): Temperature Effect on V<->SOC
- **Polarization Overpotential / IR Drop (sustained)** (`SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_15_1`, severity = `high`)
  - When: timesteps 6-99 (94 steps)
  - Magnitude: 1.2076 V
  - Narrative: Across 94 steps of sustained load (|I| ~ 3.083 A), the terminal voltage drifted across a 1.2076 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it.
  - **Observed signal**: Sustained |I| ~ 3.083 A over 94 steps; V drifted across 1.2076 V range (threshold 0.0500 V)
  - Triggers phenomenon(a): Polarization Overpotential / IR Drop

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_16

- **Predicted SOC**: 0.2149 (delta = +0.1473 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.9878 | 3.6011 | 3.9665 | -0.0000 | 0.2905 | +0.1101 | + |
| Voltage | V | 2.6785 | 2.8996 | 3.2033 | 3.5945 | 2.0264 | 2.4841 | +0.2211 | + |
| Temperature | C | 31.5497 | 31.5529 | 31.6325 | 31.6572 | 31.2669 | 31.2361 | +0.0033 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Temperature Effect on V<->SOC** (`SOCTemperatureEffectEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_16_0`, severity = `low`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 31.5529 C
  - Narrative: The cell operated hot (mean T = 31.55 C, 6.55 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward.
  - **Observed signal**: mean(T) = 31.55 C, min(T) = 31.24 C, max(T) = 31.66 C; reference OCV-table window is 20-25 C, deviation = 6.55 C (hot)
  - Triggers phenomenon(a): Temperature Effect on V<->SOC
- **Polarization Overpotential / IR Drop (sustained)** (`SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_16_1`, severity = `high`)
  - When: timesteps 3-99 (97 steps)
  - Magnitude: 1.0641 V
  - Narrative: Across 97 steps of sustained load (|I| ~ 3.063 A), the terminal voltage drifted across a 1.0641 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it.
  - **Observed signal**: Sustained |I| ~ 3.063 A over 97 steps; V drifted across 1.0641 V range (threshold 0.0500 V)
  - Triggers phenomenon(a): Polarization Overpotential / IR Drop

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_17

- **Predicted SOC**: 0.2440 (delta = +0.1764 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 3.0365 | 3.6011 | 3.9730 | -0.0000 | 0.4236 | +0.1588 | + |
| Voltage | V | 2.6785 | 2.9029 | 3.2033 | 3.5945 | 2.0264 | 2.4186 | +0.2244 | + |
| Temperature | C | 31.5497 | 31.5543 | 31.6325 | 31.6592 | 31.2669 | 31.2540 | +0.0046 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Temperature Effect on V<->SOC** (`SOCTemperatureEffectEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_17_0`, severity = `low`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 31.5543 C
  - Narrative: The cell operated hot (mean T = 31.55 C, 6.55 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward.
  - **Observed signal**: mean(T) = 31.55 C, min(T) = 31.25 C, max(T) = 31.66 C; reference OCV-table window is 20-25 C, deviation = 6.55 C (hot)
  - Triggers phenomenon(a): Temperature Effect on V<->SOC
- **Polarization Overpotential / IR Drop (sustained)** (`SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_17_1`, severity = `high`)
  - When: timesteps 3-99 (97 steps)
  - Magnitude: 1.1443 V
  - Narrative: Across 97 steps of sustained load (|I| ~ 3.108 A), the terminal voltage drifted across a 1.1443 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it.
  - **Observed signal**: Sustained |I| ~ 3.108 A over 97 steps; V drifted across 1.1443 V range (threshold 0.0500 V)
  - Triggers phenomenon(a): Polarization Overpotential / IR Drop

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_18

- **Predicted SOC**: 0.1890 (delta = +0.1214 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.9291 | 3.6011 | 3.9521 | -0.0000 | -0.1252 | +0.0514 | + |
| Voltage | V | 2.6785 | 2.8786 | 3.2033 | 3.5794 | 2.0264 | 2.4053 | +0.2000 | + |
| Temperature | C | 31.5497 | 31.5443 | 31.6325 | 31.6448 | 31.2669 | 31.2170 | -0.0053 | - |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Temperature Effect on V<->SOC** (`SOCTemperatureEffectEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_18_0`, severity = `low`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 31.5443 C
  - Narrative: The cell operated hot (mean T = 31.54 C, 6.54 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward.
  - **Observed signal**: mean(T) = 31.54 C, min(T) = 31.22 C, max(T) = 31.64 C; reference OCV-table window is 20-25 C, deviation = 6.54 C (hot)
  - Triggers phenomenon(a): Temperature Effect on V<->SOC
- **Polarization Overpotential / IR Drop (sustained)** (`SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_18_1`, severity = `high`)
  - When: timesteps 6-99 (94 steps)
  - Magnitude: 1.1046 V
  - Narrative: Across 94 steps of sustained load (|I| ~ 3.087 A), the terminal voltage drifted across a 1.1046 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it.
  - **Observed signal**: Sustained |I| ~ 3.087 A over 94 steps; V drifted across 1.1046 V range (threshold 0.0500 V)
  - Triggers phenomenon(a): Polarization Overpotential / IR Drop

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_19

- **Predicted SOC**: 0.1836 (delta = +0.1161 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.9671 | 3.6011 | 3.9887 | -0.0000 | 0.3109 | +0.0894 | + |
| Voltage | V | 2.6785 | 2.8754 | 3.2033 | 3.5373 | 2.0264 | 2.3802 | +0.1968 | + |
| Temperature | C | 31.5497 | 31.5516 | 31.6325 | 31.6455 | 31.2669 | 31.2358 | +0.0020 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Temperature Effect on V<->SOC** (`SOCTemperatureEffectEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_19_0`, severity = `low`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 31.5516 C
  - Narrative: The cell operated hot (mean T = 31.55 C, 6.55 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward.
  - **Observed signal**: mean(T) = 31.55 C, min(T) = 31.24 C, max(T) = 31.65 C; reference OCV-table window is 20-25 C, deviation = 6.55 C (hot)
  - Triggers phenomenon(a): Temperature Effect on V<->SOC
- **Polarization Overpotential / IR Drop (sustained)** (`SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_19_1`, severity = `high`)
  - When: timesteps 4-99 (96 steps)
  - Magnitude: 1.1028 V
  - Narrative: Across 96 steps of sustained load (|I| ~ 3.064 A), the terminal voltage drifted across a 1.1028 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it.
  - **Observed signal**: Sustained |I| ~ 3.064 A over 96 steps; V drifted across 1.1028 V range (threshold 0.0500 V)
  - Triggers phenomenon(a): Polarization Overpotential / IR Drop

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_20

- **Predicted SOC**: 0.4831 (delta = +0.4155 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.21341 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.7285 | 3.6011 | 4.2134 | -0.0000 | -0.3698 | -0.1492 | - |
| Voltage | V | 2.6785 | 3.0547 | 3.2033 | 3.5945 | 2.0264 | 2.4817 | +0.3761 | + |
| Temperature | C | 31.5497 | 31.5355 | 31.6325 | 31.6456 | 31.2669 | 31.1617 | -0.0141 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.213 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.2134 (delta = +0.6123)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_21

- **Predicted SOC**: 0.3723 (delta = +0.3047 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.29231 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.9755 | 3.6011 | 4.2923 | -0.0000 | 0.2840 | +0.0978 | + |
| Voltage | V | 2.6785 | 2.9977 | 3.2033 | 3.5945 | 2.0264 | 2.5395 | +0.3192 | + |
| Temperature | C | 31.5497 | 31.5504 | 31.6325 | 31.6732 | 31.2669 | 31.2548 | +0.0008 | + |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.292 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.2923 (delta = +0.6912)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_22

- **Predicted SOC**: 0.4056 (delta = +0.3380 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.48355 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.8377 | 3.6011 | 4.4835 | -0.0000 | -0.0582 | -0.0401 | - |
| Voltage | V | 2.6785 | 3.0262 | 3.2033 | 3.5945 | 2.0264 | 2.6513 | +0.3476 | + |
| Temperature | C | 31.5497 | 31.5395 | 31.6325 | 31.6446 | 31.2669 | 31.1731 | -0.0102 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.484 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.4835 (delta = +0.8824)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_23

- **Predicted SOC**: 0.4095 (delta = +0.3419 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.3611 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.7858 | 3.6011 | 4.3611 | -0.0000 | -0.7464 | -0.0919 | - |
| Voltage | V | 2.6785 | 3.0310 | 3.2033 | 3.5945 | 2.0264 | 2.5979 | +0.3525 | + |
| Temperature | C | 31.5497 | 31.5457 | 31.6325 | 31.6489 | 31.2669 | 31.2176 | -0.0039 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.361 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.3611 (delta = +0.7600)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_24

- **Predicted SOC**: 0.2295 (delta = +0.1619 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.01796 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.9688 | 3.6011 | 4.0180 | -0.0000 | 0.5757 | +0.0911 | + |
| Voltage | V | 2.6785 | 2.8914 | 3.2033 | 3.5941 | 2.0264 | 2.3205 | +0.2129 | + |
| Temperature | C | 31.5497 | 31.5514 | 31.6325 | 31.6492 | 31.2669 | 31.2463 | +0.0018 | + |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.018 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.0180 (delta = +0.4168)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_25

- **Predicted SOC**: 0.3364 (delta = +0.2689 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.27465 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 3.0329 | 3.6011 | 4.2747 | -0.0000 | 0.2773 | +0.1552 | + |
| Voltage | V | 2.6785 | 2.9916 | 3.2033 | 3.5945 | 2.0264 | 2.5284 | +0.3131 | + |
| Temperature | C | 31.5497 | 31.5492 | 31.6325 | 31.6760 | 31.2669 | 31.2110 | -0.0004 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.275 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.2747 (delta = +0.6735)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_26

- **Predicted SOC**: 0.3596 (delta = +0.2920 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.38537 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.8691 | 3.6011 | 4.3854 | -0.0000 | 0.1272 | -0.0087 | - |
| Voltage | V | 2.6785 | 2.9691 | 3.2033 | 3.5945 | 2.0264 | 2.5398 | +0.2906 | + |
| Temperature | C | 31.5497 | 31.5385 | 31.6325 | 31.6476 | 31.2669 | 31.1493 | -0.0112 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.385 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.3854 (delta = +0.7842)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_27

- **Predicted SOC**: 0.3329 (delta = +0.2653 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.01166 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.9736 | 3.6011 | 4.0117 | -0.0000 | 0.3670 | +0.0958 | + |
| Voltage | V | 2.6785 | 2.9625 | 3.2033 | 3.5945 | 2.0264 | 2.5545 | +0.2840 | + |
| Temperature | C | 31.5497 | 31.5439 | 31.6325 | 31.6535 | 31.2669 | 31.1826 | -0.0057 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.012 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.0117 (delta = +0.4105)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_28

- **Predicted SOC**: 0.1936 (delta = +0.1260 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.10417 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.9820 | 3.6011 | 4.1042 | -0.0000 | -0.0563 | +0.1043 | + |
| Voltage | V | 2.6785 | 2.8737 | 3.2033 | 3.5373 | 2.0264 | 2.2534 | +0.1952 | + |
| Temperature | C | 31.5497 | 31.5480 | 31.6325 | 31.6539 | 31.2669 | 31.2383 | -0.0017 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.104 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.1042 (delta = +0.5030)
- **Electrode Particle Cracking** (`Phenomenon_ElectrodeParticleCracking`)
  - Evidence: Voltage window widened 1.177 V -> 1.284 V, crossing the 1.280 V (= 80% of 1.600 V nominal) deep-DoD threshold associated with electrode particle cracking (Vetter et al. 2005, J. Power Sources).
  - Aggregate shift: 1.1769 -> 1.2839 (delta = +0.1069)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_29

- **Predicted SOC**: 0.2167 (delta = +0.1491 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.03384 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 3.0527 | 3.6011 | 4.0338 | -0.0000 | 0.5640 | +0.1749 | + |
| Voltage | V | 2.6785 | 2.8889 | 3.2033 | 3.5008 | 2.0264 | 2.2764 | +0.2103 | + |
| Temperature | C | 31.5497 | 31.5499 | 31.6325 | 31.6348 | 31.2669 | 31.2469 | +0.0002 | + |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.034 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.0338 (delta = +0.4327)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_30

- **Predicted SOC**: 0.1922 (delta = +0.1246 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.04348 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 3.0260 | 3.6011 | 4.0435 | -0.0000 | 0.1475 | +0.1483 | + |
| Voltage | V | 2.6785 | 2.8776 | 3.2033 | 3.4676 | 2.0264 | 2.2834 | +0.1990 | + |
| Temperature | C | 31.5497 | 31.5506 | 31.6325 | 31.6459 | 31.2669 | 31.2462 | +0.0009 | + |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.043 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.0435 (delta = +0.4423)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_31

- **Predicted SOC**: 0.2728 (delta = +0.2052 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.00578 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 3.0134 | 3.6011 | 4.0058 | -0.0000 | 0.6655 | +0.1357 | + |
| Voltage | V | 2.6785 | 2.9371 | 3.2033 | 3.5945 | 2.0264 | 2.5106 | +0.2586 | + |
| Temperature | C | 31.5497 | 31.5516 | 31.6325 | 31.6513 | 31.2669 | 31.2463 | +0.0019 | + |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.006 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.0058 (delta = +0.4046)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_32

- **Predicted SOC**: 0.2655 (delta = +0.1979 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.03182 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.9739 | 3.6011 | 4.0318 | -0.0000 | 0.2780 | +0.0962 | + |
| Voltage | V | 2.6785 | 2.9373 | 3.2033 | 3.5945 | 2.0264 | 2.5378 | +0.2588 | + |
| Temperature | C | 31.5497 | 31.5532 | 31.6325 | 31.6513 | 31.2669 | 31.2460 | +0.0036 | + |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.032 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.0318 (delta = +0.4307)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_33

- **Predicted SOC**: 0.2779 (delta = +0.2103 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.27242 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 3.0618 | 3.6011 | 4.2724 | -0.0000 | 1.0715 | +0.1840 | + |
| Voltage | V | 2.6785 | 2.9306 | 3.2033 | 3.5945 | 2.0264 | 2.4297 | +0.2521 | + |
| Temperature | C | 31.5497 | 31.5539 | 31.6325 | 31.6489 | 31.2669 | 31.2378 | +0.0042 | + |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.272 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.2724 (delta = +0.6713)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_34

- **Predicted SOC**: 0.4112 (delta = +0.3436 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.36071 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.7450 | 3.6011 | 4.3607 | -0.0000 | -0.4727 | -0.1328 | - |
| Voltage | V | 2.6785 | 3.0236 | 3.2033 | 3.5945 | 2.0264 | 2.5734 | +0.3451 | + |
| Temperature | C | 31.5497 | 31.5393 | 31.6325 | 31.6449 | 31.2669 | 31.2053 | -0.0103 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.361 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.3607 (delta = +0.7596)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_35

- **Predicted SOC**: 0.3656 (delta = +0.2980 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.40118 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.8205 | 3.6011 | 4.4012 | -0.0000 | -0.2541 | -0.0573 | - |
| Voltage | V | 2.6785 | 2.9845 | 3.2033 | 3.5945 | 2.0264 | 2.5643 | +0.3059 | + |
| Temperature | C | 31.5497 | 31.5423 | 31.6325 | 31.6399 | 31.2669 | 31.1858 | -0.0074 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.401 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.4012 (delta = +0.8000)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_36

- **Predicted SOC**: 0.3905 (delta = +0.3229 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.54637 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.7759 | 3.6011 | 4.5464 | -0.0000 | -0.5583 | -0.1018 | - |
| Voltage | V | 2.6785 | 2.9935 | 3.2033 | 3.5945 | 2.0264 | 2.6421 | +0.3150 | + |
| Temperature | C | 31.5497 | 31.5404 | 31.6325 | 31.6430 | 31.2669 | 31.2112 | -0.0093 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.546 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.5464 (delta = +0.9452)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_37

- **Predicted SOC**: 0.2720 (delta = +0.2044 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.14558 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.9696 | 3.6011 | 4.1456 | -0.0000 | 0.7086 | +0.0918 | + |
| Voltage | V | 2.6785 | 2.9562 | 3.2033 | 3.5945 | 2.0264 | 2.4845 | +0.2777 | + |
| Temperature | C | 31.5497 | 31.5512 | 31.6325 | 31.6455 | 31.2669 | 31.2309 | +0.0016 | + |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.146 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.1456 (delta = +0.5444)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_38

- **Predicted SOC**: 0.2822 (delta = +0.2146 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.14131 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.9589 | 3.6011 | 4.1413 | -0.0000 | 0.3410 | +0.0811 | + |
| Voltage | V | 2.6785 | 2.9529 | 3.2033 | 3.5932 | 2.0264 | 2.3399 | +0.2744 | + |
| Temperature | C | 31.5497 | 31.5506 | 31.6325 | 31.6642 | 31.2669 | 31.2172 | +0.0010 | + |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.141 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.1413 (delta = +0.5402)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_39

- **Predicted SOC**: 0.3554 (delta = +0.2878 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.2873 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.8586 | 3.6011 | 4.2873 | -0.0000 | -0.0607 | -0.0191 | - |
| Voltage | V | 2.6785 | 2.9693 | 3.2033 | 3.5945 | 2.0264 | 2.5679 | +0.2907 | + |
| Temperature | C | 31.5497 | 31.5411 | 31.6325 | 31.6379 | 31.2669 | 31.1880 | -0.0086 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.287 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.2873 (delta = +0.6862)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_40

- **Predicted SOC**: 0.3893 (delta = +0.3217 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.42137 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.7832 | 3.6011 | 4.4214 | -0.0000 | -0.3448 | -0.0946 | - |
| Voltage | V | 2.6785 | 2.9903 | 3.2033 | 3.5945 | 2.0264 | 2.5769 | +0.3118 | + |
| Temperature | C | 31.5497 | 31.5396 | 31.6325 | 31.6386 | 31.2669 | 31.2088 | -0.0100 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.421 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.4214 (delta = +0.8202)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_41

- **Predicted SOC**: 0.3927 (delta = +0.3251 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.42034 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.8169 | 3.6011 | 4.4203 | -0.0000 | -0.1642 | -0.0609 | - |
| Voltage | V | 2.6785 | 3.0092 | 3.2033 | 3.5945 | 2.0264 | 2.6364 | +0.3307 | + |
| Temperature | C | 31.5497 | 31.5424 | 31.6325 | 31.6428 | 31.2669 | 31.2097 | -0.0073 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.420 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.4203 (delta = +0.8192)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_42

- **Predicted SOC**: 0.3553 (delta = +0.2877 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.4706 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.8771 | 3.6011 | 4.4706 | -0.0000 | 0.1222 | -0.0006 | - |
| Voltage | V | 2.6785 | 3.0013 | 3.2033 | 3.5945 | 2.0264 | 2.6245 | +0.3228 | + |
| Temperature | C | 31.5497 | 31.5456 | 31.6325 | 31.6443 | 31.2669 | 31.2110 | -0.0041 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.471 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.4706 (delta = +0.8695)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_43

- **Predicted SOC**: 0.3270 (delta = +0.2594 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.25196 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.9393 | 3.6011 | 4.2520 | -0.0000 | 0.3802 | +0.0616 | + |
| Voltage | V | 2.6785 | 2.9712 | 3.2033 | 3.5945 | 2.0264 | 2.5728 | +0.2927 | + |
| Temperature | C | 31.5497 | 31.5436 | 31.6325 | 31.6406 | 31.2669 | 31.2064 | -0.0061 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.252 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.2520 (delta = +0.6508)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_44

- **Predicted SOC**: 0.3724 (delta = +0.3048 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.24917 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.9020 | 3.6011 | 4.2492 | -0.0000 | 0.2015 | +0.0243 | + |
| Voltage | V | 2.6785 | 2.9891 | 3.2033 | 3.5945 | 2.0264 | 2.6087 | +0.3106 | + |
| Temperature | C | 31.5497 | 31.5444 | 31.6325 | 31.6417 | 31.2669 | 31.1971 | -0.0052 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.249 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.2492 (delta = +0.6480)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_45

- **Predicted SOC**: 0.3597 (delta = +0.2921 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.30207 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.9131 | 3.6011 | 4.3021 | -0.0000 | 0.4787 | +0.0353 | + |
| Voltage | V | 2.6785 | 2.9873 | 3.2033 | 3.5945 | 2.0264 | 2.6174 | +0.3087 | + |
| Temperature | C | 31.5497 | 31.5423 | 31.6325 | 31.6331 | 31.2669 | 31.2088 | -0.0073 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.302 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.3021 (delta = +0.7009)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_46

- **Predicted SOC**: 0.3013 (delta = +0.2337 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.08637 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 3.0065 | 3.6011 | 4.0864 | -0.0000 | 0.5735 | +0.1288 | + |
| Voltage | V | 2.6785 | 2.9538 | 3.2033 | 3.5945 | 2.0264 | 2.4577 | +0.2753 | + |
| Temperature | C | 31.5497 | 31.5579 | 31.6325 | 31.6588 | 31.2669 | 31.2480 | +0.0083 | + |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.086 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.0864 (delta = +0.4852)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_47

- **Predicted SOC**: 0.2839 (delta = +0.2163 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.13827 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.9779 | 3.6011 | 4.1383 | -0.0000 | 0.2859 | +0.1001 | + |
| Voltage | V | 2.6785 | 2.9480 | 3.2033 | 3.5945 | 2.0264 | 2.4241 | +0.2695 | + |
| Temperature | C | 31.5497 | 31.5503 | 31.6325 | 31.6452 | 31.2669 | 31.2112 | +0.0006 | + |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.138 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.1383 (delta = +0.5371)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_48

- **Predicted SOC**: 0.3148 (delta = +0.2472 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.22924 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 3.0061 | 3.6011 | 4.2292 | -0.0000 | 0.5873 | +0.1283 | + |
| Voltage | V | 2.6785 | 2.9588 | 3.2033 | 3.5945 | 2.0264 | 2.5251 | +0.2802 | + |
| Temperature | C | 31.5497 | 31.5504 | 31.6325 | 31.6709 | 31.2669 | 31.2022 | +0.0007 | + |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.229 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.2292 (delta = +0.6281)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_49

- **Predicted SOC**: 0.2983 (delta = +0.2307 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.11733 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 3.0167 | 3.6011 | 4.1173 | -0.0000 | 0.5766 | +0.1390 | + |
| Voltage | V | 2.6785 | 2.9568 | 3.2033 | 3.5945 | 2.0264 | 2.4995 | +0.2783 | + |
| Temperature | C | 31.5497 | 31.5496 | 31.6325 | 31.6393 | 31.2669 | 31.2230 | -0.0000 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.117 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.1173 (delta = +0.5162)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_50

- **Predicted SOC**: 0.2936 (delta = +0.2260 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.0694 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 3.0010 | 3.6011 | 4.0694 | -0.0000 | 0.6834 | +0.1233 | + |
| Voltage | V | 2.6785 | 2.9505 | 3.2033 | 3.5945 | 2.0264 | 2.5201 | +0.2720 | + |
| Temperature | C | 31.5497 | 31.5496 | 31.6325 | 31.6441 | 31.2669 | 31.2091 | -0.0000 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.069 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.0694 (delta = +0.4683)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_51

- **Predicted SOC**: 0.2807 (delta = +0.2131 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.21813 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.9930 | 3.6011 | 4.2181 | -0.0000 | 0.2142 | +0.1153 | + |
| Voltage | V | 2.6785 | 2.9219 | 3.2033 | 3.5904 | 2.0264 | 2.4269 | +0.2434 | + |
| Temperature | C | 31.5497 | 31.5496 | 31.6325 | 31.6391 | 31.2669 | 31.2302 | -0.0000 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.218 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.2181 (delta = +0.6170)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_52

- **Predicted SOC**: 0.2518 (delta = +0.1842 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.05154 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.9192 | 3.6011 | 4.0515 | -0.0000 | -0.1641 | +0.0415 | + |
| Voltage | V | 2.6785 | 2.9284 | 3.2033 | 3.5945 | 2.0264 | 2.4347 | +0.2499 | + |
| Temperature | C | 31.5497 | 31.5566 | 31.6325 | 31.6340 | 31.2669 | 31.2549 | +0.0070 | + |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.052 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.0515 (delta = +0.4504)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_53

- **Predicted SOC**: 0.4624 (delta = +0.3948 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.1439 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.6432 | 3.6011 | 4.1439 | -0.0000 | -0.3642 | -0.2345 | - |
| Voltage | V | 2.6785 | 3.0262 | 3.2033 | 3.5945 | 2.0264 | 2.4896 | +0.3477 | + |
| Temperature | C | 31.5497 | 31.5411 | 31.6325 | 31.6553 | 31.2669 | 31.1967 | -0.0086 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.144 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.1439 (delta = +0.5428)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_54

- **Predicted SOC**: 0.2115 (delta = +0.1439 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.1657 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.9806 | 3.6011 | 4.1657 | -0.0000 | -0.2581 | +0.1029 | + |
| Voltage | V | 2.6785 | 2.8979 | 3.2033 | 3.5202 | 2.0264 | 2.3020 | +0.2194 | + |
| Temperature | C | 31.5497 | 31.5544 | 31.6325 | 31.6487 | 31.2669 | 31.2469 | +0.0047 | + |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.166 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.1657 (delta = +0.5646)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_55

- **Predicted SOC**: 0.5615 (delta = +0.4939 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.29882 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.5227 | 3.6011 | 4.2988 | -0.0000 | -1.2610 | -0.3550 | - |
| Voltage | V | 2.6785 | 3.0692 | 3.2033 | 3.5945 | 2.0264 | 2.4361 | +0.3907 | + |
| Temperature | C | 31.5497 | 31.5355 | 31.6325 | 31.6600 | 31.2669 | 31.1429 | -0.0142 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.299 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.2988 (delta = +0.6977)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_56

- **Predicted SOC**: 0.4611 (delta = +0.3935 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.51482 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.7512 | 3.6011 | 4.5148 | -0.0000 | -0.0279 | -0.1265 | - |
| Voltage | V | 2.6785 | 3.0326 | 3.2033 | 3.5945 | 2.0264 | 2.5220 | +0.3541 | + |
| Temperature | C | 31.5497 | 31.5361 | 31.6325 | 31.6449 | 31.2669 | 31.1467 | -0.0135 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.515 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.5148 (delta = +0.9137)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_57

- **Predicted SOC**: 0.4398 (delta = +0.3722 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.3053 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.8490 | 3.6011 | 4.3053 | -0.0000 | 0.4185 | -0.0287 | - |
| Voltage | V | 2.6785 | 3.0370 | 3.2033 | 3.5945 | 2.0264 | 2.6059 | +0.3585 | + |
| Temperature | C | 31.5497 | 31.5381 | 31.6325 | 31.6541 | 31.2669 | 31.1813 | -0.0115 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.305 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.3053 (delta = +0.7042)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_58

- **Predicted SOC**: 0.5135 (delta = +0.4459 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.26917 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.6741 | 3.6011 | 4.2692 | -0.0000 | -0.7340 | -0.2036 | - |
| Voltage | V | 2.6785 | 3.0657 | 3.2033 | 3.5945 | 2.0264 | 2.4739 | +0.3872 | + |
| Temperature | C | 31.5497 | 31.5486 | 31.6325 | 31.6467 | 31.2669 | 31.2665 | -0.0010 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.269 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.2692 (delta = +0.6680)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_59

- **Predicted SOC**: 0.3890 (delta = +0.3214 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.49778 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.8773 | 3.6011 | 4.4978 | -0.0000 | 0.1308 | -0.0005 | - |
| Voltage | V | 2.6785 | 3.0118 | 3.2033 | 3.5945 | 2.0264 | 2.5938 | +0.3333 | + |
| Temperature | C | 31.5497 | 31.5516 | 31.6325 | 31.6376 | 31.2669 | 31.2667 | +0.0019 | + |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.498 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.4978 (delta = +0.8966)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_60

- **Predicted SOC**: 0.3824 (delta = +0.3148 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.40742 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.8672 | 3.6011 | 4.4074 | -0.0000 | 0.1852 | -0.0106 | - |
| Voltage | V | 2.6785 | 3.0215 | 3.2033 | 3.5945 | 2.0264 | 2.6052 | +0.3430 | + |
| Temperature | C | 31.5497 | 31.5376 | 31.6325 | 31.6360 | 31.2669 | 31.1969 | -0.0121 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.407 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.4074 (delta = +0.8063)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_61

- **Predicted SOC**: 0.4643 (delta = +0.3967 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.27996 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.7469 | 3.6011 | 4.2800 | -0.0000 | 0.2306 | -0.1308 | - |
| Voltage | V | 2.6785 | 3.0434 | 3.2033 | 3.5945 | 2.0264 | 2.5332 | +0.3649 | + |
| Temperature | C | 31.5497 | 31.5423 | 31.6325 | 31.6505 | 31.2669 | 31.2147 | -0.0074 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.280 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.2800 (delta = +0.6788)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_62

- **Predicted SOC**: 0.4555 (delta = +0.3879 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.22622 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.8066 | 3.6011 | 4.2262 | -0.0000 | -0.0195 | -0.0712 | - |
| Voltage | V | 2.6785 | 3.0447 | 3.2033 | 3.5945 | 2.0264 | 2.5580 | +0.3662 | + |
| Temperature | C | 31.5497 | 31.5414 | 31.6325 | 31.6572 | 31.2669 | 31.2127 | -0.0082 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.226 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.2262 (delta = +0.6251)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_63

- **Predicted SOC**: 0.5112 (delta = +0.4436 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.12644 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.7076 | 3.6011 | 4.1264 | -0.0000 | -0.2558 | -0.1701 | - |
| Voltage | V | 2.6785 | 3.0645 | 3.2033 | 3.5945 | 2.0264 | 2.4347 | +0.3860 | + |
| Temperature | C | 31.5497 | 31.5392 | 31.6325 | 31.6580 | 31.2669 | 31.1955 | -0.0105 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.126 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.1264 (delta = +0.5253)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_64

- **Predicted SOC**: 0.5069 (delta = +0.4393 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.20615 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.6685 | 3.6011 | 4.2061 | -0.0000 | -0.4039 | -0.2092 | - |
| Voltage | V | 2.6785 | 3.0571 | 3.2033 | 3.5945 | 2.0264 | 2.4069 | +0.3786 | + |
| Temperature | C | 31.5497 | 31.5448 | 31.6325 | 31.6436 | 31.2669 | 31.2104 | -0.0049 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.206 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.2061 (delta = +0.6050)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_65

- **Predicted SOC**: 0.2531 (delta = +0.1855 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.02463 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 3.0207 | 3.6011 | 4.0246 | -0.0000 | 0.6304 | +0.1429 | + |
| Voltage | V | 2.6785 | 2.9432 | 3.2033 | 3.5945 | 2.0264 | 2.4658 | +0.2647 | + |
| Temperature | C | 31.5497 | 31.5491 | 31.6325 | 31.6610 | 31.2669 | 31.2199 | -0.0006 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.025 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.0246 (delta = +0.4235)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_66

- **Predicted SOC**: 0.3581 (delta = +0.2905 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.26787 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.8888 | 3.6011 | 4.2679 | -0.0000 | 0.3361 | +0.0111 | + |
| Voltage | V | 2.6785 | 2.9890 | 3.2033 | 3.5945 | 2.0264 | 2.5258 | +0.3105 | + |
| Temperature | C | 31.5497 | 31.5441 | 31.6325 | 31.6410 | 31.2669 | 31.2222 | -0.0055 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.268 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.2679 (delta = +0.6667)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_67

- **Predicted SOC**: 0.2790 (delta = +0.2114 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.0015 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.9960 | 3.6011 | 4.0015 | -0.0000 | 0.7817 | +0.1182 | + |
| Voltage | V | 2.6785 | 2.9541 | 3.2033 | 3.5945 | 2.0264 | 2.4339 | +0.2756 | + |
| Temperature | C | 31.5497 | 31.5515 | 31.6325 | 31.6631 | 31.2669 | 31.2408 | +0.0019 | + |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.001 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.0015 (delta = +0.4004)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_68

- **Predicted SOC**: 0.3541 (delta = +0.2865 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.42937 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.8987 | 3.6011 | 4.4294 | -0.0000 | 0.0971 | +0.0209 | + |
| Voltage | V | 2.6785 | 2.9934 | 3.2033 | 3.5945 | 2.0264 | 2.6012 | +0.3149 | + |
| Temperature | C | 31.5497 | 31.5466 | 31.6325 | 31.6477 | 31.2669 | 31.2179 | -0.0030 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.429 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.4294 (delta = +0.8282)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_69

- **Predicted SOC**: 0.3957 (delta = +0.3281 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.26501 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.8627 | 3.6011 | 4.2650 | -0.0000 | 0.3230 | -0.0151 | - |
| Voltage | V | 2.6785 | 3.0043 | 3.2033 | 3.5945 | 2.0264 | 2.5954 | +0.3258 | + |
| Temperature | C | 31.5497 | 31.5391 | 31.6325 | 31.6375 | 31.2669 | 31.2060 | -0.0105 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.265 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.2650 (delta = +0.6639)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_70

- **Predicted SOC**: 0.2958 (delta = +0.2282 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.07667 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 3.0008 | 3.6011 | 4.0767 | -0.0000 | 0.5592 | +0.1231 | + |
| Voltage | V | 2.6785 | 2.9630 | 3.2033 | 3.5945 | 2.0264 | 2.4900 | +0.2845 | + |
| Temperature | C | 31.5497 | 31.5503 | 31.6325 | 31.6532 | 31.2669 | 31.2319 | +0.0007 | + |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.077 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.0767 (delta = +0.4755)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_71

- **Predicted SOC**: 0.3729 (delta = +0.3053 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.57792 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.7728 | 3.6011 | 4.5779 | -0.0000 | -0.8697 | -0.1050 | - |
| Voltage | V | 2.6785 | 2.9868 | 3.2033 | 3.5945 | 2.0264 | 2.5944 | +0.3083 | + |
| Temperature | C | 31.5497 | 31.5409 | 31.6325 | 31.6450 | 31.2669 | 31.2090 | -0.0087 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.578 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.5779 (delta = +0.9768)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_72

- **Predicted SOC**: 0.3292 (delta = +0.2616 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.04996 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 3.0045 | 3.6011 | 4.0500 | -0.0000 | 0.4597 | +0.1268 | + |
| Voltage | V | 2.6785 | 2.9686 | 3.2033 | 3.5945 | 2.0264 | 2.5522 | +0.2901 | + |
| Temperature | C | 31.5497 | 31.5516 | 31.6325 | 31.6542 | 31.2669 | 31.2402 | +0.0019 | + |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.050 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.0500 (delta = +0.4488)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_73

- **Predicted SOC**: 0.3576 (delta = +0.2900 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.20894 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.9072 | 3.6011 | 4.2089 | -0.0000 | 0.3172 | +0.0295 | + |
| Voltage | V | 2.6785 | 2.9824 | 3.2033 | 3.5945 | 2.0264 | 2.6055 | +0.3039 | + |
| Temperature | C | 31.5497 | 31.5453 | 31.6325 | 31.6450 | 31.2669 | 31.2306 | -0.0044 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.209 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.2089 (delta = +0.6078)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_74

- **Predicted SOC**: 0.3671 (delta = +0.2995 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.19709 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.8666 | 3.6011 | 4.1971 | -0.0000 | -0.1088 | -0.0111 | - |
| Voltage | V | 2.6785 | 2.9931 | 3.2033 | 3.5945 | 2.0264 | 2.6122 | +0.3146 | + |
| Temperature | C | 31.5497 | 31.5410 | 31.6325 | 31.6315 | 31.2669 | 31.2151 | -0.0087 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.197 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.1971 (delta = +0.5960)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_75

- **Predicted SOC**: 0.3666 (delta = +0.2991 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.43873 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.7958 | 3.6011 | 4.4387 | -0.0000 | -0.4195 | -0.0819 | - |
| Voltage | V | 2.6785 | 2.9916 | 3.2033 | 3.5945 | 2.0264 | 2.6001 | +0.3131 | + |
| Temperature | C | 31.5497 | 31.5386 | 31.6325 | 31.6351 | 31.2669 | 31.2009 | -0.0111 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.439 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.4387 (delta = +0.8376)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_76

- **Predicted SOC**: 0.3959 (delta = +0.3283 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.37036 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.8028 | 3.6011 | 4.3704 | -0.0000 | -0.2847 | -0.0749 | - |
| Voltage | V | 2.6785 | 2.9983 | 3.2033 | 3.5945 | 2.0264 | 2.5637 | +0.3198 | + |
| Temperature | C | 31.5497 | 31.5375 | 31.6325 | 31.6360 | 31.2669 | 31.2090 | -0.0122 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.370 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.3704 (delta = +0.7692)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_77

- **Predicted SOC**: 0.3815 (delta = +0.3139 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.38241 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.8100 | 3.6011 | 4.3824 | -0.0000 | -0.4792 | -0.0678 | - |
| Voltage | V | 2.6785 | 2.9897 | 3.2033 | 3.5945 | 2.0264 | 2.5557 | +0.3112 | + |
| Temperature | C | 31.5497 | 31.5422 | 31.6325 | 31.6377 | 31.2669 | 31.2402 | -0.0074 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.382 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.3824 (delta = +0.7813)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_78

- **Predicted SOC**: 0.3762 (delta = +0.3086 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.33741 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.8377 | 3.6011 | 4.3374 | -0.0000 | -0.1631 | -0.0400 | - |
| Voltage | V | 2.6785 | 2.9877 | 3.2033 | 3.5945 | 2.0264 | 2.6088 | +0.3092 | + |
| Temperature | C | 31.5497 | 31.5423 | 31.6325 | 31.6450 | 31.2669 | 31.2200 | -0.0073 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.337 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.3374 (delta = +0.7363)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_79

- **Predicted SOC**: 0.3683 (delta = +0.3008 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.331 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.8475 | 3.6011 | 4.3310 | -0.0000 | -0.2900 | -0.0302 | - |
| Voltage | V | 2.6785 | 2.9817 | 3.2033 | 3.5945 | 2.0264 | 2.5756 | +0.3032 | + |
| Temperature | C | 31.5497 | 31.5484 | 31.6325 | 31.6376 | 31.2669 | 31.2328 | -0.0012 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.331 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.3310 (delta = +0.7299)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_80

- **Predicted SOC**: 0.3322 (delta = +0.2646 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.14746 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.9772 | 3.6011 | 4.1475 | -0.0000 | 0.2908 | +0.0995 | + |
| Voltage | V | 2.6785 | 2.9684 | 3.2033 | 3.5945 | 2.0264 | 2.5285 | +0.2899 | + |
| Temperature | C | 31.5497 | 31.5491 | 31.6325 | 31.6590 | 31.2669 | 31.2241 | -0.0006 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.147 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.1475 (delta = +0.5463)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_81

- **Predicted SOC**: 0.3404 (delta = +0.2728 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.17281 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.9837 | 3.6011 | 4.1728 | -0.0000 | 0.3541 | +0.1059 | + |
| Voltage | V | 2.6785 | 2.9747 | 3.2033 | 3.5945 | 2.0264 | 2.5594 | +0.2962 | + |
| Temperature | C | 31.5497 | 31.5532 | 31.6325 | 31.6673 | 31.2669 | 31.2409 | +0.0035 | + |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.173 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.1728 (delta = +0.5717)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_82

- **Predicted SOC**: 0.3053 (delta = +0.2377 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.09627 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.9575 | 3.6011 | 4.0963 | -0.0000 | 0.1779 | +0.0798 | + |
| Voltage | V | 2.6785 | 2.9389 | 3.2033 | 3.5945 | 2.0264 | 2.5155 | +0.2604 | + |
| Temperature | C | 31.5497 | 31.5504 | 31.6325 | 31.6573 | 31.2669 | 31.2352 | +0.0007 | + |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.096 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.0963 (delta = +0.4951)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_83

- **Predicted SOC**: 0.3665 (delta = +0.2989 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.35802 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.7695 | 3.6011 | 4.3580 | -0.0000 | -0.8638 | -0.1082 | - |
| Voltage | V | 2.6785 | 2.9886 | 3.2033 | 3.5945 | 2.0264 | 2.5629 | +0.3101 | + |
| Temperature | C | 31.5497 | 31.5492 | 31.6325 | 31.6726 | 31.2669 | 31.2416 | -0.0005 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.358 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.3580 (delta = +0.7569)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_84

- **Predicted SOC**: 0.3862 (delta = +0.3186 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.3858 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.7437 | 3.6011 | 4.3858 | -0.0000 | -0.9206 | -0.1340 | - |
| Voltage | V | 2.6785 | 2.9864 | 3.2033 | 3.5945 | 2.0264 | 2.5973 | +0.3079 | + |
| Temperature | C | 31.5497 | 31.5434 | 31.6325 | 31.6492 | 31.2669 | 31.2524 | -0.0063 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.386 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.3858 (delta = +0.7847)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_85

- **Predicted SOC**: 0.3446 (delta = +0.2770 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.17456 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.8541 | 3.6011 | 4.1746 | -0.0000 | -0.2830 | -0.0236 | - |
| Voltage | V | 2.6785 | 2.9650 | 3.2033 | 3.5945 | 2.0264 | 2.5664 | +0.2865 | + |
| Temperature | C | 31.5497 | 31.5455 | 31.6325 | 31.6424 | 31.2669 | 31.2219 | -0.0042 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.175 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.1746 (delta = +0.5734)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_86

- **Predicted SOC**: 0.3547 (delta = +0.2871 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.26456 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.8831 | 3.6011 | 4.2646 | -0.0000 | -0.2199 | +0.0054 | + |
| Voltage | V | 2.6785 | 2.9652 | 3.2033 | 3.5945 | 2.0264 | 2.5371 | +0.2867 | + |
| Temperature | C | 31.5497 | 31.5466 | 31.6325 | 31.6483 | 31.2669 | 31.2225 | -0.0031 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.265 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.2646 (delta = +0.6634)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_87

- **Predicted SOC**: 0.3610 (delta = +0.2934 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.33014 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.7984 | 3.6011 | 4.3301 | -0.0000 | -0.5755 | -0.0793 | - |
| Voltage | V | 2.6785 | 2.9748 | 3.2033 | 3.5945 | 2.0264 | 2.5697 | +0.2963 | + |
| Temperature | C | 31.5497 | 31.5443 | 31.6325 | 31.6524 | 31.2669 | 31.2309 | -0.0053 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.330 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.3301 (delta = +0.7290)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_88

- **Predicted SOC**: 0.3609 (delta = +0.2933 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.26464 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.7867 | 3.6011 | 4.2646 | -0.0000 | -0.5127 | -0.0911 | - |
| Voltage | V | 2.6785 | 2.9781 | 3.2033 | 3.5945 | 2.0264 | 2.6150 | +0.2996 | + |
| Temperature | C | 31.5497 | 31.5420 | 31.6325 | 31.6415 | 31.2669 | 31.2320 | -0.0077 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.265 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.2646 (delta = +0.6635)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_89

- **Predicted SOC**: 0.4339 (delta = +0.3663 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.26705 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.8653 | 3.6011 | 4.2671 | -0.0000 | 0.5114 | -0.0125 | - |
| Voltage | V | 2.6785 | 3.0463 | 3.2033 | 3.5945 | 2.0264 | 2.6431 | +0.3678 | + |
| Temperature | C | 31.5497 | 31.5315 | 31.6325 | 31.6546 | 31.2669 | 31.1422 | -0.0181 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.267 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.2671 (delta = +0.6659)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_90

- **Predicted SOC**: 0.3327 (delta = +0.2651 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.18348 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.9731 | 3.6011 | 4.1835 | -0.0000 | 0.0888 | +0.0954 | + |
| Voltage | V | 2.6785 | 2.9746 | 3.2033 | 3.5927 | 2.0264 | 2.4364 | +0.2961 | + |
| Temperature | C | 31.5497 | 31.5557 | 31.6325 | 31.6593 | 31.2669 | 31.2532 | +0.0061 | + |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.183 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.1835 (delta = +0.5823)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_91

- **Predicted SOC**: 0.3282 (delta = +0.2606 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.11624 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 3.0611 | 3.6011 | 4.1162 | -0.0000 | 0.9041 | +0.1834 | + |
| Voltage | V | 2.6785 | 2.9909 | 3.2033 | 3.5945 | 2.0264 | 2.5638 | +0.3123 | + |
| Temperature | C | 31.5497 | 31.5535 | 31.6325 | 31.6497 | 31.2669 | 31.2668 | +0.0039 | + |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.116 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.1162 (delta = +0.5151)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_92

- **Predicted SOC**: 0.2061 (delta = +0.1385 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.07743 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.9872 | 3.6011 | 4.0774 | -0.0000 | 0.0502 | +0.1095 | + |
| Voltage | V | 2.6785 | 2.8875 | 3.2033 | 3.4847 | 2.0264 | 2.2698 | +0.2090 | + |
| Temperature | C | 31.5497 | 31.5490 | 31.6325 | 31.6412 | 31.2669 | 31.2399 | -0.0006 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.077 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.0774 (delta = +0.4763)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_93

- **Predicted SOC**: 0.3562 (delta = +0.2886 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.25079 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.9089 | 3.6011 | 4.2508 | -0.0000 | 0.4752 | +0.0312 | + |
| Voltage | V | 2.6785 | 2.9922 | 3.2033 | 3.5945 | 2.0264 | 2.5218 | +0.3136 | + |
| Temperature | C | 31.5497 | 31.5413 | 31.6325 | 31.6462 | 31.2669 | 31.1753 | -0.0084 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.251 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.2508 (delta = +0.6497)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_94

- **Predicted SOC**: 0.3603 (delta = +0.2927 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.33552 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.9817 | 3.6011 | 4.3355 | -0.0000 | 0.3844 | +0.1040 | + |
| Voltage | V | 2.6785 | 3.0067 | 3.2033 | 3.5945 | 2.0264 | 2.5222 | +0.3282 | + |
| Temperature | C | 31.5497 | 31.5487 | 31.6325 | 31.6493 | 31.2669 | 31.2239 | -0.0009 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.336 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.3355 (delta = +0.7344)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_95

- **Predicted SOC**: 0.3595 (delta = +0.2919 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.35426 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.9089 | 3.6011 | 4.3543 | -0.0000 | 0.0421 | +0.0312 | + |
| Voltage | V | 2.6785 | 2.9755 | 3.2033 | 3.5945 | 2.0264 | 2.5449 | +0.2970 | + |
| Temperature | C | 31.5497 | 31.5440 | 31.6325 | 31.6497 | 31.2669 | 31.1869 | -0.0057 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.354 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.3543 (delta = +0.7531)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_96

- **Predicted SOC**: 0.3674 (delta = +0.2998 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.51572 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.9907 | 3.6011 | 4.5157 | -0.0000 | 0.1935 | +0.1130 | + |
| Voltage | V | 2.6785 | 2.9890 | 3.2033 | 3.5945 | 2.0264 | 2.5429 | +0.3105 | + |
| Temperature | C | 31.5497 | 31.5429 | 31.6325 | 31.6438 | 31.2669 | 31.1720 | -0.0067 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.516 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.5157 (delta = +0.9146)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_97

- **Predicted SOC**: 0.1814 (delta = +0.1138 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.04002 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.9791 | 3.6011 | 4.0400 | -0.0000 | -0.0913 | +0.1013 | + |
| Voltage | V | 2.6785 | 2.8721 | 3.2033 | 3.4585 | 2.0264 | 2.2622 | +0.1936 | + |
| Temperature | C | 31.5497 | 31.5517 | 31.6325 | 31.6353 | 31.2669 | 31.2561 | +0.0021 | + |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.040 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.0400 (delta = +0.4389)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_98

- **Predicted SOC**: 0.1899 (delta = +0.1223 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.13714 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.9293 | 3.6011 | 4.1371 | -0.0000 | -0.3664 | +0.0515 | + |
| Voltage | V | 2.6785 | 2.8808 | 3.2033 | 3.4943 | 2.0264 | 2.3248 | +0.2023 | + |
| Temperature | C | 31.5497 | 31.5521 | 31.6325 | 31.6591 | 31.2669 | 31.2477 | +0.0024 | + |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.137 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.1371 (delta = +0.5360)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_99

- **Predicted SOC**: 0.2428 (delta = +0.1752 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.05242 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 3.0289 | 3.6011 | 4.0524 | -0.0000 | 0.7719 | +0.1512 | + |
| Voltage | V | 2.6785 | 2.9093 | 3.2033 | 3.5922 | 2.0264 | 2.3837 | +0.2308 | + |
| Temperature | C | 31.5497 | 31.5497 | 31.6325 | 31.6475 | 31.2669 | 31.2508 | +0.0001 | + |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.052 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.0524 (delta = +0.4513)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_100

- **Predicted SOC**: 0.2081 (delta = +0.1405 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.02649 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 3.0541 | 3.6011 | 4.0265 | -0.0000 | 0.7320 | +0.1763 | + |
| Voltage | V | 2.6785 | 2.8810 | 3.2033 | 3.5427 | 2.0264 | 2.3182 | +0.2025 | + |
| Temperature | C | 31.5497 | 31.5487 | 31.6325 | 31.6444 | 31.2669 | 31.2357 | -0.0009 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.026 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.0265 (delta = +0.4254)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_101

- **Predicted SOC**: 0.2417 (delta = +0.1741 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.06435 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.9246 | 3.6011 | 4.0643 | -0.0000 | -0.0504 | +0.0468 | + |
| Voltage | V | 2.6785 | 2.9107 | 3.2033 | 3.5819 | 2.0264 | 2.3858 | +0.2322 | + |
| Temperature | C | 31.5497 | 31.5545 | 31.6325 | 31.6324 | 31.2669 | 31.2671 | +0.0049 | + |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.064 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.0643 (delta = +0.4632)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_153847_102

- **Predicted SOC**: 0.2335 (delta = +0.1659 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotConformToDatasheet
- **Violations**: isChargeCurrentLimitRespected [Family B]: 4.07716 vs limit 4

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.9552 | 3.6011 | 4.0772 | -0.0000 | 0.0739 | +0.0775 | + |
| Voltage | V | 2.6785 | 2.9155 | 3.2033 | 3.5945 | 2.0264 | 2.4397 | +0.2370 | + |
| Temperature | C | 31.5497 | 31.5483 | 31.6325 | 31.6409 | 31.2669 | 31.2274 | -0.0014 | - |

**Modifications represent the following phenomena:**

- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current rose 3.601 A -> 4.077 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold.
  - Aggregate shift: 3.6011 -> 4.0772 (delta = +0.4760)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

---

## 6. SPARQL queries and results

The nine queries below were executed against the populated graph (`*_graph.owl`).

### Q1_cell_metadata - Cell + datasheet specification triples.

```sparql
PREFIX onto: <http://www.semanticweb.org/battery-xai-ontology#>
        SELECT ?cell ?spec ?vNominal ?capacity ?vCharge ?vDischarge
        WHERE {
          ?cell a onto:BatteryCell .
          OPTIONAL { ?cell onto:hasBatterySpecification ?spec .
            OPTIONAL { ?spec onto:hasNominalVoltageValue ?vNominal }
            OPTIONAL { ?spec onto:hasNominalCapacityValue ?capacity }
            OPTIONAL { ?spec onto:hasChargeCutoffVoltage ?vCharge }
            OPTIONAL { ?spec onto:hasDischargeCutoffVoltage ?vDischarge }
          }
        }
```

| cell | spec | vNominal | capacity | vCharge | vDischarge |
| --- | --- | --- | --- | --- | --- |
| Cell_A123_LFP_18650__300749_006__qi0_greater_20260602_153847 | Spec_A123_LFP_18650__300749_006__qi0_greater_20260602_153847 | 3.3000 | 1.2000 | 3.6000 | 2.0000 |

### Q2_counterfactuals - All injected counterfactuals with original/target predictions.

```sparql
PREFIX onto: <http://www.semanticweb.org/battery-xai-ontology#>
        SELECT ?cf ?orig ?target ?kind
        WHERE {
          ?cf a onto:CounterfactualExplanation .
          OPTIONAL { ?cf onto:hasOriginalValue ?orig }
          OPTIONAL { ?cf onto:hasTargetValue ?target }
          OPTIONAL { ?cf onto:hasPredictedTarget ?kind }
        }
```

| cf | orig | target | kind |
| --- | --- | --- | --- |
| CF_qi0_greater_20260602_153847_0 | 0.0676 | 0.1826 | SOC |
| CF_qi0_greater_20260602_153847_1 | 0.0676 | 0.2708 | SOC |
| CF_qi0_greater_20260602_153847_2 | 0.0676 | 0.2048 | SOC |
| CF_qi0_greater_20260602_153847_3 | 0.0676 | 0.1738 | SOC |
| CF_qi0_greater_20260602_153847_4 | 0.0676 | 0.5556 | SOC |
| CF_qi0_greater_20260602_153847_5 | 0.0676 | 0.1839 | SOC |
| CF_qi0_greater_20260602_153847_6 | 0.0676 | 0.1684 | SOC |
| CF_qi0_greater_20260602_153847_7 | 0.0676 | 0.2590 | SOC |
| CF_qi0_greater_20260602_153847_8 | 0.0676 | 0.2755 | SOC |
| CF_qi0_greater_20260602_153847_9 | 0.0676 | 0.1689 | SOC |
| CF_qi0_greater_20260602_153847_10 | 0.0676 | 0.1705 | SOC |
| CF_qi0_greater_20260602_153847_11 | 0.0676 | 0.2269 | SOC |
| CF_qi0_greater_20260602_153847_12 | 0.0676 | 0.2080 | SOC |
| CF_qi0_greater_20260602_153847_13 | 0.0676 | 0.2291 | SOC |
| CF_qi0_greater_20260602_153847_14 | 0.0676 | 0.1722 | SOC |
| CF_qi0_greater_20260602_153847_15 | 0.0676 | 0.1686 | SOC |
| CF_qi0_greater_20260602_153847_16 | 0.0676 | 0.2149 | SOC |
| CF_qi0_greater_20260602_153847_17 | 0.0676 | 0.2440 | SOC |
| CF_qi0_greater_20260602_153847_18 | 0.0676 | 0.1890 | SOC |
| CF_qi0_greater_20260602_153847_19 | 0.0676 | 0.1836 | SOC |
| CF_qi0_greater_20260602_153847_20 | 0.0676 | 0.4831 | SOC |
| CF_qi0_greater_20260602_153847_21 | 0.0676 | 0.3723 | SOC |
| CF_qi0_greater_20260602_153847_22 | 0.0676 | 0.4056 | SOC |
| CF_qi0_greater_20260602_153847_23 | 0.0676 | 0.4095 | SOC |
| CF_qi0_greater_20260602_153847_24 | 0.0676 | 0.2295 | SOC |
| CF_qi0_greater_20260602_153847_25 | 0.0676 | 0.3364 | SOC |
| CF_qi0_greater_20260602_153847_26 | 0.0676 | 0.3596 | SOC |
| CF_qi0_greater_20260602_153847_27 | 0.0676 | 0.3329 | SOC |
| CF_qi0_greater_20260602_153847_28 | 0.0676 | 0.1936 | SOC |
| CF_qi0_greater_20260602_153847_29 | 0.0676 | 0.2167 | SOC |
| CF_qi0_greater_20260602_153847_30 | 0.0676 | 0.1922 | SOC |
| CF_qi0_greater_20260602_153847_31 | 0.0676 | 0.2728 | SOC |
| CF_qi0_greater_20260602_153847_32 | 0.0676 | 0.2655 | SOC |
| CF_qi0_greater_20260602_153847_33 | 0.0676 | 0.2779 | SOC |
| CF_qi0_greater_20260602_153847_34 | 0.0676 | 0.4112 | SOC |
| CF_qi0_greater_20260602_153847_35 | 0.0676 | 0.3656 | SOC |
| CF_qi0_greater_20260602_153847_36 | 0.0676 | 0.3905 | SOC |
| CF_qi0_greater_20260602_153847_37 | 0.0676 | 0.2720 | SOC |
| CF_qi0_greater_20260602_153847_38 | 0.0676 | 0.2822 | SOC |
| CF_qi0_greater_20260602_153847_39 | 0.0676 | 0.3554 | SOC |
| CF_qi0_greater_20260602_153847_40 | 0.0676 | 0.3893 | SOC |
| CF_qi0_greater_20260602_153847_41 | 0.0676 | 0.3927 | SOC |
| CF_qi0_greater_20260602_153847_42 | 0.0676 | 0.3553 | SOC |
| CF_qi0_greater_20260602_153847_43 | 0.0676 | 0.3270 | SOC |
| CF_qi0_greater_20260602_153847_44 | 0.0676 | 0.3724 | SOC |
| CF_qi0_greater_20260602_153847_45 | 0.0676 | 0.3597 | SOC |
| CF_qi0_greater_20260602_153847_46 | 0.0676 | 0.3013 | SOC |
| CF_qi0_greater_20260602_153847_47 | 0.0676 | 0.2839 | SOC |
| CF_qi0_greater_20260602_153847_48 | 0.0676 | 0.3148 | SOC |
| CF_qi0_greater_20260602_153847_49 | 0.0676 | 0.2983 | SOC |
| CF_qi0_greater_20260602_153847_50 | 0.0676 | 0.2936 | SOC |
| CF_qi0_greater_20260602_153847_51 | 0.0676 | 0.2807 | SOC |
| CF_qi0_greater_20260602_153847_52 | 0.0676 | 0.2518 | SOC |
| CF_qi0_greater_20260602_153847_53 | 0.0676 | 0.4624 | SOC |
| CF_qi0_greater_20260602_153847_54 | 0.0676 | 0.2115 | SOC |
| CF_qi0_greater_20260602_153847_55 | 0.0676 | 0.5615 | SOC |
| CF_qi0_greater_20260602_153847_56 | 0.0676 | 0.4611 | SOC |
| CF_qi0_greater_20260602_153847_57 | 0.0676 | 0.4398 | SOC |
| CF_qi0_greater_20260602_153847_58 | 0.0676 | 0.5135 | SOC |
| CF_qi0_greater_20260602_153847_59 | 0.0676 | 0.3890 | SOC |
| CF_qi0_greater_20260602_153847_60 | 0.0676 | 0.3824 | SOC |
| CF_qi0_greater_20260602_153847_61 | 0.0676 | 0.4643 | SOC |
| CF_qi0_greater_20260602_153847_62 | 0.0676 | 0.4555 | SOC |
| CF_qi0_greater_20260602_153847_63 | 0.0676 | 0.5112 | SOC |
| CF_qi0_greater_20260602_153847_64 | 0.0676 | 0.5069 | SOC |
| CF_qi0_greater_20260602_153847_65 | 0.0676 | 0.2531 | SOC |
| CF_qi0_greater_20260602_153847_66 | 0.0676 | 0.3581 | SOC |
| CF_qi0_greater_20260602_153847_67 | 0.0676 | 0.2790 | SOC |
| CF_qi0_greater_20260602_153847_68 | 0.0676 | 0.3541 | SOC |
| CF_qi0_greater_20260602_153847_69 | 0.0676 | 0.3957 | SOC |
| CF_qi0_greater_20260602_153847_70 | 0.0676 | 0.2958 | SOC |
| CF_qi0_greater_20260602_153847_71 | 0.0676 | 0.3729 | SOC |
| CF_qi0_greater_20260602_153847_72 | 0.0676 | 0.3292 | SOC |
| CF_qi0_greater_20260602_153847_73 | 0.0676 | 0.3576 | SOC |
| CF_qi0_greater_20260602_153847_74 | 0.0676 | 0.3671 | SOC |
| CF_qi0_greater_20260602_153847_75 | 0.0676 | 0.3666 | SOC |
| CF_qi0_greater_20260602_153847_76 | 0.0676 | 0.3959 | SOC |
| CF_qi0_greater_20260602_153847_77 | 0.0676 | 0.3815 | SOC |
| CF_qi0_greater_20260602_153847_78 | 0.0676 | 0.3762 | SOC |
| CF_qi0_greater_20260602_153847_79 | 0.0676 | 0.3683 | SOC |
| CF_qi0_greater_20260602_153847_80 | 0.0676 | 0.3322 | SOC |
| CF_qi0_greater_20260602_153847_81 | 0.0676 | 0.3404 | SOC |
| CF_qi0_greater_20260602_153847_82 | 0.0676 | 0.3053 | SOC |
| CF_qi0_greater_20260602_153847_83 | 0.0676 | 0.3665 | SOC |
| CF_qi0_greater_20260602_153847_84 | 0.0676 | 0.3862 | SOC |
| CF_qi0_greater_20260602_153847_85 | 0.0676 | 0.3446 | SOC |
| CF_qi0_greater_20260602_153847_86 | 0.0676 | 0.3547 | SOC |
| CF_qi0_greater_20260602_153847_87 | 0.0676 | 0.3610 | SOC |
| CF_qi0_greater_20260602_153847_88 | 0.0676 | 0.3609 | SOC |
| CF_qi0_greater_20260602_153847_89 | 0.0676 | 0.4339 | SOC |
| CF_qi0_greater_20260602_153847_90 | 0.0676 | 0.3327 | SOC |
| CF_qi0_greater_20260602_153847_91 | 0.0676 | 0.3282 | SOC |
| CF_qi0_greater_20260602_153847_92 | 0.0676 | 0.2061 | SOC |
| CF_qi0_greater_20260602_153847_93 | 0.0676 | 0.3562 | SOC |
| CF_qi0_greater_20260602_153847_94 | 0.0676 | 0.3603 | SOC |
| CF_qi0_greater_20260602_153847_95 | 0.0676 | 0.3595 | SOC |
| CF_qi0_greater_20260602_153847_96 | 0.0676 | 0.3674 | SOC |
| CF_qi0_greater_20260602_153847_97 | 0.0676 | 0.1814 | SOC |
| CF_qi0_greater_20260602_153847_98 | 0.0676 | 0.1899 | SOC |
| CF_qi0_greater_20260602_153847_99 | 0.0676 | 0.2428 | SOC |
| CF_qi0_greater_20260602_153847_100 | 0.0676 | 0.2081 | SOC |
| CF_qi0_greater_20260602_153847_101 | 0.0676 | 0.2417 | SOC |
| CF_qi0_greater_20260602_153847_102 | 0.0676 | 0.2335 | SOC |

### Q3_cf_aggregates - Aggregate features of each CF time series.

```sparql
PREFIX onto: <http://www.semanticweb.org/battery-xai-ontology#>
        SELECT ?cf ?vmax ?vmin ?tmean ?imaxCharge
        WHERE {
          ?cf a onto:CounterfactualExplanation ;
              onto:hasCounterfactualTimeSeries ?ts .
          OPTIONAL { ?ts onto:hasMaxVoltage ?vmax }
          OPTIONAL { ?ts onto:hasMinVoltage ?vmin }
          OPTIONAL { ?ts onto:hasMeanTemperature ?tmean }
          OPTIONAL { ?ts onto:hasMaxChargeCurrentInSeries ?imaxCharge }
        }
```

| cf | vmax | vmin | tmean | imaxCharge |
| --- | --- | --- | --- | --- |
| CF_qi0_greater_20260602_153847_0 | 3.5342 | 2.3488 | 31.5464 | 3.7800 |
| CF_qi0_greater_20260602_153847_1 | 3.5945 | 2.4341 | 31.5504 | 3.9898 |
| CF_qi0_greater_20260602_153847_2 | 3.5945 | 2.4413 | 31.5448 | 3.9429 |
| CF_qi0_greater_20260602_153847_3 | 3.5419 | 2.2868 | 31.5523 | 3.7994 |
| CF_qi0_greater_20260602_153847_4 | 3.5945 | 2.3940 | 31.5329 | 3.8884 |
| CF_qi0_greater_20260602_153847_5 | 3.5342 | 2.2241 | 31.5548 | 3.8618 |
| CF_qi0_greater_20260602_153847_6 | 3.4055 | 2.2576 | 31.5427 | 3.9623 |
| CF_qi0_greater_20260602_153847_7 | 3.5945 | 2.4776 | 31.5505 | 3.9417 |
| CF_qi0_greater_20260602_153847_8 | 3.5911 | 2.3708 | 31.5542 | 3.9731 |
| CF_qi0_greater_20260602_153847_9 | 3.4976 | 2.2628 | 31.5484 | 3.7441 |
| CF_qi0_greater_20260602_153847_10 | 3.5336 | 2.3755 | 31.5506 | 3.8082 |
| CF_qi0_greater_20260602_153847_11 | 3.5941 | 2.3172 | 31.5513 | 3.9767 |
| CF_qi0_greater_20260602_153847_12 | 3.5941 | 2.3579 | 31.5509 | 3.8865 |
| CF_qi0_greater_20260602_153847_13 | 3.5932 | 2.3570 | 31.5519 | 3.9274 |
| CF_qi0_greater_20260602_153847_14 | 3.5362 | 2.2898 | 31.5562 | 3.7498 |
| CF_qi0_greater_20260602_153847_15 | 3.5082 | 2.2577 | 31.5477 | 3.9730 |
| CF_qi0_greater_20260602_153847_16 | 3.5945 | 2.4841 | 31.5529 | 3.9665 |
| CF_qi0_greater_20260602_153847_17 | 3.5945 | 2.4186 | 31.5543 | 3.9730 |
| CF_qi0_greater_20260602_153847_18 | 3.5794 | 2.4053 | 31.5443 | 3.9521 |
| CF_qi0_greater_20260602_153847_19 | 3.5373 | 2.3802 | 31.5516 | 3.9887 |
| CF_qi0_greater_20260602_153847_20 | 3.5945 | 2.4817 | 31.5355 | 4.2134 |
| CF_qi0_greater_20260602_153847_21 | 3.5945 | 2.5395 | 31.5504 | 4.2923 |
| CF_qi0_greater_20260602_153847_22 | 3.5945 | 2.6513 | 31.5395 | 4.4835 |
| CF_qi0_greater_20260602_153847_23 | 3.5945 | 2.5979 | 31.5457 | 4.3611 |
| CF_qi0_greater_20260602_153847_24 | 3.5941 | 2.3205 | 31.5514 | 4.0180 |
| CF_qi0_greater_20260602_153847_25 | 3.5945 | 2.5284 | 31.5492 | 4.2747 |
| CF_qi0_greater_20260602_153847_26 | 3.5945 | 2.5398 | 31.5385 | 4.3854 |
| CF_qi0_greater_20260602_153847_27 | 3.5945 | 2.5545 | 31.5439 | 4.0117 |
| CF_qi0_greater_20260602_153847_28 | 3.5373 | 2.2534 | 31.5480 | 4.1042 |
| CF_qi0_greater_20260602_153847_29 | 3.5008 | 2.2764 | 31.5499 | 4.0338 |
| CF_qi0_greater_20260602_153847_30 | 3.4676 | 2.2834 | 31.5506 | 4.0435 |
| CF_qi0_greater_20260602_153847_31 | 3.5945 | 2.5106 | 31.5516 | 4.0058 |
| CF_qi0_greater_20260602_153847_32 | 3.5945 | 2.5378 | 31.5532 | 4.0318 |
| CF_qi0_greater_20260602_153847_33 | 3.5945 | 2.4297 | 31.5539 | 4.2724 |
| CF_qi0_greater_20260602_153847_34 | 3.5945 | 2.5734 | 31.5393 | 4.3607 |
| CF_qi0_greater_20260602_153847_35 | 3.5945 | 2.5643 | 31.5423 | 4.4012 |
| CF_qi0_greater_20260602_153847_36 | 3.5945 | 2.6421 | 31.5404 | 4.5464 |
| CF_qi0_greater_20260602_153847_37 | 3.5945 | 2.4845 | 31.5512 | 4.1456 |
| CF_qi0_greater_20260602_153847_38 | 3.5932 | 2.3399 | 31.5506 | 4.1413 |
| CF_qi0_greater_20260602_153847_39 | 3.5945 | 2.5679 | 31.5411 | 4.2873 |
| CF_qi0_greater_20260602_153847_40 | 3.5945 | 2.5769 | 31.5396 | 4.4214 |
| CF_qi0_greater_20260602_153847_41 | 3.5945 | 2.6364 | 31.5424 | 4.4203 |
| CF_qi0_greater_20260602_153847_42 | 3.5945 | 2.6245 | 31.5456 | 4.4706 |
| CF_qi0_greater_20260602_153847_43 | 3.5945 | 2.5728 | 31.5436 | 4.2520 |
| CF_qi0_greater_20260602_153847_44 | 3.5945 | 2.6087 | 31.5444 | 4.2492 |
| CF_qi0_greater_20260602_153847_45 | 3.5945 | 2.6174 | 31.5423 | 4.3021 |
| CF_qi0_greater_20260602_153847_46 | 3.5945 | 2.4577 | 31.5579 | 4.0864 |
| CF_qi0_greater_20260602_153847_47 | 3.5945 | 2.4241 | 31.5503 | 4.1383 |
| CF_qi0_greater_20260602_153847_48 | 3.5945 | 2.5251 | 31.5504 | 4.2292 |
| CF_qi0_greater_20260602_153847_49 | 3.5945 | 2.4995 | 31.5496 | 4.1173 |
| CF_qi0_greater_20260602_153847_50 | 3.5945 | 2.5201 | 31.5496 | 4.0694 |
| CF_qi0_greater_20260602_153847_51 | 3.5904 | 2.4269 | 31.5496 | 4.2181 |
| CF_qi0_greater_20260602_153847_52 | 3.5945 | 2.4347 | 31.5566 | 4.0515 |
| CF_qi0_greater_20260602_153847_53 | 3.5945 | 2.4896 | 31.5411 | 4.1439 |
| CF_qi0_greater_20260602_153847_54 | 3.5202 | 2.3020 | 31.5544 | 4.1657 |
| CF_qi0_greater_20260602_153847_55 | 3.5945 | 2.4361 | 31.5355 | 4.2988 |
| CF_qi0_greater_20260602_153847_56 | 3.5945 | 2.5220 | 31.5361 | 4.5148 |
| CF_qi0_greater_20260602_153847_57 | 3.5945 | 2.6059 | 31.5381 | 4.3053 |
| CF_qi0_greater_20260602_153847_58 | 3.5945 | 2.4739 | 31.5486 | 4.2692 |
| CF_qi0_greater_20260602_153847_59 | 3.5945 | 2.5938 | 31.5516 | 4.4978 |
| CF_qi0_greater_20260602_153847_60 | 3.5945 | 2.6052 | 31.5376 | 4.4074 |
| CF_qi0_greater_20260602_153847_61 | 3.5945 | 2.5332 | 31.5423 | 4.2800 |
| CF_qi0_greater_20260602_153847_62 | 3.5945 | 2.5580 | 31.5414 | 4.2262 |
| CF_qi0_greater_20260602_153847_63 | 3.5945 | 2.4347 | 31.5392 | 4.1264 |
| CF_qi0_greater_20260602_153847_64 | 3.5945 | 2.4069 | 31.5448 | 4.2061 |
| CF_qi0_greater_20260602_153847_65 | 3.5945 | 2.4658 | 31.5491 | 4.0246 |
| CF_qi0_greater_20260602_153847_66 | 3.5945 | 2.5258 | 31.5441 | 4.2679 |
| CF_qi0_greater_20260602_153847_67 | 3.5945 | 2.4339 | 31.5515 | 4.0015 |
| CF_qi0_greater_20260602_153847_68 | 3.5945 | 2.6012 | 31.5466 | 4.4294 |
| CF_qi0_greater_20260602_153847_69 | 3.5945 | 2.5954 | 31.5391 | 4.2650 |
| CF_qi0_greater_20260602_153847_70 | 3.5945 | 2.4900 | 31.5503 | 4.0767 |
| CF_qi0_greater_20260602_153847_71 | 3.5945 | 2.5944 | 31.5409 | 4.5779 |
| CF_qi0_greater_20260602_153847_72 | 3.5945 | 2.5522 | 31.5516 | 4.0500 |
| CF_qi0_greater_20260602_153847_73 | 3.5945 | 2.6055 | 31.5453 | 4.2089 |
| CF_qi0_greater_20260602_153847_74 | 3.5945 | 2.6122 | 31.5410 | 4.1971 |
| CF_qi0_greater_20260602_153847_75 | 3.5945 | 2.6001 | 31.5386 | 4.4387 |
| CF_qi0_greater_20260602_153847_76 | 3.5945 | 2.5637 | 31.5375 | 4.3704 |
| CF_qi0_greater_20260602_153847_77 | 3.5945 | 2.5557 | 31.5422 | 4.3824 |
| CF_qi0_greater_20260602_153847_78 | 3.5945 | 2.6088 | 31.5423 | 4.3374 |
| CF_qi0_greater_20260602_153847_79 | 3.5945 | 2.5756 | 31.5484 | 4.3310 |
| CF_qi0_greater_20260602_153847_80 | 3.5945 | 2.5285 | 31.5491 | 4.1475 |
| CF_qi0_greater_20260602_153847_81 | 3.5945 | 2.5594 | 31.5532 | 4.1728 |
| CF_qi0_greater_20260602_153847_82 | 3.5945 | 2.5155 | 31.5504 | 4.0963 |
| CF_qi0_greater_20260602_153847_83 | 3.5945 | 2.5629 | 31.5492 | 4.3580 |
| CF_qi0_greater_20260602_153847_84 | 3.5945 | 2.5973 | 31.5434 | 4.3858 |
| CF_qi0_greater_20260602_153847_85 | 3.5945 | 2.5664 | 31.5455 | 4.1746 |
| CF_qi0_greater_20260602_153847_86 | 3.5945 | 2.5371 | 31.5466 | 4.2646 |
| CF_qi0_greater_20260602_153847_87 | 3.5945 | 2.5697 | 31.5443 | 4.3301 |
| CF_qi0_greater_20260602_153847_88 | 3.5945 | 2.6150 | 31.5420 | 4.2646 |
| CF_qi0_greater_20260602_153847_89 | 3.5945 | 2.6431 | 31.5315 | 4.2671 |
| CF_qi0_greater_20260602_153847_90 | 3.5927 | 2.4364 | 31.5557 | 4.1835 |
| CF_qi0_greater_20260602_153847_91 | 3.5945 | 2.5638 | 31.5535 | 4.1162 |
| CF_qi0_greater_20260602_153847_92 | 3.4847 | 2.2698 | 31.5490 | 4.0774 |
| CF_qi0_greater_20260602_153847_93 | 3.5945 | 2.5218 | 31.5413 | 4.2508 |
| CF_qi0_greater_20260602_153847_94 | 3.5945 | 2.5222 | 31.5487 | 4.3355 |
| CF_qi0_greater_20260602_153847_95 | 3.5945 | 2.5449 | 31.5440 | 4.3543 |
| CF_qi0_greater_20260602_153847_96 | 3.5945 | 2.5429 | 31.5429 | 4.5157 |
| CF_qi0_greater_20260602_153847_97 | 3.4585 | 2.2622 | 31.5517 | 4.0400 |
| CF_qi0_greater_20260602_153847_98 | 3.4943 | 2.3248 | 31.5521 | 4.1371 |
| CF_qi0_greater_20260602_153847_99 | 3.5922 | 2.3837 | 31.5497 | 4.0524 |
| CF_qi0_greater_20260602_153847_100 | 3.5427 | 2.3182 | 31.5487 | 4.0265 |
| CF_qi0_greater_20260602_153847_101 | 3.5819 | 2.3858 | 31.5545 | 4.0643 |
| CF_qi0_greater_20260602_153847_102 | 3.5945 | 2.4397 | 31.5483 | 4.0772 |

### Q4_cf_phenomena - Phenomena explaining each CF (CF -> CR -> PE -> Phenomenon).

```sparql
PREFIX onto: <http://www.semanticweb.org/battery-xai-ontology#>
        SELECT ?cf ?phenomenon ?label ?evidence
        WHERE {
          ?cf a onto:CounterfactualExplanation ;
              onto:revealsCausalRelationship ?cr .
          ?cr onto:explainedByPhenomenon ?pe .
          ?pe onto:invokesPhenomenon ?phenomenon .
          OPTIONAL { ?phenomenon onto:hasPhenomenonName ?label }
          OPTIONAL { ?pe onto:hasPhenomenonExplanationText ?evidence }
        }
```

| cf | phenomenon | label | evidence |
| --- | --- | --- | --- |
| CF_qi0_greater_20260602_153847_0 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_1 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_2 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_3 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_4 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_5 | Phenomenon_ElectrodeParticleCracking | Electrode Particle Cracking | Voltage window widened 1.177 V -> 1.310 V, crossing the 1.280 V (= 80% of 1.600 V nominal) deep-DoD threshold associated with electrode particle cracking (Vetter et al. 2005, J. Power Sources). |
| CF_qi0_greater_20260602_153847_5 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_6 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_7 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_8 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_9 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_10 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_11 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_12 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_13 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_14 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_15 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_16 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_17 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_18 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_19 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_20 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.213 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_20 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_21 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.292 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_21 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_22 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.484 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_22 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_23 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.361 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_23 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_24 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.018 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_24 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_25 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.275 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_25 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_26 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.385 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_26 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_27 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.012 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_27 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_28 | Phenomenon_ElectrodeParticleCracking | Electrode Particle Cracking | Voltage window widened 1.177 V -> 1.284 V, crossing the 1.280 V (= 80% of 1.600 V nominal) deep-DoD threshold associated with electrode particle cracking (Vetter et al. 2005, J. Power Sources). |
| CF_qi0_greater_20260602_153847_28 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.104 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_28 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_29 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.034 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_29 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_30 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.043 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_30 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_31 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.006 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_31 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_32 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.032 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_32 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_33 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.272 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_33 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_34 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.361 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_34 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_35 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.401 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_35 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_36 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.546 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_36 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_37 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.146 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_37 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_38 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.141 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_38 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_39 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.287 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_39 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_40 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.421 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_40 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_41 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.420 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_41 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_42 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.471 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_42 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_43 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.252 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_43 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_44 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.249 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_44 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_45 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.302 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_45 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_46 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.086 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_46 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_47 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.138 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_47 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_48 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.229 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_48 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_49 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.117 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_49 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_50 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.069 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_50 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_51 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.218 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_51 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_52 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.052 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_52 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_53 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.144 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_53 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_54 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.166 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_54 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_55 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.299 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_55 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_56 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.515 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_56 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_57 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.305 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_57 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_58 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.269 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_58 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_59 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.498 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_59 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_60 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.407 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_60 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_61 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.280 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_61 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_62 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.226 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_62 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_63 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.126 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_63 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_64 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.206 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_64 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_65 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.025 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_65 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_66 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.268 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_66 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_67 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.001 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_67 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_68 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.429 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_68 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_69 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.265 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_69 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_70 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.077 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_70 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_71 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.578 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_71 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_72 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.050 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_72 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_73 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.209 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_73 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_74 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.197 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_74 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_75 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.439 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_75 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_76 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.370 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_76 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_77 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.382 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_77 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_78 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.337 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_78 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_79 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.331 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_79 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_80 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.147 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_80 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_81 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.173 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_81 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_82 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.096 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_82 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_83 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.358 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_83 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_84 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.386 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_84 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_85 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.175 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_85 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_86 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.265 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_86 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_87 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.330 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_87 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_88 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.265 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_88 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_89 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.267 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_89 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_90 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.183 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_90 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_91 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.116 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_91 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_92 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.077 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_92 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_93 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.251 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_93 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_94 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.336 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_94 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_95 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.354 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_95 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_96 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.516 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_96 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_97 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.040 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_97 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_98 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.137 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_98 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_99 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.052 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_99 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_100 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.026 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_100 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_101 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.064 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_101 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_153847_102 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current rose 3.601 A -> 4.077 A and crossed the 4.00 A datasheet limit. Yang et al. (PNAS 2018) show that anode polarization at supra-rated C-rates can drive the graphite potential below 0 V vs Li/Li+, the lithium-plating threshold. |
| CF_qi0_greater_20260602_153847_102 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |

### Q5_cell_phenomena - Phenomena exhibited by the cell under investigation.

```sparql
PREFIX onto: <http://www.semanticweb.org/battery-xai-ontology#>
        SELECT ?cell ?phenomenon ?label ?description
        WHERE {
          ?cell a onto:BatteryCell ;
                onto:exhibits ?phenomenon .
          OPTIONAL { ?phenomenon onto:hasPhenomenonName ?label }
          OPTIONAL { ?phenomenon onto:hasPhenomenonDescription ?description }
        }
```

| cell | phenomenon | label | description |
| --- | --- | --- | --- |
| Cell_A123_LFP_18650__300749_006__qi0_greater_20260602_153847 | Phenomenon_SOC_PolarizationOverpotential | Polarization Overpotential / IR Drop | Under load the measured terminal voltage is V = OCV - I*R - eta(I, SOC, T). Sudden current increases produce a voltage sag of magnitude R*dI (immediate, ohmic) plus a slower diffusion / charge-transfer eta build-up; once current is removed, voltage rebounds toward OCV. Plett (J. Power Sources 2004 Parts 2-3) standardised the RC ECM that decomposes V_term into these three terms for use in extended Kalman filters. Yang et al. (PNAS 2018) show that during fast charging the anode polarization can drive the graphite potential below 0 V vs Li/Li+, the threshold for lithium plating - so the same overpotential signal is also the leading indicator of plating risk on the SOH side. |
| Cell_A123_LFP_18650__300749_006__qi0_greater_20260602_153847 | Phenomenon_SOC_TemperatureEffect | Temperature Effect on V<->SOC | Lithium-ion diffusion, electrolyte conductivity and charge-transfer kinetics change with temperature, so the open-circuit voltage at a given true SOC shifts. Zhang et al. (Energies 2018) characterised the OCV-SOC curve at -20, 0, 25 and 45 C and report a uniform downward shift at higher T versus the room-temperature reference. The temperature-coefficient of voltage (TCV) on common chemistries lies around 200-500 uV/C (Plett ECE5710 lecture notes; Linear Tech app notes), so a 10 C deviation from the OCV-table reference biases the inferred SOC by 2-5 mV worth of voltage - small in absolute terms but enough to skew estimates in the flat LFP / NMC plateaus where dV/dSOC is small. |
| Cell_A123_LFP_18650__300749_006__qi0_greater_20260602_153847 | Phenomenon_ElectrodeParticleCracking | Electrode Particle Cracking | Mechanical fracture of electrode active-material particles due to repeated lithiation/delithiation strain, especially under wide voltage windows (deep depth-of-discharge). |
| Cell_A123_LFP_18650__300749_006__qi0_greater_20260602_153847 | Phenomenon_LithiumPlating | Lithium Plating | Metallic lithium deposition on the anode that occurs when the negative-electrode potential drops below 0 V vs Li/Li+. Triggered by high charge C-rates and low temperatures. |

### Q6_cell_episodes - Operating episodes detected on the cell -> the phenomenon each episode triggers (the 'what happened to this cell' chain).

```sparql
PREFIX onto: <http://www.semanticweb.org/battery-xai-ontology#>
        SELECT ?episode ?narrative ?severity ?phenomenon ?phLabel
        WHERE {
          ?cell a onto:BatteryCell ;
                onto:experiencedEpisode ?episode .
          OPTIONAL { ?episode onto:hasEpisodeNarrative ?narrative }
          OPTIONAL { ?episode onto:hasEpisodeSeverity ?severity }
          OPTIONAL { ?episode onto:triggersPhenomenon ?phenomenon .
            OPTIONAL { ?phenomenon onto:hasPhenomenonName ?phLabel }
          }
        }
```

| episode | narrative | severity | phenomenon | phLabel |
| --- | --- | --- | --- | --- |
| SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_153847_1 | Across 91 steps of sustained load (|I| ~ 3.109 A), the terminal voltage drifted across a 1.0566 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it. | high | Phenomenon_SOC_PolarizationOverpotential | Polarization Overpotential / IR Drop |
| SOCTemperatureEffectEpisode_qi0_greater_20260602_153847_0 | The cell operated hot (mean T = 31.55 C, 6.55 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward. | low | Phenomenon_SOC_TemperatureEffect | Temperature Effect on V<->SOC |

### Q7_cf_resolves_episodes - Which episode each counterfactual resolves (CF -> cfResolvesEpisode -> Episode).

```sparql
PREFIX onto: <http://www.semanticweb.org/battery-xai-ontology#>
        SELECT ?cf ?episode ?narrative
        WHERE {
          ?cf onto:cfResolvesEpisode ?episode .
          OPTIONAL { ?episode onto:hasEpisodeNarrative ?narrative }
        }
```

| cf | episode | narrative |
| --- | --- | --- |
| _(empty)_ | _(empty)_ | _(empty)_ |

### Q8_observable_phenomena - End-to-end observable-phenomena explainer: for each detected episode, the phenomenon it triggers, the observability rule that defines that phenomenon, the actual numeric signal that fired, and the recommended mitigation.

```sparql
PREFIX onto: <http://www.semanticweb.org/battery-xai-ontology#>
        SELECT ?episode ?phLabel ?observability ?signal ?mitigation
        WHERE {
          ?cell a onto:BatteryCell ;
                onto:experiencedEpisode ?episode .
          ?episode onto:triggersPhenomenon ?ph .
          OPTIONAL { ?ph onto:hasPhenomenonName ?phLabel }
          OPTIONAL { ?ph onto:hasObservabilityRule ?observability }
          OPTIONAL { ?episode onto:hasObservedSignal ?signal }
          OPTIONAL { ?ph onto:hasMitigationHint ?mitigation }
        }
```

| episode | phLabel | observability | signal | mitigation |
| --- | --- | --- | --- | --- |
| SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_153847_1 | Polarization Overpotential / IR Drop | Two complementary signals. (a) step-onset: at any current step where |dI| > 1 A, the immediate |dV| at the transition exceeds 0.05 V (= R*dI + eta). (b) sustained-load drift: across any sustained window (|I| > 1 A for >= 8 steps), the V range under near-constant current exceeds 0.05 V (polarization + diffusion build-up). | Sustained |I| ~ 3.109 A over 91 steps; V drifted across 1.0566 V range (threshold 0.0500 V) | Apply a rest-period correction, use Plett's RC ECM (J. Power Sources 2004 Parts 2-3), or run a Kalman filter that carries explicit polarization states. |
| SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_153847_1 | Polarization Overpotential / IR Drop | Two complementary signals. (a) step-onset: at any current step where |dI| > 1 A, the immediate |dV| at the transition exceeds 0.05 V (= R*dI + eta). (b) sustained-load drift: across any sustained window (|I| > 1 A for >= 8 steps), the V range under near-constant current exceeds 0.05 V (polarization + diffusion build-up). | Sustained |I| ~ 3.109 A over 91 steps; V drifted across 1.0566 V range (threshold 0.0500 V) | Apply a rest-period correction, use Plett\'s RC ECM (J. Power Sources 2004 Parts 2-3), or run a Kalman filter that carries explicit polarization states. |
| SOCTemperatureEffectEpisode_qi0_greater_20260602_153847_0 | Temperature Effect on V<->SOC | Bidirectional: emit if the window's mean temperature lies more than 5 C outside the 20-25 C reference range the OCV table was characterised against. Cold (mean T < 15 C) biases V-based SOC downward; hot (mean T > 30 C) biases it upward. | mean(T) = 31.55 C, min(T) = 31.27 C, max(T) = 31.63 C; reference OCV-table window is 20-25 C, deviation = 6.55 C (hot) | Use a temperature-dependent OCV table or a temperature-aware equivalent-circuit / Kalman model with a temperature state, as in Plett (J. Power Sources 2004 Part 2). |
| SOCTemperatureEffectEpisode_qi0_greater_20260602_153847_0 | Temperature Effect on V<->SOC | Bidirectional: emit if the window\'s mean temperature lies more than 5 C outside the 20-25 C reference range the OCV table was characterised against. Cold (mean T < 15 C) biases V-based SOC downward; hot (mean T > 30 C) biases it upward. | mean(T) = 31.55 C, min(T) = 31.27 C, max(T) = 31.63 C; reference OCV-table window is 20-25 C, deviation = 6.55 C (hot) | Use a temperature-dependent OCV table or a temperature-aware equivalent-circuit / Kalman model with a temperature state, as in Plett (J. Power Sources 2004 Part 2). |

### Q9_cf_episodes - Operating episodes detected on each CF (Episode -> episodeOfCF -> CF).

```sparql
PREFIX onto: <http://www.semanticweb.org/battery-xai-ontology#>
        SELECT ?cf ?episode ?narrative ?severity ?phenomenon ?phLabel
        WHERE {
          ?episode onto:episodeOfCF ?cf .
          OPTIONAL { ?episode onto:hasEpisodeNarrative ?narrative }
          OPTIONAL { ?episode onto:hasEpisodeSeverity ?severity }
          OPTIONAL { ?episode onto:triggersPhenomenon ?phenomenon .
            OPTIONAL { ?phenomenon onto:hasPhenomenonName ?phLabel }
          }
        }
```

| cf | episode | narrative | severity | phenomenon | phLabel |
| --- | --- | --- | --- | --- | --- |
| CF_qi0_greater_20260602_153847_0 | SOCTemperatureEffectEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_0_0 | The cell operated hot (mean T = 31.55 C, 6.55 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward. | low | Phenomenon_SOC_TemperatureEffect | Temperature Effect on V<->SOC |
| CF_qi0_greater_20260602_153847_0 | SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_0_1 | Across 95 steps of sustained load (|I| ~ 3.054 A), the terminal voltage drifted across a 1.1267 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it. | high | Phenomenon_SOC_PolarizationOverpotential | Polarization Overpotential / IR Drop |
| CF_qi0_greater_20260602_153847_1 | SOCTemperatureEffectEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_1_0 | The cell operated hot (mean T = 31.55 C, 6.55 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward. | low | Phenomenon_SOC_TemperatureEffect | Temperature Effect on V<->SOC |
| CF_qi0_greater_20260602_153847_1 | SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_1_1 | Across 96 steps of sustained load (|I| ~ 3.094 A), the terminal voltage drifted across a 1.1604 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it. | high | Phenomenon_SOC_PolarizationOverpotential | Polarization Overpotential / IR Drop |
| CF_qi0_greater_20260602_153847_2 | SOCTemperatureEffectEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_2_0 | The cell operated hot (mean T = 31.54 C, 6.54 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward. | low | Phenomenon_SOC_TemperatureEffect | Temperature Effect on V<->SOC |
| CF_qi0_greater_20260602_153847_2 | SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_2_1 | Across 99 steps of sustained load (|I| ~ 3.028 A), the terminal voltage drifted across a 1.1347 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it. | high | Phenomenon_SOC_PolarizationOverpotential | Polarization Overpotential / IR Drop |
| CF_qi0_greater_20260602_153847_3 | SOCTemperatureEffectEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_3_0 | The cell operated hot (mean T = 31.55 C, 6.55 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward. | low | Phenomenon_SOC_TemperatureEffect | Temperature Effect on V<->SOC |
| CF_qi0_greater_20260602_153847_3 | SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_3_1 | Across 95 steps of sustained load (|I| ~ 3.060 A), the terminal voltage drifted across a 1.2321 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it. | high | Phenomenon_SOC_PolarizationOverpotential | Polarization Overpotential / IR Drop |
| CF_qi0_greater_20260602_153847_4 | SOCTemperatureEffectEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_4_0 | The cell operated hot (mean T = 31.53 C, 6.53 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward. | low | Phenomenon_SOC_TemperatureEffect | Temperature Effect on V<->SOC |
| CF_qi0_greater_20260602_153847_4 | SOCVoltageHysteresisEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_4_1 | The window contains both charge (87 steps, mean V = 3.031 V) and discharge (12 steps, mean V = 3.152 V) segments separated by 0.121 V. A V -> SOC inversion is multi-valued: the same voltage maps to different SOCs depending on the direction of travel. | medium | Phenomenon_SOC_VoltageHysteresis | Voltage Hysteresis (Charge vs Discharge) |
| CF_qi0_greater_20260602_153847_4 | SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_4_2 | Across 9 steps of sustained load (|I| ~ 1.287 A), the terminal voltage drifted across a 0.2195 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it. | high | Phenomenon_SOC_PolarizationOverpotential | Polarization Overpotential / IR Drop |
| CF_qi0_greater_20260602_153847_4 | SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_4_3 | Across 84 steps of sustained load (|I| ~ 2.977 A), the terminal voltage drifted across a 1.2005 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it. | high | Phenomenon_SOC_PolarizationOverpotential | Polarization Overpotential / IR Drop |
| CF_qi0_greater_20260602_153847_5 | SOCTemperatureEffectEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_5_0 | The cell operated hot (mean T = 31.55 C, 6.55 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward. | low | Phenomenon_SOC_TemperatureEffect | Temperature Effect on V<->SOC |
| CF_qi0_greater_20260602_153847_5 | SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_5_1 | Across 95 steps of sustained load (|I| ~ 3.076 A), the terminal voltage drifted across a 1.2541 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it. | high | Phenomenon_SOC_PolarizationOverpotential | Polarization Overpotential / IR Drop |
| CF_qi0_greater_20260602_153847_6 | SOCTemperatureEffectEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_6_0 | The cell operated hot (mean T = 31.54 C, 6.54 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward. | low | Phenomenon_SOC_TemperatureEffect | Temperature Effect on V<->SOC |
| CF_qi0_greater_20260602_153847_6 | SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_6_1 | Across 96 steps of sustained load (|I| ~ 3.125 A), the terminal voltage drifted across a 1.0199 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it. | high | Phenomenon_SOC_PolarizationOverpotential | Polarization Overpotential / IR Drop |
| CF_qi0_greater_20260602_153847_7 | SOCTemperatureEffectEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_7_0 | The cell operated hot (mean T = 31.55 C, 6.55 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward. | low | Phenomenon_SOC_TemperatureEffect | Temperature Effect on V<->SOC |
| CF_qi0_greater_20260602_153847_7 | SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_7_1 | Across 97 steps of sustained load (|I| ~ 3.063 A), the terminal voltage drifted across a 1.0548 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it. | high | Phenomenon_SOC_PolarizationOverpotential | Polarization Overpotential / IR Drop |
| CF_qi0_greater_20260602_153847_8 | SOCTemperatureEffectEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_8_0 | The cell operated hot (mean T = 31.55 C, 6.55 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward. | low | Phenomenon_SOC_TemperatureEffect | Temperature Effect on V<->SOC |
| CF_qi0_greater_20260602_153847_8 | SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_8_1 | Across 95 steps of sustained load (|I| ~ 3.084 A), the terminal voltage drifted across a 1.1105 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it. | high | Phenomenon_SOC_PolarizationOverpotential | Polarization Overpotential / IR Drop |
| CF_qi0_greater_20260602_153847_9 | SOCTemperatureEffectEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_9_0 | The cell operated hot (mean T = 31.55 C, 6.55 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward. | low | Phenomenon_SOC_TemperatureEffect | Temperature Effect on V<->SOC |
| CF_qi0_greater_20260602_153847_9 | SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_9_1 | Across 96 steps of sustained load (|I| ~ 3.061 A), the terminal voltage drifted across a 1.1916 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it. | high | Phenomenon_SOC_PolarizationOverpotential | Polarization Overpotential / IR Drop |
| CF_qi0_greater_20260602_153847_10 | SOCTemperatureEffectEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_10_0 | The cell operated hot (mean T = 31.55 C, 6.55 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward. | low | Phenomenon_SOC_TemperatureEffect | Temperature Effect on V<->SOC |
| CF_qi0_greater_20260602_153847_10 | SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_10_1 | Across 96 steps of sustained load (|I| ~ 3.060 A), the terminal voltage drifted across a 1.0885 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it. | high | Phenomenon_SOC_PolarizationOverpotential | Polarization Overpotential / IR Drop |
| CF_qi0_greater_20260602_153847_11 | SOCTemperatureEffectEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_11_0 | The cell operated hot (mean T = 31.55 C, 6.55 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward. | low | Phenomenon_SOC_TemperatureEffect | Temperature Effect on V<->SOC |
| CF_qi0_greater_20260602_153847_11 | SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_11_1 | Across 99 steps of sustained load (|I| ~ 3.099 A), the terminal voltage drifted across a 1.2769 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it. | high | Phenomenon_SOC_PolarizationOverpotential | Polarization Overpotential / IR Drop |
| CF_qi0_greater_20260602_153847_12 | SOCTemperatureEffectEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_12_0 | The cell operated hot (mean T = 31.55 C, 6.55 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward. | low | Phenomenon_SOC_TemperatureEffect | Temperature Effect on V<->SOC |
| CF_qi0_greater_20260602_153847_12 | SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_12_1 | Across 98 steps of sustained load (|I| ~ 3.052 A), the terminal voltage drifted across a 1.2320 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it. | high | Phenomenon_SOC_PolarizationOverpotential | Polarization Overpotential / IR Drop |
| CF_qi0_greater_20260602_153847_13 | SOCTemperatureEffectEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_13_0 | The cell operated hot (mean T = 31.55 C, 6.55 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward. | low | Phenomenon_SOC_TemperatureEffect | Temperature Effect on V<->SOC |
| CF_qi0_greater_20260602_153847_13 | SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_13_1 | Across 92 steps of sustained load (|I| ~ 3.154 A), the terminal voltage drifted across a 1.1065 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it. | high | Phenomenon_SOC_PolarizationOverpotential | Polarization Overpotential / IR Drop |
| CF_qi0_greater_20260602_153847_14 | SOCTemperatureEffectEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_14_0 | The cell operated hot (mean T = 31.56 C, 6.56 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward. | low | Phenomenon_SOC_TemperatureEffect | Temperature Effect on V<->SOC |
| CF_qi0_greater_20260602_153847_14 | SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_14_1 | Across 97 steps of sustained load (|I| ~ 3.038 A), the terminal voltage drifted across a 1.2271 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it. | high | Phenomenon_SOC_PolarizationOverpotential | Polarization Overpotential / IR Drop |
| CF_qi0_greater_20260602_153847_15 | SOCTemperatureEffectEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_15_0 | The cell operated hot (mean T = 31.55 C, 6.55 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward. | low | Phenomenon_SOC_TemperatureEffect | Temperature Effect on V<->SOC |
| CF_qi0_greater_20260602_153847_15 | SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_15_1 | Across 94 steps of sustained load (|I| ~ 3.083 A), the terminal voltage drifted across a 1.2076 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it. | high | Phenomenon_SOC_PolarizationOverpotential | Polarization Overpotential / IR Drop |
| CF_qi0_greater_20260602_153847_16 | SOCTemperatureEffectEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_16_0 | The cell operated hot (mean T = 31.55 C, 6.55 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward. | low | Phenomenon_SOC_TemperatureEffect | Temperature Effect on V<->SOC |
| CF_qi0_greater_20260602_153847_16 | SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_16_1 | Across 97 steps of sustained load (|I| ~ 3.063 A), the terminal voltage drifted across a 1.0641 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it. | high | Phenomenon_SOC_PolarizationOverpotential | Polarization Overpotential / IR Drop |
| CF_qi0_greater_20260602_153847_17 | SOCTemperatureEffectEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_17_0 | The cell operated hot (mean T = 31.55 C, 6.55 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward. | low | Phenomenon_SOC_TemperatureEffect | Temperature Effect on V<->SOC |
| CF_qi0_greater_20260602_153847_17 | SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_17_1 | Across 97 steps of sustained load (|I| ~ 3.108 A), the terminal voltage drifted across a 1.1443 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it. | high | Phenomenon_SOC_PolarizationOverpotential | Polarization Overpotential / IR Drop |
| CF_qi0_greater_20260602_153847_18 | SOCTemperatureEffectEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_18_0 | The cell operated hot (mean T = 31.54 C, 6.54 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward. | low | Phenomenon_SOC_TemperatureEffect | Temperature Effect on V<->SOC |
| CF_qi0_greater_20260602_153847_18 | SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_18_1 | Across 94 steps of sustained load (|I| ~ 3.087 A), the terminal voltage drifted across a 1.1046 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it. | high | Phenomenon_SOC_PolarizationOverpotential | Polarization Overpotential / IR Drop |
| CF_qi0_greater_20260602_153847_19 | SOCTemperatureEffectEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_19_0 | The cell operated hot (mean T = 31.55 C, 6.55 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward. | low | Phenomenon_SOC_TemperatureEffect | Temperature Effect on V<->SOC |
| CF_qi0_greater_20260602_153847_19 | SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_153847_CF_qi0_greater_20260602_153847_19_1 | Across 96 steps of sustained load (|I| ~ 3.064 A), the terminal voltage drifted across a 1.1028 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it. | high | Phenomenon_SOC_PolarizationOverpotential | Polarization Overpotential / IR Drop |

---

## 7. Artefacts

- OWL graph: `qi0_greater_20260602_153847_graph.owl`
- JSON context: `qi0_greater_20260602_153847_graph.json`
- This summary: `qi0_greater_20260602_153847_summary.md`

_Source ontology_: `E:\Counterfactual-explanation\Data\Ontologies\Energetic\battery_xai_ontology.owl`
