# SOH Knowledge Graph Result

- **Use case**: `battery_soh`
- **Method**: `nsga2`
- **Model**: SOH ENCODERLSTM Model (1_1)
- **Direction**: greater (CF aims to increase SOH)
- **Run id**: `encoderlstm_1_1_qi0_20260605_223203`
- **Generated**: 2026-06-05T22:32:05.209046

## 1. Cell under investigation

- **Name**: A123 LFP 18650 (300749-006)
- **Part number**: 300749-006
- **Individual**: `Cell_A123_LFP_18650__300749_006__encoderlstm_1_1_qi0_20260605_223203`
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

The counterfactual generator (`nsga2`) was asked to find inputs whose predicted SOH would be **greater** than this baseline.

## 4. What happened to this cell (observable phenomena)

We track a small, scientifically-grounded set of phenomena that can be detected directly from the I / V / T traces of this single window. For **SOH** the catalogue is: polarization-driven voltage curve shift, internal resistance growth, capacity fade via shortened CC phase, and temperature rise under load. Each carries an observability rule, a mitigation hint and the citations that ground it.

**2 observable phenomenon event(s)** were detected. Each is materialised as an `OperatingEpisode` individual in the KG and linked to the underlying `BatteryPhenomenon` it instantiates.

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223203_0`, severity = `high`)
  - When: timesteps 0-920 (921 steps)
  - Magnitude: 0.0326 V/step
  - Narrative: Voltage curve flattens steeply during 921 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0326 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0326 V/step, mean = 0.0009 V/step over 921 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223203_1`, severity = `high`)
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

### CF_encoderlstm_1_1_qi0_20260605_223203_0

- **Predicted SOH**: 0.8941 (delta = +0.0179 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.4560 | 1.6338 | 4.0002 | 3.5300 | -0.0000 | -0.4194 | -0.8223 | - |
| Voltage | V | 2.0785 | 2.2029 | 3.5933 | 3.5933 | -0.0000 | 0.3222 | +0.1244 | + |
| Temperature | C | 30.5345 | 31.3267 | 55.7551 | 50.6314 | 0.0000 | 7.6829 | +0.7922 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Peak temperature lowered 55.76 C -> 50.63 C (-5.12 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever.
  - Aggregate shift: 55.7551 -> 50.6314 (delta = -5.1237)
- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current lowered 4.00 A -> 3.53 A (-0.47 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) — an SOH-recovery lever.
  - Aggregate shift: 4.0002 -> 3.5300 (delta = -0.4701)

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_0_0`, severity = `high`)
  - When: timesteps 0-928 (929 steps)
  - Magnitude: 3.2711 V/step
  - Narrative: Voltage curve flattens steeply during 929 steps of sustained ~1.791 A: |dV/dt| peaks at 3.2711 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 3.2711 V/step, mean = 0.0044 V/step over 929 sustained steps at |I| ~ 1.791 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_0_1`, severity = `high`)
  - When: timesteps 0-926 (927 steps)
  - Magnitude: -42.8137 C
  - Narrative: Across 927 steps of sustained ~1.795 A load, temperature shifted by -42.814 C (dT/dt = -0.0462 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -42.814 C, dT/dt = -0.0462 C/step over 927 steps at |I| ~ 1.795 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_1_1_qi0_20260605_223203_1

- **Predicted SOH**: 0.8933 (delta = +0.0172 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.4560 | 1.6337 | 4.0002 | 3.5300 | -0.0000 | -0.4195 | -0.8223 | - |
| Voltage | V | 2.0785 | 2.2029 | 3.5933 | 3.5933 | -0.0000 | 0.3222 | +0.1244 | + |
| Temperature | C | 30.5345 | 31.8852 | 55.7551 | 51.9311 | 0.0000 | 7.6829 | +1.3507 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Peak temperature lowered 55.76 C -> 51.93 C (-3.82 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever.
  - Aggregate shift: 55.7551 -> 51.9311 (delta = -3.8240)
- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current lowered 4.00 A -> 3.53 A (-0.47 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) — an SOH-recovery lever.
  - Aggregate shift: 4.0002 -> 3.5300 (delta = -0.4702)

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_1_0`, severity = `high`)
  - When: timesteps 0-928 (929 steps)
  - Magnitude: 3.2711 V/step
  - Narrative: Voltage curve flattens steeply during 929 steps of sustained ~1.791 A: |dV/dt| peaks at 3.2711 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 3.2711 V/step, mean = 0.0044 V/step over 929 sustained steps at |I| ~ 1.791 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_1_1`, severity = `high`)
  - When: timesteps 0-926 (927 steps)
  - Magnitude: -44.2056 C
  - Narrative: Across 927 steps of sustained ~1.795 A load, temperature shifted by -44.206 C (dT/dt = -0.0477 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -44.206 C, dT/dt = -0.0477 C/step over 927 steps at |I| ~ 1.795 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_1_1_qi0_20260605_223203_2

- **Predicted SOH**: 0.8933 (delta = +0.0172 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.4560 | 1.6340 | 4.0002 | 3.5303 | -0.0000 | -0.4192 | -0.8221 | - |
| Voltage | V | 2.0785 | 2.2029 | 3.5933 | 3.5933 | -0.0000 | 0.3222 | +0.1244 | + |
| Temperature | C | 30.5345 | 31.8703 | 55.7551 | 51.8929 | 0.0000 | 7.6829 | +1.3358 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Peak temperature lowered 55.76 C -> 51.89 C (-3.86 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever.
  - Aggregate shift: 55.7551 -> 51.8929 (delta = -3.8621)
- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current lowered 4.00 A -> 3.53 A (-0.47 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) — an SOH-recovery lever.
  - Aggregate shift: 4.0002 -> 3.5303 (delta = -0.4699)

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_2_0`, severity = `high`)
  - When: timesteps 0-928 (929 steps)
  - Magnitude: 3.2711 V/step
  - Narrative: Voltage curve flattens steeply during 929 steps of sustained ~1.792 A: |dV/dt| peaks at 3.2711 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 3.2711 V/step, mean = 0.0044 V/step over 929 sustained steps at |I| ~ 1.792 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_2_1`, severity = `high`)
  - When: timesteps 0-926 (927 steps)
  - Magnitude: -44.1675 C
  - Narrative: Across 927 steps of sustained ~1.795 A load, temperature shifted by -44.167 C (dT/dt = -0.0477 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -44.167 C, dT/dt = -0.0477 C/step over 927 steps at |I| ~ 1.795 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_1_1_qi0_20260605_223203_3

- **Predicted SOH**: 0.8933 (delta = +0.0172 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.4560 | 1.6340 | 4.0002 | 3.5303 | -0.0000 | -0.4192 | -0.8221 | - |
| Voltage | V | 2.0785 | 2.2029 | 3.5933 | 3.5933 | -0.0000 | 0.3222 | +0.1244 | + |
| Temperature | C | 30.5345 | 31.8708 | 55.7551 | 51.9059 | 0.0000 | 7.6829 | +1.3363 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Peak temperature lowered 55.76 C -> 51.91 C (-3.85 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever.
  - Aggregate shift: 55.7551 -> 51.9059 (delta = -3.8492)
- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current lowered 4.00 A -> 3.53 A (-0.47 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) — an SOH-recovery lever.
  - Aggregate shift: 4.0002 -> 3.5303 (delta = -0.4699)

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_3_0`, severity = `high`)
  - When: timesteps 0-928 (929 steps)
  - Magnitude: 3.2711 V/step
  - Narrative: Voltage curve flattens steeply during 929 steps of sustained ~1.792 A: |dV/dt| peaks at 3.2711 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 3.2711 V/step, mean = 0.0044 V/step over 929 sustained steps at |I| ~ 1.792 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_3_1`, severity = `high`)
  - When: timesteps 0-926 (927 steps)
  - Magnitude: -44.1805 C
  - Narrative: Across 927 steps of sustained ~1.795 A load, temperature shifted by -44.181 C (dT/dt = -0.0477 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -44.181 C, dT/dt = -0.0477 C/step over 927 steps at |I| ~ 1.795 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_1_1_qi0_20260605_223203_4

- **Predicted SOH**: 0.8933 (delta = +0.0172 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.4560 | 1.6336 | 4.0002 | 3.5299 | -0.0000 | -0.4196 | -0.8224 | - |
| Voltage | V | 2.0785 | 2.2029 | 3.5933 | 3.5933 | -0.0000 | 0.3222 | +0.1244 | + |
| Temperature | C | 30.5345 | 31.8716 | 55.7551 | 51.9766 | 0.0000 | 7.6829 | +1.3371 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Peak temperature lowered 55.76 C -> 51.98 C (-3.78 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever.
  - Aggregate shift: 55.7551 -> 51.9766 (delta = -3.7785)
- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current lowered 4.00 A -> 3.53 A (-0.47 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) — an SOH-recovery lever.
  - Aggregate shift: 4.0002 -> 3.5299 (delta = -0.4703)

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_4_0`, severity = `high`)
  - When: timesteps 0-928 (929 steps)
  - Magnitude: 3.2711 V/step
  - Narrative: Voltage curve flattens steeply during 929 steps of sustained ~1.791 A: |dV/dt| peaks at 3.2711 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 3.2711 V/step, mean = 0.0044 V/step over 929 sustained steps at |I| ~ 1.791 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_4_1`, severity = `high`)
  - When: timesteps 0-926 (927 steps)
  - Magnitude: -44.2513 C
  - Narrative: Across 927 steps of sustained ~1.795 A load, temperature shifted by -44.251 C (dT/dt = -0.0478 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -44.251 C, dT/dt = -0.0478 C/step over 927 steps at |I| ~ 1.795 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_1_1_qi0_20260605_223203_5

- **Predicted SOH**: 0.8933 (delta = +0.0172 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.4560 | 1.6337 | 4.0002 | 3.5299 | -0.0000 | -0.4196 | -0.8224 | - |
| Voltage | V | 2.0785 | 2.2029 | 3.5933 | 3.5933 | -0.0000 | 0.3222 | +0.1244 | + |
| Temperature | C | 30.5345 | 31.8574 | 55.7551 | 51.9192 | 0.0000 | 7.6829 | +1.3229 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Peak temperature lowered 55.76 C -> 51.92 C (-3.84 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever.
  - Aggregate shift: 55.7551 -> 51.9192 (delta = -3.8359)
- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current lowered 4.00 A -> 3.53 A (-0.47 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) — an SOH-recovery lever.
  - Aggregate shift: 4.0002 -> 3.5299 (delta = -0.4703)

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_5_0`, severity = `high`)
  - When: timesteps 0-928 (929 steps)
  - Magnitude: 3.2711 V/step
  - Narrative: Voltage curve flattens steeply during 929 steps of sustained ~1.791 A: |dV/dt| peaks at 3.2711 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 3.2711 V/step, mean = 0.0044 V/step over 929 sustained steps at |I| ~ 1.791 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_5_1`, severity = `high`)
  - When: timesteps 0-926 (927 steps)
  - Magnitude: -44.1938 C
  - Narrative: Across 927 steps of sustained ~1.795 A load, temperature shifted by -44.194 C (dT/dt = -0.0477 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -44.194 C, dT/dt = -0.0477 C/step over 927 steps at |I| ~ 1.795 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_1_1_qi0_20260605_223203_6

- **Predicted SOH**: 0.8968 (delta = +0.0206 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.4560 | 1.7273 | 4.0002 | 3.5682 | -0.0000 | -0.3979 | -0.7287 | - |
| Voltage | V | 2.0785 | 2.2029 | 3.5933 | 3.5933 | -0.0000 | 0.3222 | +0.1244 | + |
| Temperature | C | 30.5345 | 31.6798 | 55.7551 | 51.8607 | 0.0000 | 7.6829 | +1.1453 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Peak temperature lowered 55.76 C -> 51.86 C (-3.89 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever.
  - Aggregate shift: 55.7551 -> 51.8607 (delta = -3.8944)
- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current lowered 4.00 A -> 3.57 A (-0.43 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) — an SOH-recovery lever.
  - Aggregate shift: 4.0002 -> 3.5682 (delta = -0.4319)

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_6_0`, severity = `high`)
  - When: timesteps 0-930 (931 steps)
  - Magnitude: 3.2711 V/step
  - Narrative: Voltage curve flattens steeply during 931 steps of sustained ~1.989 A: |dV/dt| peaks at 3.2711 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 3.2711 V/step, mean = 0.0044 V/step over 931 sustained steps at |I| ~ 1.989 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_6_1`, severity = `high`)
  - When: timesteps 0-929 (930 steps)
  - Magnitude: -43.9810 C
  - Narrative: Across 930 steps of sustained ~1.991 A load, temperature shifted by -43.981 C (dT/dt = -0.0473 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -43.981 C, dT/dt = -0.0473 C/step over 930 steps at |I| ~ 1.991 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_1_1_qi0_20260605_223203_7

- **Predicted SOH**: 0.8961 (delta = +0.0200 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.4560 | 1.7273 | 4.0002 | 3.5682 | -0.0000 | -0.3980 | -0.7287 | - |
| Voltage | V | 2.0785 | 2.2029 | 3.5933 | 3.5933 | -0.0000 | 0.3222 | +0.1244 | + |
| Temperature | C | 30.5345 | 32.0707 | 55.7551 | 52.4975 | 0.0000 | 7.6829 | +1.5362 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Peak temperature lowered 55.76 C -> 52.50 C (-3.26 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever.
  - Aggregate shift: 55.7551 -> 52.4975 (delta = -3.2576)
- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current lowered 4.00 A -> 3.57 A (-0.43 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) — an SOH-recovery lever.
  - Aggregate shift: 4.0002 -> 3.5682 (delta = -0.4320)

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_7_0`, severity = `high`)
  - When: timesteps 0-930 (931 steps)
  - Magnitude: 3.2711 V/step
  - Narrative: Voltage curve flattens steeply during 931 steps of sustained ~1.989 A: |dV/dt| peaks at 3.2711 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 3.2711 V/step, mean = 0.0044 V/step over 931 sustained steps at |I| ~ 1.989 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_7_1`, severity = `high`)
  - When: timesteps 0-929 (930 steps)
  - Magnitude: -44.7750 C
  - Narrative: Across 930 steps of sustained ~1.991 A load, temperature shifted by -44.775 C (dT/dt = -0.0482 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -44.775 C, dT/dt = -0.0482 C/step over 930 steps at |I| ~ 1.991 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_1_1_qi0_20260605_223203_8

- **Predicted SOH**: 0.8961 (delta = +0.0200 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.4560 | 1.7275 | 4.0002 | 3.5685 | -0.0000 | -0.3977 | -0.7285 | - |
| Voltage | V | 2.0785 | 2.2029 | 3.5933 | 3.5933 | -0.0000 | 0.3222 | +0.1244 | + |
| Temperature | C | 30.5345 | 32.0592 | 55.7551 | 52.4729 | 0.0000 | 7.6829 | +1.5247 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Peak temperature lowered 55.76 C -> 52.47 C (-3.28 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever.
  - Aggregate shift: 55.7551 -> 52.4729 (delta = -3.2822)
- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current lowered 4.00 A -> 3.57 A (-0.43 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) — an SOH-recovery lever.
  - Aggregate shift: 4.0002 -> 3.5685 (delta = -0.4317)

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_8_0`, severity = `high`)
  - When: timesteps 0-930 (931 steps)
  - Magnitude: 3.2711 V/step
  - Narrative: Voltage curve flattens steeply during 931 steps of sustained ~1.989 A: |dV/dt| peaks at 3.2711 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 3.2711 V/step, mean = 0.0044 V/step over 931 sustained steps at |I| ~ 1.989 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_8_1`, severity = `high`)
  - When: timesteps 0-929 (930 steps)
  - Magnitude: -44.7504 C
  - Narrative: Across 930 steps of sustained ~1.991 A load, temperature shifted by -44.750 C (dT/dt = -0.0482 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -44.750 C, dT/dt = -0.0482 C/step over 930 steps at |I| ~ 1.991 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_1_1_qi0_20260605_223203_9

- **Predicted SOH**: 0.8961 (delta = +0.0200 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.4560 | 1.7275 | 4.0002 | 3.5685 | -0.0000 | -0.3977 | -0.7285 | - |
| Voltage | V | 2.0785 | 2.2029 | 3.5933 | 3.5933 | -0.0000 | 0.3222 | +0.1244 | + |
| Temperature | C | 30.5345 | 32.0595 | 55.7551 | 52.4802 | 0.0000 | 7.6829 | +1.5250 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Peak temperature lowered 55.76 C -> 52.48 C (-3.27 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever.
  - Aggregate shift: 55.7551 -> 52.4802 (delta = -3.2749)
- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current lowered 4.00 A -> 3.57 A (-0.43 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) — an SOH-recovery lever.
  - Aggregate shift: 4.0002 -> 3.5685 (delta = -0.4317)

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_9_0`, severity = `high`)
  - When: timesteps 0-930 (931 steps)
  - Magnitude: 3.2711 V/step
  - Narrative: Voltage curve flattens steeply during 931 steps of sustained ~1.989 A: |dV/dt| peaks at 3.2711 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 3.2711 V/step, mean = 0.0044 V/step over 931 sustained steps at |I| ~ 1.989 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_9_1`, severity = `high`)
  - When: timesteps 0-929 (930 steps)
  - Magnitude: -44.7577 C
  - Narrative: Across 930 steps of sustained ~1.991 A load, temperature shifted by -44.758 C (dT/dt = -0.0482 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -44.758 C, dT/dt = -0.0482 C/step over 930 steps at |I| ~ 1.991 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_1_1_qi0_20260605_223203_10

- **Predicted SOH**: 0.8961 (delta = +0.0200 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.4560 | 1.7272 | 4.0002 | 3.5681 | -0.0000 | -0.3980 | -0.7288 | - |
| Voltage | V | 2.0785 | 2.2029 | 3.5933 | 3.5933 | -0.0000 | 0.3222 | +0.1244 | + |
| Temperature | C | 30.5345 | 32.0594 | 55.7551 | 52.5262 | 0.0000 | 7.6829 | +1.5249 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Peak temperature lowered 55.76 C -> 52.53 C (-3.23 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever.
  - Aggregate shift: 55.7551 -> 52.5262 (delta = -3.2289)
- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current lowered 4.00 A -> 3.57 A (-0.43 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) — an SOH-recovery lever.
  - Aggregate shift: 4.0002 -> 3.5681 (delta = -0.4321)

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_10_0`, severity = `high`)
  - When: timesteps 0-930 (931 steps)
  - Magnitude: 3.2711 V/step
  - Narrative: Voltage curve flattens steeply during 931 steps of sustained ~1.989 A: |dV/dt| peaks at 3.2711 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 3.2711 V/step, mean = 0.0044 V/step over 931 sustained steps at |I| ~ 1.989 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_10_1`, severity = `high`)
  - When: timesteps 0-929 (930 steps)
  - Magnitude: -44.8037 C
  - Narrative: Across 930 steps of sustained ~1.991 A load, temperature shifted by -44.804 C (dT/dt = -0.0482 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -44.804 C, dT/dt = -0.0482 C/step over 930 steps at |I| ~ 1.991 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_1_1_qi0_20260605_223203_11

- **Predicted SOH**: 0.8961 (delta = +0.0200 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.4560 | 1.7273 | 4.0002 | 3.5681 | -0.0000 | -0.3980 | -0.7288 | - |
| Voltage | V | 2.0785 | 2.2029 | 3.5933 | 3.5933 | -0.0000 | 0.3222 | +0.1244 | + |
| Temperature | C | 30.5345 | 32.0487 | 55.7551 | 52.4890 | 0.0000 | 7.6829 | +1.5142 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Peak temperature lowered 55.76 C -> 52.49 C (-3.27 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever.
  - Aggregate shift: 55.7551 -> 52.4890 (delta = -3.2660)
- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current lowered 4.00 A -> 3.57 A (-0.43 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) — an SOH-recovery lever.
  - Aggregate shift: 4.0002 -> 3.5681 (delta = -0.4320)

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_11_0`, severity = `high`)
  - When: timesteps 0-930 (931 steps)
  - Magnitude: 3.2711 V/step
  - Narrative: Voltage curve flattens steeply during 931 steps of sustained ~1.989 A: |dV/dt| peaks at 3.2711 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 3.2711 V/step, mean = 0.0044 V/step over 931 sustained steps at |I| ~ 1.989 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_11_1`, severity = `high`)
  - When: timesteps 0-929 (930 steps)
  - Magnitude: -44.7666 C
  - Narrative: Across 930 steps of sustained ~1.991 A load, temperature shifted by -44.767 C (dT/dt = -0.0482 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -44.767 C, dT/dt = -0.0482 C/step over 930 steps at |I| ~ 1.991 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_1_1_qi0_20260605_223203_12

- **Predicted SOH**: 0.8987 (delta = +0.0225 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.4560 | 1.7974 | 4.0002 | 3.5984 | -0.0000 | -0.3752 | -0.6587 | - |
| Voltage | V | 2.0785 | 2.2029 | 3.5933 | 3.5933 | -0.0000 | 0.3222 | +0.1244 | + |
| Temperature | C | 30.5345 | 31.9157 | 55.7551 | 52.3931 | 0.0000 | 7.6829 | +1.3812 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Peak temperature lowered 55.76 C -> 52.39 C (-3.36 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever.
  - Aggregate shift: 55.7551 -> 52.3931 (delta = -3.3620)
- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current lowered 4.00 A -> 3.60 A (-0.40 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) — an SOH-recovery lever.
  - Aggregate shift: 4.0002 -> 3.5984 (delta = -0.4018)

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_12_0`, severity = `high`)
  - When: timesteps 0-932 (933 steps)
  - Magnitude: 3.2711 V/step
  - Narrative: Voltage curve flattens steeply during 933 steps of sustained ~2.139 A: |dV/dt| peaks at 3.2711 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 3.2711 V/step, mean = 0.0044 V/step over 933 sustained steps at |I| ~ 2.139 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_12_1`, severity = `high`)
  - When: timesteps 0-930 (931 steps)
  - Magnitude: -44.5967 C
  - Narrative: Across 931 steps of sustained ~2.143 A load, temperature shifted by -44.597 C (dT/dt = -0.0480 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -44.597 C, dT/dt = -0.0480 C/step over 931 steps at |I| ~ 2.143 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_1_1_qi0_20260605_223203_13

- **Predicted SOH**: 0.8981 (delta = +0.0219 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.4560 | 1.7974 | 4.0002 | 3.5984 | -0.0000 | -0.3752 | -0.6587 | - |
| Voltage | V | 2.0785 | 2.2029 | 3.5933 | 3.5933 | -0.0000 | 0.3222 | +0.1244 | + |
| Temperature | C | 30.5345 | 32.2131 | 55.7551 | 52.8610 | 0.0000 | 7.6829 | +1.6786 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Peak temperature lowered 55.76 C -> 52.86 C (-2.89 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever.
  - Aggregate shift: 55.7551 -> 52.8610 (delta = -2.8941)
- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current lowered 4.00 A -> 3.60 A (-0.40 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) — an SOH-recovery lever.
  - Aggregate shift: 4.0002 -> 3.5984 (delta = -0.4018)

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_13_0`, severity = `high`)
  - When: timesteps 0-932 (933 steps)
  - Magnitude: 3.2711 V/step
  - Narrative: Voltage curve flattens steeply during 933 steps of sustained ~2.139 A: |dV/dt| peaks at 3.2711 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 3.2711 V/step, mean = 0.0044 V/step over 933 sustained steps at |I| ~ 2.139 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_13_1`, severity = `high`)
  - When: timesteps 0-930 (931 steps)
  - Magnitude: -45.1396 C
  - Narrative: Across 931 steps of sustained ~2.143 A load, temperature shifted by -45.140 C (dT/dt = -0.0485 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -45.140 C, dT/dt = -0.0485 C/step over 931 steps at |I| ~ 2.143 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_1_1_qi0_20260605_223203_14

- **Predicted SOH**: 0.8981 (delta = +0.0219 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.4560 | 1.7975 | 4.0002 | 3.5986 | -0.0000 | -0.3750 | -0.6585 | - |
| Voltage | V | 2.0785 | 2.2029 | 3.5933 | 3.5933 | -0.0000 | 0.3222 | +0.1244 | + |
| Temperature | C | 30.5345 | 32.2041 | 55.7551 | 52.8480 | 0.0000 | 7.6829 | +1.6696 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Peak temperature lowered 55.76 C -> 52.85 C (-2.91 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever.
  - Aggregate shift: 55.7551 -> 52.8480 (delta = -2.9071)
- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current lowered 4.00 A -> 3.60 A (-0.40 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) — an SOH-recovery lever.
  - Aggregate shift: 4.0002 -> 3.5986 (delta = -0.4016)

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_14_0`, severity = `high`)
  - When: timesteps 0-932 (933 steps)
  - Magnitude: 3.2711 V/step
  - Narrative: Voltage curve flattens steeply during 933 steps of sustained ~2.139 A: |dV/dt| peaks at 3.2711 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 3.2711 V/step, mean = 0.0044 V/step over 933 sustained steps at |I| ~ 2.139 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_14_1`, severity = `high`)
  - When: timesteps 0-930 (931 steps)
  - Magnitude: -45.1266 C
  - Narrative: Across 931 steps of sustained ~2.143 A load, temperature shifted by -45.127 C (dT/dt = -0.0485 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -45.127 C, dT/dt = -0.0485 C/step over 931 steps at |I| ~ 2.143 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_1_1_qi0_20260605_223203_15

- **Predicted SOH**: 0.8981 (delta = +0.0219 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.4560 | 1.7973 | 4.0002 | 3.5983 | -0.0000 | -0.3753 | -0.6588 | - |
| Voltage | V | 2.0785 | 2.2029 | 3.5933 | 3.5933 | -0.0000 | 0.3222 | +0.1244 | + |
| Temperature | C | 30.5345 | 32.2036 | 55.7551 | 52.8813 | 0.0000 | 7.6829 | +1.6691 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Peak temperature lowered 55.76 C -> 52.88 C (-2.87 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever.
  - Aggregate shift: 55.7551 -> 52.8813 (delta = -2.8737)
- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current lowered 4.00 A -> 3.60 A (-0.40 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) — an SOH-recovery lever.
  - Aggregate shift: 4.0002 -> 3.5983 (delta = -0.4019)

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_15_0`, severity = `high`)
  - When: timesteps 0-932 (933 steps)
  - Magnitude: 3.2711 V/step
  - Narrative: Voltage curve flattens steeply during 933 steps of sustained ~2.139 A: |dV/dt| peaks at 3.2711 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 3.2711 V/step, mean = 0.0044 V/step over 933 sustained steps at |I| ~ 2.139 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_15_1`, severity = `high`)
  - When: timesteps 0-930 (931 steps)
  - Magnitude: -45.1600 C
  - Narrative: Across 931 steps of sustained ~2.143 A load, temperature shifted by -45.160 C (dT/dt = -0.0486 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -45.160 C, dT/dt = -0.0486 C/step over 931 steps at |I| ~ 2.143 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_1_1_qi0_20260605_223203_16

- **Predicted SOH**: 0.8981 (delta = +0.0220 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.4560 | 1.7973 | 4.0002 | 3.5983 | -0.0000 | -0.3753 | -0.6587 | - |
| Voltage | V | 2.0785 | 2.2029 | 3.5933 | 3.5933 | -0.0000 | 0.3222 | +0.1244 | + |
| Temperature | C | 30.5345 | 32.1951 | 55.7551 | 52.8545 | 0.0000 | 7.6829 | +1.6606 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Peak temperature lowered 55.76 C -> 52.85 C (-2.90 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever.
  - Aggregate shift: 55.7551 -> 52.8545 (delta = -2.9005)
- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current lowered 4.00 A -> 3.60 A (-0.40 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) — an SOH-recovery lever.
  - Aggregate shift: 4.0002 -> 3.5983 (delta = -0.4019)

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_16_0`, severity = `high`)
  - When: timesteps 0-932 (933 steps)
  - Magnitude: 3.2711 V/step
  - Narrative: Voltage curve flattens steeply during 933 steps of sustained ~2.139 A: |dV/dt| peaks at 3.2711 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 3.2711 V/step, mean = 0.0044 V/step over 933 sustained steps at |I| ~ 2.139 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_16_1`, severity = `high`)
  - When: timesteps 0-930 (931 steps)
  - Magnitude: -45.1332 C
  - Narrative: Across 931 steps of sustained ~2.143 A load, temperature shifted by -45.133 C (dT/dt = -0.0485 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -45.133 C, dT/dt = -0.0485 C/step over 931 steps at |I| ~ 2.143 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_1_1_qi0_20260605_223203_17

- **Predicted SOH**: 0.8999 (delta = +0.0238 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.4560 | 1.8521 | 4.0002 | 3.6238 | -0.0000 | -0.3542 | -0.6040 | - |
| Voltage | V | 2.0785 | 2.2029 | 3.5933 | 3.5933 | -0.0000 | 0.3222 | +0.1244 | + |
| Temperature | C | 30.5345 | 32.0902 | 55.7551 | 52.7140 | 0.0000 | 7.6829 | +1.5557 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Peak temperature lowered 55.76 C -> 52.71 C (-3.04 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever.
  - Aggregate shift: 55.7551 -> 52.7140 (delta = -3.0410)
- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current lowered 4.00 A -> 3.62 A (-0.38 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) — an SOH-recovery lever.
  - Aggregate shift: 4.0002 -> 3.6238 (delta = -0.3764)

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_17_0`, severity = `high`)
  - When: timesteps 0-934 (935 steps)
  - Magnitude: 3.2711 V/step
  - Narrative: Voltage curve flattens steeply during 935 steps of sustained ~2.257 A: |dV/dt| peaks at 3.2711 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 3.2711 V/step, mean = 0.0044 V/step over 935 sustained steps at |I| ~ 2.257 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_17_1`, severity = `high`)
  - When: timesteps 0-931 (932 steps)
  - Magnitude: -44.9938 C
  - Narrative: Across 932 steps of sustained ~2.264 A load, temperature shifted by -44.994 C (dT/dt = -0.0483 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -44.994 C, dT/dt = -0.0483 C/step over 932 steps at |I| ~ 2.264 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_1_1_qi0_20260605_223203_18

- **Predicted SOH**: 0.8996 (delta = +0.0235 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.4560 | 1.8521 | 4.0002 | 3.6237 | -0.0000 | -0.3543 | -0.6040 | - |
| Voltage | V | 2.0785 | 2.2029 | 3.5933 | 3.5933 | -0.0000 | 0.3222 | +0.1244 | + |
| Temperature | C | 30.5345 | 32.3278 | 55.7551 | 53.1209 | 0.0000 | 7.6829 | +1.7933 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Peak temperature lowered 55.76 C -> 53.12 C (-2.63 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever.
  - Aggregate shift: 55.7551 -> 53.1209 (delta = -2.6341)
- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current lowered 4.00 A -> 3.62 A (-0.38 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) — an SOH-recovery lever.
  - Aggregate shift: 4.0002 -> 3.6237 (delta = -0.3764)

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_18_0`, severity = `high`)
  - When: timesteps 0-934 (935 steps)
  - Magnitude: 3.2711 V/step
  - Narrative: Voltage curve flattens steeply during 935 steps of sustained ~2.257 A: |dV/dt| peaks at 3.2711 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 3.2711 V/step, mean = 0.0044 V/step over 935 sustained steps at |I| ~ 2.257 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_18_1`, severity = `high`)
  - When: timesteps 0-931 (932 steps)
  - Magnitude: -45.4001 C
  - Narrative: Across 932 steps of sustained ~2.264 A load, temperature shifted by -45.400 C (dT/dt = -0.0488 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -45.400 C, dT/dt = -0.0488 C/step over 932 steps at |I| ~ 2.264 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_1_1_qi0_20260605_223203_19

- **Predicted SOH**: 0.8996 (delta = +0.0235 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.4560 | 1.8522 | 4.0002 | 3.6240 | -0.0000 | -0.3540 | -0.6038 | - |
| Voltage | V | 2.0785 | 2.2029 | 3.5933 | 3.5933 | -0.0000 | 0.3222 | +0.1244 | + |
| Temperature | C | 30.5345 | 32.3202 | 55.7551 | 53.1106 | 0.0000 | 7.6829 | +1.7857 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Peak temperature lowered 55.76 C -> 53.11 C (-2.64 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever.
  - Aggregate shift: 55.7551 -> 53.1106 (delta = -2.6444)
- **Lithium Plating** (`Phenomenon_LithiumPlating`)
  - Evidence: Peak charge current lowered 4.00 A -> 3.62 A (-0.38 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) — an SOH-recovery lever.
  - Aggregate shift: 4.0002 -> 3.6240 (delta = -0.3762)

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_19_0`, severity = `high`)
  - When: timesteps 0-934 (935 steps)
  - Magnitude: 3.2711 V/step
  - Narrative: Voltage curve flattens steeply during 935 steps of sustained ~2.257 A: |dV/dt| peaks at 3.2711 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 3.2711 V/step, mean = 0.0044 V/step over 935 sustained steps at |I| ~ 2.257 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_19_1`, severity = `high`)
  - When: timesteps 0-931 (932 steps)
  - Magnitude: -45.3898 C
  - Narrative: Across 932 steps of sustained ~2.264 A load, temperature shifted by -45.390 C (dT/dt = -0.0488 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -45.390 C, dT/dt = -0.0488 C/step over 932 steps at |I| ~ 2.264 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load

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
| Cell_A123_LFP_18650__300749_006__encoderlstm_1_1_qi0_20260605_223203 | Spec_A123_LFP_18650__300749_006__encoderlstm_1_1_qi0_20260605_223203 | 3.3000 | 1.2000 | 3.6500 | 1.9500 |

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
| CF_encoderlstm_1_1_qi0_20260605_223203_0 | 0.8761 | 0.8941 | SOH |
| CF_encoderlstm_1_1_qi0_20260605_223203_1 | 0.8761 | 0.8933 | SOH |
| CF_encoderlstm_1_1_qi0_20260605_223203_2 | 0.8761 | 0.8933 | SOH |
| CF_encoderlstm_1_1_qi0_20260605_223203_3 | 0.8761 | 0.8933 | SOH |
| CF_encoderlstm_1_1_qi0_20260605_223203_4 | 0.8761 | 0.8933 | SOH |
| CF_encoderlstm_1_1_qi0_20260605_223203_5 | 0.8761 | 0.8933 | SOH |
| CF_encoderlstm_1_1_qi0_20260605_223203_6 | 0.8761 | 0.8968 | SOH |
| CF_encoderlstm_1_1_qi0_20260605_223203_7 | 0.8761 | 0.8961 | SOH |
| CF_encoderlstm_1_1_qi0_20260605_223203_8 | 0.8761 | 0.8961 | SOH |
| CF_encoderlstm_1_1_qi0_20260605_223203_9 | 0.8761 | 0.8961 | SOH |
| CF_encoderlstm_1_1_qi0_20260605_223203_10 | 0.8761 | 0.8961 | SOH |
| CF_encoderlstm_1_1_qi0_20260605_223203_11 | 0.8761 | 0.8961 | SOH |
| CF_encoderlstm_1_1_qi0_20260605_223203_12 | 0.8761 | 0.8987 | SOH |
| CF_encoderlstm_1_1_qi0_20260605_223203_13 | 0.8761 | 0.8981 | SOH |
| CF_encoderlstm_1_1_qi0_20260605_223203_14 | 0.8761 | 0.8981 | SOH |
| CF_encoderlstm_1_1_qi0_20260605_223203_15 | 0.8761 | 0.8981 | SOH |
| CF_encoderlstm_1_1_qi0_20260605_223203_16 | 0.8761 | 0.8981 | SOH |
| CF_encoderlstm_1_1_qi0_20260605_223203_17 | 0.8761 | 0.8999 | SOH |
| CF_encoderlstm_1_1_qi0_20260605_223203_18 | 0.8761 | 0.8996 | SOH |
| CF_encoderlstm_1_1_qi0_20260605_223203_19 | 0.8761 | 0.8996 | SOH |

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
| CF_encoderlstm_1_1_qi0_20260605_223203_0 | 3.5933 | 2.7528 | 46.1907 | 3.5300 |
| CF_encoderlstm_1_1_qi0_20260605_223203_1 | 3.5933 | 2.7528 | 47.1003 | 3.5300 |
| CF_encoderlstm_1_1_qi0_20260605_223203_2 | 3.5933 | 2.7528 | 47.0761 | 3.5303 |
| CF_encoderlstm_1_1_qi0_20260605_223203_3 | 3.5933 | 2.7528 | 47.0770 | 3.5303 |
| CF_encoderlstm_1_1_qi0_20260605_223203_4 | 3.5933 | 2.7528 | 47.0782 | 3.5299 |
| CF_encoderlstm_1_1_qi0_20260605_223203_5 | 3.5933 | 2.7528 | 47.0551 | 3.5299 |
| CF_encoderlstm_1_1_qi0_20260605_223203_6 | 3.5933 | 2.7528 | 46.7657 | 3.5682 |
| CF_encoderlstm_1_1_qi0_20260605_223203_7 | 3.5933 | 2.7528 | 47.4025 | 3.5682 |
| CF_encoderlstm_1_1_qi0_20260605_223203_8 | 3.5933 | 2.7528 | 47.3838 | 3.5685 |
| CF_encoderlstm_1_1_qi0_20260605_223203_9 | 3.5933 | 2.7528 | 47.3843 | 3.5685 |
| CF_encoderlstm_1_1_qi0_20260605_223203_10 | 3.5933 | 2.7528 | 47.3841 | 3.5681 |
| CF_encoderlstm_1_1_qi0_20260605_223203_11 | 3.5933 | 2.7528 | 47.3666 | 3.5681 |
| CF_encoderlstm_1_1_qi0_20260605_223203_12 | 3.5933 | 2.7528 | 47.1500 | 3.5984 |
| CF_encoderlstm_1_1_qi0_20260605_223203_13 | 3.5933 | 2.7528 | 47.6344 | 3.5984 |
| CF_encoderlstm_1_1_qi0_20260605_223203_14 | 3.5933 | 2.7528 | 47.6197 | 3.5986 |
| CF_encoderlstm_1_1_qi0_20260605_223203_15 | 3.5933 | 2.7528 | 47.6189 | 3.5983 |
| CF_encoderlstm_1_1_qi0_20260605_223203_16 | 3.5933 | 2.7528 | 47.6050 | 3.5983 |
| CF_encoderlstm_1_1_qi0_20260605_223203_17 | 3.5933 | 2.7528 | 47.4343 | 3.6238 |
| CF_encoderlstm_1_1_qi0_20260605_223203_18 | 3.5933 | 2.7528 | 47.8212 | 3.6237 |
| CF_encoderlstm_1_1_qi0_20260605_223203_19 | 3.5933 | 2.7528 | 47.8089 | 3.6240 |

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
| CF_encoderlstm_1_1_qi0_20260605_223203_0 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current lowered 4.00 A -> 3.53 A (-0.47 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) — an SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_0 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current lowered 4.00 A -> 3.53 A (-0.47 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) \°24 an SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_0 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.76 C -> 50.63 C (-5.12 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_0 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.76 C -> 50.63 C (-5.12 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) \°24 a direct SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_1 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current lowered 4.00 A -> 3.53 A (-0.47 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) — an SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_1 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current lowered 4.00 A -> 3.53 A (-0.47 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) \°24 an SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_1 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.76 C -> 51.93 C (-3.82 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_1 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.76 C -> 51.93 C (-3.82 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) \°24 a direct SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_2 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current lowered 4.00 A -> 3.53 A (-0.47 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) — an SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_2 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current lowered 4.00 A -> 3.53 A (-0.47 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) \°24 an SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_2 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.76 C -> 51.89 C (-3.86 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_2 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.76 C -> 51.89 C (-3.86 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) \°24 a direct SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_3 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.76 C -> 51.91 C (-3.85 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_3 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.76 C -> 51.91 C (-3.85 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) \°24 a direct SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_3 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current lowered 4.00 A -> 3.53 A (-0.47 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) — an SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_3 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current lowered 4.00 A -> 3.53 A (-0.47 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) \°24 an SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_4 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current lowered 4.00 A -> 3.53 A (-0.47 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) — an SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_4 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current lowered 4.00 A -> 3.53 A (-0.47 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) \°24 an SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_4 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.76 C -> 51.98 C (-3.78 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_4 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.76 C -> 51.98 C (-3.78 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) \°24 a direct SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_5 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current lowered 4.00 A -> 3.53 A (-0.47 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) — an SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_5 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current lowered 4.00 A -> 3.53 A (-0.47 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) \°24 an SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_5 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.76 C -> 51.92 C (-3.84 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_5 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.76 C -> 51.92 C (-3.84 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) \°24 a direct SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_6 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.76 C -> 51.86 C (-3.89 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_6 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.76 C -> 51.86 C (-3.89 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) \°24 a direct SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_6 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current lowered 4.00 A -> 3.57 A (-0.43 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) — an SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_6 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current lowered 4.00 A -> 3.57 A (-0.43 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) \°24 an SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_7 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current lowered 4.00 A -> 3.57 A (-0.43 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) — an SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_7 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current lowered 4.00 A -> 3.57 A (-0.43 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) \°24 an SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_7 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.76 C -> 52.50 C (-3.26 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_7 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.76 C -> 52.50 C (-3.26 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) \°24 a direct SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_8 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current lowered 4.00 A -> 3.57 A (-0.43 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) — an SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_8 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current lowered 4.00 A -> 3.57 A (-0.43 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) \°24 an SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_8 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.76 C -> 52.47 C (-3.28 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_8 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.76 C -> 52.47 C (-3.28 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) \°24 a direct SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_9 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current lowered 4.00 A -> 3.57 A (-0.43 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) — an SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_9 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current lowered 4.00 A -> 3.57 A (-0.43 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) \°24 an SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_9 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.76 C -> 52.48 C (-3.27 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_9 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.76 C -> 52.48 C (-3.27 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) \°24 a direct SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_10 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.76 C -> 52.53 C (-3.23 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_10 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.76 C -> 52.53 C (-3.23 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) \°24 a direct SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_10 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current lowered 4.00 A -> 3.57 A (-0.43 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) — an SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_10 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current lowered 4.00 A -> 3.57 A (-0.43 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) \°24 an SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_11 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current lowered 4.00 A -> 3.57 A (-0.43 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) — an SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_11 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current lowered 4.00 A -> 3.57 A (-0.43 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) \°24 an SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_11 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.76 C -> 52.49 C (-3.27 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_11 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.76 C -> 52.49 C (-3.27 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) \°24 a direct SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_12 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current lowered 4.00 A -> 3.60 A (-0.40 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) — an SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_12 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current lowered 4.00 A -> 3.60 A (-0.40 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) \°24 an SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_12 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.76 C -> 52.39 C (-3.36 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_12 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.76 C -> 52.39 C (-3.36 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) \°24 a direct SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_13 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current lowered 4.00 A -> 3.60 A (-0.40 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) — an SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_13 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current lowered 4.00 A -> 3.60 A (-0.40 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) \°24 an SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_13 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.76 C -> 52.86 C (-2.89 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_13 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.76 C -> 52.86 C (-2.89 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) \°24 a direct SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_14 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current lowered 4.00 A -> 3.60 A (-0.40 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) — an SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_14 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current lowered 4.00 A -> 3.60 A (-0.40 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) \°24 an SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_14 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.76 C -> 52.85 C (-2.91 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_14 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.76 C -> 52.85 C (-2.91 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) \°24 a direct SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_15 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.76 C -> 52.88 C (-2.87 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_15 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.76 C -> 52.88 C (-2.87 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) \°24 a direct SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_15 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current lowered 4.00 A -> 3.60 A (-0.40 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) — an SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_15 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current lowered 4.00 A -> 3.60 A (-0.40 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) \°24 an SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_16 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current lowered 4.00 A -> 3.60 A (-0.40 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) — an SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_16 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current lowered 4.00 A -> 3.60 A (-0.40 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) \°24 an SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_16 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.76 C -> 52.85 C (-2.90 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_16 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.76 C -> 52.85 C (-2.90 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) \°24 a direct SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_17 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current lowered 4.00 A -> 3.62 A (-0.38 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) — an SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_17 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current lowered 4.00 A -> 3.62 A (-0.38 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) \°24 an SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_17 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.76 C -> 52.71 C (-3.04 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_17 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.76 C -> 52.71 C (-3.04 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) \°24 a direct SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_18 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.76 C -> 53.12 C (-2.63 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_18 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.76 C -> 53.12 C (-2.63 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) \°24 a direct SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_18 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current lowered 4.00 A -> 3.62 A (-0.38 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) — an SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_18 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current lowered 4.00 A -> 3.62 A (-0.38 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) \°24 an SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_19 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current lowered 4.00 A -> 3.62 A (-0.38 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) — an SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_19 | Phenomenon_LithiumPlating | Lithium Plating | Peak charge current lowered 4.00 A -> 3.62 A (-0.38 A). A gentler charge rate reduces anode polarization / lithium-plating stress (Yang et al., PNAS 2018) \°24 an SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_19 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.76 C -> 53.11 C (-2.64 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever. |
| CF_encoderlstm_1_1_qi0_20260605_223203_19 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.76 C -> 53.11 C (-2.64 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) \°24 a direct SOH-recovery lever. |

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
| Cell_A123_LFP_18650__300749_006__encoderlstm_1_1_qi0_20260605_223203 | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift | As the cell ages, the effective overpotential under a given current grows: the discharge / charge voltage curve flattens earlier and incremental-capacity (ICA) peaks shift toward lower voltages. Wang et al. (ACS Omega 2022) report that at 90% SOH after high-T aging the SEI-film resistance and charge-transfer resistance approximately double versus a fresh cell, which is exactly the observed |dV/dt| / ICA-shift signature. |
| Cell_A123_LFP_18650__300749_006__encoderlstm_1_1_qi0_20260605_223203 | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load | Aged cells dissipate more energy as heat under the same applied current because Joule heat scales with I^2*R and R has grown. Wang et al. (ACS Omega 2022) report 'when SOH is degraded significantly, the cell impedance has increased very significantly, resulting in an increase in Joule heating', and 'with further aging the temperature rise rate increases significantly'. Waldmann et al. (J. Power Sources 2014) frame the same phenomenon via an Arrhenius plot on cycled 18650 cells and identify 25 C as the regime boundary between cold-side lithium plating and warm-side SEI / cathode degradation. |
| Cell_A123_LFP_18650__300749_006__encoderlstm_1_1_qi0_20260605_223203 | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load | Aged cells dissipate more energy as heat under the same applied current because Joule heat scales with I^2*R and R has grown. Wang et al. (ACS Omega 2022) report \'when SOH is degraded significantly, the cell impedance has increased very significantly, resulting in an increase in Joule heating\', and \'with further aging the temperature rise rate increases significantly\'. Waldmann et al. (J. Power Sources 2014) frame the same phenomenon via an Arrhenius plot on cycled 18650 cells and identify 25 C as the regime boundary between cold-side lithium plating and warm-side SEI / cathode degradation. |
| Cell_A123_LFP_18650__300749_006__encoderlstm_1_1_qi0_20260605_223203 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Temperature-enhanced SEI growth following Arrhenius kinetics. Mean operating temperature is the dominant accelerator. |
| Cell_A123_LFP_18650__300749_006__encoderlstm_1_1_qi0_20260605_223203 | Phenomenon_LithiumPlating | Lithium Plating | Metallic lithium deposition on the anode that occurs when the negative-electrode potential drops below 0 V vs Li/Li+. Triggered by high charge C-rates and low temperatures. |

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
| SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223203_0 | Voltage curve flattens steeply during 921 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0326 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223203_1 | Across 921 steps of sustained ~4.000 A load, temperature shifted by -7.159 C (dT/dt = -0.0078 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |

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
| SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223203_0 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0326 V/step, mean = 0.0009 V/step over 921 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223203_0 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0326 V/step, mean = 0.0009 V/step over 921 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223203_1 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -7.159 C, dT/dt = -0.0078 C/step over 921 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |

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
| CF_encoderlstm_1_1_qi0_20260605_223203_0 | SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_0_0 | Voltage curve flattens steeply during 929 steps of sustained ~1.791 A: |dV/dt| peaks at 3.2711 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_1_1_qi0_20260605_223203_0 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_0_1 | Across 927 steps of sustained ~1.795 A load, temperature shifted by -42.814 C (dT/dt = -0.0462 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_1_1_qi0_20260605_223203_1 | SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_1_0 | Voltage curve flattens steeply during 929 steps of sustained ~1.791 A: |dV/dt| peaks at 3.2711 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_1_1_qi0_20260605_223203_1 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_1_1 | Across 927 steps of sustained ~1.795 A load, temperature shifted by -44.206 C (dT/dt = -0.0477 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_1_1_qi0_20260605_223203_2 | SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_2_0 | Voltage curve flattens steeply during 929 steps of sustained ~1.792 A: |dV/dt| peaks at 3.2711 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_1_1_qi0_20260605_223203_2 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_2_1 | Across 927 steps of sustained ~1.795 A load, temperature shifted by -44.167 C (dT/dt = -0.0477 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_1_1_qi0_20260605_223203_3 | SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_3_0 | Voltage curve flattens steeply during 929 steps of sustained ~1.792 A: |dV/dt| peaks at 3.2711 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_1_1_qi0_20260605_223203_3 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_3_1 | Across 927 steps of sustained ~1.795 A load, temperature shifted by -44.181 C (dT/dt = -0.0477 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_1_1_qi0_20260605_223203_4 | SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_4_0 | Voltage curve flattens steeply during 929 steps of sustained ~1.791 A: |dV/dt| peaks at 3.2711 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_1_1_qi0_20260605_223203_4 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_4_1 | Across 927 steps of sustained ~1.795 A load, temperature shifted by -44.251 C (dT/dt = -0.0478 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_1_1_qi0_20260605_223203_5 | SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_5_0 | Voltage curve flattens steeply during 929 steps of sustained ~1.791 A: |dV/dt| peaks at 3.2711 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_1_1_qi0_20260605_223203_5 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_5_1 | Across 927 steps of sustained ~1.795 A load, temperature shifted by -44.194 C (dT/dt = -0.0477 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_1_1_qi0_20260605_223203_6 | SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_6_0 | Voltage curve flattens steeply during 931 steps of sustained ~1.989 A: |dV/dt| peaks at 3.2711 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_1_1_qi0_20260605_223203_6 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_6_1 | Across 930 steps of sustained ~1.991 A load, temperature shifted by -43.981 C (dT/dt = -0.0473 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_1_1_qi0_20260605_223203_7 | SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_7_0 | Voltage curve flattens steeply during 931 steps of sustained ~1.989 A: |dV/dt| peaks at 3.2711 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_1_1_qi0_20260605_223203_7 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_7_1 | Across 930 steps of sustained ~1.991 A load, temperature shifted by -44.775 C (dT/dt = -0.0482 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_1_1_qi0_20260605_223203_8 | SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_8_0 | Voltage curve flattens steeply during 931 steps of sustained ~1.989 A: |dV/dt| peaks at 3.2711 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_1_1_qi0_20260605_223203_8 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_8_1 | Across 930 steps of sustained ~1.991 A load, temperature shifted by -44.750 C (dT/dt = -0.0482 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_1_1_qi0_20260605_223203_9 | SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_9_0 | Voltage curve flattens steeply during 931 steps of sustained ~1.989 A: |dV/dt| peaks at 3.2711 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_1_1_qi0_20260605_223203_9 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_9_1 | Across 930 steps of sustained ~1.991 A load, temperature shifted by -44.758 C (dT/dt = -0.0482 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_1_1_qi0_20260605_223203_10 | SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_10_0 | Voltage curve flattens steeply during 931 steps of sustained ~1.989 A: |dV/dt| peaks at 3.2711 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_1_1_qi0_20260605_223203_10 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_10_1 | Across 930 steps of sustained ~1.991 A load, temperature shifted by -44.804 C (dT/dt = -0.0482 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_1_1_qi0_20260605_223203_11 | SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_11_0 | Voltage curve flattens steeply during 931 steps of sustained ~1.989 A: |dV/dt| peaks at 3.2711 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_1_1_qi0_20260605_223203_11 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_11_1 | Across 930 steps of sustained ~1.991 A load, temperature shifted by -44.767 C (dT/dt = -0.0482 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_1_1_qi0_20260605_223203_12 | SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_12_0 | Voltage curve flattens steeply during 933 steps of sustained ~2.139 A: |dV/dt| peaks at 3.2711 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_1_1_qi0_20260605_223203_12 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_12_1 | Across 931 steps of sustained ~2.143 A load, temperature shifted by -44.597 C (dT/dt = -0.0480 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_1_1_qi0_20260605_223203_13 | SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_13_0 | Voltage curve flattens steeply during 933 steps of sustained ~2.139 A: |dV/dt| peaks at 3.2711 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_1_1_qi0_20260605_223203_13 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_13_1 | Across 931 steps of sustained ~2.143 A load, temperature shifted by -45.140 C (dT/dt = -0.0485 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_1_1_qi0_20260605_223203_14 | SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_14_0 | Voltage curve flattens steeply during 933 steps of sustained ~2.139 A: |dV/dt| peaks at 3.2711 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_1_1_qi0_20260605_223203_14 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_14_1 | Across 931 steps of sustained ~2.143 A load, temperature shifted by -45.127 C (dT/dt = -0.0485 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_1_1_qi0_20260605_223203_15 | SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_15_0 | Voltage curve flattens steeply during 933 steps of sustained ~2.139 A: |dV/dt| peaks at 3.2711 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_1_1_qi0_20260605_223203_15 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_15_1 | Across 931 steps of sustained ~2.143 A load, temperature shifted by -45.160 C (dT/dt = -0.0486 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_1_1_qi0_20260605_223203_16 | SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_16_0 | Voltage curve flattens steeply during 933 steps of sustained ~2.139 A: |dV/dt| peaks at 3.2711 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_1_1_qi0_20260605_223203_16 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_16_1 | Across 931 steps of sustained ~2.143 A load, temperature shifted by -45.133 C (dT/dt = -0.0485 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_1_1_qi0_20260605_223203_17 | SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_17_0 | Voltage curve flattens steeply during 935 steps of sustained ~2.257 A: |dV/dt| peaks at 3.2711 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_1_1_qi0_20260605_223203_17 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_17_1 | Across 932 steps of sustained ~2.264 A load, temperature shifted by -44.994 C (dT/dt = -0.0483 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_1_1_qi0_20260605_223203_18 | SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_18_0 | Voltage curve flattens steeply during 935 steps of sustained ~2.257 A: |dV/dt| peaks at 3.2711 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_1_1_qi0_20260605_223203_18 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_18_1 | Across 932 steps of sustained ~2.264 A load, temperature shifted by -45.400 C (dT/dt = -0.0488 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_1_1_qi0_20260605_223203_19 | SOHPolarizationVoltageShiftEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_19_0 | Voltage curve flattens steeply during 935 steps of sustained ~2.257 A: |dV/dt| peaks at 3.2711 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_1_1_qi0_20260605_223203_19 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_1_1_qi0_20260605_223203_CF_encoderlstm_1_1_qi0_20260605_223203_19_1 | Across 932 steps of sustained ~2.264 A load, temperature shifted by -45.390 C (dT/dt = -0.0488 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |

---

## 7. Artefacts

- OWL graph: `encoderlstm_1_1_qi0_20260605_223203_graph.owl`
- JSON context: `encoderlstm_1_1_qi0_20260605_223203_graph.json`
- This summary: `encoderlstm_1_1_qi0_20260605_223203_summary.md`

_Source ontology_: `E:\Counterfactual-explanation\Data\Ontologies\Energetic\battery_xai_ontology.owl`
