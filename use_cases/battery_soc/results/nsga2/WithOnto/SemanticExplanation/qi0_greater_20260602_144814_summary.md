# SOC Knowledge Graph Result

- **Use case**: `battery_soc`
- **Method**: `nsga2`
- **Model**: SOC LSTM Model (soc_simple_prediction1.h5)
- **Direction**: greater (CF aims to increase SOC)
- **Run id**: `qi0_greater_20260602_144814`
- **Generated**: 2026-06-02T14:48:16.115194

## 1. Cell under investigation

- **Name**: A123 LFP 18650 (300749-006)
- **Part number**: 300749-006
- **Individual**: `Cell_A123_LFP_18650__300749_006__qi0_greater_20260602_144814`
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

The counterfactual generator (`nsga2`) was asked to find inputs whose predicted SOC would be **greater** than this baseline.

## 4. What happened to this cell (observable phenomena)

We track a small, scientifically-grounded set of phenomena that can be detected directly from the I / V / T traces of this single window. For **SOC** the catalogue is: temperature effect on V<->SOC, voltage hysteresis between charge and discharge, and polarization overpotential / IR drop. Each carries an observability rule, a mitigation hint and the citations that ground it.

**2 observable phenomenon event(s)** were detected. Each is materialised as an `OperatingEpisode` individual in the KG and linked to the underlying `BatteryPhenomenon` it instantiates.

- **Temperature Effect on V<->SOC** (`SOCTemperatureEffectEpisode_qi0_greater_20260602_144814_0`, severity = `low`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 31.5497 C
  - Narrative: The cell operated hot (mean T = 31.55 C, 6.55 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward.
  - **Observed signal**: mean(T) = 31.55 C, min(T) = 31.27 C, max(T) = 31.63 C; reference OCV-table window is 20-25 C, deviation = 6.55 C (hot)
  - Triggers phenomenon(a): Temperature Effect on V<->SOC
  - **Phenomenon class**: `LowTemperatureDegradation`
  - **Observability rule**: Bidirectional: emit if the window's mean temperature lies more than 5 C outside the 20-25 C reference range the OCV table was characterised against. Cold (mean T < 15 C) biases V-based SOC downward; hot (mean T > 30 C) biases it upward.
  - **Mitigation hint**: Use a temperature-dependent OCV table or a temperature-aware equivalent-circuit / Kalman model with a temperature state, as in Plett (J. Power Sources 2004 Part 2).
  - **References**: Zhang et al. 2018, Energies 11(9), 2408 - OCV and SOC characterization of high-capacity Li-ion battery under different temperatures - https://doi.org/10.3390/en11092408; Plett 2004, J. Power Sources 134(2), 262-276 - EKF for BMS, Part 2: Modeling and Identification - https://doi.org/10.1016/j.jpowsour.2004.02.032; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature-dependent ageing mechanisms (defines the 25 C regime boundary) - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Polarization Overpotential / IR Drop (sustained)** (`SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_144814_1`, severity = `high`)
  - When: timesteps 9-99 (91 steps)
  - Magnitude: 1.0566 V
  - Narrative: Across 91 steps of sustained load (|I| ~ 3.109 A), the terminal voltage drifted across a 1.0566 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it.
  - **Observed signal**: Sustained |I| ~ 3.109 A over 91 steps; V drifted across 1.0566 V range (threshold 0.0500 V)
  - Triggers phenomenon(a): Polarization Overpotential / IR Drop
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: Two complementary signals. (a) step-onset: at any current step where |dI| > 1 A, the immediate |dV| at the transition exceeds 0.05 V (= R*dI + eta). (b) sustained-load drift: across any sustained window (|I| > 1 A for >= 8 steps), the V range under near-constant current exceeds 0.05 V (polarization + diffusion build-up).
  - **Mitigation hint**: Apply a rest-period correction, use Plett's RC ECM (J. Power Sources 2004 Parts 2-3), or run a Kalman filter that carries explicit polarization states.
  - **References**: Plett 2004, J. Power Sources 134(2), 262-276 - EKF for BMS Part 2: Modeling and Identification - https://doi.org/10.1016/j.jpowsour.2004.02.032; Plett 2004, J. Power Sources 134(2), 277-292 - EKF for BMS Part 3: State and Parameter Estimation - https://doi.org/10.1016/j.jpowsour.2004.02.033; Yang et al. 2018, PNAS 115(28), 7266-7271 - Fast charging of Li-ion batteries at all temperatures (graphite anode potential vs Li/Li+ threshold) - https://doi.org/10.1073/pnas.1807115115

## 5. Counterfactual explanations (20)

### CF_qi0_greater_20260602_144814_0

- **Predicted SOC**: 0.1795 (delta = +0.1119 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 3.2314 | 3.6011 | 3.6958 | -0.0000 | 1.6476 | +0.3537 | + |
| Voltage | V | 2.6785 | 2.9150 | 3.2033 | 3.3661 | 2.0264 | 2.2717 | +0.2365 | + |
| Temperature | C | 31.5497 | 32.5682 | 31.6325 | 32.6849 | 31.2669 | 32.2783 | +1.0185 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Temperature Effect on V<->SOC** (`SOCTemperatureEffectEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_0_0`, severity = `low`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 32.5682 C
  - Narrative: The cell operated hot (mean T = 32.57 C, 7.57 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward.
  - **Observed signal**: mean(T) = 32.57 C, min(T) = 32.28 C, max(T) = 32.68 C; reference OCV-table window is 20-25 C, deviation = 7.57 C (hot)
  - Triggers phenomenon(a): Temperature Effect on V<->SOC
- **Polarization Overpotential / IR Drop (sustained)** (`SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_0_1`, severity = `high`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 1.0944 V
  - Narrative: Across 100 steps of sustained load (|I| ~ 3.231 A), the terminal voltage drifted across a 1.0944 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it.
  - **Observed signal**: Sustained |I| ~ 3.231 A over 100 steps; V drifted across 1.0944 V range (threshold 0.0500 V)
  - Triggers phenomenon(a): Polarization Overpotential / IR Drop

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_144814_1

- **Predicted SOC**: 0.1778 (delta = +0.1102 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 3.2481 | 3.6011 | 3.6959 | -0.0000 | 1.6477 | +0.3704 | + |
| Voltage | V | 2.6785 | 2.9154 | 3.2033 | 3.3724 | 2.0264 | 2.2717 | +0.2369 | + |
| Temperature | C | 31.5497 | 32.5629 | 31.6325 | 32.6835 | 31.2669 | 32.2614 | +1.0133 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Temperature Effect on V<->SOC** (`SOCTemperatureEffectEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_1_0`, severity = `low`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 32.5629 C
  - Narrative: The cell operated hot (mean T = 32.56 C, 7.56 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward.
  - **Observed signal**: mean(T) = 32.56 C, min(T) = 32.26 C, max(T) = 32.68 C; reference OCV-table window is 20-25 C, deviation = 7.56 C (hot)
  - Triggers phenomenon(a): Temperature Effect on V<->SOC
- **Polarization Overpotential / IR Drop (sustained)** (`SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_1_1`, severity = `high`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 1.1007 V
  - Narrative: Across 100 steps of sustained load (|I| ~ 3.248 A), the terminal voltage drifted across a 1.1007 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it.
  - **Observed signal**: Sustained |I| ~ 3.248 A over 100 steps; V drifted across 1.1007 V range (threshold 0.0500 V)
  - Triggers phenomenon(a): Polarization Overpotential / IR Drop

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_144814_2

- **Predicted SOC**: 0.1758 (delta = +0.1082 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 3.2648 | 3.6011 | 3.6959 | -0.0000 | 1.6477 | +0.3870 | + |
| Voltage | V | 2.6785 | 2.9159 | 3.2033 | 3.3797 | 2.0264 | 2.2717 | +0.2374 | + |
| Temperature | C | 31.5497 | 32.5578 | 31.6325 | 32.6797 | 31.2669 | 32.2544 | +1.0081 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Temperature Effect on V<->SOC** (`SOCTemperatureEffectEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_2_0`, severity = `low`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 32.5578 C
  - Narrative: The cell operated hot (mean T = 32.56 C, 7.56 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward.
  - **Observed signal**: mean(T) = 32.56 C, min(T) = 32.25 C, max(T) = 32.68 C; reference OCV-table window is 20-25 C, deviation = 7.56 C (hot)
  - Triggers phenomenon(a): Temperature Effect on V<->SOC
- **Polarization Overpotential / IR Drop (sustained)** (`SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_2_1`, severity = `high`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 1.1080 V
  - Narrative: Across 100 steps of sustained load (|I| ~ 3.265 A), the terminal voltage drifted across a 1.1080 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it.
  - **Observed signal**: Sustained |I| ~ 3.265 A over 100 steps; V drifted across 1.1080 V range (threshold 0.0500 V)
  - Triggers phenomenon(a): Polarization Overpotential / IR Drop

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_144814_3

- **Predicted SOC**: 0.1738 (delta = +0.1062 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 3.2814 | 3.6011 | 3.6960 | -0.0000 | 1.6477 | +0.4037 | + |
| Voltage | V | 2.6785 | 2.9163 | 3.2033 | 3.3875 | 2.0264 | 2.2717 | +0.2378 | + |
| Temperature | C | 31.5497 | 32.5525 | 31.6325 | 32.6745 | 31.2669 | 32.2514 | +1.0028 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Temperature Effect on V<->SOC** (`SOCTemperatureEffectEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_3_0`, severity = `low`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 32.5525 C
  - Narrative: The cell operated hot (mean T = 32.55 C, 7.55 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward.
  - **Observed signal**: mean(T) = 32.55 C, min(T) = 32.25 C, max(T) = 32.67 C; reference OCV-table window is 20-25 C, deviation = 7.55 C (hot)
  - Triggers phenomenon(a): Temperature Effect on V<->SOC
- **Polarization Overpotential / IR Drop (sustained)** (`SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_3_1`, severity = `high`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 1.1157 V
  - Narrative: Across 100 steps of sustained load (|I| ~ 3.281 A), the terminal voltage drifted across a 1.1157 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it.
  - **Observed signal**: Sustained |I| ~ 3.281 A over 100 steps; V drifted across 1.1157 V range (threshold 0.0500 V)
  - Triggers phenomenon(a): Polarization Overpotential / IR Drop

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_144814_4

- **Predicted SOC**: 0.1716 (delta = +0.1040 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 3.2982 | 3.6011 | 3.6960 | -0.0000 | 1.6477 | +0.4205 | + |
| Voltage | V | 2.6785 | 2.9166 | 3.2033 | 3.3955 | 2.0264 | 2.2717 | +0.2381 | + |
| Temperature | C | 31.5497 | 32.5469 | 31.6325 | 32.6714 | 31.2669 | 32.2474 | +0.9973 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Temperature Effect on V<->SOC** (`SOCTemperatureEffectEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_4_0`, severity = `low`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 32.5469 C
  - Narrative: The cell operated hot (mean T = 32.55 C, 7.55 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward.
  - **Observed signal**: mean(T) = 32.55 C, min(T) = 32.25 C, max(T) = 32.67 C; reference OCV-table window is 20-25 C, deviation = 7.55 C (hot)
  - Triggers phenomenon(a): Temperature Effect on V<->SOC
- **Polarization Overpotential / IR Drop (sustained)** (`SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_4_1`, severity = `high`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 1.1237 V
  - Narrative: Across 100 steps of sustained load (|I| ~ 3.298 A), the terminal voltage drifted across a 1.1237 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it.
  - **Observed signal**: Sustained |I| ~ 3.298 A over 100 steps; V drifted across 1.1237 V range (threshold 0.0500 V)
  - Triggers phenomenon(a): Polarization Overpotential / IR Drop

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_144814_5

- **Predicted SOC**: 0.1695 (delta = +0.1019 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 3.3154 | 3.6011 | 3.6960 | -0.0000 | 1.6476 | +0.4377 | + |
| Voltage | V | 2.6785 | 2.9169 | 3.2033 | 3.4045 | 2.0264 | 2.2717 | +0.2384 | + |
| Temperature | C | 31.5497 | 32.5414 | 31.6325 | 32.6701 | 31.2669 | 32.2404 | +0.9917 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Temperature Effect on V<->SOC** (`SOCTemperatureEffectEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_5_0`, severity = `low`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 32.5414 C
  - Narrative: The cell operated hot (mean T = 32.54 C, 7.54 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward.
  - **Observed signal**: mean(T) = 32.54 C, min(T) = 32.24 C, max(T) = 32.67 C; reference OCV-table window is 20-25 C, deviation = 7.54 C (hot)
  - Triggers phenomenon(a): Temperature Effect on V<->SOC
- **Polarization Overpotential / IR Drop (sustained)** (`SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_5_1`, severity = `high`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 1.1328 V
  - Narrative: Across 100 steps of sustained load (|I| ~ 3.315 A), the terminal voltage drifted across a 1.1328 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it.
  - **Observed signal**: Sustained |I| ~ 3.315 A over 100 steps; V drifted across 1.1328 V range (threshold 0.0500 V)
  - Triggers phenomenon(a): Polarization Overpotential / IR Drop

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_144814_6

- **Predicted SOC**: 0.1923 (delta = +0.1247 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 3.0742 | 3.6011 | 3.6011 | -0.0000 | 1.4907 | +0.1965 | + |
| Voltage | V | 2.6785 | 2.9757 | 3.2033 | 3.3718 | 2.0264 | 2.3485 | +0.2972 | + |
| Temperature | C | 31.5497 | 32.7009 | 31.6325 | 32.8740 | 31.2669 | 32.4004 | +1.1512 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Temperature Effect on V<->SOC** (`SOCTemperatureEffectEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_6_0`, severity = `low`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 32.7009 C
  - Narrative: The cell operated hot (mean T = 32.70 C, 7.70 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward.
  - **Observed signal**: mean(T) = 32.70 C, min(T) = 32.40 C, max(T) = 32.87 C; reference OCV-table window is 20-25 C, deviation = 7.70 C (hot)
  - Triggers phenomenon(a): Temperature Effect on V<->SOC
- **Polarization Overpotential / IR Drop (sustained)** (`SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_6_1`, severity = `high`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 1.0233 V
  - Narrative: Across 100 steps of sustained load (|I| ~ 3.074 A), the terminal voltage drifted across a 1.0233 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it.
  - **Observed signal**: Sustained |I| ~ 3.074 A over 100 steps; V drifted across 1.0233 V range (threshold 0.0500 V)
  - Triggers phenomenon(a): Polarization Overpotential / IR Drop

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_144814_7

- **Predicted SOC**: 0.1901 (delta = +0.1225 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 3.0556 | 3.6011 | 3.6011 | -0.0000 | 1.4907 | +0.1778 | + |
| Voltage | V | 2.6785 | 2.9753 | 3.2033 | 3.3718 | 2.0264 | 2.3485 | +0.2968 | + |
| Temperature | C | 31.5497 | 32.7023 | 31.6325 | 32.8944 | 31.2669 | 32.4082 | +1.1527 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Temperature Effect on V<->SOC** (`SOCTemperatureEffectEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_7_0`, severity = `low`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 32.7023 C
  - Narrative: The cell operated hot (mean T = 32.70 C, 7.70 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward.
  - **Observed signal**: mean(T) = 32.70 C, min(T) = 32.41 C, max(T) = 32.89 C; reference OCV-table window is 20-25 C, deviation = 7.70 C (hot)
  - Triggers phenomenon(a): Temperature Effect on V<->SOC
- **Polarization Overpotential / IR Drop (sustained)** (`SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_7_1`, severity = `high`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 1.0233 V
  - Narrative: Across 100 steps of sustained load (|I| ~ 3.056 A), the terminal voltage drifted across a 1.0233 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it.
  - **Observed signal**: Sustained |I| ~ 3.056 A over 100 steps; V drifted across 1.0233 V range (threshold 0.0500 V)
  - Triggers phenomenon(a): Polarization Overpotential / IR Drop

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_144814_8

- **Predicted SOC**: 0.1894 (delta = +0.1218 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.9996 | 3.6011 | 3.6011 | -0.0000 | 1.4907 | +0.1218 | + |
| Voltage | V | 2.6785 | 2.9745 | 3.2033 | 3.3762 | 2.0264 | 2.3485 | +0.2960 | + |
| Temperature | C | 31.5497 | 32.7041 | 31.6325 | 32.8944 | 31.2669 | 32.3736 | +1.1545 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Temperature Effect on V<->SOC** (`SOCTemperatureEffectEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_8_0`, severity = `low`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 32.7041 C
  - Narrative: The cell operated hot (mean T = 32.70 C, 7.70 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward.
  - **Observed signal**: mean(T) = 32.70 C, min(T) = 32.37 C, max(T) = 32.89 C; reference OCV-table window is 20-25 C, deviation = 7.70 C (hot)
  - Triggers phenomenon(a): Temperature Effect on V<->SOC
- **Polarization Overpotential / IR Drop (sustained)** (`SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_8_1`, severity = `high`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 1.0277 V
  - Narrative: Across 100 steps of sustained load (|I| ~ 3.000 A), the terminal voltage drifted across a 1.0277 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it.
  - **Observed signal**: Sustained |I| ~ 3.000 A over 100 steps; V drifted across 1.0277 V range (threshold 0.0500 V)
  - Triggers phenomenon(a): Polarization Overpotential / IR Drop

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_144814_9

- **Predicted SOC**: 0.1855 (delta = +0.1179 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.8317 | 3.6011 | 3.6011 | -0.0000 | 1.4915 | -0.0461 | - |
| Voltage | V | 2.6785 | 2.9732 | 3.2033 | 3.3834 | 2.0264 | 2.3485 | +0.2946 | + |
| Temperature | C | 31.5497 | 32.6891 | 31.6325 | 32.9225 | 31.2669 | 32.1327 | +1.1395 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Temperature Effect on V<->SOC** (`SOCTemperatureEffectEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_9_0`, severity = `low`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 32.6891 C
  - Narrative: The cell operated hot (mean T = 32.69 C, 7.69 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward.
  - **Observed signal**: mean(T) = 32.69 C, min(T) = 32.13 C, max(T) = 32.92 C; reference OCV-table window is 20-25 C, deviation = 7.69 C (hot)
  - Triggers phenomenon(a): Temperature Effect on V<->SOC
- **Polarization Overpotential / IR Drop (sustained)** (`SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_9_1`, severity = `high`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 1.0349 V
  - Narrative: Across 100 steps of sustained load (|I| ~ 2.832 A), the terminal voltage drifted across a 1.0349 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it.
  - **Observed signal**: Sustained |I| ~ 2.832 A over 100 steps; V drifted across 1.0349 V range (threshold 0.0500 V)
  - Triggers phenomenon(a): Polarization Overpotential / IR Drop

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_144814_10

- **Predicted SOC**: 0.1875 (delta = +0.1199 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.7757 | 3.6011 | 3.6011 | -0.0000 | 1.4919 | -0.1021 | - |
| Voltage | V | 2.6785 | 2.9730 | 3.2033 | 3.3840 | 2.0264 | 2.3485 | +0.2944 | + |
| Temperature | C | 31.5497 | 32.6769 | 31.6325 | 32.9249 | 31.2669 | 32.0301 | +1.1272 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Temperature Effect on V<->SOC** (`SOCTemperatureEffectEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_10_0`, severity = `low`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 32.6769 C
  - Narrative: The cell operated hot (mean T = 32.68 C, 7.68 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward.
  - **Observed signal**: mean(T) = 32.68 C, min(T) = 32.03 C, max(T) = 32.92 C; reference OCV-table window is 20-25 C, deviation = 7.68 C (hot)
  - Triggers phenomenon(a): Temperature Effect on V<->SOC
- **Polarization Overpotential / IR Drop (sustained)** (`SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_10_1`, severity = `high`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 1.0355 V
  - Narrative: Across 100 steps of sustained load (|I| ~ 2.776 A), the terminal voltage drifted across a 1.0355 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it.
  - **Observed signal**: Sustained |I| ~ 2.776 A over 100 steps; V drifted across 1.0355 V range (threshold 0.0500 V)
  - Triggers phenomenon(a): Polarization Overpotential / IR Drop

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_144814_11

- **Predicted SOC**: 0.1923 (delta = +0.1247 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 3.0929 | 3.6011 | 3.6011 | -0.0000 | 1.4907 | +0.2151 | + |
| Voltage | V | 2.6785 | 2.9761 | 3.2033 | 3.3532 | 2.0264 | 2.3485 | +0.2975 | + |
| Temperature | C | 31.5497 | 32.6989 | 31.6325 | 32.8740 | 31.2669 | 32.4004 | +1.1492 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Temperature Effect on V<->SOC** (`SOCTemperatureEffectEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_11_0`, severity = `low`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 32.6989 C
  - Narrative: The cell operated hot (mean T = 32.70 C, 7.70 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward.
  - **Observed signal**: mean(T) = 32.70 C, min(T) = 32.40 C, max(T) = 32.87 C; reference OCV-table window is 20-25 C, deviation = 7.70 C (hot)
  - Triggers phenomenon(a): Temperature Effect on V<->SOC
- **Polarization Overpotential / IR Drop (sustained)** (`SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_11_1`, severity = `high`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 1.0047 V
  - Narrative: Across 100 steps of sustained load (|I| ~ 3.093 A), the terminal voltage drifted across a 1.0047 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it.
  - **Observed signal**: Sustained |I| ~ 3.093 A over 100 steps; V drifted across 1.0047 V range (threshold 0.0500 V)
  - Triggers phenomenon(a): Polarization Overpotential / IR Drop

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_144814_12

- **Predicted SOC**: 0.1832 (delta = +0.1156 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.6451 | 3.6011 | 3.6011 | -0.0000 | 1.4918 | -0.2327 | - |
| Voltage | V | 2.6785 | 2.9728 | 3.2033 | 3.3869 | 2.0264 | 2.3485 | +0.2943 | + |
| Temperature | C | 31.5497 | 32.6368 | 31.6325 | 32.9412 | 31.2669 | 31.8719 | +1.0872 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Temperature Effect on V<->SOC** (`SOCTemperatureEffectEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_12_0`, severity = `low`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 32.6368 C
  - Narrative: The cell operated hot (mean T = 32.64 C, 7.64 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward.
  - **Observed signal**: mean(T) = 32.64 C, min(T) = 31.87 C, max(T) = 32.94 C; reference OCV-table window is 20-25 C, deviation = 7.64 C (hot)
  - Triggers phenomenon(a): Temperature Effect on V<->SOC
- **Polarization Overpotential / IR Drop (sustained)** (`SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_12_1`, severity = `high`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 1.0384 V
  - Narrative: Across 100 steps of sustained load (|I| ~ 2.645 A), the terminal voltage drifted across a 1.0384 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it.
  - **Observed signal**: Sustained |I| ~ 2.645 A over 100 steps; V drifted across 1.0384 V range (threshold 0.0500 V)
  - Triggers phenomenon(a): Polarization Overpotential / IR Drop

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_144814_13

- **Predicted SOC**: 0.1732 (delta = +0.1056 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 2.4025 | 3.6011 | 3.6003 | -0.0000 | 1.4915 | -0.4753 | - |
| Voltage | V | 2.6785 | 2.9733 | 3.2033 | 3.3920 | 2.0264 | 2.3485 | +0.2948 | + |
| Temperature | C | 31.5497 | 32.5147 | 31.6325 | 32.9534 | 31.2669 | 31.4783 | +0.9651 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Temperature Effect on V<->SOC** (`SOCTemperatureEffectEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_13_0`, severity = `low`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 32.5147 C
  - Narrative: The cell operated hot (mean T = 32.51 C, 7.51 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward.
  - **Observed signal**: mean(T) = 32.51 C, min(T) = 31.48 C, max(T) = 32.95 C; reference OCV-table window is 20-25 C, deviation = 7.51 C (hot)
  - Triggers phenomenon(a): Temperature Effect on V<->SOC
- **Polarization Overpotential / IR Drop (sustained)** (`SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_13_1`, severity = `high`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 1.0435 V
  - Narrative: Across 100 steps of sustained load (|I| ~ 2.402 A), the terminal voltage drifted across a 1.0435 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it.
  - **Observed signal**: Sustained |I| ~ 2.402 A over 100 steps; V drifted across 1.0435 V range (threshold 0.0500 V)
  - Triggers phenomenon(a): Polarization Overpotential / IR Drop

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_144814_14

- **Predicted SOC**: 0.1944 (delta = +0.1268 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 3.1350 | 3.6011 | 3.6011 | -0.0000 | 1.4907 | +0.2573 | + |
| Voltage | V | 2.6785 | 2.9779 | 3.2033 | 3.3613 | 2.0264 | 2.3485 | +0.2994 | + |
| Temperature | C | 31.5497 | 32.6954 | 31.6325 | 32.8740 | 31.2669 | 32.4004 | +1.1457 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Temperature Effect on V<->SOC** (`SOCTemperatureEffectEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_14_0`, severity = `low`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 32.6954 C
  - Narrative: The cell operated hot (mean T = 32.70 C, 7.70 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward.
  - **Observed signal**: mean(T) = 32.70 C, min(T) = 32.40 C, max(T) = 32.87 C; reference OCV-table window is 20-25 C, deviation = 7.70 C (hot)
  - Triggers phenomenon(a): Temperature Effect on V<->SOC
- **Polarization Overpotential / IR Drop (sustained)** (`SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_14_1`, severity = `high`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 1.0128 V
  - Narrative: Across 100 steps of sustained load (|I| ~ 3.135 A), the terminal voltage drifted across a 1.0128 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it.
  - **Observed signal**: Sustained |I| ~ 3.135 A over 100 steps; V drifted across 1.0128 V range (threshold 0.0500 V)
  - Triggers phenomenon(a): Polarization Overpotential / IR Drop

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_144814_15

- **Predicted SOC**: 0.2113 (delta = +0.1437 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 3.4091 | 3.6011 | 3.6011 | -0.0000 | 1.4924 | +0.5314 | + |
| Voltage | V | 2.6785 | 2.9858 | 3.2033 | 3.4489 | 2.0264 | 2.3485 | +0.3073 | + |
| Temperature | C | 31.5497 | 32.6268 | 31.6325 | 32.8343 | 31.2669 | 32.2015 | +1.0771 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Temperature Effect on V<->SOC** (`SOCTemperatureEffectEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_15_0`, severity = `low`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 32.6268 C
  - Narrative: The cell operated hot (mean T = 32.63 C, 7.63 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward.
  - **Observed signal**: mean(T) = 32.63 C, min(T) = 32.20 C, max(T) = 32.83 C; reference OCV-table window is 20-25 C, deviation = 7.63 C (hot)
  - Triggers phenomenon(a): Temperature Effect on V<->SOC
- **Polarization Overpotential / IR Drop (sustained)** (`SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_15_1`, severity = `high`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 1.1004 V
  - Narrative: Across 100 steps of sustained load (|I| ~ 3.409 A), the terminal voltage drifted across a 1.1004 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it.
  - **Observed signal**: Sustained |I| ~ 3.409 A over 100 steps; V drifted across 1.1004 V range (threshold 0.0500 V)
  - Triggers phenomenon(a): Polarization Overpotential / IR Drop

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_144814_16

- **Predicted SOC**: 0.1901 (delta = +0.1225 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 3.4302 | 3.6011 | 3.6010 | -0.0000 | 2.1081 | +0.5525 | + |
| Voltage | V | 2.6785 | 2.9771 | 3.2033 | 3.4121 | 2.0264 | 2.3481 | +0.2986 | + |
| Temperature | C | 31.5497 | 31.4271 | 31.6325 | 31.9378 | 31.2669 | 31.0573 | -0.1226 | - |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Temperature Effect on V<->SOC** (`SOCTemperatureEffectEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_16_0`, severity = `low`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 31.4271 C
  - Narrative: The cell operated hot (mean T = 31.43 C, 6.43 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward.
  - **Observed signal**: mean(T) = 31.43 C, min(T) = 31.06 C, max(T) = 31.94 C; reference OCV-table window is 20-25 C, deviation = 6.43 C (hot)
  - Triggers phenomenon(a): Temperature Effect on V<->SOC
- **Polarization Overpotential / IR Drop (sustained)** (`SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_16_1`, severity = `high`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 1.0639 V
  - Narrative: Across 100 steps of sustained load (|I| ~ 3.430 A), the terminal voltage drifted across a 1.0639 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it.
  - **Observed signal**: Sustained |I| ~ 3.430 A over 100 steps; V drifted across 1.0639 V range (threshold 0.0500 V)
  - Triggers phenomenon(a): Polarization Overpotential / IR Drop

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_144814_17

- **Predicted SOC**: 0.1900 (delta = +0.1224 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 3.4302 | 3.6011 | 3.6010 | -0.0000 | 2.1080 | +0.5525 | + |
| Voltage | V | 2.6785 | 2.9770 | 3.2033 | 3.4116 | 2.0264 | 2.3481 | +0.2985 | + |
| Temperature | C | 31.5497 | 31.4212 | 31.6325 | 31.9378 | 31.2669 | 31.0573 | -0.1284 | - |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Temperature Effect on V<->SOC** (`SOCTemperatureEffectEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_17_0`, severity = `low`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 31.4212 C
  - Narrative: The cell operated hot (mean T = 31.42 C, 6.42 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward.
  - **Observed signal**: mean(T) = 31.42 C, min(T) = 31.06 C, max(T) = 31.94 C; reference OCV-table window is 20-25 C, deviation = 6.42 C (hot)
  - Triggers phenomenon(a): Temperature Effect on V<->SOC
- **Polarization Overpotential / IR Drop (sustained)** (`SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_17_1`, severity = `high`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 1.0635 V
  - Narrative: Across 100 steps of sustained load (|I| ~ 3.430 A), the terminal voltage drifted across a 1.0635 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it.
  - **Observed signal**: Sustained |I| ~ 3.430 A over 100 steps; V drifted across 1.0635 V range (threshold 0.0500 V)
  - Triggers phenomenon(a): Polarization Overpotential / IR Drop

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_144814_18

- **Predicted SOC**: 0.1982 (delta = +0.1306 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 3.4302 | 3.6011 | 3.6006 | -0.0000 | 2.1081 | +0.5524 | + |
| Voltage | V | 2.6785 | 2.9810 | 3.2033 | 3.4278 | 2.0264 | 2.3485 | +0.3025 | + |
| Temperature | C | 31.5497 | 31.9549 | 31.6325 | 32.4770 | 31.2669 | 31.3605 | +0.4052 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Temperature Effect on V<->SOC** (`SOCTemperatureEffectEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_18_0`, severity = `low`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 31.9549 C
  - Narrative: The cell operated hot (mean T = 31.95 C, 6.95 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward.
  - **Observed signal**: mean(T) = 31.95 C, min(T) = 31.36 C, max(T) = 32.48 C; reference OCV-table window is 20-25 C, deviation = 6.95 C (hot)
  - Triggers phenomenon(a): Temperature Effect on V<->SOC
- **Polarization Overpotential / IR Drop (sustained)** (`SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_18_1`, severity = `high`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 1.0793 V
  - Narrative: Across 100 steps of sustained load (|I| ~ 3.430 A), the terminal voltage drifted across a 1.0793 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it.
  - **Observed signal**: Sustained |I| ~ 3.430 A over 100 steps; V drifted across 1.0793 V range (threshold 0.0500 V)
  - Triggers phenomenon(a): Polarization Overpotential / IR Drop

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_qi0_greater_20260602_144814_19

- **Predicted SOC**: 0.1983 (delta = +0.1307 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.8777 | 3.4302 | 3.6011 | 3.6006 | -0.0000 | 2.1082 | +0.5524 | + |
| Voltage | V | 2.6785 | 2.9811 | 3.2033 | 3.4282 | 2.0264 | 2.3485 | +0.3026 | + |
| Temperature | C | 31.5497 | 31.9664 | 31.6325 | 32.4701 | 31.2669 | 31.3605 | +0.4167 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Temperature Effect on V<->SOC** (`SOCTemperatureEffectEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_19_0`, severity = `low`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 31.9664 C
  - Narrative: The cell operated hot (mean T = 31.97 C, 6.97 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward.
  - **Observed signal**: mean(T) = 31.97 C, min(T) = 31.36 C, max(T) = 32.47 C; reference OCV-table window is 20-25 C, deviation = 6.97 C (hot)
  - Triggers phenomenon(a): Temperature Effect on V<->SOC
- **Polarization Overpotential / IR Drop (sustained)** (`SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_19_1`, severity = `high`)
  - When: timesteps 0-99 (100 steps)
  - Magnitude: 1.0797 V
  - Narrative: Across 100 steps of sustained load (|I| ~ 3.430 A), the terminal voltage drifted across a 1.0797 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it.
  - **Observed signal**: Sustained |I| ~ 3.430 A over 100 steps; V drifted across 1.0797 V range (threshold 0.0500 V)
  - Triggers phenomenon(a): Polarization Overpotential / IR Drop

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
| Cell_A123_LFP_18650__300749_006__qi0_greater_20260602_144814 | Spec_A123_LFP_18650__300749_006__qi0_greater_20260602_144814 | 3.3000 | 1.2000 | 3.6000 | 2.0000 |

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
| CF_qi0_greater_20260602_144814_0 | 0.0676 | 0.1795 | SOC |
| CF_qi0_greater_20260602_144814_1 | 0.0676 | 0.1778 | SOC |
| CF_qi0_greater_20260602_144814_2 | 0.0676 | 0.1758 | SOC |
| CF_qi0_greater_20260602_144814_3 | 0.0676 | 0.1738 | SOC |
| CF_qi0_greater_20260602_144814_4 | 0.0676 | 0.1716 | SOC |
| CF_qi0_greater_20260602_144814_5 | 0.0676 | 0.1695 | SOC |
| CF_qi0_greater_20260602_144814_6 | 0.0676 | 0.1923 | SOC |
| CF_qi0_greater_20260602_144814_7 | 0.0676 | 0.1901 | SOC |
| CF_qi0_greater_20260602_144814_8 | 0.0676 | 0.1894 | SOC |
| CF_qi0_greater_20260602_144814_9 | 0.0676 | 0.1855 | SOC |
| CF_qi0_greater_20260602_144814_10 | 0.0676 | 0.1875 | SOC |
| CF_qi0_greater_20260602_144814_11 | 0.0676 | 0.1923 | SOC |
| CF_qi0_greater_20260602_144814_12 | 0.0676 | 0.1832 | SOC |
| CF_qi0_greater_20260602_144814_13 | 0.0676 | 0.1732 | SOC |
| CF_qi0_greater_20260602_144814_14 | 0.0676 | 0.1944 | SOC |
| CF_qi0_greater_20260602_144814_15 | 0.0676 | 0.2113 | SOC |
| CF_qi0_greater_20260602_144814_16 | 0.0676 | 0.1901 | SOC |
| CF_qi0_greater_20260602_144814_17 | 0.0676 | 0.1900 | SOC |
| CF_qi0_greater_20260602_144814_18 | 0.0676 | 0.1982 | SOC |
| CF_qi0_greater_20260602_144814_19 | 0.0676 | 0.1983 | SOC |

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
| CF_qi0_greater_20260602_144814_0 | 3.3661 | 2.2717 | 32.5682 | 3.6958 |
| CF_qi0_greater_20260602_144814_1 | 3.3724 | 2.2717 | 32.5629 | 3.6959 |
| CF_qi0_greater_20260602_144814_2 | 3.3797 | 2.2717 | 32.5578 | 3.6959 |
| CF_qi0_greater_20260602_144814_3 | 3.3875 | 2.2717 | 32.5525 | 3.6960 |
| CF_qi0_greater_20260602_144814_4 | 3.3955 | 2.2717 | 32.5469 | 3.6960 |
| CF_qi0_greater_20260602_144814_5 | 3.4045 | 2.2717 | 32.5414 | 3.6960 |
| CF_qi0_greater_20260602_144814_6 | 3.3718 | 2.3485 | 32.7009 | 3.6011 |
| CF_qi0_greater_20260602_144814_7 | 3.3718 | 2.3485 | 32.7023 | 3.6011 |
| CF_qi0_greater_20260602_144814_8 | 3.3762 | 2.3485 | 32.7041 | 3.6011 |
| CF_qi0_greater_20260602_144814_9 | 3.3834 | 2.3485 | 32.6891 | 3.6011 |
| CF_qi0_greater_20260602_144814_10 | 3.3840 | 2.3485 | 32.6769 | 3.6011 |
| CF_qi0_greater_20260602_144814_11 | 3.3532 | 2.3485 | 32.6989 | 3.6011 |
| CF_qi0_greater_20260602_144814_12 | 3.3869 | 2.3485 | 32.6368 | 3.6011 |
| CF_qi0_greater_20260602_144814_13 | 3.3920 | 2.3485 | 32.5147 | 3.6003 |
| CF_qi0_greater_20260602_144814_14 | 3.3613 | 2.3485 | 32.6954 | 3.6011 |
| CF_qi0_greater_20260602_144814_15 | 3.4489 | 2.3485 | 32.6268 | 3.6011 |
| CF_qi0_greater_20260602_144814_16 | 3.4121 | 2.3481 | 31.4271 | 3.6010 |
| CF_qi0_greater_20260602_144814_17 | 3.4116 | 2.3481 | 31.4212 | 3.6010 |
| CF_qi0_greater_20260602_144814_18 | 3.4278 | 2.3485 | 31.9549 | 3.6006 |
| CF_qi0_greater_20260602_144814_19 | 3.4282 | 2.3485 | 31.9664 | 3.6006 |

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
| CF_qi0_greater_20260602_144814_0 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_144814_1 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_144814_2 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_144814_3 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_144814_4 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_144814_5 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_144814_6 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_144814_7 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_144814_8 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_144814_9 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_144814_10 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_144814_11 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_144814_12 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_144814_13 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_144814_14 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_144814_15 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_144814_16 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_144814_17 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_144814_18 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |
| CF_qi0_greater_20260602_144814_19 | Phenomenon_OCV_SOC | _(unbound)_ | _(unbound)_ |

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
| Cell_A123_LFP_18650__300749_006__qi0_greater_20260602_144814 | Phenomenon_SOC_TemperatureEffect | Temperature Effect on V<->SOC | Lithium-ion diffusion, electrolyte conductivity and charge-transfer kinetics change with temperature, so the open-circuit voltage at a given true SOC shifts. Zhang et al. (Energies 2018) characterised the OCV-SOC curve at -20, 0, 25 and 45 C and report a uniform downward shift at higher T versus the room-temperature reference. The temperature-coefficient of voltage (TCV) on common chemistries lies around 200-500 uV/C (Plett ECE5710 lecture notes; Linear Tech app notes), so a 10 C deviation from the OCV-table reference biases the inferred SOC by 2-5 mV worth of voltage - small in absolute terms but enough to skew estimates in the flat LFP / NMC plateaus where dV/dSOC is small. |
| Cell_A123_LFP_18650__300749_006__qi0_greater_20260602_144814 | Phenomenon_SOC_PolarizationOverpotential | Polarization Overpotential / IR Drop | Under load the measured terminal voltage is V = OCV - I*R - eta(I, SOC, T). Sudden current increases produce a voltage sag of magnitude R*dI (immediate, ohmic) plus a slower diffusion / charge-transfer eta build-up; once current is removed, voltage rebounds toward OCV. Plett (J. Power Sources 2004 Parts 2-3) standardised the RC ECM that decomposes V_term into these three terms for use in extended Kalman filters. Yang et al. (PNAS 2018) show that during fast charging the anode polarization can drive the graphite potential below 0 V vs Li/Li+, the threshold for lithium plating - so the same overpotential signal is also the leading indicator of plating risk on the SOH side. |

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
| SOCTemperatureEffectEpisode_qi0_greater_20260602_144814_0 | The cell operated hot (mean T = 31.55 C, 6.55 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward. | low | Phenomenon_SOC_TemperatureEffect | Temperature Effect on V<->SOC |
| SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_144814_1 | Across 91 steps of sustained load (|I| ~ 3.109 A), the terminal voltage drifted across a 1.0566 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it. | high | Phenomenon_SOC_PolarizationOverpotential | Polarization Overpotential / IR Drop |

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
| SOCTemperatureEffectEpisode_qi0_greater_20260602_144814_0 | Temperature Effect on V<->SOC | Bidirectional: emit if the window's mean temperature lies more than 5 C outside the 20-25 C reference range the OCV table was characterised against. Cold (mean T < 15 C) biases V-based SOC downward; hot (mean T > 30 C) biases it upward. | mean(T) = 31.55 C, min(T) = 31.27 C, max(T) = 31.63 C; reference OCV-table window is 20-25 C, deviation = 6.55 C (hot) | Use a temperature-dependent OCV table or a temperature-aware equivalent-circuit / Kalman model with a temperature state, as in Plett (J. Power Sources 2004 Part 2). |
| SOCTemperatureEffectEpisode_qi0_greater_20260602_144814_0 | Temperature Effect on V<->SOC | Bidirectional: emit if the window\'s mean temperature lies more than 5 C outside the 20-25 C reference range the OCV table was characterised against. Cold (mean T < 15 C) biases V-based SOC downward; hot (mean T > 30 C) biases it upward. | mean(T) = 31.55 C, min(T) = 31.27 C, max(T) = 31.63 C; reference OCV-table window is 20-25 C, deviation = 6.55 C (hot) | Use a temperature-dependent OCV table or a temperature-aware equivalent-circuit / Kalman model with a temperature state, as in Plett (J. Power Sources 2004 Part 2). |
| SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_144814_1 | Polarization Overpotential / IR Drop | Two complementary signals. (a) step-onset: at any current step where |dI| > 1 A, the immediate |dV| at the transition exceeds 0.05 V (= R*dI + eta). (b) sustained-load drift: across any sustained window (|I| > 1 A for >= 8 steps), the V range under near-constant current exceeds 0.05 V (polarization + diffusion build-up). | Sustained |I| ~ 3.109 A over 91 steps; V drifted across 1.0566 V range (threshold 0.0500 V) | Apply a rest-period correction, use Plett's RC ECM (J. Power Sources 2004 Parts 2-3), or run a Kalman filter that carries explicit polarization states. |
| SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_144814_1 | Polarization Overpotential / IR Drop | Two complementary signals. (a) step-onset: at any current step where |dI| > 1 A, the immediate |dV| at the transition exceeds 0.05 V (= R*dI + eta). (b) sustained-load drift: across any sustained window (|I| > 1 A for >= 8 steps), the V range under near-constant current exceeds 0.05 V (polarization + diffusion build-up). | Sustained |I| ~ 3.109 A over 91 steps; V drifted across 1.0566 V range (threshold 0.0500 V) | Apply a rest-period correction, use Plett\'s RC ECM (J. Power Sources 2004 Parts 2-3), or run a Kalman filter that carries explicit polarization states. |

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
| CF_qi0_greater_20260602_144814_0 | SOCTemperatureEffectEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_0_0 | The cell operated hot (mean T = 32.57 C, 7.57 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward. | low | Phenomenon_SOC_TemperatureEffect | Temperature Effect on V<->SOC |
| CF_qi0_greater_20260602_144814_0 | SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_0_1 | Across 100 steps of sustained load (|I| ~ 3.231 A), the terminal voltage drifted across a 1.0944 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it. | high | Phenomenon_SOC_PolarizationOverpotential | Polarization Overpotential / IR Drop |
| CF_qi0_greater_20260602_144814_1 | SOCTemperatureEffectEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_1_0 | The cell operated hot (mean T = 32.56 C, 7.56 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward. | low | Phenomenon_SOC_TemperatureEffect | Temperature Effect on V<->SOC |
| CF_qi0_greater_20260602_144814_1 | SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_1_1 | Across 100 steps of sustained load (|I| ~ 3.248 A), the terminal voltage drifted across a 1.1007 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it. | high | Phenomenon_SOC_PolarizationOverpotential | Polarization Overpotential / IR Drop |
| CF_qi0_greater_20260602_144814_2 | SOCTemperatureEffectEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_2_0 | The cell operated hot (mean T = 32.56 C, 7.56 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward. | low | Phenomenon_SOC_TemperatureEffect | Temperature Effect on V<->SOC |
| CF_qi0_greater_20260602_144814_2 | SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_2_1 | Across 100 steps of sustained load (|I| ~ 3.265 A), the terminal voltage drifted across a 1.1080 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it. | high | Phenomenon_SOC_PolarizationOverpotential | Polarization Overpotential / IR Drop |
| CF_qi0_greater_20260602_144814_3 | SOCTemperatureEffectEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_3_0 | The cell operated hot (mean T = 32.55 C, 7.55 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward. | low | Phenomenon_SOC_TemperatureEffect | Temperature Effect on V<->SOC |
| CF_qi0_greater_20260602_144814_3 | SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_3_1 | Across 100 steps of sustained load (|I| ~ 3.281 A), the terminal voltage drifted across a 1.1157 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it. | high | Phenomenon_SOC_PolarizationOverpotential | Polarization Overpotential / IR Drop |
| CF_qi0_greater_20260602_144814_4 | SOCTemperatureEffectEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_4_0 | The cell operated hot (mean T = 32.55 C, 7.55 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward. | low | Phenomenon_SOC_TemperatureEffect | Temperature Effect on V<->SOC |
| CF_qi0_greater_20260602_144814_4 | SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_4_1 | Across 100 steps of sustained load (|I| ~ 3.298 A), the terminal voltage drifted across a 1.1237 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it. | high | Phenomenon_SOC_PolarizationOverpotential | Polarization Overpotential / IR Drop |
| CF_qi0_greater_20260602_144814_5 | SOCTemperatureEffectEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_5_0 | The cell operated hot (mean T = 32.54 C, 7.54 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward. | low | Phenomenon_SOC_TemperatureEffect | Temperature Effect on V<->SOC |
| CF_qi0_greater_20260602_144814_5 | SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_5_1 | Across 100 steps of sustained load (|I| ~ 3.315 A), the terminal voltage drifted across a 1.1328 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it. | high | Phenomenon_SOC_PolarizationOverpotential | Polarization Overpotential / IR Drop |
| CF_qi0_greater_20260602_144814_6 | SOCTemperatureEffectEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_6_0 | The cell operated hot (mean T = 32.70 C, 7.70 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward. | low | Phenomenon_SOC_TemperatureEffect | Temperature Effect on V<->SOC |
| CF_qi0_greater_20260602_144814_6 | SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_6_1 | Across 100 steps of sustained load (|I| ~ 3.074 A), the terminal voltage drifted across a 1.0233 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it. | high | Phenomenon_SOC_PolarizationOverpotential | Polarization Overpotential / IR Drop |
| CF_qi0_greater_20260602_144814_7 | SOCTemperatureEffectEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_7_0 | The cell operated hot (mean T = 32.70 C, 7.70 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward. | low | Phenomenon_SOC_TemperatureEffect | Temperature Effect on V<->SOC |
| CF_qi0_greater_20260602_144814_7 | SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_7_1 | Across 100 steps of sustained load (|I| ~ 3.056 A), the terminal voltage drifted across a 1.0233 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it. | high | Phenomenon_SOC_PolarizationOverpotential | Polarization Overpotential / IR Drop |
| CF_qi0_greater_20260602_144814_8 | SOCTemperatureEffectEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_8_0 | The cell operated hot (mean T = 32.70 C, 7.70 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward. | low | Phenomenon_SOC_TemperatureEffect | Temperature Effect on V<->SOC |
| CF_qi0_greater_20260602_144814_8 | SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_8_1 | Across 100 steps of sustained load (|I| ~ 3.000 A), the terminal voltage drifted across a 1.0277 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it. | high | Phenomenon_SOC_PolarizationOverpotential | Polarization Overpotential / IR Drop |
| CF_qi0_greater_20260602_144814_9 | SOCTemperatureEffectEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_9_0 | The cell operated hot (mean T = 32.69 C, 7.69 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward. | low | Phenomenon_SOC_TemperatureEffect | Temperature Effect on V<->SOC |
| CF_qi0_greater_20260602_144814_9 | SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_9_1 | Across 100 steps of sustained load (|I| ~ 2.832 A), the terminal voltage drifted across a 1.0349 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it. | high | Phenomenon_SOC_PolarizationOverpotential | Polarization Overpotential / IR Drop |
| CF_qi0_greater_20260602_144814_10 | SOCTemperatureEffectEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_10_0 | The cell operated hot (mean T = 32.68 C, 7.68 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward. | low | Phenomenon_SOC_TemperatureEffect | Temperature Effect on V<->SOC |
| CF_qi0_greater_20260602_144814_10 | SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_10_1 | Across 100 steps of sustained load (|I| ~ 2.776 A), the terminal voltage drifted across a 1.0355 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it. | high | Phenomenon_SOC_PolarizationOverpotential | Polarization Overpotential / IR Drop |
| CF_qi0_greater_20260602_144814_11 | SOCTemperatureEffectEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_11_0 | The cell operated hot (mean T = 32.70 C, 7.70 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward. | low | Phenomenon_SOC_TemperatureEffect | Temperature Effect on V<->SOC |
| CF_qi0_greater_20260602_144814_11 | SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_11_1 | Across 100 steps of sustained load (|I| ~ 3.093 A), the terminal voltage drifted across a 1.0047 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it. | high | Phenomenon_SOC_PolarizationOverpotential | Polarization Overpotential / IR Drop |
| CF_qi0_greater_20260602_144814_12 | SOCTemperatureEffectEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_12_0 | The cell operated hot (mean T = 32.64 C, 7.64 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward. | low | Phenomenon_SOC_TemperatureEffect | Temperature Effect on V<->SOC |
| CF_qi0_greater_20260602_144814_12 | SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_12_1 | Across 100 steps of sustained load (|I| ~ 2.645 A), the terminal voltage drifted across a 1.0384 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it. | high | Phenomenon_SOC_PolarizationOverpotential | Polarization Overpotential / IR Drop |
| CF_qi0_greater_20260602_144814_13 | SOCTemperatureEffectEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_13_0 | The cell operated hot (mean T = 32.51 C, 7.51 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward. | low | Phenomenon_SOC_TemperatureEffect | Temperature Effect on V<->SOC |
| CF_qi0_greater_20260602_144814_13 | SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_13_1 | Across 100 steps of sustained load (|I| ~ 2.402 A), the terminal voltage drifted across a 1.0435 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it. | high | Phenomenon_SOC_PolarizationOverpotential | Polarization Overpotential / IR Drop |
| CF_qi0_greater_20260602_144814_14 | SOCTemperatureEffectEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_14_0 | The cell operated hot (mean T = 32.70 C, 7.70 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward. | low | Phenomenon_SOC_TemperatureEffect | Temperature Effect on V<->SOC |
| CF_qi0_greater_20260602_144814_14 | SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_14_1 | Across 100 steps of sustained load (|I| ~ 3.135 A), the terminal voltage drifted across a 1.0128 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it. | high | Phenomenon_SOC_PolarizationOverpotential | Polarization Overpotential / IR Drop |
| CF_qi0_greater_20260602_144814_15 | SOCTemperatureEffectEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_15_0 | The cell operated hot (mean T = 32.63 C, 7.63 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward. | low | Phenomenon_SOC_TemperatureEffect | Temperature Effect on V<->SOC |
| CF_qi0_greater_20260602_144814_15 | SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_15_1 | Across 100 steps of sustained load (|I| ~ 3.409 A), the terminal voltage drifted across a 1.1004 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it. | high | Phenomenon_SOC_PolarizationOverpotential | Polarization Overpotential / IR Drop |
| CF_qi0_greater_20260602_144814_16 | SOCTemperatureEffectEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_16_0 | The cell operated hot (mean T = 31.43 C, 6.43 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward. | low | Phenomenon_SOC_TemperatureEffect | Temperature Effect on V<->SOC |
| CF_qi0_greater_20260602_144814_16 | SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_16_1 | Across 100 steps of sustained load (|I| ~ 3.430 A), the terminal voltage drifted across a 1.0639 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it. | high | Phenomenon_SOC_PolarizationOverpotential | Polarization Overpotential / IR Drop |
| CF_qi0_greater_20260602_144814_17 | SOCTemperatureEffectEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_17_0 | The cell operated hot (mean T = 31.42 C, 6.42 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward. | low | Phenomenon_SOC_TemperatureEffect | Temperature Effect on V<->SOC |
| CF_qi0_greater_20260602_144814_17 | SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_17_1 | Across 100 steps of sustained load (|I| ~ 3.430 A), the terminal voltage drifted across a 1.0635 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it. | high | Phenomenon_SOC_PolarizationOverpotential | Polarization Overpotential / IR Drop |
| CF_qi0_greater_20260602_144814_18 | SOCTemperatureEffectEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_18_0 | The cell operated hot (mean T = 31.95 C, 6.95 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward. | low | Phenomenon_SOC_TemperatureEffect | Temperature Effect on V<->SOC |
| CF_qi0_greater_20260602_144814_18 | SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_18_1 | Across 100 steps of sustained load (|I| ~ 3.430 A), the terminal voltage drifted across a 1.0793 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it. | high | Phenomenon_SOC_PolarizationOverpotential | Polarization Overpotential / IR Drop |
| CF_qi0_greater_20260602_144814_19 | SOCTemperatureEffectEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_19_0 | The cell operated hot (mean T = 31.97 C, 6.97 C outside the 20-25 C OCV-table reference). The same true SOC reads at a upward-shifted voltage, so a voltage-only SOC estimator using the room-temperature OCV table is biased upward. | low | Phenomenon_SOC_TemperatureEffect | Temperature Effect on V<->SOC |
| CF_qi0_greater_20260602_144814_19 | SOCPolarizationOverpotentialEpisode_qi0_greater_20260602_144814_CF_qi0_greater_20260602_144814_19_1 | Across 100 steps of sustained load (|I| ~ 3.430 A), the terminal voltage drifted across a 1.0797 V range. Under near-constant current, that drift is dominated by IR + polarization overpotential build-up; a V-based SOC estimator that ignores eta accumulates error proportional to it. | high | Phenomenon_SOC_PolarizationOverpotential | Polarization Overpotential / IR Drop |

---

## 7. Artefacts

- OWL graph: `qi0_greater_20260602_144814_graph.owl`
- JSON context: `qi0_greater_20260602_144814_graph.json`
- This summary: `qi0_greater_20260602_144814_summary.md`

_Source ontology_: `E:\Counterfactual-explanation\Data\Ontologies\Energetic\battery_xai_ontology.owl`
