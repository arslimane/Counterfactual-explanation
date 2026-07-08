# SOH Knowledge Graph Result

- **Use case**: `battery_soh`
- **Method**: `gradient`
- **Model**: SOH ENCODERLSTM Model (25_25)
- **Direction**: greater (CF aims to increase SOH)
- **Run id**: `encoderlstm_25_25_qi0_20260605_082211`
- **Generated**: 2026-06-05T08:22:13.670970

## 1. Cell under investigation

- **Name**: A123 LFP 18650 (300749-006)
- **Part number**: 300749-006
- **Individual**: `Cell_A123_LFP_18650__300749_006__encoderlstm_25_25_qi0_20260605_082211`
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
| Current | A | -0.0061 | 4.0005 | 1.7694 | 1.8029 | -0.0000 | 4.0002 |
| Voltage | V | -0.0000 | 3.6000 | 2.0203 | 1.6749 | -0.0000 | 3.6000 |
| Temperature | C | 0.0000 | 46.8974 | 24.0808 | 19.9892 | 0.0000 | 43.6714 |

## 3. Model prediction on the query

The model **SOH ENCODERLSTM Model (25_25)** predicts **SOH = 0.6590** for the cell above using the input window summarised in section 2.

The counterfactual generator (`gradient`) was asked to find inputs whose predicted SOH would be **greater** than this baseline.

## 4. What happened to this cell (observable phenomena)

We track a small, scientifically-grounded set of phenomena that can be detected directly from the I / V / T traces of this single window. For **SOH** the catalogue is: polarization-driven voltage curve shift, internal resistance growth, capacity fade via shortened CC phase, and temperature rise under load. Each carries an observability rule, a mitigation hint and the citations that ground it.

**45 observable phenomenon event(s)** were detected. Each is materialised as an `OperatingEpisode` individual in the KG and linked to the underlying `BatteryPhenomenon` it instantiates.

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_0`, severity = `high`)
  - When: timesteps 0-672 (673 steps)
  - Magnitude: 0.0467 V/step
  - Narrative: Voltage curve flattens steeply during 673 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0467 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0467 V/step, mean = 0.0013 V/step over 673 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_1`, severity = `high`)
  - When: timesteps 1500-2458 (959 steps)
  - Magnitude: 0.0283 V/step
  - Narrative: Voltage curve flattens steeply during 959 steps of sustained ~2.995 A: |dV/dt| peaks at 0.0283 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0283 V/step, mean = 0.0008 V/step over 959 sustained steps at |I| ~ 2.995 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_2`, severity = `high`)
  - When: timesteps 3000-3672 (673 steps)
  - Magnitude: 0.0470 V/step
  - Narrative: Voltage curve flattens steeply during 673 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0470 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0470 V/step, mean = 0.0013 V/step over 673 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_3`, severity = `high`)
  - When: timesteps 4500-7041 (2542 steps)
  - Magnitude: 0.7096 V/step
  - Narrative: Voltage curve flattens steeply during 2542 steps of sustained ~2.068 A: |dV/dt| peaks at 0.7096 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.7096 V/step, mean = 0.0009 V/step over 2542 sustained steps at |I| ~ 2.068 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_4`, severity = `high`)
  - When: timesteps 7500-8456 (957 steps)
  - Magnitude: 0.0283 V/step
  - Narrative: Voltage curve flattens steeply during 957 steps of sustained ~2.997 A: |dV/dt| peaks at 0.0283 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0283 V/step, mean = 0.0008 V/step over 957 sustained steps at |I| ~ 2.997 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_5`, severity = `high`)
  - When: timesteps 9000-9671 (672 steps)
  - Magnitude: 0.0483 V/step
  - Narrative: Voltage curve flattens steeply during 672 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0483 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0483 V/step, mean = 0.0014 V/step over 672 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_6`, severity = `high`)
  - When: timesteps 10500-11168 (669 steps)
  - Magnitude: 0.0456 V/step
  - Narrative: Voltage curve flattens steeply during 669 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0456 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0456 V/step, mean = 0.0013 V/step over 669 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_7`, severity = `high`)
  - When: timesteps 12000-12646 (647 steps)
  - Magnitude: 0.0284 V/step
  - Narrative: Voltage curve flattens steeply during 647 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0284 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0284 V/step, mean = 0.0011 V/step over 647 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_8`, severity = `high`)
  - When: timesteps 13500-14170 (671 steps)
  - Magnitude: 0.0500 V/step
  - Narrative: Voltage curve flattens steeply during 671 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0500 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0500 V/step, mean = 0.0014 V/step over 671 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_9`, severity = `high`)
  - When: timesteps 15000-17538 (2539 steps)
  - Magnitude: 0.7099 V/step
  - Narrative: Voltage curve flattens steeply during 2539 steps of sustained ~2.066 A: |dV/dt| peaks at 0.7099 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.7099 V/step, mean = 0.0009 V/step over 2539 sustained steps at |I| ~ 2.066 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_10`, severity = `high`)
  - When: timesteps 18000-18645 (646 steps)
  - Magnitude: 0.0284 V/step
  - Narrative: Voltage curve flattens steeply during 646 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0284 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0284 V/step, mean = 0.0011 V/step over 646 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_11`, severity = `high`)
  - When: timesteps 19500-20169 (670 steps)
  - Magnitude: 0.0513 V/step
  - Narrative: Voltage curve flattens steeply during 670 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0513 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0513 V/step, mean = 0.0014 V/step over 670 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_12`, severity = `high`)
  - When: timesteps 21000-21664 (665 steps)
  - Magnitude: 0.0435 V/step
  - Narrative: Voltage curve flattens steeply during 665 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0435 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0435 V/step, mean = 0.0013 V/step over 665 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_13`, severity = `high`)
  - When: timesteps 22500-23143 (644 steps)
  - Magnitude: 0.0286 V/step
  - Narrative: Voltage curve flattens steeply during 644 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0286 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0286 V/step, mean = 0.0011 V/step over 644 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_14`, severity = `high`)
  - When: timesteps 24000-24668 (669 steps)
  - Magnitude: 0.0536 V/step
  - Narrative: Voltage curve flattens steeply during 669 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0536 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0536 V/step, mean = 0.0014 V/step over 669 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_15`, severity = `high`)
  - When: timesteps 25500-28034 (2535 steps)
  - Magnitude: 0.7101 V/step
  - Narrative: Voltage curve flattens steeply during 2535 steps of sustained ~2.064 A: |dV/dt| peaks at 0.7101 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.7101 V/step, mean = 0.0009 V/step over 2535 sustained steps at |I| ~ 2.064 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_16`, severity = `high`)
  - When: timesteps 28500-29142 (643 steps)
  - Magnitude: 0.0286 V/step
  - Narrative: Voltage curve flattens steeply during 643 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0286 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0286 V/step, mean = 0.0011 V/step over 643 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_17`, severity = `high`)
  - When: timesteps 30000-30667 (668 steps)
  - Magnitude: 0.0552 V/step
  - Narrative: Voltage curve flattens steeply during 668 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0552 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0552 V/step, mean = 0.0014 V/step over 668 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_18`, severity = `high`)
  - When: timesteps 31500-32514 (1015 steps)
  - Magnitude: 0.0373 V/step
  - Narrative: Voltage curve flattens steeply during 1015 steps of sustained ~2.897 A: |dV/dt| peaks at 0.0373 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0373 V/step, mean = 0.0008 V/step over 1015 sustained steps at |I| ~ 2.897 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_19`, severity = `high`)
  - When: timesteps 33000-33641 (642 steps)
  - Magnitude: 0.0286 V/step
  - Narrative: Voltage curve flattens steeply during 642 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0286 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0286 V/step, mean = 0.0011 V/step over 642 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_20`, severity = `high`)
  - When: timesteps 34500-35166 (667 steps)
  - Magnitude: 0.0581 V/step
  - Narrative: Voltage curve flattens steeply during 667 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0581 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0581 V/step, mean = 0.0014 V/step over 667 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_21`, severity = `high`)
  - When: timesteps 36000-37499 (1500 steps)
  - Magnitude: 0.0219 V/step
  - Narrative: Voltage curve flattens steeply during 1500 steps of sustained ~1.500 A: |dV/dt| peaks at 0.0219 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0219 V/step, mean = 0.0005 V/step over 1500 sustained steps at |I| ~ 1.500 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Internal Resistance Growth** (`SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_082211_22`, severity = `high`)
  - When: timesteps 672-35999 (35328 steps)
  - Magnitude: 0.2841 Ohm
  - Narrative: At 73 current step transition(s) the cell's effective dV/dI sat at a median of 0.2841 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell.
  - **Observed signal**: |dV/dI| across 73 current step(s): median = 0.2841 Ohm, max = 1.8083 Ohm (threshold 0.0500 Ohm; fresh 18650 ~ 0.03 Ohm)
  - Triggers phenomenon(a): Internal Resistance Growth
  - **Phenomenon class**: `ResistanceIncrease`
  - **Observability rule**: Find timesteps with |dI| > 0.05 * nominal_capacity (~60 mA for a 1.2 Ah cell) and compute R_eff = |dV / dI|. A fresh quality 18650 (e.g. Samsung 25R) shows ~25-50 mOhm DC-IR (Battery University BU-902); end-of-life cells reach 2-10x the fresh value (Schmitt et al. 2025). The detector emits when median R_eff at step transitions exceeds 0.05 Ohm, i.e. at least doubled vs the fresh-cell baseline.
  - **Mitigation hint**: Reduce current step magnitudes; introduce rest periods so the next pulse starts from equilibrium. If R has more than tripled, retire the cell.
  - **References**: Schmitt et al. 2025, J. Power Sources 645, 237907 - How degradation of Li-ion batteries impacts capacity fade and resistance increase - https://doi.org/10.1016/j.jpowsour.2025.237907; Battery University BU-902 - How does internal resistance affect performance? - https://batteryuniversity.com/article/how-does-internal-resistance-affect-performance
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_23`, severity = `high`)
  - When: timesteps 0-672 (673 steps)
  - Magnitude: -4.0559 C
  - Narrative: Across 673 steps of sustained ~4.000 A load, temperature shifted by -4.056 C (dT/dt = -0.0060 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -4.056 C, dT/dt = -0.0060 C/step over 673 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_24`, severity = `high`)
  - When: timesteps 1500-2371 (872 steps)
  - Magnitude: -5.7495 C
  - Narrative: Across 872 steps of sustained ~3.285 A load, temperature shifted by -5.750 C (dT/dt = -0.0066 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -5.750 C, dT/dt = -0.0066 C/step over 872 steps at |I| ~ 3.285 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_25`, severity = `high`)
  - When: timesteps 3000-3672 (673 steps)
  - Magnitude: -5.3545 C
  - Narrative: Across 673 steps of sustained ~4.000 A load, temperature shifted by -5.354 C (dT/dt = -0.0080 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -5.354 C, dT/dt = -0.0080 C/step over 673 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_26`, severity = `high`)
  - When: timesteps 4500-6948 (2449 steps)
  - Magnitude: -5.9821 C
  - Narrative: Across 2449 steps of sustained ~2.144 A load, temperature shifted by -5.982 C (dT/dt = -0.0024 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -5.982 C, dT/dt = -0.0024 C/step over 2449 steps at |I| ~ 2.144 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_27`, severity = `high`)
  - When: timesteps 7500-8371 (872 steps)
  - Magnitude: -5.7544 C
  - Narrative: Across 872 steps of sustained ~3.281 A load, temperature shifted by -5.754 C (dT/dt = -0.0066 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -5.754 C, dT/dt = -0.0066 C/step over 872 steps at |I| ~ 3.281 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_28`, severity = `high`)
  - When: timesteps 9000-9671 (672 steps)
  - Magnitude: -5.4202 C
  - Narrative: Across 672 steps of sustained ~4.000 A load, temperature shifted by -5.420 C (dT/dt = -0.0081 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -5.420 C, dT/dt = -0.0081 C/step over 672 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_29`, severity = `high`)
  - When: timesteps 10500-11168 (669 steps)
  - Magnitude: -4.1058 C
  - Narrative: Across 669 steps of sustained ~4.000 A load, temperature shifted by -4.106 C (dT/dt = -0.0061 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -4.106 C, dT/dt = -0.0061 C/step over 669 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_30`, severity = `high`)
  - When: timesteps 12000-12646 (647 steps)
  - Magnitude: -4.1533 C
  - Narrative: Across 647 steps of sustained ~4.000 A load, temperature shifted by -4.153 C (dT/dt = -0.0064 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -4.153 C, dT/dt = -0.0064 C/step over 647 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_31`, severity = `high`)
  - When: timesteps 13500-14170 (671 steps)
  - Magnitude: -5.4271 C
  - Narrative: Across 671 steps of sustained ~4.000 A load, temperature shifted by -5.427 C (dT/dt = -0.0081 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -5.427 C, dT/dt = -0.0081 C/step over 671 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_32`, severity = `high`)
  - When: timesteps 15000-17444 (2445 steps)
  - Magnitude: -5.9115 C
  - Narrative: Across 2445 steps of sustained ~2.142 A load, temperature shifted by -5.911 C (dT/dt = -0.0024 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -5.911 C, dT/dt = -0.0024 C/step over 2445 steps at |I| ~ 2.142 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_33`, severity = `high`)
  - When: timesteps 18000-18645 (646 steps)
  - Magnitude: -4.1855 C
  - Narrative: Across 646 steps of sustained ~4.000 A load, temperature shifted by -4.186 C (dT/dt = -0.0065 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -4.186 C, dT/dt = -0.0065 C/step over 646 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_34`, severity = `high`)
  - When: timesteps 19500-20169 (670 steps)
  - Magnitude: -5.4779 C
  - Narrative: Across 670 steps of sustained ~4.000 A load, temperature shifted by -5.478 C (dT/dt = -0.0082 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -5.478 C, dT/dt = -0.0082 C/step over 670 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_35`, severity = `high`)
  - When: timesteps 21000-21664 (665 steps)
  - Magnitude: -3.9836 C
  - Narrative: Across 665 steps of sustained ~4.000 A load, temperature shifted by -3.984 C (dT/dt = -0.0060 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -3.984 C, dT/dt = -0.0060 C/step over 665 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_36`, severity = `high`)
  - When: timesteps 22500-23143 (644 steps)
  - Magnitude: -4.1119 C
  - Narrative: Across 644 steps of sustained ~4.000 A load, temperature shifted by -4.112 C (dT/dt = -0.0064 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -4.112 C, dT/dt = -0.0064 C/step over 644 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_37`, severity = `high`)
  - When: timesteps 24000-24668 (669 steps)
  - Magnitude: -5.6195 C
  - Narrative: Across 669 steps of sustained ~4.000 A load, temperature shifted by -5.619 C (dT/dt = -0.0084 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -5.619 C, dT/dt = -0.0084 C/step over 669 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_38`, severity = `high`)
  - When: timesteps 25500-27941 (2442 steps)
  - Magnitude: -5.8533 C
  - Narrative: Across 2442 steps of sustained ~2.139 A load, temperature shifted by -5.853 C (dT/dt = -0.0024 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -5.853 C, dT/dt = -0.0024 C/step over 2442 steps at |I| ~ 2.139 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_39`, severity = `high`)
  - When: timesteps 28500-29142 (643 steps)
  - Magnitude: -4.1134 C
  - Narrative: Across 643 steps of sustained ~4.000 A load, temperature shifted by -4.113 C (dT/dt = -0.0064 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -4.113 C, dT/dt = -0.0064 C/step over 643 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_40`, severity = `high`)
  - When: timesteps 30000-30667 (668 steps)
  - Magnitude: -5.6746 C
  - Narrative: Across 668 steps of sustained ~4.000 A load, temperature shifted by -5.675 C (dT/dt = -0.0085 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -5.675 C, dT/dt = -0.0085 C/step over 668 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_41`, severity = `high`)
  - When: timesteps 31500-32424 (925 steps)
  - Magnitude: -5.5744 C
  - Narrative: Across 925 steps of sustained ~3.170 A load, temperature shifted by -5.574 C (dT/dt = -0.0060 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -5.574 C, dT/dt = -0.0060 C/step over 925 steps at |I| ~ 3.170 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_42`, severity = `high`)
  - When: timesteps 33000-33641 (642 steps)
  - Magnitude: -4.0316 C
  - Narrative: Across 642 steps of sustained ~4.000 A load, temperature shifted by -4.032 C (dT/dt = -0.0063 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -4.032 C, dT/dt = -0.0063 C/step over 642 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_43`, severity = `high`)
  - When: timesteps 34500-35166 (667 steps)
  - Magnitude: -5.8232 C
  - Narrative: Across 667 steps of sustained ~4.000 A load, temperature shifted by -5.823 C (dT/dt = -0.0087 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -5.823 C, dT/dt = -0.0087 C/step over 667 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_44`, severity = `high`)
  - When: timesteps 36000-37499 (1500 steps)
  - Magnitude: -6.9232 C
  - Narrative: Across 1500 steps of sustained ~1.500 A load, temperature shifted by -6.923 C (dT/dt = -0.0046 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -6.923 C, dT/dt = -0.0046 C/step over 1500 steps at |I| ~ 1.500 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112

## 5. Counterfactual explanations (20)

### CF_encoderlstm_25_25_qi0_20260605_082211_0

- **Predicted SOH**: 0.7062 (delta = +0.0472 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, ViolatesPhysicalLaw, NotRespectingCFProperties

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 1.7694 | 1.7695 | 4.0005 | 4.0187 | -0.0061 | -0.0156 | +0.0000 | + |
| Voltage | V | 2.0203 | 2.4537 | 3.6000 | 3.6003 | -0.0000 | 0.7940 | +0.4334 | + |
| Temperature | C | 24.0808 | 26.1969 | 46.8974 | 38.8495 | 0.0000 | 14.4030 | +2.1161 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Mean temperature rose 24.08 C -> 26.20 C and crossed the 25 C boundary above which Waldmann et al. (2014) identify Arrhenius-driven SEI growth as the dominant aging mode.
  - Aggregate shift: 24.0808 -> 26.1969 (delta = +2.1161)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_082211_1

- **Predicted SOH**: 0.7059 (delta = +0.0469 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, ViolatesPhysicalLaw, NotRespectingCFProperties

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 1.7694 | 1.7693 | 4.0005 | 4.0180 | -0.0061 | -0.0197 | -0.0002 | - |
| Voltage | V | 2.0203 | 2.4537 | 3.6000 | 3.6003 | -0.0000 | 0.7940 | +0.4334 | + |
| Temperature | C | 24.0808 | 26.2025 | 46.8974 | 38.9578 | 0.0000 | 14.4030 | +2.1217 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Mean temperature rose 24.08 C -> 26.20 C and crossed the 25 C boundary above which Waldmann et al. (2014) identify Arrhenius-driven SEI growth as the dominant aging mode.
  - Aggregate shift: 24.0808 -> 26.2025 (delta = +2.1217)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_082211_2

- **Predicted SOH**: 0.7029 (delta = +0.0439 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, ViolatesPhysicalLaw, NotRespectingCFProperties

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 1.7694 | 1.8073 | 4.0005 | 4.0799 | -0.0061 | 0.0152 | +0.0379 | + |
| Voltage | V | 2.0203 | 2.4541 | 3.6000 | 3.6003 | -0.0000 | 0.7940 | +0.4338 | + |
| Temperature | C | 24.0808 | 24.6890 | 46.8974 | 36.0649 | 0.0000 | 14.4030 | +0.6082 | + |

_(no phenomenon mapping triggered for this CF)_

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_082211_3

- **Predicted SOH**: 0.7026 (delta = +0.0436 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, ViolatesPhysicalLaw, NotRespectingCFProperties

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 1.7694 | 1.8069 | 4.0005 | 4.0759 | -0.0061 | 0.0175 | +0.0375 | + |
| Voltage | V | 2.0203 | 2.4541 | 3.6000 | 3.6003 | -0.0000 | 0.7940 | +0.4338 | + |
| Temperature | C | 24.0808 | 24.6951 | 46.8974 | 36.2067 | 0.0000 | 14.4030 | +0.6143 | + |

_(no phenomenon mapping triggered for this CF)_

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_082211_4

- **Predicted SOH**: 0.7304 (delta = +0.0714 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotRespectingCFProperties

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 1.7694 | 1.7317 | 4.0005 | 3.9706 | -0.0061 | -0.0540 | -0.0378 | - |
| Voltage | V | 2.0203 | 2.4480 | 3.6000 | 3.6003 | -0.0000 | 0.7940 | +0.4277 | + |
| Temperature | C | 24.0808 | 28.0023 | 46.8974 | 42.9756 | 0.0000 | 14.4030 | +3.9215 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Mean temperature rose 24.08 C -> 28.00 C and crossed the 25 C boundary above which Waldmann et al. (2014) identify Arrhenius-driven SEI growth as the dominant aging mode.
  - Aggregate shift: 24.0808 -> 28.0023 (delta = +3.9215)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_082211_5

- **Predicted SOH**: 0.7307 (delta = +0.0717 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotRespectingCFProperties

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 1.7694 | 1.7315 | 4.0005 | 3.9740 | -0.0061 | -0.0527 | -0.0379 | - |
| Voltage | V | 2.0203 | 2.4480 | 3.6000 | 3.6003 | -0.0000 | 0.7940 | +0.4277 | + |
| Temperature | C | 24.0808 | 28.0013 | 46.8974 | 42.6445 | 0.0000 | 14.4030 | +3.9206 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Mean temperature rose 24.08 C -> 28.00 C and crossed the 25 C boundary above which Waldmann et al. (2014) identify Arrhenius-driven SEI growth as the dominant aging mode.
  - Aggregate shift: 24.0808 -> 28.0013 (delta = +3.9206)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_082211_6

- **Predicted SOH**: 0.7303 (delta = +0.0713 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotRespectingCFProperties

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 1.7694 | 1.7314 | 4.0005 | 3.9740 | -0.0061 | -0.0510 | -0.0381 | - |
| Voltage | V | 2.0203 | 2.4480 | 3.6000 | 3.6003 | -0.0000 | 0.7940 | +0.4277 | + |
| Temperature | C | 24.0808 | 28.0075 | 46.8974 | 43.0270 | 0.0000 | 14.4030 | +3.9268 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Mean temperature rose 24.08 C -> 28.01 C and crossed the 25 C boundary above which Waldmann et al. (2014) identify Arrhenius-driven SEI growth as the dominant aging mode.
  - Aggregate shift: 24.0808 -> 28.0075 (delta = +3.9268)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_082211_7

- **Predicted SOH**: 0.7306 (delta = +0.0716 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotRespectingCFProperties

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 1.7694 | 1.7314 | 4.0005 | 3.9750 | -0.0061 | -0.0513 | -0.0380 | - |
| Voltage | V | 2.0203 | 2.4480 | 3.6000 | 3.6003 | -0.0000 | 0.7940 | +0.4277 | + |
| Temperature | C | 24.0808 | 27.9995 | 46.8974 | 43.1110 | 0.0000 | 14.4030 | +3.9187 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Mean temperature rose 24.08 C -> 28.00 C and crossed the 25 C boundary above which Waldmann et al. (2014) identify Arrhenius-driven SEI growth as the dominant aging mode.
  - Aggregate shift: 24.0808 -> 27.9995 (delta = +3.9187)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_082211_8

- **Predicted SOH**: 0.7301 (delta = +0.0711 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotRespectingCFProperties

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 1.7694 | 1.7314 | 4.0005 | 3.9708 | -0.0061 | -0.0518 | -0.0380 | - |
| Voltage | V | 2.0203 | 2.4480 | 3.6000 | 3.6003 | -0.0000 | 0.7940 | +0.4277 | + |
| Temperature | C | 24.0808 | 28.0078 | 46.8974 | 42.8665 | 0.0000 | 14.4030 | +3.9270 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Mean temperature rose 24.08 C -> 28.01 C and crossed the 25 C boundary above which Waldmann et al. (2014) identify Arrhenius-driven SEI growth as the dominant aging mode.
  - Aggregate shift: 24.0808 -> 28.0078 (delta = +3.9270)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_082211_9

- **Predicted SOH**: 0.7305 (delta = +0.0715 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotRespectingCFProperties

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 1.7694 | 1.7314 | 4.0005 | 3.9748 | -0.0061 | -0.0529 | -0.0381 | - |
| Voltage | V | 2.0203 | 2.4480 | 3.6000 | 3.6003 | -0.0000 | 0.7940 | +0.4277 | + |
| Temperature | C | 24.0808 | 28.0067 | 46.8974 | 42.8769 | 0.0000 | 14.4030 | +3.9259 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Mean temperature rose 24.08 C -> 28.01 C and crossed the 25 C boundary above which Waldmann et al. (2014) identify Arrhenius-driven SEI growth as the dominant aging mode.
  - Aggregate shift: 24.0808 -> 28.0067 (delta = +3.9259)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_082211_10

- **Predicted SOH**: 0.7308 (delta = +0.0718 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotRespectingCFProperties

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 1.7694 | 1.7314 | 4.0005 | 3.9749 | -0.0061 | -0.0531 | -0.0380 | - |
| Voltage | V | 2.0203 | 2.4480 | 3.6000 | 3.6003 | -0.0000 | 0.7940 | +0.4277 | + |
| Temperature | C | 24.0808 | 27.9943 | 46.8974 | 42.1719 | 0.0000 | 14.4030 | +3.9136 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Mean temperature rose 24.08 C -> 27.99 C and crossed the 25 C boundary above which Waldmann et al. (2014) identify Arrhenius-driven SEI growth as the dominant aging mode.
  - Aggregate shift: 24.0808 -> 27.9943 (delta = +3.9136)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_082211_11

- **Predicted SOH**: 0.7307 (delta = +0.0717 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotRespectingCFProperties

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 1.7694 | 1.7315 | 4.0005 | 3.9709 | -0.0061 | -0.0500 | -0.0379 | - |
| Voltage | V | 2.0203 | 2.4480 | 3.6000 | 3.6003 | -0.0000 | 0.7940 | +0.4277 | + |
| Temperature | C | 24.0808 | 27.9969 | 46.8974 | 42.6031 | 0.0000 | 14.4030 | +3.9162 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Mean temperature rose 24.08 C -> 28.00 C and crossed the 25 C boundary above which Waldmann et al. (2014) identify Arrhenius-driven SEI growth as the dominant aging mode.
  - Aggregate shift: 24.0808 -> 27.9969 (delta = +3.9162)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_082211_12

- **Predicted SOH**: 0.7305 (delta = +0.0715 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotRespectingCFProperties

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 1.7694 | 1.7315 | 4.0005 | 3.9704 | -0.0061 | -0.0506 | -0.0380 | - |
| Voltage | V | 2.0203 | 2.4480 | 3.6000 | 3.6003 | -0.0000 | 0.7940 | +0.4277 | + |
| Temperature | C | 24.0808 | 28.0015 | 46.8974 | 42.9336 | 0.0000 | 14.4030 | +3.9207 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Mean temperature rose 24.08 C -> 28.00 C and crossed the 25 C boundary above which Waldmann et al. (2014) identify Arrhenius-driven SEI growth as the dominant aging mode.
  - Aggregate shift: 24.0808 -> 28.0015 (delta = +3.9207)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_082211_13

- **Predicted SOH**: 0.7307 (delta = +0.0717 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotRespectingCFProperties

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 1.7694 | 1.7315 | 4.0005 | 3.9748 | -0.0061 | -0.0516 | -0.0379 | - |
| Voltage | V | 2.0203 | 2.4480 | 3.6000 | 3.6003 | -0.0000 | 0.7940 | +0.4277 | + |
| Temperature | C | 24.0808 | 27.9943 | 46.8974 | 42.8636 | 0.0000 | 14.4030 | +3.9135 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Mean temperature rose 24.08 C -> 27.99 C and crossed the 25 C boundary above which Waldmann et al. (2014) identify Arrhenius-driven SEI growth as the dominant aging mode.
  - Aggregate shift: 24.0808 -> 27.9943 (delta = +3.9135)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_082211_14

- **Predicted SOH**: 0.7307 (delta = +0.0717 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotRespectingCFProperties

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 1.7694 | 1.7315 | 4.0005 | 3.9708 | -0.0061 | -0.0538 | -0.0379 | - |
| Voltage | V | 2.0203 | 2.4480 | 3.6000 | 3.6003 | -0.0000 | 0.7940 | +0.4277 | + |
| Temperature | C | 24.0808 | 28.0017 | 46.8974 | 43.0844 | 0.0000 | 14.4030 | +3.9209 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Mean temperature rose 24.08 C -> 28.00 C and crossed the 25 C boundary above which Waldmann et al. (2014) identify Arrhenius-driven SEI growth as the dominant aging mode.
  - Aggregate shift: 24.0808 -> 28.0017 (delta = +3.9209)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_082211_15

- **Predicted SOH**: 0.7307 (delta = +0.0717 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotRespectingCFProperties

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 1.7694 | 1.7315 | 4.0005 | 3.9671 | -0.0061 | -0.0527 | -0.0379 | - |
| Voltage | V | 2.0203 | 2.4480 | 3.6000 | 3.6003 | -0.0000 | 0.7940 | +0.4277 | + |
| Temperature | C | 24.0808 | 27.9999 | 46.8974 | 42.8276 | 0.0000 | 14.4030 | +3.9192 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Mean temperature rose 24.08 C -> 28.00 C and crossed the 25 C boundary above which Waldmann et al. (2014) identify Arrhenius-driven SEI growth as the dominant aging mode.
  - Aggregate shift: 24.0808 -> 27.9999 (delta = +3.9192)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_082211_16

- **Predicted SOH**: 0.7307 (delta = +0.0717 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotRespectingCFProperties

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 1.7694 | 1.7314 | 4.0005 | 3.9675 | -0.0061 | -0.0565 | -0.0380 | - |
| Voltage | V | 2.0203 | 2.4480 | 3.6000 | 3.6003 | -0.0000 | 0.7940 | +0.4277 | + |
| Temperature | C | 24.0808 | 27.9981 | 46.8974 | 43.0027 | 0.0000 | 14.4030 | +3.9174 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Mean temperature rose 24.08 C -> 28.00 C and crossed the 25 C boundary above which Waldmann et al. (2014) identify Arrhenius-driven SEI growth as the dominant aging mode.
  - Aggregate shift: 24.0808 -> 27.9981 (delta = +3.9174)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_082211_17

- **Predicted SOH**: 0.7305 (delta = +0.0715 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotRespectingCFProperties

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 1.7694 | 1.7315 | 4.0005 | 3.9690 | -0.0061 | -0.0509 | -0.0379 | - |
| Voltage | V | 2.0203 | 2.4480 | 3.6000 | 3.6003 | -0.0000 | 0.7940 | +0.4277 | + |
| Temperature | C | 24.0808 | 28.0001 | 46.8974 | 42.5159 | 0.0000 | 14.4030 | +3.9194 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Mean temperature rose 24.08 C -> 28.00 C and crossed the 25 C boundary above which Waldmann et al. (2014) identify Arrhenius-driven SEI growth as the dominant aging mode.
  - Aggregate shift: 24.0808 -> 28.0001 (delta = +3.9194)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_082211_18

- **Predicted SOH**: 0.7303 (delta = +0.0713 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotRespectingCFProperties

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 1.7694 | 1.7314 | 4.0005 | 3.9735 | -0.0061 | -0.0529 | -0.0380 | - |
| Voltage | V | 2.0203 | 2.4480 | 3.6000 | 3.6003 | -0.0000 | 0.7940 | +0.4277 | + |
| Temperature | C | 24.0808 | 28.0050 | 46.8974 | 42.8872 | 0.0000 | 14.4030 | +3.9242 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Mean temperature rose 24.08 C -> 28.00 C and crossed the 25 C boundary above which Waldmann et al. (2014) identify Arrhenius-driven SEI growth as the dominant aging mode.
  - Aggregate shift: 24.0808 -> 28.0050 (delta = +3.9242)

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_082211_19

- **Predicted SOH**: 0.7303 (delta = +0.0713 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotRespectingCFProperties

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 1.7694 | 1.7314 | 4.0005 | 3.9719 | -0.0061 | -0.0508 | -0.0381 | - |
| Voltage | V | 2.0203 | 2.4480 | 3.6000 | 3.6003 | -0.0000 | 0.7940 | +0.4277 | + |
| Temperature | C | 24.0808 | 28.0048 | 46.8974 | 42.6351 | 0.0000 | 14.4030 | +3.9240 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Mean temperature rose 24.08 C -> 28.00 C and crossed the 25 C boundary above which Waldmann et al. (2014) identify Arrhenius-driven SEI growth as the dominant aging mode.
  - Aggregate shift: 24.0808 -> 28.0048 (delta = +3.9240)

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
| Cell_A123_LFP_18650__300749_006__encoderlstm_25_25_qi0_20260605_082211 | Spec_A123_LFP_18650__300749_006__encoderlstm_25_25_qi0_20260605_082211 | 3.3000 | 1.2000 | 3.6500 | 1.9500 |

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
| CF_encoderlstm_25_25_qi0_20260605_082211_0 | 0.6590 | 0.7062 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_082211_1 | 0.6590 | 0.7059 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_082211_2 | 0.6590 | 0.7029 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_082211_3 | 0.6590 | 0.7026 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_082211_4 | 0.6590 | 0.7304 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_082211_5 | 0.6590 | 0.7307 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_082211_6 | 0.6590 | 0.7303 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_082211_7 | 0.6590 | 0.7306 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_082211_8 | 0.6590 | 0.7301 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_082211_9 | 0.6590 | 0.7305 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_082211_10 | 0.6590 | 0.7308 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_082211_11 | 0.6590 | 0.7307 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_082211_12 | 0.6590 | 0.7305 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_082211_13 | 0.6590 | 0.7307 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_082211_14 | 0.6590 | 0.7307 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_082211_15 | 0.6590 | 0.7307 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_082211_16 | 0.6590 | 0.7307 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_082211_17 | 0.6590 | 0.7305 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_082211_18 | 0.6590 | 0.7303 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_082211_19 | 0.6590 | 0.7303 | SOH |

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
| CF_encoderlstm_25_25_qi0_20260605_082211_0 | 3.6003 | 3.1482 | 34.2750 | 4.0187 |
| CF_encoderlstm_25_25_qi0_20260605_082211_1 | 3.6003 | 3.1482 | 34.2844 | 4.0180 |
| CF_encoderlstm_25_25_qi0_20260605_082211_2 | 3.6003 | 3.2359 | 31.7343 | 4.0799 |
| CF_encoderlstm_25_25_qi0_20260605_082211_3 | 3.6003 | 3.2359 | 31.7445 | 4.0759 |
| CF_encoderlstm_25_25_qi0_20260605_082211_4 | 3.6003 | 2.9285 | 37.3169 | 3.9706 |
| CF_encoderlstm_25_25_qi0_20260605_082211_5 | 3.6003 | 2.9285 | 37.3154 | 3.9740 |
| CF_encoderlstm_25_25_qi0_20260605_082211_6 | 3.6003 | 2.9285 | 37.3258 | 3.9740 |
| CF_encoderlstm_25_25_qi0_20260605_082211_7 | 3.6003 | 2.9285 | 37.3123 | 3.9750 |
| CF_encoderlstm_25_25_qi0_20260605_082211_8 | 3.6003 | 2.9285 | 37.3263 | 3.9708 |
| CF_encoderlstm_25_25_qi0_20260605_082211_9 | 3.6003 | 2.9285 | 37.3243 | 3.9748 |
| CF_encoderlstm_25_25_qi0_20260605_082211_10 | 3.6003 | 2.9285 | 37.3036 | 3.9749 |
| CF_encoderlstm_25_25_qi0_20260605_082211_11 | 3.6003 | 2.9285 | 37.3079 | 3.9709 |
| CF_encoderlstm_25_25_qi0_20260605_082211_12 | 3.6003 | 2.9285 | 37.3156 | 3.9704 |
| CF_encoderlstm_25_25_qi0_20260605_082211_13 | 3.6003 | 2.9285 | 37.3035 | 3.9748 |
| CF_encoderlstm_25_25_qi0_20260605_082211_14 | 3.6003 | 2.9285 | 37.3159 | 3.9708 |
| CF_encoderlstm_25_25_qi0_20260605_082211_15 | 3.6003 | 2.9285 | 37.3130 | 3.9671 |
| CF_encoderlstm_25_25_qi0_20260605_082211_16 | 3.6003 | 2.9285 | 37.3100 | 3.9675 |
| CF_encoderlstm_25_25_qi0_20260605_082211_17 | 3.6003 | 2.9285 | 37.3133 | 3.9690 |
| CF_encoderlstm_25_25_qi0_20260605_082211_18 | 3.6003 | 2.9285 | 37.3215 | 3.9735 |
| CF_encoderlstm_25_25_qi0_20260605_082211_19 | 3.6003 | 2.9285 | 37.3212 | 3.9719 |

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
| CF_encoderlstm_25_25_qi0_20260605_082211_0 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Mean temperature rose 24.08 C -> 26.20 C and crossed the 25 C boundary above which Waldmann et al. (2014) identify Arrhenius-driven SEI growth as the dominant aging mode. |
| CF_encoderlstm_25_25_qi0_20260605_082211_0 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | _(unbound)_ |
| CF_encoderlstm_25_25_qi0_20260605_082211_0 | Phenomenon_CapacityFade | _(unbound)_ | _(unbound)_ |
| CF_encoderlstm_25_25_qi0_20260605_082211_1 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Mean temperature rose 24.08 C -> 26.20 C and crossed the 25 C boundary above which Waldmann et al. (2014) identify Arrhenius-driven SEI growth as the dominant aging mode. |
| CF_encoderlstm_25_25_qi0_20260605_082211_1 | Phenomenon_CapacityFade | _(unbound)_ | _(unbound)_ |
| CF_encoderlstm_25_25_qi0_20260605_082211_1 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | _(unbound)_ |
| CF_encoderlstm_25_25_qi0_20260605_082211_2 | Phenomenon_CapacityFade | _(unbound)_ | _(unbound)_ |
| CF_encoderlstm_25_25_qi0_20260605_082211_2 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | _(unbound)_ |
| CF_encoderlstm_25_25_qi0_20260605_082211_3 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | _(unbound)_ |
| CF_encoderlstm_25_25_qi0_20260605_082211_3 | Phenomenon_CapacityFade | _(unbound)_ | _(unbound)_ |
| CF_encoderlstm_25_25_qi0_20260605_082211_4 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Mean temperature rose 24.08 C -> 28.00 C and crossed the 25 C boundary above which Waldmann et al. (2014) identify Arrhenius-driven SEI growth as the dominant aging mode. |
| CF_encoderlstm_25_25_qi0_20260605_082211_4 | Phenomenon_CapacityFade | _(unbound)_ | _(unbound)_ |
| CF_encoderlstm_25_25_qi0_20260605_082211_5 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Mean temperature rose 24.08 C -> 28.00 C and crossed the 25 C boundary above which Waldmann et al. (2014) identify Arrhenius-driven SEI growth as the dominant aging mode. |
| CF_encoderlstm_25_25_qi0_20260605_082211_5 | Phenomenon_CapacityFade | _(unbound)_ | _(unbound)_ |
| CF_encoderlstm_25_25_qi0_20260605_082211_6 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Mean temperature rose 24.08 C -> 28.01 C and crossed the 25 C boundary above which Waldmann et al. (2014) identify Arrhenius-driven SEI growth as the dominant aging mode. |
| CF_encoderlstm_25_25_qi0_20260605_082211_6 | Phenomenon_CapacityFade | _(unbound)_ | _(unbound)_ |
| CF_encoderlstm_25_25_qi0_20260605_082211_7 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Mean temperature rose 24.08 C -> 28.00 C and crossed the 25 C boundary above which Waldmann et al. (2014) identify Arrhenius-driven SEI growth as the dominant aging mode. |
| CF_encoderlstm_25_25_qi0_20260605_082211_7 | Phenomenon_CapacityFade | _(unbound)_ | _(unbound)_ |
| CF_encoderlstm_25_25_qi0_20260605_082211_8 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Mean temperature rose 24.08 C -> 28.01 C and crossed the 25 C boundary above which Waldmann et al. (2014) identify Arrhenius-driven SEI growth as the dominant aging mode. |
| CF_encoderlstm_25_25_qi0_20260605_082211_8 | Phenomenon_CapacityFade | _(unbound)_ | _(unbound)_ |
| CF_encoderlstm_25_25_qi0_20260605_082211_9 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Mean temperature rose 24.08 C -> 28.01 C and crossed the 25 C boundary above which Waldmann et al. (2014) identify Arrhenius-driven SEI growth as the dominant aging mode. |
| CF_encoderlstm_25_25_qi0_20260605_082211_9 | Phenomenon_CapacityFade | _(unbound)_ | _(unbound)_ |
| CF_encoderlstm_25_25_qi0_20260605_082211_10 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Mean temperature rose 24.08 C -> 27.99 C and crossed the 25 C boundary above which Waldmann et al. (2014) identify Arrhenius-driven SEI growth as the dominant aging mode. |
| CF_encoderlstm_25_25_qi0_20260605_082211_10 | Phenomenon_CapacityFade | _(unbound)_ | _(unbound)_ |
| CF_encoderlstm_25_25_qi0_20260605_082211_11 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Mean temperature rose 24.08 C -> 28.00 C and crossed the 25 C boundary above which Waldmann et al. (2014) identify Arrhenius-driven SEI growth as the dominant aging mode. |
| CF_encoderlstm_25_25_qi0_20260605_082211_11 | Phenomenon_CapacityFade | _(unbound)_ | _(unbound)_ |
| CF_encoderlstm_25_25_qi0_20260605_082211_12 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Mean temperature rose 24.08 C -> 28.00 C and crossed the 25 C boundary above which Waldmann et al. (2014) identify Arrhenius-driven SEI growth as the dominant aging mode. |
| CF_encoderlstm_25_25_qi0_20260605_082211_12 | Phenomenon_CapacityFade | _(unbound)_ | _(unbound)_ |
| CF_encoderlstm_25_25_qi0_20260605_082211_13 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Mean temperature rose 24.08 C -> 27.99 C and crossed the 25 C boundary above which Waldmann et al. (2014) identify Arrhenius-driven SEI growth as the dominant aging mode. |
| CF_encoderlstm_25_25_qi0_20260605_082211_13 | Phenomenon_CapacityFade | _(unbound)_ | _(unbound)_ |
| CF_encoderlstm_25_25_qi0_20260605_082211_14 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Mean temperature rose 24.08 C -> 28.00 C and crossed the 25 C boundary above which Waldmann et al. (2014) identify Arrhenius-driven SEI growth as the dominant aging mode. |
| CF_encoderlstm_25_25_qi0_20260605_082211_14 | Phenomenon_CapacityFade | _(unbound)_ | _(unbound)_ |
| CF_encoderlstm_25_25_qi0_20260605_082211_15 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Mean temperature rose 24.08 C -> 28.00 C and crossed the 25 C boundary above which Waldmann et al. (2014) identify Arrhenius-driven SEI growth as the dominant aging mode. |
| CF_encoderlstm_25_25_qi0_20260605_082211_15 | Phenomenon_CapacityFade | _(unbound)_ | _(unbound)_ |
| CF_encoderlstm_25_25_qi0_20260605_082211_16 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Mean temperature rose 24.08 C -> 28.00 C and crossed the 25 C boundary above which Waldmann et al. (2014) identify Arrhenius-driven SEI growth as the dominant aging mode. |
| CF_encoderlstm_25_25_qi0_20260605_082211_16 | Phenomenon_CapacityFade | _(unbound)_ | _(unbound)_ |
| CF_encoderlstm_25_25_qi0_20260605_082211_17 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Mean temperature rose 24.08 C -> 28.00 C and crossed the 25 C boundary above which Waldmann et al. (2014) identify Arrhenius-driven SEI growth as the dominant aging mode. |
| CF_encoderlstm_25_25_qi0_20260605_082211_17 | Phenomenon_CapacityFade | _(unbound)_ | _(unbound)_ |
| CF_encoderlstm_25_25_qi0_20260605_082211_18 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Mean temperature rose 24.08 C -> 28.00 C and crossed the 25 C boundary above which Waldmann et al. (2014) identify Arrhenius-driven SEI growth as the dominant aging mode. |
| CF_encoderlstm_25_25_qi0_20260605_082211_18 | Phenomenon_CapacityFade | _(unbound)_ | _(unbound)_ |
| CF_encoderlstm_25_25_qi0_20260605_082211_19 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Mean temperature rose 24.08 C -> 28.00 C and crossed the 25 C boundary above which Waldmann et al. (2014) identify Arrhenius-driven SEI growth as the dominant aging mode. |
| CF_encoderlstm_25_25_qi0_20260605_082211_19 | Phenomenon_CapacityFade | _(unbound)_ | _(unbound)_ |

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
| Cell_A123_LFP_18650__300749_006__encoderlstm_25_25_qi0_20260605_082211 | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift | As the cell ages, the effective overpotential under a given current grows: the discharge / charge voltage curve flattens earlier and incremental-capacity (ICA) peaks shift toward lower voltages. Wang et al. (ACS Omega 2022) report that at 90% SOH after high-T aging the SEI-film resistance and charge-transfer resistance approximately double versus a fresh cell, which is exactly the observed |dV/dt| / ICA-shift signature. |
| Cell_A123_LFP_18650__300749_006__encoderlstm_25_25_qi0_20260605_082211 | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load | Aged cells dissipate more energy as heat under the same applied current because Joule heat scales with I^2*R and R has grown. Wang et al. (ACS Omega 2022) report 'when SOH is degraded significantly, the cell impedance has increased very significantly, resulting in an increase in Joule heating', and 'with further aging the temperature rise rate increases significantly'. Waldmann et al. (J. Power Sources 2014) frame the same phenomenon via an Arrhenius plot on cycled 18650 cells and identify 25 C as the regime boundary between cold-side lithium plating and warm-side SEI / cathode degradation. |
| Cell_A123_LFP_18650__300749_006__encoderlstm_25_25_qi0_20260605_082211 | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load | Aged cells dissipate more energy as heat under the same applied current because Joule heat scales with I^2*R and R has grown. Wang et al. (ACS Omega 2022) report \'when SOH is degraded significantly, the cell impedance has increased very significantly, resulting in an increase in Joule heating\', and \'with further aging the temperature rise rate increases significantly\'. Waldmann et al. (J. Power Sources 2014) frame the same phenomenon via an Arrhenius plot on cycled 18650 cells and identify 25 C as the regime boundary between cold-side lithium plating and warm-side SEI / cathode degradation. |
| Cell_A123_LFP_18650__300749_006__encoderlstm_25_25_qi0_20260605_082211 | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth | The cell's effective ohmic + interface resistance grows with cycles (SEI thickening, contact loss, electrolyte depletion). At every change in current the terminal voltage shifts by R_internal*dI plus the polarization overpotential, so |dV/dI| at step transitions probes resistance directly. Schmitt et al. (J. Power Sources 2025) report across 814 commercial NMC / NCA / LFP cells that capacity fade and 10-second DC-pulse resistance increase follow a power-law relationship with strong negative Pearson correlation (>97% of cells). |
| Cell_A123_LFP_18650__300749_006__encoderlstm_25_25_qi0_20260605_082211 | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth | The cell\'s effective ohmic + interface resistance grows with cycles (SEI thickening, contact loss, electrolyte depletion). At every change in current the terminal voltage shifts by R_internal*dI plus the polarization overpotential, so |dV/dI| at step transitions probes resistance directly. Schmitt et al. (J. Power Sources 2025) report across 814 commercial NMC / NCA / LFP cells that capacity fade and 10-second DC-pulse resistance increase follow a power-law relationship with strong negative Pearson correlation (>97% of cells). |
| Cell_A123_LFP_18650__300749_006__encoderlstm_25_25_qi0_20260605_082211 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Temperature-enhanced SEI growth following Arrhenius kinetics. Mean operating temperature is the dominant accelerator. |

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
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_35 | Across 665 steps of sustained ~4.000 A load, temperature shifted by -3.984 C (dT/dt = -0.0060 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_9 | Voltage curve flattens steeply during 2539 steps of sustained ~2.066 A: |dV/dt| peaks at 0.7099 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_11 | Voltage curve flattens steeply during 670 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0513 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_8 | Voltage curve flattens steeply during 671 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0500 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_23 | Across 673 steps of sustained ~4.000 A load, temperature shifted by -4.056 C (dT/dt = -0.0060 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_36 | Across 644 steps of sustained ~4.000 A load, temperature shifted by -4.112 C (dT/dt = -0.0064 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_18 | Voltage curve flattens steeply during 1015 steps of sustained ~2.897 A: |dV/dt| peaks at 0.0373 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_082211_22 | At 73 current step transition(s) the cell's effective dV/dI sat at a median of 0.2841 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell. | high | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth |
| SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_082211_22 | At 73 current step transition(s) the cell\'s effective dV/dI sat at a median of 0.2841 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell. | high | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_37 | Across 669 steps of sustained ~4.000 A load, temperature shifted by -5.619 C (dT/dt = -0.0084 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_24 | Across 872 steps of sustained ~3.285 A load, temperature shifted by -5.750 C (dT/dt = -0.0066 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_38 | Across 2442 steps of sustained ~2.139 A load, temperature shifted by -5.853 C (dT/dt = -0.0024 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_2 | Voltage curve flattens steeply during 673 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0470 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_19 | Voltage curve flattens steeply during 642 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0286 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_39 | Across 643 steps of sustained ~4.000 A load, temperature shifted by -4.113 C (dT/dt = -0.0064 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_3 | Voltage curve flattens steeply during 2542 steps of sustained ~2.068 A: |dV/dt| peaks at 0.7096 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_25 | Across 673 steps of sustained ~4.000 A load, temperature shifted by -5.354 C (dT/dt = -0.0080 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_16 | Voltage curve flattens steeply during 643 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0286 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_40 | Across 668 steps of sustained ~4.000 A load, temperature shifted by -5.675 C (dT/dt = -0.0085 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_4 | Voltage curve flattens steeply during 957 steps of sustained ~2.997 A: |dV/dt| peaks at 0.0283 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_26 | Across 2449 steps of sustained ~2.144 A load, temperature shifted by -5.982 C (dT/dt = -0.0024 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_5 | Voltage curve flattens steeply during 672 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0483 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_14 | Voltage curve flattens steeply during 669 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0536 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_41 | Across 925 steps of sustained ~3.170 A load, temperature shifted by -5.574 C (dT/dt = -0.0060 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_15 | Voltage curve flattens steeply during 2535 steps of sustained ~2.064 A: |dV/dt| peaks at 0.7101 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_6 | Voltage curve flattens steeply during 669 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0456 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_27 | Across 872 steps of sustained ~3.281 A load, temperature shifted by -5.754 C (dT/dt = -0.0066 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_7 | Voltage curve flattens steeply during 647 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0284 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_12 | Voltage curve flattens steeply during 665 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0435 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_42 | Across 642 steps of sustained ~4.000 A load, temperature shifted by -4.032 C (dT/dt = -0.0063 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_28 | Across 672 steps of sustained ~4.000 A load, temperature shifted by -5.420 C (dT/dt = -0.0081 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_21 | Voltage curve flattens steeply during 1500 steps of sustained ~1.500 A: |dV/dt| peaks at 0.0219 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_43 | Across 667 steps of sustained ~4.000 A load, temperature shifted by -5.823 C (dT/dt = -0.0087 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_29 | Across 669 steps of sustained ~4.000 A load, temperature shifted by -4.106 C (dT/dt = -0.0061 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_17 | Voltage curve flattens steeply during 668 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0552 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_10 | Voltage curve flattens steeply during 646 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0284 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_30 | Across 647 steps of sustained ~4.000 A load, temperature shifted by -4.153 C (dT/dt = -0.0064 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_31 | Across 671 steps of sustained ~4.000 A load, temperature shifted by -5.427 C (dT/dt = -0.0081 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_0 | Voltage curve flattens steeply during 673 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0467 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_44 | Across 1500 steps of sustained ~1.500 A load, temperature shifted by -6.923 C (dT/dt = -0.0046 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_13 | Voltage curve flattens steeply during 644 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0286 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_32 | Across 2445 steps of sustained ~2.142 A load, temperature shifted by -5.911 C (dT/dt = -0.0024 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_33 | Across 646 steps of sustained ~4.000 A load, temperature shifted by -4.186 C (dT/dt = -0.0065 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_20 | Voltage curve flattens steeply during 667 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0581 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_34 | Across 670 steps of sustained ~4.000 A load, temperature shifted by -5.478 C (dT/dt = -0.0082 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_1 | Voltage curve flattens steeply during 959 steps of sustained ~2.995 A: |dV/dt| peaks at 0.0283 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |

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
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_35 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -3.984 C, dT/dt = -0.0060 C/step over 665 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_9 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.7099 V/step, mean = 0.0009 V/step over 2539 sustained steps at |I| ~ 2.066 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_9 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.7099 V/step, mean = 0.0009 V/step over 2539 sustained steps at |I| ~ 2.066 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_11 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0513 V/step, mean = 0.0014 V/step over 670 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_11 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0513 V/step, mean = 0.0014 V/step over 670 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_8 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0500 V/step, mean = 0.0014 V/step over 671 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_8 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0500 V/step, mean = 0.0014 V/step over 671 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_23 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -4.056 C, dT/dt = -0.0060 C/step over 673 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_36 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -4.112 C, dT/dt = -0.0064 C/step over 644 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_18 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0373 V/step, mean = 0.0008 V/step over 1015 sustained steps at |I| ~ 2.897 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_18 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0373 V/step, mean = 0.0008 V/step over 1015 sustained steps at |I| ~ 2.897 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_082211_22 | Internal Resistance Growth | Find timesteps with |dI| > 0.05 * nominal_capacity (~60 mA for a 1.2 Ah cell) and compute R_eff = |dV / dI|. A fresh quality 18650 (e.g. Samsung 25R) shows ~25-50 mOhm DC-IR (Battery University BU-902); end-of-life cells reach 2-10x the fresh value (Schmitt et al. 2025). The detector emits when median R_eff at step transitions exceeds 0.05 Ohm, i.e. at least doubled vs the fresh-cell baseline. | |dV/dI| across 73 current step(s): median = 0.2841 Ohm, max = 1.8083 Ohm (threshold 0.0500 Ohm; fresh 18650 ~ 0.03 Ohm) | Reduce current step magnitudes; introduce rest periods so the next pulse starts from equilibrium. If R has more than tripled, retire the cell. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_37 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -5.619 C, dT/dt = -0.0084 C/step over 669 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_24 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -5.750 C, dT/dt = -0.0066 C/step over 872 steps at |I| ~ 3.285 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_38 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -5.853 C, dT/dt = -0.0024 C/step over 2442 steps at |I| ~ 2.139 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_2 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0470 V/step, mean = 0.0013 V/step over 673 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_2 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0470 V/step, mean = 0.0013 V/step over 673 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_19 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0286 V/step, mean = 0.0011 V/step over 642 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_19 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0286 V/step, mean = 0.0011 V/step over 642 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_39 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -4.113 C, dT/dt = -0.0064 C/step over 643 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_3 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.7096 V/step, mean = 0.0009 V/step over 2542 sustained steps at |I| ~ 2.068 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_3 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.7096 V/step, mean = 0.0009 V/step over 2542 sustained steps at |I| ~ 2.068 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_25 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -5.354 C, dT/dt = -0.0080 C/step over 673 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_16 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0286 V/step, mean = 0.0011 V/step over 643 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_16 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0286 V/step, mean = 0.0011 V/step over 643 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_40 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -5.675 C, dT/dt = -0.0085 C/step over 668 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_4 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0283 V/step, mean = 0.0008 V/step over 957 sustained steps at |I| ~ 2.997 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_4 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0283 V/step, mean = 0.0008 V/step over 957 sustained steps at |I| ~ 2.997 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_26 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -5.982 C, dT/dt = -0.0024 C/step over 2449 steps at |I| ~ 2.144 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_5 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0483 V/step, mean = 0.0014 V/step over 672 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_5 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0483 V/step, mean = 0.0014 V/step over 672 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_14 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0536 V/step, mean = 0.0014 V/step over 669 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_14 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0536 V/step, mean = 0.0014 V/step over 669 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_41 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -5.574 C, dT/dt = -0.0060 C/step over 925 steps at |I| ~ 3.170 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_15 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.7101 V/step, mean = 0.0009 V/step over 2535 sustained steps at |I| ~ 2.064 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_15 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.7101 V/step, mean = 0.0009 V/step over 2535 sustained steps at |I| ~ 2.064 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_6 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0456 V/step, mean = 0.0013 V/step over 669 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_6 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0456 V/step, mean = 0.0013 V/step over 669 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_27 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -5.754 C, dT/dt = -0.0066 C/step over 872 steps at |I| ~ 3.281 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_7 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0284 V/step, mean = 0.0011 V/step over 647 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_7 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0284 V/step, mean = 0.0011 V/step over 647 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_12 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0435 V/step, mean = 0.0013 V/step over 665 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_12 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0435 V/step, mean = 0.0013 V/step over 665 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_42 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -4.032 C, dT/dt = -0.0063 C/step over 642 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_28 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -5.420 C, dT/dt = -0.0081 C/step over 672 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_21 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0219 V/step, mean = 0.0005 V/step over 1500 sustained steps at |I| ~ 1.500 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_21 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0219 V/step, mean = 0.0005 V/step over 1500 sustained steps at |I| ~ 1.500 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_43 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -5.823 C, dT/dt = -0.0087 C/step over 667 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_29 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -4.106 C, dT/dt = -0.0061 C/step over 669 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_17 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0552 V/step, mean = 0.0014 V/step over 668 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_17 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0552 V/step, mean = 0.0014 V/step over 668 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_10 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0284 V/step, mean = 0.0011 V/step over 646 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_10 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0284 V/step, mean = 0.0011 V/step over 646 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_30 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -4.153 C, dT/dt = -0.0064 C/step over 647 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_31 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -5.427 C, dT/dt = -0.0081 C/step over 671 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_0 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0467 V/step, mean = 0.0013 V/step over 673 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_0 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0467 V/step, mean = 0.0013 V/step over 673 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_44 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -6.923 C, dT/dt = -0.0046 C/step over 1500 steps at |I| ~ 1.500 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_13 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0286 V/step, mean = 0.0011 V/step over 644 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_13 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0286 V/step, mean = 0.0011 V/step over 644 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_32 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -5.911 C, dT/dt = -0.0024 C/step over 2445 steps at |I| ~ 2.142 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_33 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -4.186 C, dT/dt = -0.0065 C/step over 646 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_20 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0581 V/step, mean = 0.0014 V/step over 667 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_20 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0581 V/step, mean = 0.0014 V/step over 667 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_082211_34 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -5.478 C, dT/dt = -0.0082 C/step over 670 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_1 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0283 V/step, mean = 0.0008 V/step over 959 sustained steps at |I| ~ 2.995 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_082211_1 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0283 V/step, mean = 0.0008 V/step over 959 sustained steps at |I| ~ 2.995 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |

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
| _(empty)_ | _(empty)_ | _(empty)_ | _(empty)_ | _(empty)_ | _(empty)_ |

---

## 7. Artefacts

- OWL graph: `encoderlstm_25_25_qi0_20260605_082211_graph.owl`
- JSON context: `encoderlstm_25_25_qi0_20260605_082211_graph.json`
- This summary: `encoderlstm_25_25_qi0_20260605_082211_summary.md`

_Source ontology_: `E:\Counterfactual-explanation\Data\Ontologies\Energetic\battery_xai_ontology.owl`
