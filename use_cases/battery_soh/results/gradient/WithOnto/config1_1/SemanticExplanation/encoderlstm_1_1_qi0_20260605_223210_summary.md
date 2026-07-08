# SOH Knowledge Graph Result

- **Use case**: `battery_soh`
- **Method**: `gradient`
- **Model**: SOH ENCODERLSTM Model (1_1)
- **Direction**: greater (CF aims to increase SOH)
- **Run id**: `encoderlstm_1_1_qi0_20260605_223210`
- **Generated**: 2026-06-05T22:32:12.120276

## 1. Cell under investigation

- **Name**: A123 LFP 18650 (300749-006)
- **Part number**: 300749-006
- **Individual**: `Cell_A123_LFP_18650__300749_006__encoderlstm_1_1_qi0_20260605_223210`
- **Nominal voltage**: 3.300 V
- **Nominal capacity**: 1.200 Ah
- **Charge cutoff**: 3.650 V
- **Discharge cutoff**: 1.950 V
- **Operating temperature**: -30.0 C to 55.0 C
- **Max charge current (datasheet)**: 10.000 A
- **Max continuous current**: 30.000 A

## 2. Input time-series summary

| Feature | Unit | Min | Max | Mean | Std | P05 | P95 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | -0.0000 | 4.0002 | 2.4560 | 1.9474 | -0.0000 | 4.0001 |
| Voltage | V | -0.0000 | 3.5933 | 2.0785 | 1.6499 | -0.0000 | 3.4673 |
| Temperature | C | 0.0000 | 55.7551 | 30.5345 | 24.2568 | 0.0000 | 53.3769 |

## 3. Model prediction on the query

The model **SOH ENCODERLSTM Model (1_1)** predicts **SOH = 0.8761** for the cell above using the input window summarised in section 2.

The counterfactual generator (`gradient`) was asked to find inputs whose predicted SOH would be **greater** than this baseline.

## 4. What happened to this cell (observable phenomena)

We track a small, scientifically-grounded set of phenomena that can be detected directly from the I / V / T traces of this single window. For **SOH** the catalogue is: polarization-driven voltage curve shift, internal resistance growth, capacity fade via shortened CC phase, and temperature rise under load. Each carries an observability rule, a mitigation hint and the citations that ground it.

**2 observable phenomenon event(s)** were detected. Each is materialised as an `OperatingEpisode` individual in the KG and linked to the underlying `BatteryPhenomenon` it instantiates.

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223210_0`, severity = `high`)
  - When: timesteps 0-920 (921 steps)
  - Magnitude: 0.0326 V/step
  - Narrative: Voltage curve flattens steeply during 921 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0326 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0326 V/step, mean = 0.0009 V/step over 921 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223210_1`, severity = `high`)
  - When: timesteps 0-920 (921 steps)
  - Magnitude: -7.1591 C
  - Narrative: Across 921 steps of sustained ~4.000 A load, temperature shifted by -7.159 C (dT/dt = -0.0078 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -7.159 C, dT/dt = -0.0078 C/step over 921 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112

## 5. Counterfactual explanations (20)

### CF_encoderlstm_1_1_qi0_20260605_223210_0

- **Predicted SOH**: 0.9463 (delta = +0.0702 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.4560 | 2.4731 | 4.0002 | 4.0221 | -0.0000 | 0.0257 | +0.0171 | + |
| Voltage | V | 2.0785 | 2.3958 | 3.5933 | 3.6003 | -0.0000 | 0.7940 | +0.3173 | + |
| Temperature | C | 30.5345 | 40.4914 | 55.7551 | 54.2337 | 0.0000 | 18.8162 | +9.9569 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_0_0`, severity = `high`)
  - When: timesteps 0-920 (921 steps)
  - Magnitude: 0.0355 V/step
  - Narrative: Voltage curve flattens steeply during 921 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0355 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0355 V/step, mean = 0.0009 V/step over 921 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Internal Resistance Growth** (`SOHInternalResistanceGrowthEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_0_1`, severity = `high`)
  - When: timesteps 920-920 (1 steps)
  - Magnitude: 0.7022 Ohm
  - Narrative: At 1 current step transition(s) the cell's effective dV/dI sat at a median of 0.7022 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell.
  - **Observed signal**: |dV/dI| across 1 current step(s): median = 0.7022 Ohm, max = 0.7022 Ohm (threshold 0.0500 Ohm; fresh 18650 ~ 0.03 Ohm)
  - Triggers phenomenon(a): Internal Resistance Growth

**This CF resolves the following operating episodes (from section 4):**

- Temperature Rise Under Load (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223210_1`)
  - Across 921 steps of sustained ~4.000 A load, temperature shifted by -7.159 C (dT/dt = -0.0078 C/step). Elevated heating under the same current flags grown internal dissipation.

### CF_encoderlstm_1_1_qi0_20260605_223210_1

- **Predicted SOH**: 0.9463 (delta = +0.0702 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.4560 | 2.4730 | 4.0002 | 4.0247 | -0.0000 | 0.0287 | +0.0169 | + |
| Voltage | V | 2.0785 | 2.3956 | 3.5933 | 3.6003 | -0.0000 | 0.7940 | +0.3170 | + |
| Temperature | C | 30.5345 | 40.4914 | 55.7551 | 54.2337 | 0.0000 | 18.8162 | +9.9569 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_1_0`, severity = `high`)
  - When: timesteps 0-920 (921 steps)
  - Magnitude: 0.0325 V/step
  - Narrative: Voltage curve flattens steeply during 921 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0325 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0325 V/step, mean = 0.0009 V/step over 921 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Internal Resistance Growth** (`SOHInternalResistanceGrowthEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_1_1`, severity = `high`)
  - When: timesteps 920-920 (1 steps)
  - Magnitude: 0.7023 Ohm
  - Narrative: At 1 current step transition(s) the cell's effective dV/dI sat at a median of 0.7023 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell.
  - **Observed signal**: |dV/dI| across 1 current step(s): median = 0.7023 Ohm, max = 0.7023 Ohm (threshold 0.0500 Ohm; fresh 18650 ~ 0.03 Ohm)
  - Triggers phenomenon(a): Internal Resistance Growth

**This CF resolves the following operating episodes (from section 4):**

- Temperature Rise Under Load (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223210_1`)
  - Across 921 steps of sustained ~4.000 A load, temperature shifted by -7.159 C (dT/dt = -0.0078 C/step). Elevated heating under the same current flags grown internal dissipation.

### CF_encoderlstm_1_1_qi0_20260605_223210_2

- **Predicted SOH**: 0.9464 (delta = +0.0702 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.4560 | 2.4817 | 4.0002 | 4.0319 | -0.0000 | 0.0370 | +0.0256 | + |
| Voltage | V | 2.0785 | 2.1979 | 3.5933 | 3.2873 | -0.0000 | 0.7940 | +0.1193 | + |
| Temperature | C | 30.5345 | 40.4914 | 55.7551 | 54.2337 | 0.0000 | 18.8162 | +9.9569 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_2_0`, severity = `high`)
  - When: timesteps 0-920 (921 steps)
  - Magnitude: 0.0323 V/step
  - Narrative: Voltage curve flattens steeply during 921 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0323 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0323 V/step, mean = 0.0009 V/step over 921 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Internal Resistance Growth** (`SOHInternalResistanceGrowthEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_2_1`, severity = `high`)
  - When: timesteps 920-920 (1 steps)
  - Magnitude: 0.6241 Ohm
  - Narrative: At 1 current step transition(s) the cell's effective dV/dI sat at a median of 0.6241 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell.
  - **Observed signal**: |dV/dI| across 1 current step(s): median = 0.6241 Ohm, max = 0.6241 Ohm (threshold 0.0500 Ohm; fresh 18650 ~ 0.03 Ohm)
  - Triggers phenomenon(a): Internal Resistance Growth

**This CF resolves the following operating episodes (from section 4):**

- Temperature Rise Under Load (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223210_1`)
  - Across 921 steps of sustained ~4.000 A load, temperature shifted by -7.159 C (dT/dt = -0.0078 C/step). Elevated heating under the same current flags grown internal dissipation.

### CF_encoderlstm_1_1_qi0_20260605_223210_3

- **Predicted SOH**: 0.9464 (delta = +0.0703 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.4560 | 2.4816 | 4.0002 | 4.0334 | -0.0000 | 0.0386 | +0.0255 | + |
| Voltage | V | 2.0785 | 2.1983 | 3.5933 | 3.2873 | -0.0000 | 0.7940 | +0.1198 | + |
| Temperature | C | 30.5345 | 40.4914 | 55.7551 | 54.2337 | 0.0000 | 18.8162 | +9.9569 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_3_0`, severity = `high`)
  - When: timesteps 0-920 (921 steps)
  - Magnitude: 0.0292 V/step
  - Narrative: Voltage curve flattens steeply during 921 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0292 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0292 V/step, mean = 0.0008 V/step over 921 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Internal Resistance Growth** (`SOHInternalResistanceGrowthEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_3_1`, severity = `high`)
  - When: timesteps 920-920 (1 steps)
  - Magnitude: 0.6241 Ohm
  - Narrative: At 1 current step transition(s) the cell's effective dV/dI sat at a median of 0.6241 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell.
  - **Observed signal**: |dV/dI| across 1 current step(s): median = 0.6241 Ohm, max = 0.6241 Ohm (threshold 0.0500 Ohm; fresh 18650 ~ 0.03 Ohm)
  - Triggers phenomenon(a): Internal Resistance Growth

**This CF resolves the following operating episodes (from section 4):**

- Temperature Rise Under Load (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223210_1`)
  - Across 921 steps of sustained ~4.000 A load, temperature shifted by -7.159 C (dT/dt = -0.0078 C/step). Elevated heating under the same current flags grown internal dissipation.

### CF_encoderlstm_1_1_qi0_20260605_223210_4

- **Predicted SOH**: 0.9463 (delta = +0.0702 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.4560 | 2.4820 | 4.0002 | 4.0301 | -0.0000 | 0.0355 | +0.0260 | + |
| Voltage | V | 2.0785 | 2.1973 | 3.5933 | 3.2873 | -0.0000 | 0.7940 | +0.1188 | + |
| Temperature | C | 30.5345 | 40.4914 | 55.7551 | 54.2337 | 0.0000 | 18.8162 | +9.9569 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_4_0`, severity = `high`)
  - When: timesteps 0-920 (921 steps)
  - Magnitude: 0.0317 V/step
  - Narrative: Voltage curve flattens steeply during 921 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0317 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0317 V/step, mean = 0.0009 V/step over 921 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Internal Resistance Growth** (`SOHInternalResistanceGrowthEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_4_1`, severity = `high`)
  - When: timesteps 920-920 (1 steps)
  - Magnitude: 0.6242 Ohm
  - Narrative: At 1 current step transition(s) the cell's effective dV/dI sat at a median of 0.6242 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell.
  - **Observed signal**: |dV/dI| across 1 current step(s): median = 0.6242 Ohm, max = 0.6242 Ohm (threshold 0.0500 Ohm; fresh 18650 ~ 0.03 Ohm)
  - Triggers phenomenon(a): Internal Resistance Growth

**This CF resolves the following operating episodes (from section 4):**

- Temperature Rise Under Load (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223210_1`)
  - Across 921 steps of sustained ~4.000 A load, temperature shifted by -7.159 C (dT/dt = -0.0078 C/step). Elevated heating under the same current flags grown internal dissipation.

### CF_encoderlstm_1_1_qi0_20260605_223210_5

- **Predicted SOH**: 0.9464 (delta = +0.0703 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.4560 | 2.4818 | 4.0002 | 4.0256 | -0.0000 | 0.0301 | +0.0258 | + |
| Voltage | V | 2.0785 | 2.1981 | 3.5933 | 3.2873 | -0.0000 | 0.7940 | +0.1196 | + |
| Temperature | C | 30.5345 | 40.4914 | 55.7551 | 54.2337 | 0.0000 | 18.8162 | +9.9569 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_5_0`, severity = `high`)
  - When: timesteps 0-920 (921 steps)
  - Magnitude: 0.0317 V/step
  - Narrative: Voltage curve flattens steeply during 921 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0317 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0317 V/step, mean = 0.0008 V/step over 921 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Internal Resistance Growth** (`SOHInternalResistanceGrowthEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_5_1`, severity = `high`)
  - When: timesteps 920-920 (1 steps)
  - Magnitude: 0.6240 Ohm
  - Narrative: At 1 current step transition(s) the cell's effective dV/dI sat at a median of 0.6240 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell.
  - **Observed signal**: |dV/dI| across 1 current step(s): median = 0.6240 Ohm, max = 0.6240 Ohm (threshold 0.0500 Ohm; fresh 18650 ~ 0.03 Ohm)
  - Triggers phenomenon(a): Internal Resistance Growth

**This CF resolves the following operating episodes (from section 4):**

- Temperature Rise Under Load (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223210_1`)
  - Across 921 steps of sustained ~4.000 A load, temperature shifted by -7.159 C (dT/dt = -0.0078 C/step). Elevated heating under the same current flags grown internal dissipation.

### CF_encoderlstm_1_1_qi0_20260605_223210_6

- **Predicted SOH**: 0.9464 (delta = +0.0702 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.4560 | 2.4819 | 4.0002 | 4.0320 | -0.0000 | 0.0373 | +0.0259 | + |
| Voltage | V | 2.0785 | 2.1977 | 3.5933 | 3.2873 | -0.0000 | 0.7940 | +0.1192 | + |
| Temperature | C | 30.5345 | 40.4914 | 55.7551 | 54.2337 | 0.0000 | 18.8162 | +9.9569 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_6_0`, severity = `high`)
  - When: timesteps 0-920 (921 steps)
  - Magnitude: 0.0308 V/step
  - Narrative: Voltage curve flattens steeply during 921 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0308 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0308 V/step, mean = 0.0009 V/step over 921 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Internal Resistance Growth** (`SOHInternalResistanceGrowthEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_6_1`, severity = `high`)
  - When: timesteps 920-920 (1 steps)
  - Magnitude: 0.6241 Ohm
  - Narrative: At 1 current step transition(s) the cell's effective dV/dI sat at a median of 0.6241 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell.
  - **Observed signal**: |dV/dI| across 1 current step(s): median = 0.6241 Ohm, max = 0.6241 Ohm (threshold 0.0500 Ohm; fresh 18650 ~ 0.03 Ohm)
  - Triggers phenomenon(a): Internal Resistance Growth

**This CF resolves the following operating episodes (from section 4):**

- Temperature Rise Under Load (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223210_1`)
  - Across 921 steps of sustained ~4.000 A load, temperature shifted by -7.159 C (dT/dt = -0.0078 C/step). Elevated heating under the same current flags grown internal dissipation.

### CF_encoderlstm_1_1_qi0_20260605_223210_7

- **Predicted SOH**: 0.9463 (delta = +0.0702 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.4560 | 2.4816 | 4.0002 | 4.0342 | -0.0000 | 0.0398 | +0.0256 | + |
| Voltage | V | 2.0785 | 2.1974 | 3.5933 | 3.2873 | -0.0000 | 0.7940 | +0.1188 | + |
| Temperature | C | 30.5345 | 40.4914 | 55.7551 | 54.2337 | 0.0000 | 18.8162 | +9.9569 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_7_0`, severity = `high`)
  - When: timesteps 0-920 (921 steps)
  - Magnitude: 0.0350 V/step
  - Narrative: Voltage curve flattens steeply during 921 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0350 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0350 V/step, mean = 0.0009 V/step over 921 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Internal Resistance Growth** (`SOHInternalResistanceGrowthEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_7_1`, severity = `high`)
  - When: timesteps 920-920 (1 steps)
  - Magnitude: 0.6242 Ohm
  - Narrative: At 1 current step transition(s) the cell's effective dV/dI sat at a median of 0.6242 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell.
  - **Observed signal**: |dV/dI| across 1 current step(s): median = 0.6242 Ohm, max = 0.6242 Ohm (threshold 0.0500 Ohm; fresh 18650 ~ 0.03 Ohm)
  - Triggers phenomenon(a): Internal Resistance Growth

**This CF resolves the following operating episodes (from section 4):**

- Temperature Rise Under Load (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223210_1`)
  - Across 921 steps of sustained ~4.000 A load, temperature shifted by -7.159 C (dT/dt = -0.0078 C/step). Elevated heating under the same current flags grown internal dissipation.

### CF_encoderlstm_1_1_qi0_20260605_223210_8

- **Predicted SOH**: 0.9463 (delta = +0.0702 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.4560 | 2.4819 | 4.0002 | 4.0321 | -0.0000 | 0.0374 | +0.0259 | + |
| Voltage | V | 2.0785 | 2.1972 | 3.5933 | 3.2873 | -0.0000 | 0.7940 | +0.1187 | + |
| Temperature | C | 30.5345 | 40.4914 | 55.7551 | 54.2337 | 0.0000 | 18.8162 | +9.9569 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_8_0`, severity = `high`)
  - When: timesteps 0-920 (921 steps)
  - Magnitude: 0.0325 V/step
  - Narrative: Voltage curve flattens steeply during 921 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0325 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0325 V/step, mean = 0.0009 V/step over 921 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Internal Resistance Growth** (`SOHInternalResistanceGrowthEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_8_1`, severity = `high`)
  - When: timesteps 920-920 (1 steps)
  - Magnitude: 0.6241 Ohm
  - Narrative: At 1 current step transition(s) the cell's effective dV/dI sat at a median of 0.6241 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell.
  - **Observed signal**: |dV/dI| across 1 current step(s): median = 0.6241 Ohm, max = 0.6241 Ohm (threshold 0.0500 Ohm; fresh 18650 ~ 0.03 Ohm)
  - Triggers phenomenon(a): Internal Resistance Growth

**This CF resolves the following operating episodes (from section 4):**

- Temperature Rise Under Load (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223210_1`)
  - Across 921 steps of sustained ~4.000 A load, temperature shifted by -7.159 C (dT/dt = -0.0078 C/step). Elevated heating under the same current flags grown internal dissipation.

### CF_encoderlstm_1_1_qi0_20260605_223210_9

- **Predicted SOH**: 0.9376 (delta = +0.0615 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.4560 | 2.4647 | 4.0002 | 4.0151 | -0.0000 | 0.0118 | +0.0086 | + |
| Voltage | V | 2.0785 | 2.5074 | 3.5933 | 3.6003 | -0.0000 | 0.7940 | +0.4289 | + |
| Temperature | C | 30.5345 | 40.4914 | 55.7551 | 54.2337 | 0.0000 | 18.8162 | +9.9569 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_9_0`, severity = `high`)
  - When: timesteps 0-920 (921 steps)
  - Magnitude: 0.0351 V/step
  - Narrative: Voltage curve flattens steeply during 921 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0351 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0351 V/step, mean = 0.0005 V/step over 921 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Internal Resistance Growth** (`SOHInternalResistanceGrowthEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_9_1`, severity = `high`)
  - When: timesteps 920-920 (1 steps)
  - Magnitude: 0.7020 Ohm
  - Narrative: At 1 current step transition(s) the cell's effective dV/dI sat at a median of 0.7020 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell.
  - **Observed signal**: |dV/dI| across 1 current step(s): median = 0.7020 Ohm, max = 0.7020 Ohm (threshold 0.0500 Ohm; fresh 18650 ~ 0.03 Ohm)
  - Triggers phenomenon(a): Internal Resistance Growth

**This CF resolves the following operating episodes (from section 4):**

- Temperature Rise Under Load (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223210_1`)
  - Across 921 steps of sustained ~4.000 A load, temperature shifted by -7.159 C (dT/dt = -0.0078 C/step). Elevated heating under the same current flags grown internal dissipation.

### CF_encoderlstm_1_1_qi0_20260605_223210_10

- **Predicted SOH**: 0.9376 (delta = +0.0615 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.4560 | 2.4650 | 4.0002 | 4.0126 | -0.0000 | 0.0122 | +0.0089 | + |
| Voltage | V | 2.0785 | 2.5076 | 3.5933 | 3.6003 | -0.0000 | 0.7940 | +0.4290 | + |
| Temperature | C | 30.5345 | 40.4914 | 55.7551 | 54.2337 | 0.0000 | 18.8162 | +9.9569 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_10_0`, severity = `high`)
  - When: timesteps 0-920 (921 steps)
  - Magnitude: 0.0377 V/step
  - Narrative: Voltage curve flattens steeply during 921 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0377 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0377 V/step, mean = 0.0006 V/step over 921 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Internal Resistance Growth** (`SOHInternalResistanceGrowthEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_10_1`, severity = `high`)
  - When: timesteps 920-920 (1 steps)
  - Magnitude: 0.7019 Ohm
  - Narrative: At 1 current step transition(s) the cell's effective dV/dI sat at a median of 0.7019 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell.
  - **Observed signal**: |dV/dI| across 1 current step(s): median = 0.7019 Ohm, max = 0.7019 Ohm (threshold 0.0500 Ohm; fresh 18650 ~ 0.03 Ohm)
  - Triggers phenomenon(a): Internal Resistance Growth

**This CF resolves the following operating episodes (from section 4):**

- Temperature Rise Under Load (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223210_1`)
  - Across 921 steps of sustained ~4.000 A load, temperature shifted by -7.159 C (dT/dt = -0.0078 C/step). Elevated heating under the same current flags grown internal dissipation.

### CF_encoderlstm_1_1_qi0_20260605_223210_11

- **Predicted SOH**: 0.9464 (delta = +0.0703 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.4560 | 2.4813 | 4.0002 | 4.0297 | -0.0000 | 0.0347 | +0.0253 | + |
| Voltage | V | 2.0785 | 2.1981 | 3.5933 | 3.2873 | -0.0000 | 0.7940 | +0.1196 | + |
| Temperature | C | 30.5345 | 40.4914 | 55.7551 | 54.2337 | 0.0000 | 18.8162 | +9.9569 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_11_0`, severity = `high`)
  - When: timesteps 0-920 (921 steps)
  - Magnitude: 0.0308 V/step
  - Narrative: Voltage curve flattens steeply during 921 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0308 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0308 V/step, mean = 0.0008 V/step over 921 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Internal Resistance Growth** (`SOHInternalResistanceGrowthEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_11_1`, severity = `high`)
  - When: timesteps 920-920 (1 steps)
  - Magnitude: 0.6241 Ohm
  - Narrative: At 1 current step transition(s) the cell's effective dV/dI sat at a median of 0.6241 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell.
  - **Observed signal**: |dV/dI| across 1 current step(s): median = 0.6241 Ohm, max = 0.6241 Ohm (threshold 0.0500 Ohm; fresh 18650 ~ 0.03 Ohm)
  - Triggers phenomenon(a): Internal Resistance Growth

**This CF resolves the following operating episodes (from section 4):**

- Temperature Rise Under Load (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223210_1`)
  - Across 921 steps of sustained ~4.000 A load, temperature shifted by -7.159 C (dT/dt = -0.0078 C/step). Elevated heating under the same current flags grown internal dissipation.

### CF_encoderlstm_1_1_qi0_20260605_223210_12

- **Predicted SOH**: 0.9464 (delta = +0.0703 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.4560 | 2.4814 | 4.0002 | 4.0318 | -0.0000 | 0.0370 | +0.0254 | + |
| Voltage | V | 2.0785 | 2.1980 | 3.5933 | 3.2873 | -0.0000 | 0.7940 | +0.1195 | + |
| Temperature | C | 30.5345 | 40.4914 | 55.7551 | 54.2337 | 0.0000 | 18.8162 | +9.9569 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_12_0`, severity = `high`)
  - When: timesteps 0-920 (921 steps)
  - Magnitude: 0.0318 V/step
  - Narrative: Voltage curve flattens steeply during 921 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0318 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0318 V/step, mean = 0.0008 V/step over 921 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Internal Resistance Growth** (`SOHInternalResistanceGrowthEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_12_1`, severity = `high`)
  - When: timesteps 920-920 (1 steps)
  - Magnitude: 0.6241 Ohm
  - Narrative: At 1 current step transition(s) the cell's effective dV/dI sat at a median of 0.6241 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell.
  - **Observed signal**: |dV/dI| across 1 current step(s): median = 0.6241 Ohm, max = 0.6241 Ohm (threshold 0.0500 Ohm; fresh 18650 ~ 0.03 Ohm)
  - Triggers phenomenon(a): Internal Resistance Growth

**This CF resolves the following operating episodes (from section 4):**

- Temperature Rise Under Load (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223210_1`)
  - Across 921 steps of sustained ~4.000 A load, temperature shifted by -7.159 C (dT/dt = -0.0078 C/step). Elevated heating under the same current flags grown internal dissipation.

### CF_encoderlstm_1_1_qi0_20260605_223210_13

- **Predicted SOH**: 0.9464 (delta = +0.0702 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.4560 | 2.4816 | 4.0002 | 4.0314 | -0.0000 | 0.0371 | +0.0255 | + |
| Voltage | V | 2.0785 | 2.1978 | 3.5933 | 3.2873 | -0.0000 | 0.7940 | +0.1192 | + |
| Temperature | C | 30.5345 | 40.4914 | 55.7551 | 54.2337 | 0.0000 | 18.8162 | +9.9569 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_13_0`, severity = `high`)
  - When: timesteps 0-920 (921 steps)
  - Magnitude: 0.0336 V/step
  - Narrative: Voltage curve flattens steeply during 921 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0336 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0336 V/step, mean = 0.0009 V/step over 921 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Internal Resistance Growth** (`SOHInternalResistanceGrowthEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_13_1`, severity = `high`)
  - When: timesteps 920-920 (1 steps)
  - Magnitude: 0.6242 Ohm
  - Narrative: At 1 current step transition(s) the cell's effective dV/dI sat at a median of 0.6242 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell.
  - **Observed signal**: |dV/dI| across 1 current step(s): median = 0.6242 Ohm, max = 0.6242 Ohm (threshold 0.0500 Ohm; fresh 18650 ~ 0.03 Ohm)
  - Triggers phenomenon(a): Internal Resistance Growth

**This CF resolves the following operating episodes (from section 4):**

- Temperature Rise Under Load (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223210_1`)
  - Across 921 steps of sustained ~4.000 A load, temperature shifted by -7.159 C (dT/dt = -0.0078 C/step). Elevated heating under the same current flags grown internal dissipation.

### CF_encoderlstm_1_1_qi0_20260605_223210_14

- **Predicted SOH**: 0.9464 (delta = +0.0702 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.4560 | 2.4815 | 4.0002 | 4.0314 | -0.0000 | 0.0367 | +0.0254 | + |
| Voltage | V | 2.0785 | 2.1977 | 3.5933 | 3.2873 | -0.0000 | 0.7940 | +0.1192 | + |
| Temperature | C | 30.5345 | 40.4914 | 55.7551 | 54.2337 | 0.0000 | 18.8162 | +9.9569 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_14_0`, severity = `high`)
  - When: timesteps 0-920 (921 steps)
  - Magnitude: 0.0315 V/step
  - Narrative: Voltage curve flattens steeply during 921 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0315 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0315 V/step, mean = 0.0008 V/step over 921 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Internal Resistance Growth** (`SOHInternalResistanceGrowthEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_14_1`, severity = `high`)
  - When: timesteps 920-920 (1 steps)
  - Magnitude: 0.6241 Ohm
  - Narrative: At 1 current step transition(s) the cell's effective dV/dI sat at a median of 0.6241 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell.
  - **Observed signal**: |dV/dI| across 1 current step(s): median = 0.6241 Ohm, max = 0.6241 Ohm (threshold 0.0500 Ohm; fresh 18650 ~ 0.03 Ohm)
  - Triggers phenomenon(a): Internal Resistance Growth

**This CF resolves the following operating episodes (from section 4):**

- Temperature Rise Under Load (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223210_1`)
  - Across 921 steps of sustained ~4.000 A load, temperature shifted by -7.159 C (dT/dt = -0.0078 C/step). Elevated heating under the same current flags grown internal dissipation.

### CF_encoderlstm_1_1_qi0_20260605_223210_15

- **Predicted SOH**: 0.9464 (delta = +0.0702 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.4560 | 2.4816 | 4.0002 | 4.0279 | -0.0000 | 0.0327 | +0.0256 | + |
| Voltage | V | 2.0785 | 2.1976 | 3.5933 | 3.2873 | -0.0000 | 0.7940 | +0.1190 | + |
| Temperature | C | 30.5345 | 40.4914 | 55.7551 | 54.2337 | 0.0000 | 18.8162 | +9.9569 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_15_0`, severity = `high`)
  - When: timesteps 0-920 (921 steps)
  - Magnitude: 0.0315 V/step
  - Narrative: Voltage curve flattens steeply during 921 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0315 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0315 V/step, mean = 0.0008 V/step over 921 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Internal Resistance Growth** (`SOHInternalResistanceGrowthEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_15_1`, severity = `high`)
  - When: timesteps 920-920 (1 steps)
  - Magnitude: 0.6241 Ohm
  - Narrative: At 1 current step transition(s) the cell's effective dV/dI sat at a median of 0.6241 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell.
  - **Observed signal**: |dV/dI| across 1 current step(s): median = 0.6241 Ohm, max = 0.6241 Ohm (threshold 0.0500 Ohm; fresh 18650 ~ 0.03 Ohm)
  - Triggers phenomenon(a): Internal Resistance Growth

**This CF resolves the following operating episodes (from section 4):**

- Temperature Rise Under Load (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223210_1`)
  - Across 921 steps of sustained ~4.000 A load, temperature shifted by -7.159 C (dT/dt = -0.0078 C/step). Elevated heating under the same current flags grown internal dissipation.

### CF_encoderlstm_1_1_qi0_20260605_223210_16

- **Predicted SOH**: 0.9464 (delta = +0.0703 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.4560 | 2.4813 | 4.0002 | 4.0329 | -0.0000 | 0.0384 | +0.0253 | + |
| Voltage | V | 2.0785 | 2.1979 | 3.5933 | 3.2873 | -0.0000 | 0.7940 | +0.1194 | + |
| Temperature | C | 30.5345 | 40.4914 | 55.7551 | 54.2337 | 0.0000 | 18.8162 | +9.9569 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_16_0`, severity = `high`)
  - When: timesteps 0-920 (921 steps)
  - Magnitude: 0.0307 V/step
  - Narrative: Voltage curve flattens steeply during 921 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0307 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0307 V/step, mean = 0.0008 V/step over 921 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Internal Resistance Growth** (`SOHInternalResistanceGrowthEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_16_1`, severity = `high`)
  - When: timesteps 920-920 (1 steps)
  - Magnitude: 0.6242 Ohm
  - Narrative: At 1 current step transition(s) the cell's effective dV/dI sat at a median of 0.6242 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell.
  - **Observed signal**: |dV/dI| across 1 current step(s): median = 0.6242 Ohm, max = 0.6242 Ohm (threshold 0.0500 Ohm; fresh 18650 ~ 0.03 Ohm)
  - Triggers phenomenon(a): Internal Resistance Growth

**This CF resolves the following operating episodes (from section 4):**

- Temperature Rise Under Load (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223210_1`)
  - Across 921 steps of sustained ~4.000 A load, temperature shifted by -7.159 C (dT/dt = -0.0078 C/step). Elevated heating under the same current flags grown internal dissipation.

### CF_encoderlstm_1_1_qi0_20260605_223210_17

- **Predicted SOH**: 0.9464 (delta = +0.0702 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.4560 | 2.4815 | 4.0002 | 4.0308 | -0.0000 | 0.0359 | +0.0254 | + |
| Voltage | V | 2.0785 | 2.1979 | 3.5933 | 3.2873 | -0.0000 | 0.7940 | +0.1194 | + |
| Temperature | C | 30.5345 | 40.4914 | 55.7551 | 54.2337 | 0.0000 | 18.8162 | +9.9569 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_17_0`, severity = `high`)
  - When: timesteps 0-920 (921 steps)
  - Magnitude: 0.0318 V/step
  - Narrative: Voltage curve flattens steeply during 921 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0318 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0318 V/step, mean = 0.0008 V/step over 921 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Internal Resistance Growth** (`SOHInternalResistanceGrowthEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_17_1`, severity = `high`)
  - When: timesteps 920-920 (1 steps)
  - Magnitude: 0.6241 Ohm
  - Narrative: At 1 current step transition(s) the cell's effective dV/dI sat at a median of 0.6241 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell.
  - **Observed signal**: |dV/dI| across 1 current step(s): median = 0.6241 Ohm, max = 0.6241 Ohm (threshold 0.0500 Ohm; fresh 18650 ~ 0.03 Ohm)
  - Triggers phenomenon(a): Internal Resistance Growth

**This CF resolves the following operating episodes (from section 4):**

- Temperature Rise Under Load (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223210_1`)
  - Across 921 steps of sustained ~4.000 A load, temperature shifted by -7.159 C (dT/dt = -0.0078 C/step). Elevated heating under the same current flags grown internal dissipation.

### CF_encoderlstm_1_1_qi0_20260605_223210_18

- **Predicted SOH**: 0.9464 (delta = +0.0702 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.4560 | 2.4814 | 4.0002 | 4.0328 | -0.0000 | 0.0385 | +0.0254 | + |
| Voltage | V | 2.0785 | 2.1977 | 3.5933 | 3.2873 | -0.0000 | 0.7940 | +0.1192 | + |
| Temperature | C | 30.5345 | 40.4914 | 55.7551 | 54.2337 | 0.0000 | 18.8162 | +9.9569 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_18_0`, severity = `high`)
  - When: timesteps 0-920 (921 steps)
  - Magnitude: 0.0344 V/step
  - Narrative: Voltage curve flattens steeply during 921 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0344 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0344 V/step, mean = 0.0008 V/step over 921 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Internal Resistance Growth** (`SOHInternalResistanceGrowthEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_18_1`, severity = `high`)
  - When: timesteps 920-920 (1 steps)
  - Magnitude: 0.6242 Ohm
  - Narrative: At 1 current step transition(s) the cell's effective dV/dI sat at a median of 0.6242 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell.
  - **Observed signal**: |dV/dI| across 1 current step(s): median = 0.6242 Ohm, max = 0.6242 Ohm (threshold 0.0500 Ohm; fresh 18650 ~ 0.03 Ohm)
  - Triggers phenomenon(a): Internal Resistance Growth

**This CF resolves the following operating episodes (from section 4):**

- Temperature Rise Under Load (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223210_1`)
  - Across 921 steps of sustained ~4.000 A load, temperature shifted by -7.159 C (dT/dt = -0.0078 C/step). Elevated heating under the same current flags grown internal dissipation.

### CF_encoderlstm_1_1_qi0_20260605_223210_19

- **Predicted SOH**: 0.9464 (delta = +0.0702 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.4560 | 2.4813 | 4.0002 | 4.0313 | -0.0000 | 0.0367 | +0.0253 | + |
| Voltage | V | 2.0785 | 2.1977 | 3.5933 | 3.2873 | -0.0000 | 0.7940 | +0.1191 | + |
| Temperature | C | 30.5345 | 40.4914 | 55.7551 | 54.2337 | 0.0000 | 18.8162 | +9.9569 | + |

_(no phenomenon mapping triggered for this CF)_

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_19_0`, severity = `high`)
  - When: timesteps 0-920 (921 steps)
  - Magnitude: 0.0330 V/step
  - Narrative: Voltage curve flattens steeply during 921 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0330 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0330 V/step, mean = 0.0008 V/step over 921 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Internal Resistance Growth** (`SOHInternalResistanceGrowthEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_19_1`, severity = `high`)
  - When: timesteps 920-920 (1 steps)
  - Magnitude: 0.6242 Ohm
  - Narrative: At 1 current step transition(s) the cell's effective dV/dI sat at a median of 0.6242 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell.
  - **Observed signal**: |dV/dI| across 1 current step(s): median = 0.6242 Ohm, max = 0.6242 Ohm (threshold 0.0500 Ohm; fresh 18650 ~ 0.03 Ohm)
  - Triggers phenomenon(a): Internal Resistance Growth

**This CF resolves the following operating episodes (from section 4):**

- Temperature Rise Under Load (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223210_1`)
  - Across 921 steps of sustained ~4.000 A load, temperature shifted by -7.159 C (dT/dt = -0.0078 C/step). Elevated heating under the same current flags grown internal dissipation.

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
| Cell_A123_LFP_18650__300749_006__encoderlstm_1_1_qi0_20260605_223210 | Spec_A123_LFP_18650__300749_006__encoderlstm_1_1_qi0_20260605_223210 | 3.3000 | 1.2000 | 3.6500 | 1.9500 |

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
| CF_encoderlstm_1_1_qi0_20260605_223210_0 | 0.8761 | 0.9463 | SOH |
| CF_encoderlstm_1_1_qi0_20260605_223210_1 | 0.8761 | 0.9463 | SOH |
| CF_encoderlstm_1_1_qi0_20260605_223210_2 | 0.8761 | 0.9464 | SOH |
| CF_encoderlstm_1_1_qi0_20260605_223210_3 | 0.8761 | 0.9464 | SOH |
| CF_encoderlstm_1_1_qi0_20260605_223210_4 | 0.8761 | 0.9463 | SOH |
| CF_encoderlstm_1_1_qi0_20260605_223210_5 | 0.8761 | 0.9464 | SOH |
| CF_encoderlstm_1_1_qi0_20260605_223210_6 | 0.8761 | 0.9464 | SOH |
| CF_encoderlstm_1_1_qi0_20260605_223210_7 | 0.8761 | 0.9463 | SOH |
| CF_encoderlstm_1_1_qi0_20260605_223210_8 | 0.8761 | 0.9463 | SOH |
| CF_encoderlstm_1_1_qi0_20260605_223210_9 | 0.8761 | 0.9376 | SOH |
| CF_encoderlstm_1_1_qi0_20260605_223210_10 | 0.8761 | 0.9376 | SOH |
| CF_encoderlstm_1_1_qi0_20260605_223210_11 | 0.8761 | 0.9464 | SOH |
| CF_encoderlstm_1_1_qi0_20260605_223210_12 | 0.8761 | 0.9464 | SOH |
| CF_encoderlstm_1_1_qi0_20260605_223210_13 | 0.8761 | 0.9464 | SOH |
| CF_encoderlstm_1_1_qi0_20260605_223210_14 | 0.8761 | 0.9464 | SOH |
| CF_encoderlstm_1_1_qi0_20260605_223210_15 | 0.8761 | 0.9464 | SOH |
| CF_encoderlstm_1_1_qi0_20260605_223210_16 | 0.8761 | 0.9464 | SOH |
| CF_encoderlstm_1_1_qi0_20260605_223210_17 | 0.8761 | 0.9464 | SOH |
| CF_encoderlstm_1_1_qi0_20260605_223210_18 | 0.8761 | 0.9464 | SOH |
| CF_encoderlstm_1_1_qi0_20260605_223210_19 | 0.8761 | 0.9464 | SOH |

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
| CF_encoderlstm_1_1_qi0_20260605_223210_0 | 3.6003 | 2.8463 | 54.1179 | 4.0221 |
| CF_encoderlstm_1_1_qi0_20260605_223210_1 | 3.6003 | 2.8225 | 54.1179 | 4.0247 |
| CF_encoderlstm_1_1_qi0_20260605_223210_2 | 3.2873 | 2.5096 | 54.1179 | 4.0319 |
| CF_encoderlstm_1_1_qi0_20260605_223210_3 | 3.2873 | 2.5993 | 54.1179 | 4.0334 |
| CF_encoderlstm_1_1_qi0_20260605_223210_4 | 3.2873 | 2.4516 | 54.1179 | 4.0301 |
| CF_encoderlstm_1_1_qi0_20260605_223210_5 | 3.2873 | 2.5535 | 54.1179 | 4.0256 |
| CF_encoderlstm_1_1_qi0_20260605_223210_6 | 3.2873 | 2.5142 | 54.1179 | 4.0320 |
| CF_encoderlstm_1_1_qi0_20260605_223210_7 | 3.2873 | 2.4560 | 54.1179 | 4.0342 |
| CF_encoderlstm_1_1_qi0_20260605_223210_8 | 3.2873 | 2.4675 | 54.1179 | 4.0321 |
| CF_encoderlstm_1_1_qi0_20260605_223210_9 | 3.6003 | 3.1330 | 54.1179 | 4.0151 |
| CF_encoderlstm_1_1_qi0_20260605_223210_10 | 3.6003 | 3.1238 | 54.1179 | 4.0126 |
| CF_encoderlstm_1_1_qi0_20260605_223210_11 | 3.2873 | 2.5851 | 54.1179 | 4.0297 |
| CF_encoderlstm_1_1_qi0_20260605_223210_12 | 3.2873 | 2.5714 | 54.1179 | 4.0318 |
| CF_encoderlstm_1_1_qi0_20260605_223210_13 | 3.2873 | 2.5021 | 54.1179 | 4.0314 |
| CF_encoderlstm_1_1_qi0_20260605_223210_14 | 3.2873 | 2.5165 | 54.1179 | 4.0314 |
| CF_encoderlstm_1_1_qi0_20260605_223210_15 | 3.2873 | 2.5116 | 54.1179 | 4.0279 |
| CF_encoderlstm_1_1_qi0_20260605_223210_16 | 3.2873 | 2.5555 | 54.1179 | 4.0329 |
| CF_encoderlstm_1_1_qi0_20260605_223210_17 | 3.2873 | 2.5476 | 54.1179 | 4.0308 |
| CF_encoderlstm_1_1_qi0_20260605_223210_18 | 3.2873 | 2.5093 | 54.1179 | 4.0328 |
| CF_encoderlstm_1_1_qi0_20260605_223210_19 | 3.2873 | 2.5162 | 54.1179 | 4.0313 |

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
| CF_encoderlstm_1_1_qi0_20260605_223210_0 | Phenomenon_LithiumPlating | Lithium Plating | _(unbound)_ |
| CF_encoderlstm_1_1_qi0_20260605_223210_0 | Phenomenon_LowTempDegradation | _(unbound)_ | _(unbound)_ |
| CF_encoderlstm_1_1_qi0_20260605_223210_1 | Phenomenon_LithiumPlating | Lithium Plating | _(unbound)_ |
| CF_encoderlstm_1_1_qi0_20260605_223210_1 | Phenomenon_LowTempDegradation | _(unbound)_ | _(unbound)_ |
| CF_encoderlstm_1_1_qi0_20260605_223210_2 | Phenomenon_LithiumPlating | Lithium Plating | _(unbound)_ |
| CF_encoderlstm_1_1_qi0_20260605_223210_2 | Phenomenon_LowTempDegradation | _(unbound)_ | _(unbound)_ |
| CF_encoderlstm_1_1_qi0_20260605_223210_3 | Phenomenon_CapacityFade | _(unbound)_ | _(unbound)_ |
| CF_encoderlstm_1_1_qi0_20260605_223210_3 | Phenomenon_LithiumPlating | Lithium Plating | _(unbound)_ |
| CF_encoderlstm_1_1_qi0_20260605_223210_3 | Phenomenon_LowTempDegradation | _(unbound)_ | _(unbound)_ |
| CF_encoderlstm_1_1_qi0_20260605_223210_4 | Phenomenon_LithiumPlating | Lithium Plating | _(unbound)_ |
| CF_encoderlstm_1_1_qi0_20260605_223210_4 | Phenomenon_LowTempDegradation | _(unbound)_ | _(unbound)_ |
| CF_encoderlstm_1_1_qi0_20260605_223210_5 | Phenomenon_CapacityFade | _(unbound)_ | _(unbound)_ |
| CF_encoderlstm_1_1_qi0_20260605_223210_5 | Phenomenon_LithiumPlating | Lithium Plating | _(unbound)_ |
| CF_encoderlstm_1_1_qi0_20260605_223210_5 | Phenomenon_LowTempDegradation | _(unbound)_ | _(unbound)_ |
| CF_encoderlstm_1_1_qi0_20260605_223210_6 | Phenomenon_LithiumPlating | Lithium Plating | _(unbound)_ |
| CF_encoderlstm_1_1_qi0_20260605_223210_6 | Phenomenon_LowTempDegradation | _(unbound)_ | _(unbound)_ |
| CF_encoderlstm_1_1_qi0_20260605_223210_7 | Phenomenon_LithiumPlating | Lithium Plating | _(unbound)_ |
| CF_encoderlstm_1_1_qi0_20260605_223210_7 | Phenomenon_LowTempDegradation | _(unbound)_ | _(unbound)_ |
| CF_encoderlstm_1_1_qi0_20260605_223210_8 | Phenomenon_LithiumPlating | Lithium Plating | _(unbound)_ |
| CF_encoderlstm_1_1_qi0_20260605_223210_8 | Phenomenon_LowTempDegradation | _(unbound)_ | _(unbound)_ |
| CF_encoderlstm_1_1_qi0_20260605_223210_9 | Phenomenon_CapacityFade | _(unbound)_ | _(unbound)_ |
| CF_encoderlstm_1_1_qi0_20260605_223210_9 | Phenomenon_LithiumPlating | Lithium Plating | _(unbound)_ |
| CF_encoderlstm_1_1_qi0_20260605_223210_9 | Phenomenon_LowTempDegradation | _(unbound)_ | _(unbound)_ |
| CF_encoderlstm_1_1_qi0_20260605_223210_10 | Phenomenon_CapacityFade | _(unbound)_ | _(unbound)_ |
| CF_encoderlstm_1_1_qi0_20260605_223210_10 | Phenomenon_LithiumPlating | Lithium Plating | _(unbound)_ |
| CF_encoderlstm_1_1_qi0_20260605_223210_10 | Phenomenon_LowTempDegradation | _(unbound)_ | _(unbound)_ |
| CF_encoderlstm_1_1_qi0_20260605_223210_11 | Phenomenon_CapacityFade | _(unbound)_ | _(unbound)_ |
| CF_encoderlstm_1_1_qi0_20260605_223210_11 | Phenomenon_LithiumPlating | Lithium Plating | _(unbound)_ |
| CF_encoderlstm_1_1_qi0_20260605_223210_11 | Phenomenon_LowTempDegradation | _(unbound)_ | _(unbound)_ |
| CF_encoderlstm_1_1_qi0_20260605_223210_12 | Phenomenon_CapacityFade | _(unbound)_ | _(unbound)_ |
| CF_encoderlstm_1_1_qi0_20260605_223210_12 | Phenomenon_LithiumPlating | Lithium Plating | _(unbound)_ |
| CF_encoderlstm_1_1_qi0_20260605_223210_12 | Phenomenon_LowTempDegradation | _(unbound)_ | _(unbound)_ |
| CF_encoderlstm_1_1_qi0_20260605_223210_13 | Phenomenon_LithiumPlating | Lithium Plating | _(unbound)_ |
| CF_encoderlstm_1_1_qi0_20260605_223210_13 | Phenomenon_LowTempDegradation | _(unbound)_ | _(unbound)_ |
| CF_encoderlstm_1_1_qi0_20260605_223210_14 | Phenomenon_LithiumPlating | Lithium Plating | _(unbound)_ |
| CF_encoderlstm_1_1_qi0_20260605_223210_14 | Phenomenon_LowTempDegradation | _(unbound)_ | _(unbound)_ |
| CF_encoderlstm_1_1_qi0_20260605_223210_15 | Phenomenon_LithiumPlating | Lithium Plating | _(unbound)_ |
| CF_encoderlstm_1_1_qi0_20260605_223210_15 | Phenomenon_LowTempDegradation | _(unbound)_ | _(unbound)_ |
| CF_encoderlstm_1_1_qi0_20260605_223210_16 | Phenomenon_CapacityFade | _(unbound)_ | _(unbound)_ |
| CF_encoderlstm_1_1_qi0_20260605_223210_16 | Phenomenon_LithiumPlating | Lithium Plating | _(unbound)_ |
| CF_encoderlstm_1_1_qi0_20260605_223210_16 | Phenomenon_LowTempDegradation | _(unbound)_ | _(unbound)_ |
| CF_encoderlstm_1_1_qi0_20260605_223210_17 | Phenomenon_CapacityFade | _(unbound)_ | _(unbound)_ |
| CF_encoderlstm_1_1_qi0_20260605_223210_17 | Phenomenon_LithiumPlating | Lithium Plating | _(unbound)_ |
| CF_encoderlstm_1_1_qi0_20260605_223210_17 | Phenomenon_LowTempDegradation | _(unbound)_ | _(unbound)_ |
| CF_encoderlstm_1_1_qi0_20260605_223210_18 | Phenomenon_LithiumPlating | Lithium Plating | _(unbound)_ |
| CF_encoderlstm_1_1_qi0_20260605_223210_18 | Phenomenon_LowTempDegradation | _(unbound)_ | _(unbound)_ |
| CF_encoderlstm_1_1_qi0_20260605_223210_19 | Phenomenon_LithiumPlating | Lithium Plating | _(unbound)_ |
| CF_encoderlstm_1_1_qi0_20260605_223210_19 | Phenomenon_LowTempDegradation | _(unbound)_ | _(unbound)_ |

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
| Cell_A123_LFP_18650__300749_006__encoderlstm_1_1_qi0_20260605_223210 | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift | As the cell ages, the effective overpotential under a given current grows: the discharge / charge voltage curve flattens earlier and incremental-capacity (ICA) peaks shift toward lower voltages. Wang et al. (ACS Omega 2022) report that at 90% SOH after high-T aging the SEI-film resistance and charge-transfer resistance approximately double versus a fresh cell, which is exactly the observed |dV/dt| / ICA-shift signature. |
| Cell_A123_LFP_18650__300749_006__encoderlstm_1_1_qi0_20260605_223210 | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load | Aged cells dissipate more energy as heat under the same applied current because Joule heat scales with I^2*R and R has grown. Wang et al. (ACS Omega 2022) report 'when SOH is degraded significantly, the cell impedance has increased very significantly, resulting in an increase in Joule heating', and 'with further aging the temperature rise rate increases significantly'. Waldmann et al. (J. Power Sources 2014) frame the same phenomenon via an Arrhenius plot on cycled 18650 cells and identify 25 C as the regime boundary between cold-side lithium plating and warm-side SEI / cathode degradation. |
| Cell_A123_LFP_18650__300749_006__encoderlstm_1_1_qi0_20260605_223210 | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load | Aged cells dissipate more energy as heat under the same applied current because Joule heat scales with I^2*R and R has grown. Wang et al. (ACS Omega 2022) report \'when SOH is degraded significantly, the cell impedance has increased very significantly, resulting in an increase in Joule heating\', and \'with further aging the temperature rise rate increases significantly\'. Waldmann et al. (J. Power Sources 2014) frame the same phenomenon via an Arrhenius plot on cycled 18650 cells and identify 25 C as the regime boundary between cold-side lithium plating and warm-side SEI / cathode degradation. |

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
| SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223210_0 | Voltage curve flattens steeply during 921 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0326 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223210_1 | Across 921 steps of sustained ~4.000 A load, temperature shifted by -7.159 C (dT/dt = -0.0078 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |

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
| CF_encoderlstm_1_1_qi0_20260605_223210_0 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223210_1 | Across 921 steps of sustained ~4.000 A load, temperature shifted by -7.159 C (dT/dt = -0.0078 C/step). Elevated heating under the same current flags grown internal dissipation. |
| CF_encoderlstm_1_1_qi0_20260605_223210_1 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223210_1 | Across 921 steps of sustained ~4.000 A load, temperature shifted by -7.159 C (dT/dt = -0.0078 C/step). Elevated heating under the same current flags grown internal dissipation. |
| CF_encoderlstm_1_1_qi0_20260605_223210_2 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223210_1 | Across 921 steps of sustained ~4.000 A load, temperature shifted by -7.159 C (dT/dt = -0.0078 C/step). Elevated heating under the same current flags grown internal dissipation. |
| CF_encoderlstm_1_1_qi0_20260605_223210_3 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223210_1 | Across 921 steps of sustained ~4.000 A load, temperature shifted by -7.159 C (dT/dt = -0.0078 C/step). Elevated heating under the same current flags grown internal dissipation. |
| CF_encoderlstm_1_1_qi0_20260605_223210_4 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223210_1 | Across 921 steps of sustained ~4.000 A load, temperature shifted by -7.159 C (dT/dt = -0.0078 C/step). Elevated heating under the same current flags grown internal dissipation. |
| CF_encoderlstm_1_1_qi0_20260605_223210_5 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223210_1 | Across 921 steps of sustained ~4.000 A load, temperature shifted by -7.159 C (dT/dt = -0.0078 C/step). Elevated heating under the same current flags grown internal dissipation. |
| CF_encoderlstm_1_1_qi0_20260605_223210_6 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223210_1 | Across 921 steps of sustained ~4.000 A load, temperature shifted by -7.159 C (dT/dt = -0.0078 C/step). Elevated heating under the same current flags grown internal dissipation. |
| CF_encoderlstm_1_1_qi0_20260605_223210_7 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223210_1 | Across 921 steps of sustained ~4.000 A load, temperature shifted by -7.159 C (dT/dt = -0.0078 C/step). Elevated heating under the same current flags grown internal dissipation. |
| CF_encoderlstm_1_1_qi0_20260605_223210_8 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223210_1 | Across 921 steps of sustained ~4.000 A load, temperature shifted by -7.159 C (dT/dt = -0.0078 C/step). Elevated heating under the same current flags grown internal dissipation. |
| CF_encoderlstm_1_1_qi0_20260605_223210_9 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223210_1 | Across 921 steps of sustained ~4.000 A load, temperature shifted by -7.159 C (dT/dt = -0.0078 C/step). Elevated heating under the same current flags grown internal dissipation. |
| CF_encoderlstm_1_1_qi0_20260605_223210_10 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223210_1 | Across 921 steps of sustained ~4.000 A load, temperature shifted by -7.159 C (dT/dt = -0.0078 C/step). Elevated heating under the same current flags grown internal dissipation. |
| CF_encoderlstm_1_1_qi0_20260605_223210_11 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223210_1 | Across 921 steps of sustained ~4.000 A load, temperature shifted by -7.159 C (dT/dt = -0.0078 C/step). Elevated heating under the same current flags grown internal dissipation. |
| CF_encoderlstm_1_1_qi0_20260605_223210_12 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223210_1 | Across 921 steps of sustained ~4.000 A load, temperature shifted by -7.159 C (dT/dt = -0.0078 C/step). Elevated heating under the same current flags grown internal dissipation. |
| CF_encoderlstm_1_1_qi0_20260605_223210_13 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223210_1 | Across 921 steps of sustained ~4.000 A load, temperature shifted by -7.159 C (dT/dt = -0.0078 C/step). Elevated heating under the same current flags grown internal dissipation. |
| CF_encoderlstm_1_1_qi0_20260605_223210_14 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223210_1 | Across 921 steps of sustained ~4.000 A load, temperature shifted by -7.159 C (dT/dt = -0.0078 C/step). Elevated heating under the same current flags grown internal dissipation. |
| CF_encoderlstm_1_1_qi0_20260605_223210_15 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223210_1 | Across 921 steps of sustained ~4.000 A load, temperature shifted by -7.159 C (dT/dt = -0.0078 C/step). Elevated heating under the same current flags grown internal dissipation. |
| CF_encoderlstm_1_1_qi0_20260605_223210_16 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223210_1 | Across 921 steps of sustained ~4.000 A load, temperature shifted by -7.159 C (dT/dt = -0.0078 C/step). Elevated heating under the same current flags grown internal dissipation. |
| CF_encoderlstm_1_1_qi0_20260605_223210_17 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223210_1 | Across 921 steps of sustained ~4.000 A load, temperature shifted by -7.159 C (dT/dt = -0.0078 C/step). Elevated heating under the same current flags grown internal dissipation. |
| CF_encoderlstm_1_1_qi0_20260605_223210_18 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223210_1 | Across 921 steps of sustained ~4.000 A load, temperature shifted by -7.159 C (dT/dt = -0.0078 C/step). Elevated heating under the same current flags grown internal dissipation. |
| CF_encoderlstm_1_1_qi0_20260605_223210_19 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223210_1 | Across 921 steps of sustained ~4.000 A load, temperature shifted by -7.159 C (dT/dt = -0.0078 C/step). Elevated heating under the same current flags grown internal dissipation. |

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
| SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223210_0 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0326 V/step, mean = 0.0009 V/step over 921 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223210_0 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0326 V/step, mean = 0.0009 V/step over 921 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223210_1 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -7.159 C, dT/dt = -0.0078 C/step over 921 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |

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
| CF_encoderlstm_1_1_qi0_20260605_223210_0 | SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_0_0 | Voltage curve flattens steeply during 921 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0355 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_1_1_qi0_20260605_223210_0 | SOHInternalResistanceGrowthEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_0_1 | At 1 current step transition(s) the cell's effective dV/dI sat at a median of 0.7022 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell. | high | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth |
| CF_encoderlstm_1_1_qi0_20260605_223210_1 | SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_1_0 | Voltage curve flattens steeply during 921 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0325 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_1_1_qi0_20260605_223210_1 | SOHInternalResistanceGrowthEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_1_1 | At 1 current step transition(s) the cell's effective dV/dI sat at a median of 0.7023 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell. | high | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth |
| CF_encoderlstm_1_1_qi0_20260605_223210_2 | SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_2_0 | Voltage curve flattens steeply during 921 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0323 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_1_1_qi0_20260605_223210_2 | SOHInternalResistanceGrowthEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_2_1 | At 1 current step transition(s) the cell's effective dV/dI sat at a median of 0.6241 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell. | high | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth |
| CF_encoderlstm_1_1_qi0_20260605_223210_3 | SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_3_0 | Voltage curve flattens steeply during 921 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0292 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_1_1_qi0_20260605_223210_3 | SOHInternalResistanceGrowthEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_3_1 | At 1 current step transition(s) the cell's effective dV/dI sat at a median of 0.6241 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell. | high | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth |
| CF_encoderlstm_1_1_qi0_20260605_223210_4 | SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_4_0 | Voltage curve flattens steeply during 921 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0317 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_1_1_qi0_20260605_223210_4 | SOHInternalResistanceGrowthEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_4_1 | At 1 current step transition(s) the cell's effective dV/dI sat at a median of 0.6242 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell. | high | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth |
| CF_encoderlstm_1_1_qi0_20260605_223210_5 | SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_5_0 | Voltage curve flattens steeply during 921 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0317 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_1_1_qi0_20260605_223210_5 | SOHInternalResistanceGrowthEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_5_1 | At 1 current step transition(s) the cell's effective dV/dI sat at a median of 0.6240 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell. | high | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth |
| CF_encoderlstm_1_1_qi0_20260605_223210_6 | SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_6_0 | Voltage curve flattens steeply during 921 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0308 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_1_1_qi0_20260605_223210_6 | SOHInternalResistanceGrowthEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_6_1 | At 1 current step transition(s) the cell's effective dV/dI sat at a median of 0.6241 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell. | high | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth |
| CF_encoderlstm_1_1_qi0_20260605_223210_7 | SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_7_0 | Voltage curve flattens steeply during 921 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0350 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_1_1_qi0_20260605_223210_7 | SOHInternalResistanceGrowthEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_7_1 | At 1 current step transition(s) the cell's effective dV/dI sat at a median of 0.6242 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell. | high | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth |
| CF_encoderlstm_1_1_qi0_20260605_223210_8 | SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_8_0 | Voltage curve flattens steeply during 921 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0325 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_1_1_qi0_20260605_223210_8 | SOHInternalResistanceGrowthEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_8_1 | At 1 current step transition(s) the cell's effective dV/dI sat at a median of 0.6241 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell. | high | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth |
| CF_encoderlstm_1_1_qi0_20260605_223210_9 | SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_9_0 | Voltage curve flattens steeply during 921 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0351 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_1_1_qi0_20260605_223210_9 | SOHInternalResistanceGrowthEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_9_1 | At 1 current step transition(s) the cell's effective dV/dI sat at a median of 0.7020 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell. | high | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth |
| CF_encoderlstm_1_1_qi0_20260605_223210_10 | SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_10_0 | Voltage curve flattens steeply during 921 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0377 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_1_1_qi0_20260605_223210_10 | SOHInternalResistanceGrowthEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_10_1 | At 1 current step transition(s) the cell's effective dV/dI sat at a median of 0.7019 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell. | high | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth |
| CF_encoderlstm_1_1_qi0_20260605_223210_11 | SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_11_0 | Voltage curve flattens steeply during 921 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0308 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_1_1_qi0_20260605_223210_11 | SOHInternalResistanceGrowthEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_11_1 | At 1 current step transition(s) the cell's effective dV/dI sat at a median of 0.6241 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell. | high | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth |
| CF_encoderlstm_1_1_qi0_20260605_223210_12 | SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_12_0 | Voltage curve flattens steeply during 921 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0318 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_1_1_qi0_20260605_223210_12 | SOHInternalResistanceGrowthEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_12_1 | At 1 current step transition(s) the cell's effective dV/dI sat at a median of 0.6241 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell. | high | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth |
| CF_encoderlstm_1_1_qi0_20260605_223210_13 | SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_13_0 | Voltage curve flattens steeply during 921 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0336 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_1_1_qi0_20260605_223210_13 | SOHInternalResistanceGrowthEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_13_1 | At 1 current step transition(s) the cell's effective dV/dI sat at a median of 0.6242 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell. | high | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth |
| CF_encoderlstm_1_1_qi0_20260605_223210_14 | SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_14_0 | Voltage curve flattens steeply during 921 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0315 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_1_1_qi0_20260605_223210_14 | SOHInternalResistanceGrowthEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_14_1 | At 1 current step transition(s) the cell's effective dV/dI sat at a median of 0.6241 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell. | high | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth |
| CF_encoderlstm_1_1_qi0_20260605_223210_15 | SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_15_0 | Voltage curve flattens steeply during 921 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0315 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_1_1_qi0_20260605_223210_15 | SOHInternalResistanceGrowthEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_15_1 | At 1 current step transition(s) the cell's effective dV/dI sat at a median of 0.6241 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell. | high | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth |
| CF_encoderlstm_1_1_qi0_20260605_223210_16 | SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_16_0 | Voltage curve flattens steeply during 921 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0307 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_1_1_qi0_20260605_223210_16 | SOHInternalResistanceGrowthEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_16_1 | At 1 current step transition(s) the cell's effective dV/dI sat at a median of 0.6242 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell. | high | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth |
| CF_encoderlstm_1_1_qi0_20260605_223210_17 | SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_17_0 | Voltage curve flattens steeply during 921 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0318 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_1_1_qi0_20260605_223210_17 | SOHInternalResistanceGrowthEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_17_1 | At 1 current step transition(s) the cell's effective dV/dI sat at a median of 0.6241 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell. | high | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth |
| CF_encoderlstm_1_1_qi0_20260605_223210_18 | SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_18_0 | Voltage curve flattens steeply during 921 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0344 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_1_1_qi0_20260605_223210_18 | SOHInternalResistanceGrowthEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_18_1 | At 1 current step transition(s) the cell's effective dV/dI sat at a median of 0.6242 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell. | high | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth |
| CF_encoderlstm_1_1_qi0_20260605_223210_19 | SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_19_0 | Voltage curve flattens steeply during 921 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0330 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_1_1_qi0_20260605_223210_19 | SOHInternalResistanceGrowthEpisode_encoderlstm_1_1_qi0_20260605_223210_CF_encoderlstm_1_1_qi0_20260605_223210_19_1 | At 1 current step transition(s) the cell's effective dV/dI sat at a median of 0.6242 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell. | high | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth |

---

## 7. Artefacts

- OWL graph: `encoderlstm_1_1_qi0_20260605_223210_graph.owl`
- JSON context: `encoderlstm_1_1_qi0_20260605_223210_graph.json`
- This summary: `encoderlstm_1_1_qi0_20260605_223210_summary.md`

_Source ontology_: `E:\Counterfactual-explanation\Data\Ontologies\Energetic\battery_xai_ontology.owl`
