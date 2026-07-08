# SOH Knowledge Graph Result

- **Use case**: `battery_soh`
- **Method**: `genetic`
- **Model**: SOH ENCODERLSTM Model (25_25)
- **Direction**: greater (CF aims to increase SOH)
- **Run id**: `encoderlstm_25_25_qi0_20260605_230337`
- **Generated**: 2026-06-05T23:03:39.374324

## 1. Cell under investigation

- **Name**: A123 LFP 18650 (300749-006)
- **Part number**: 300749-006
- **Individual**: `Cell_A123_LFP_18650__300749_006__encoderlstm_25_25_qi0_20260605_230337`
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
| Current | A | -0.0000 | 4.0005 | 2.2841 | 1.8220 | -0.0000 | 4.0002 |
| Voltage | V | -0.0000 | 3.5983 | 2.2557 | 1.5824 | -0.0000 | 3.4616 |
| Temperature | C | 0.0000 | 55.8867 | 32.3419 | 22.6845 | 0.0000 | 50.2118 |

## 3. Model prediction on the query

The model **SOH ENCODERLSTM Model (25_25)** predicts **SOH = 0.8797** for the cell above using the input window summarised in section 2.

The counterfactual generator (`genetic`) was asked to find inputs whose predicted SOH would be **greater** than this baseline.

## 4. What happened to this cell (observable phenomena)

We track a small, scientifically-grounded set of phenomena that can be detected directly from the I / V / T traces of this single window. For **SOH** the catalogue is: polarization-driven voltage curve shift, internal resistance growth, capacity fade via shortened CC phase, and temperature rise under load. Each carries an observability rule, a mitigation hint and the citations that ground it.

**42 observable phenomenon event(s)** were detected. Each is materialised as an `OperatingEpisode` individual in the KG and linked to the underlying `BatteryPhenomenon` it instantiates.

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_0`, severity = `high`)
  - When: timesteps 0-916 (917 steps)
  - Magnitude: 0.0690 V/step
  - Narrative: Voltage curve flattens steeply during 917 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0690 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0690 V/step, mean = 0.0011 V/step over 917 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_1`, severity = `high`)
  - When: timesteps 1500-2410 (911 steps)
  - Magnitude: 0.0373 V/step
  - Narrative: Voltage curve flattens steeply during 911 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0373 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0373 V/step, mean = 0.0010 V/step over 911 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_2`, severity = `high`)
  - When: timesteps 3000-3912 (913 steps)
  - Magnitude: 0.0474 V/step
  - Narrative: Voltage curve flattens steeply during 913 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0474 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0474 V/step, mean = 0.0010 V/step over 913 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_3`, severity = `high`)
  - When: timesteps 4500-6916 (2417 steps)
  - Magnitude: 0.8126 V/step
  - Narrative: Voltage curve flattens steeply during 2417 steps of sustained ~2.449 A: |dV/dt| peaks at 0.8126 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.8126 V/step, mean = 0.0011 V/step over 2417 sustained steps at |I| ~ 2.449 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_4`, severity = `high`)
  - When: timesteps 7500-8409 (910 steps)
  - Magnitude: 0.0374 V/step
  - Narrative: Voltage curve flattens steeply during 910 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0374 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0374 V/step, mean = 0.0010 V/step over 910 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_5`, severity = `high`)
  - When: timesteps 9000-9912 (913 steps)
  - Magnitude: 0.0477 V/step
  - Narrative: Voltage curve flattens steeply during 913 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0477 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0477 V/step, mean = 0.0010 V/step over 913 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_6`, severity = `high`)
  - When: timesteps 10500-11415 (916 steps)
  - Magnitude: 0.0689 V/step
  - Narrative: Voltage curve flattens steeply during 916 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0689 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0689 V/step, mean = 0.0011 V/step over 916 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_7`, severity = `high`)
  - When: timesteps 12000-12909 (910 steps)
  - Magnitude: 0.0373 V/step
  - Narrative: Voltage curve flattens steeply during 910 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0373 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0373 V/step, mean = 0.0010 V/step over 910 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_8`, severity = `high`)
  - When: timesteps 13500-14412 (913 steps)
  - Magnitude: 0.0481 V/step
  - Narrative: Voltage curve flattens steeply during 913 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0481 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0481 V/step, mean = 0.0010 V/step over 913 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_9`, severity = `high`)
  - When: timesteps 15000-17415 (2416 steps)
  - Magnitude: 0.8124 V/step
  - Narrative: Voltage curve flattens steeply during 2416 steps of sustained ~2.448 A: |dV/dt| peaks at 0.8124 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.8124 V/step, mean = 0.0011 V/step over 2416 sustained steps at |I| ~ 2.448 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_10`, severity = `high`)
  - When: timesteps 18000-18908 (909 steps)
  - Magnitude: 0.0371 V/step
  - Narrative: Voltage curve flattens steeply during 909 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0371 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0371 V/step, mean = 0.0010 V/step over 909 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_11`, severity = `high`)
  - When: timesteps 19500-20411 (912 steps)
  - Magnitude: 0.0484 V/step
  - Narrative: Voltage curve flattens steeply during 912 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0484 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0484 V/step, mean = 0.0010 V/step over 912 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_12`, severity = `high`)
  - When: timesteps 21000-21915 (916 steps)
  - Magnitude: 0.0687 V/step
  - Narrative: Voltage curve flattens steeply during 916 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0687 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0687 V/step, mean = 0.0011 V/step over 916 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_13`, severity = `high`)
  - When: timesteps 22500-23408 (909 steps)
  - Magnitude: 0.0372 V/step
  - Narrative: Voltage curve flattens steeply during 909 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0372 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0372 V/step, mean = 0.0010 V/step over 909 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_14`, severity = `high`)
  - When: timesteps 24000-24911 (912 steps)
  - Magnitude: 0.0489 V/step
  - Narrative: Voltage curve flattens steeply during 912 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0489 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0489 V/step, mean = 0.0010 V/step over 912 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_15`, severity = `high`)
  - When: timesteps 25500-27914 (2415 steps)
  - Magnitude: 0.8123 V/step
  - Narrative: Voltage curve flattens steeply during 2415 steps of sustained ~2.447 A: |dV/dt| peaks at 0.8123 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.8123 V/step, mean = 0.0011 V/step over 2415 sustained steps at |I| ~ 2.447 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_16`, severity = `high`)
  - When: timesteps 28500-29407 (908 steps)
  - Magnitude: 0.0370 V/step
  - Narrative: Voltage curve flattens steeply during 908 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0370 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0370 V/step, mean = 0.0010 V/step over 908 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_17`, severity = `high`)
  - When: timesteps 30000-30911 (912 steps)
  - Magnitude: 0.0495 V/step
  - Narrative: Voltage curve flattens steeply during 912 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0495 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0495 V/step, mean = 0.0010 V/step over 912 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_18`, severity = `high`)
  - When: timesteps 31500-32414 (915 steps)
  - Magnitude: 0.0688 V/step
  - Narrative: Voltage curve flattens steeply during 915 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0688 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0688 V/step, mean = 0.0011 V/step over 915 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_19`, severity = `high`)
  - When: timesteps 33000-33907 (908 steps)
  - Magnitude: 0.0369 V/step
  - Narrative: Voltage curve flattens steeply during 908 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0369 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0369 V/step, mean = 0.0010 V/step over 908 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_20`, severity = `high`)
  - When: timesteps 34500-35410 (911 steps)
  - Magnitude: 0.0497 V/step
  - Narrative: Voltage curve flattens steeply during 911 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0497 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0497 V/step, mean = 0.0010 V/step over 911 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_21`, severity = `high`)
  - When: timesteps 36000-37499 (1500 steps)
  - Magnitude: 0.0399 V/step
  - Narrative: Voltage curve flattens steeply during 1500 steps of sustained ~1.500 A: |dV/dt| peaks at 0.0399 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0399 V/step, mean = 0.0006 V/step over 1500 sustained steps at |I| ~ 1.500 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Internal Resistance Growth** (`SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_230337_22`, severity = `high`)
  - When: timesteps 5999-26999 (21001 steps)
  - Magnitude: 0.3250 Ohm
  - Narrative: At 3 current step transition(s) the cell's effective dV/dI sat at a median of 0.3250 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell.
  - **Observed signal**: |dV/dI| across 3 current step(s): median = 0.3250 Ohm, max = 0.3250 Ohm (threshold 0.0500 Ohm; fresh 18650 ~ 0.03 Ohm)
  - Triggers phenomenon(a): Internal Resistance Growth
  - **Phenomenon class**: `ResistanceIncrease`
  - **Observability rule**: Find timesteps with |dI| > 0.05 * nominal_capacity (~60 mA for a 1.2 Ah cell) and compute R_eff = |dV / dI|. A fresh quality 18650 (e.g. Samsung 25R) shows ~25-50 mOhm DC-IR (Battery University BU-902); end-of-life cells reach 2-10x the fresh value (Schmitt et al. 2025). The detector emits when median R_eff at step transitions exceeds 0.05 Ohm, i.e. at least doubled vs the fresh-cell baseline.
  - **Mitigation hint**: Reduce current step magnitudes; introduce rest periods so the next pulse starts from equilibrium. If R has more than tripled, retire the cell.
  - **References**: Schmitt et al. 2025, J. Power Sources 645, 237907 - How degradation of Li-ion batteries impacts capacity fade and resistance increase - https://doi.org/10.1016/j.jpowsour.2025.237907; Battery University BU-902 - How does internal resistance affect performance? - https://batteryuniversity.com/article/how-does-internal-resistance-affect-performance
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_23`, severity = `low`)
  - When: timesteps 0-916 (917 steps)
  - Magnitude: -1.0382 C
  - Narrative: Across 917 steps of sustained ~4.000 A load, temperature shifted by -1.038 C (dT/dt = -0.0011 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -1.038 C, dT/dt = -0.0011 C/step over 917 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_24`, severity = `high`)
  - When: timesteps 1500-2410 (911 steps)
  - Magnitude: -7.1598 C
  - Narrative: Across 911 steps of sustained ~4.000 A load, temperature shifted by -7.160 C (dT/dt = -0.0079 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -7.160 C, dT/dt = -0.0079 C/step over 911 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_25`, severity = `medium`)
  - When: timesteps 3000-3912 (913 steps)
  - Magnitude: -2.0798 C
  - Narrative: Across 913 steps of sustained ~4.000 A load, temperature shifted by -2.080 C (dT/dt = -0.0023 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -2.080 C, dT/dt = -0.0023 C/step over 913 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_26`, severity = `low`)
  - When: timesteps 4500-6916 (2417 steps)
  - Magnitude: -1.0228 C
  - Narrative: Across 2417 steps of sustained ~2.449 A load, temperature shifted by -1.023 C (dT/dt = -0.0004 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -1.023 C, dT/dt = -0.0004 C/step over 2417 steps at |I| ~ 2.449 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_27`, severity = `high`)
  - When: timesteps 7500-8409 (910 steps)
  - Magnitude: -7.1608 C
  - Narrative: Across 910 steps of sustained ~4.000 A load, temperature shifted by -7.161 C (dT/dt = -0.0079 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -7.161 C, dT/dt = -0.0079 C/step over 910 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_28`, severity = `medium`)
  - When: timesteps 9000-9912 (913 steps)
  - Magnitude: -2.0700 C
  - Narrative: Across 913 steps of sustained ~4.000 A load, temperature shifted by -2.070 C (dT/dt = -0.0023 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -2.070 C, dT/dt = -0.0023 C/step over 913 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_29`, severity = `high`)
  - When: timesteps 12000-12909 (910 steps)
  - Magnitude: -7.1534 C
  - Narrative: Across 910 steps of sustained ~4.000 A load, temperature shifted by -7.153 C (dT/dt = -0.0079 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -7.153 C, dT/dt = -0.0079 C/step over 910 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_30`, severity = `medium`)
  - When: timesteps 13500-14412 (913 steps)
  - Magnitude: -2.0349 C
  - Narrative: Across 913 steps of sustained ~4.000 A load, temperature shifted by -2.035 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -2.035 C, dT/dt = -0.0022 C/step over 913 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_31`, severity = `high`)
  - When: timesteps 18000-18908 (909 steps)
  - Magnitude: -7.1416 C
  - Narrative: Across 909 steps of sustained ~4.000 A load, temperature shifted by -7.142 C (dT/dt = -0.0079 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -7.142 C, dT/dt = -0.0079 C/step over 909 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_32`, severity = `medium`)
  - When: timesteps 19500-20411 (912 steps)
  - Magnitude: -2.0081 C
  - Narrative: Across 912 steps of sustained ~4.000 A load, temperature shifted by -2.008 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -2.008 C, dT/dt = -0.0022 C/step over 912 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_33`, severity = `low`)
  - When: timesteps 21000-21915 (916 steps)
  - Magnitude: -1.0098 C
  - Narrative: Across 916 steps of sustained ~4.000 A load, temperature shifted by -1.010 C (dT/dt = -0.0011 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -1.010 C, dT/dt = -0.0011 C/step over 916 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_34`, severity = `high`)
  - When: timesteps 22500-23408 (909 steps)
  - Magnitude: -7.1415 C
  - Narrative: Across 909 steps of sustained ~4.000 A load, temperature shifted by -7.142 C (dT/dt = -0.0079 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -7.142 C, dT/dt = -0.0079 C/step over 909 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_35`, severity = `medium`)
  - When: timesteps 24000-24911 (912 steps)
  - Magnitude: -2.0423 C
  - Narrative: Across 912 steps of sustained ~4.000 A load, temperature shifted by -2.042 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -2.042 C, dT/dt = -0.0022 C/step over 912 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_36`, severity = `low`)
  - When: timesteps 25500-27914 (2415 steps)
  - Magnitude: -1.0021 C
  - Narrative: Across 2415 steps of sustained ~2.447 A load, temperature shifted by -1.002 C (dT/dt = -0.0004 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -1.002 C, dT/dt = -0.0004 C/step over 2415 steps at |I| ~ 2.447 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_37`, severity = `high`)
  - When: timesteps 28500-29407 (908 steps)
  - Magnitude: -7.1491 C
  - Narrative: Across 908 steps of sustained ~4.000 A load, temperature shifted by -7.149 C (dT/dt = -0.0079 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -7.149 C, dT/dt = -0.0079 C/step over 908 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_38`, severity = `medium`)
  - When: timesteps 30000-30911 (912 steps)
  - Magnitude: -2.0301 C
  - Narrative: Across 912 steps of sustained ~4.000 A load, temperature shifted by -2.030 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -2.030 C, dT/dt = -0.0022 C/step over 912 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_39`, severity = `high`)
  - When: timesteps 33000-33907 (908 steps)
  - Magnitude: -7.1259 C
  - Narrative: Across 908 steps of sustained ~4.000 A load, temperature shifted by -7.126 C (dT/dt = -0.0079 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -7.126 C, dT/dt = -0.0079 C/step over 908 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_40`, severity = `medium`)
  - When: timesteps 34500-35410 (911 steps)
  - Magnitude: -2.0430 C
  - Narrative: Across 911 steps of sustained ~4.000 A load, temperature shifted by -2.043 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -2.043 C, dT/dt = -0.0022 C/step over 911 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_41`, severity = `high`)
  - When: timesteps 36000-37499 (1500 steps)
  - Magnitude: -3.1565 C
  - Narrative: Across 1500 steps of sustained ~1.500 A load, temperature shifted by -3.157 C (dT/dt = -0.0021 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -3.157 C, dT/dt = -0.0021 C/step over 1500 steps at |I| ~ 1.500 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112

## 5. Counterfactual explanations (20)

### CF_encoderlstm_25_25_qi0_20260605_230337_0

- **Predicted SOH**: 0.9042 (delta = +0.0245 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.2841 | 2.5863 | 4.0005 | 4.8579 | -0.0000 | -0.6138 | +0.3022 | + |
| Voltage | V | 2.2557 | 2.7030 | 3.5983 | 3.5983 | -0.0000 | 1.3596 | +0.4473 | + |
| Temperature | C | 32.3419 | 44.9839 | 55.8867 | 52.7058 | 0.0000 | 30.4285 | +12.6420 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever.
  - Aggregate shift: 55.8867 -> 52.7058 (delta = -3.1808)

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_0_0`, severity = `high`)
  - When: timesteps 0-2806 (2807 steps)
  - Magnitude: 2.2381 V/step
  - Narrative: Voltage curve flattens steeply during 2807 steps of sustained ~2.520 A: |dV/dt| peaks at 2.2381 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2381 V/step, mean = 0.0028 V/step over 2807 sustained steps at |I| ~ 2.520 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_0_1`, severity = `high`)
  - When: timesteps 2927-13305 (10379 steps)
  - Magnitude: 2.2382 V/step
  - Narrative: Voltage curve flattens steeply during 10379 steps of sustained ~2.702 A: |dV/dt| peaks at 2.2382 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2382 V/step, mean = 0.0027 V/step over 10379 sustained steps at |I| ~ 2.702 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_0_2`, severity = `high`)
  - When: timesteps 13426-23802 (10377 steps)
  - Magnitude: 2.2387 V/step
  - Narrative: Voltage curve flattens steeply during 10377 steps of sustained ~2.701 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2387 V/step, mean = 0.0027 V/step over 10377 sustained steps at |I| ~ 2.701 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_0_3`, severity = `high`)
  - When: timesteps 23923-34300 (10378 steps)
  - Magnitude: 2.2387 V/step
  - Narrative: Voltage curve flattens steeply during 10378 steps of sustained ~2.700 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2387 V/step, mean = 0.0027 V/step over 10378 sustained steps at |I| ~ 2.700 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_0_4`, severity = `high`)
  - When: timesteps 34421-37499 (3079 steps)
  - Magnitude: 2.2353 V/step
  - Narrative: Voltage curve flattens steeply during 3079 steps of sustained ~2.736 A: |dV/dt| peaks at 2.2353 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2353 V/step, mean = 0.0021 V/step over 3079 sustained steps at |I| ~ 2.736 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Internal Resistance Growth** (`SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_0_5`, severity = `high`)
  - When: timesteps 916-35999 (35084 steps)
  - Magnitude: 0.5584 Ohm
  - Narrative: At 45 current step transition(s) the cell's effective dV/dI sat at a median of 0.5584 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell.
  - **Observed signal**: |dV/dI| across 45 current step(s): median = 0.5584 Ohm, max = 0.7370 Ohm (threshold 0.0500 Ohm; fresh 18650 ~ 0.03 Ohm)
  - Triggers phenomenon(a): Internal Resistance Growth
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_0_6`, severity = `high`)
  - When: timesteps 0-2747 (2748 steps)
  - Magnitude: -22.2631 C
  - Narrative: Across 2748 steps of sustained ~2.573 A load, temperature shifted by -22.263 C (dT/dt = -0.0081 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.263 C, dT/dt = -0.0081 C/step over 2748 steps at |I| ~ 2.573 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_0_7`, severity = `high`)
  - When: timesteps 34483-37499 (3017 steps)
  - Magnitude: 16.0336 C
  - Narrative: Across 3017 steps of sustained ~2.791 A load, temperature shifted by +16.034 C (dT/dt = +0.0053 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = +16.034 C, dT/dt = +0.0053 C/step over 3017 steps at |I| ~ 2.791 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_230337_1

- **Predicted SOH**: 0.9043 (delta = +0.0246 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.2841 | 2.5884 | 4.0005 | 4.8262 | -0.0000 | -0.7623 | +0.3043 | + |
| Voltage | V | 2.2557 | 2.7030 | 3.5983 | 3.5983 | -0.0000 | 1.3596 | +0.4473 | + |
| Temperature | C | 32.3419 | 44.9462 | 55.8867 | 52.7058 | 0.0000 | 30.4285 | +12.6044 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever.
  - Aggregate shift: 55.8867 -> 52.7058 (delta = -3.1808)

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_1_0`, severity = `high`)
  - When: timesteps 0-1433 (1434 steps)
  - Magnitude: 2.2341 V/step
  - Narrative: Voltage curve flattens steeply during 1434 steps of sustained ~1.842 A: |dV/dt| peaks at 2.2341 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2341 V/step, mean = 0.0023 V/step over 1434 sustained steps at |I| ~ 1.842 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_1_1`, severity = `high`)
  - When: timesteps 1500-11844 (10345 steps)
  - Magnitude: 2.2382 V/step
  - Narrative: Voltage curve flattens steeply during 10345 steps of sustained ~2.713 A: |dV/dt| peaks at 2.2382 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2382 V/step, mean = 0.0026 V/step over 10345 sustained steps at |I| ~ 2.713 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_1_2`, severity = `high`)
  - When: timesteps 11985-22344 (10360 steps)
  - Magnitude: 2.2387 V/step
  - Narrative: Voltage curve flattens steeply during 10360 steps of sustained ~2.710 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2387 V/step, mean = 0.0027 V/step over 10360 sustained steps at |I| ~ 2.710 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_1_3`, severity = `high`)
  - When: timesteps 22484-32842 (10359 steps)
  - Magnitude: 2.2387 V/step
  - Narrative: Voltage curve flattens steeply during 10359 steps of sustained ~2.709 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2387 V/step, mean = 0.0027 V/step over 10359 sustained steps at |I| ~ 2.709 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_1_4`, severity = `high`)
  - When: timesteps 32982-37499 (4518 steps)
  - Magnitude: 2.2378 V/step
  - Narrative: Voltage curve flattens steeply during 4518 steps of sustained ~2.792 A: |dV/dt| peaks at 2.2378 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2378 V/step, mean = 0.0024 V/step over 4518 sustained steps at |I| ~ 2.792 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Internal Resistance Growth** (`SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_1_5`, severity = `high`)
  - When: timesteps 916-35999 (35084 steps)
  - Magnitude: 0.5585 Ohm
  - Narrative: At 45 current step transition(s) the cell's effective dV/dI sat at a median of 0.5585 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell.
  - **Observed signal**: |dV/dI| across 45 current step(s): median = 0.5585 Ohm, max = 0.7370 Ohm (threshold 0.0500 Ohm; fresh 18650 ~ 0.03 Ohm)
  - Triggers phenomenon(a): Internal Resistance Growth
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_1_6`, severity = `high`)
  - When: timesteps 0-1379 (1380 steps)
  - Magnitude: -22.2631 C
  - Narrative: Across 1380 steps of sustained ~1.911 A load, temperature shifted by -22.263 C (dT/dt = -0.0161 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.263 C, dT/dt = -0.0161 C/step over 1380 steps at |I| ~ 1.911 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_1_7`, severity = `high`)
  - When: timesteps 1500-11780 (10281 steps)
  - Magnitude: -22.2769 C
  - Narrative: Across 10281 steps of sustained ~2.729 A load, temperature shifted by -22.277 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.277 C, dT/dt = -0.0022 C/step over 10281 steps at |I| ~ 2.729 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_1_8`, severity = `high`)
  - When: timesteps 12000-22279 (10280 steps)
  - Magnitude: -22.2767 C
  - Narrative: Across 10280 steps of sustained ~2.730 A load, temperature shifted by -22.277 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.277 C, dT/dt = -0.0022 C/step over 10280 steps at |I| ~ 2.730 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_1_9`, severity = `high`)
  - When: timesteps 22500-32777 (10278 steps)
  - Magnitude: -22.2765 C
  - Narrative: Across 10278 steps of sustained ~2.730 A load, temperature shifted by -22.276 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.276 C, dT/dt = -0.0022 C/step over 10278 steps at |I| ~ 2.730 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_1_10`, severity = `high`)
  - When: timesteps 33000-37499 (4500 steps)
  - Magnitude: -6.3830 C
  - Narrative: Across 4500 steps of sustained ~2.803 A load, temperature shifted by -6.383 C (dT/dt = -0.0014 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -6.383 C, dT/dt = -0.0014 C/step over 4500 steps at |I| ~ 2.803 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_230337_2

- **Predicted SOH**: 0.9043 (delta = +0.0246 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.2841 | 2.5847 | 4.0005 | 4.8229 | -0.0000 | -0.7625 | +0.3005 | + |
| Voltage | V | 2.2557 | 2.7030 | 3.5983 | 3.5983 | -0.0000 | 1.3596 | +0.4473 | + |
| Temperature | C | 32.3419 | 44.9447 | 55.8867 | 52.7058 | 0.0000 | 30.4285 | +12.6028 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever.
  - Aggregate shift: 55.8867 -> 52.7058 (delta = -3.1808)

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_2_0`, severity = `high`)
  - When: timesteps 0-1434 (1435 steps)
  - Magnitude: 2.2341 V/step
  - Narrative: Voltage curve flattens steeply during 1435 steps of sustained ~1.841 A: |dV/dt| peaks at 2.2341 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2341 V/step, mean = 0.0023 V/step over 1435 sustained steps at |I| ~ 1.841 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_2_1`, severity = `high`)
  - When: timesteps 1500-11845 (10346 steps)
  - Magnitude: 2.2382 V/step
  - Narrative: Voltage curve flattens steeply during 10346 steps of sustained ~2.710 A: |dV/dt| peaks at 2.2382 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2382 V/step, mean = 0.0026 V/step over 10346 sustained steps at |I| ~ 2.710 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_2_2`, severity = `high`)
  - When: timesteps 11986-22345 (10360 steps)
  - Magnitude: 2.2387 V/step
  - Narrative: Voltage curve flattens steeply during 10360 steps of sustained ~2.707 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2387 V/step, mean = 0.0027 V/step over 10360 sustained steps at |I| ~ 2.707 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_2_3`, severity = `high`)
  - When: timesteps 22486-32843 (10358 steps)
  - Magnitude: 2.2387 V/step
  - Narrative: Voltage curve flattens steeply during 10358 steps of sustained ~2.705 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2387 V/step, mean = 0.0027 V/step over 10358 sustained steps at |I| ~ 2.705 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_2_4`, severity = `high`)
  - When: timesteps 32984-37499 (4516 steps)
  - Magnitude: 2.2378 V/step
  - Narrative: Voltage curve flattens steeply during 4516 steps of sustained ~2.788 A: |dV/dt| peaks at 2.2378 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2378 V/step, mean = 0.0024 V/step over 4516 sustained steps at |I| ~ 2.788 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Internal Resistance Growth** (`SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_2_5`, severity = `high`)
  - When: timesteps 916-35999 (35084 steps)
  - Magnitude: 0.5585 Ohm
  - Narrative: At 45 current step transition(s) the cell's effective dV/dI sat at a median of 0.5585 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell.
  - **Observed signal**: |dV/dI| across 45 current step(s): median = 0.5585 Ohm, max = 0.7370 Ohm (threshold 0.0500 Ohm; fresh 18650 ~ 0.03 Ohm)
  - Triggers phenomenon(a): Internal Resistance Growth
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_2_6`, severity = `high`)
  - When: timesteps 0-1380 (1381 steps)
  - Magnitude: -22.2631 C
  - Narrative: Across 1381 steps of sustained ~1.910 A load, temperature shifted by -22.263 C (dT/dt = -0.0161 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.263 C, dT/dt = -0.0161 C/step over 1381 steps at |I| ~ 1.910 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_2_7`, severity = `high`)
  - When: timesteps 1500-11780 (10281 steps)
  - Magnitude: -22.2769 C
  - Narrative: Across 10281 steps of sustained ~2.726 A load, temperature shifted by -22.277 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.277 C, dT/dt = -0.0022 C/step over 10281 steps at |I| ~ 2.726 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_2_8`, severity = `high`)
  - When: timesteps 12000-22280 (10281 steps)
  - Magnitude: -22.2767 C
  - Narrative: Across 10281 steps of sustained ~2.727 A load, temperature shifted by -22.277 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.277 C, dT/dt = -0.0022 C/step over 10281 steps at |I| ~ 2.727 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_2_9`, severity = `high`)
  - When: timesteps 22500-32778 (10279 steps)
  - Magnitude: -22.2765 C
  - Narrative: Across 10279 steps of sustained ~2.726 A load, temperature shifted by -22.276 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.276 C, dT/dt = -0.0022 C/step over 10279 steps at |I| ~ 2.726 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_2_10`, severity = `high`)
  - When: timesteps 33000-37499 (4500 steps)
  - Magnitude: -6.3861 C
  - Narrative: Across 4500 steps of sustained ~2.798 A load, temperature shifted by -6.386 C (dT/dt = -0.0014 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -6.386 C, dT/dt = -0.0014 C/step over 4500 steps at |I| ~ 2.798 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_230337_3

- **Predicted SOH**: 0.9043 (delta = +0.0246 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.2841 | 2.5834 | 4.0005 | 4.8207 | -0.0000 | -0.7623 | +0.2992 | + |
| Voltage | V | 2.2557 | 2.7030 | 3.5983 | 3.5983 | -0.0000 | 1.3596 | +0.4473 | + |
| Temperature | C | 32.3419 | 44.9441 | 55.8867 | 52.7058 | 0.0000 | 30.4285 | +12.6022 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever.
  - Aggregate shift: 55.8867 -> 52.7058 (delta = -3.1808)

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_3_0`, severity = `high`)
  - When: timesteps 0-1434 (1435 steps)
  - Magnitude: 2.2341 V/step
  - Narrative: Voltage curve flattens steeply during 1435 steps of sustained ~1.841 A: |dV/dt| peaks at 2.2341 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2341 V/step, mean = 0.0023 V/step over 1435 sustained steps at |I| ~ 1.841 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_3_1`, severity = `high`)
  - When: timesteps 1500-11846 (10347 steps)
  - Magnitude: 2.2382 V/step
  - Narrative: Voltage curve flattens steeply during 10347 steps of sustained ~2.708 A: |dV/dt| peaks at 2.2382 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2382 V/step, mean = 0.0026 V/step over 10347 sustained steps at |I| ~ 2.708 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_3_2`, severity = `high`)
  - When: timesteps 11987-22346 (10360 steps)
  - Magnitude: 2.2387 V/step
  - Narrative: Voltage curve flattens steeply during 10360 steps of sustained ~2.705 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2387 V/step, mean = 0.0027 V/step over 10360 sustained steps at |I| ~ 2.705 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_3_3`, severity = `high`)
  - When: timesteps 22487-32843 (10357 steps)
  - Magnitude: 2.2387 V/step
  - Narrative: Voltage curve flattens steeply during 10357 steps of sustained ~2.705 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2387 V/step, mean = 0.0027 V/step over 10357 sustained steps at |I| ~ 2.705 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_3_4`, severity = `high`)
  - When: timesteps 32984-37499 (4516 steps)
  - Magnitude: 2.2378 V/step
  - Narrative: Voltage curve flattens steeply during 4516 steps of sustained ~2.787 A: |dV/dt| peaks at 2.2378 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2378 V/step, mean = 0.0024 V/step over 4516 sustained steps at |I| ~ 2.787 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Internal Resistance Growth** (`SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_3_5`, severity = `high`)
  - When: timesteps 916-35999 (35084 steps)
  - Magnitude: 0.5585 Ohm
  - Narrative: At 45 current step transition(s) the cell's effective dV/dI sat at a median of 0.5585 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell.
  - **Observed signal**: |dV/dI| across 45 current step(s): median = 0.5585 Ohm, max = 0.7370 Ohm (threshold 0.0500 Ohm; fresh 18650 ~ 0.03 Ohm)
  - Triggers phenomenon(a): Internal Resistance Growth
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_3_6`, severity = `high`)
  - When: timesteps 0-1380 (1381 steps)
  - Magnitude: -22.2631 C
  - Narrative: Across 1381 steps of sustained ~1.910 A load, temperature shifted by -22.263 C (dT/dt = -0.0161 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.263 C, dT/dt = -0.0161 C/step over 1381 steps at |I| ~ 1.910 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_3_7`, severity = `high`)
  - When: timesteps 1500-11781 (10282 steps)
  - Magnitude: -22.2769 C
  - Narrative: Across 10282 steps of sustained ~2.725 A load, temperature shifted by -22.277 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.277 C, dT/dt = -0.0022 C/step over 10282 steps at |I| ~ 2.725 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_3_8`, severity = `high`)
  - When: timesteps 12000-22281 (10282 steps)
  - Magnitude: -22.2767 C
  - Narrative: Across 10282 steps of sustained ~2.725 A load, temperature shifted by -22.277 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.277 C, dT/dt = -0.0022 C/step over 10282 steps at |I| ~ 2.725 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_3_9`, severity = `high`)
  - When: timesteps 22500-32778 (10279 steps)
  - Magnitude: -22.2765 C
  - Narrative: Across 10279 steps of sustained ~2.724 A load, temperature shifted by -22.276 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.276 C, dT/dt = -0.0022 C/step over 10279 steps at |I| ~ 2.724 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_3_10`, severity = `high`)
  - When: timesteps 33000-37499 (4500 steps)
  - Magnitude: -6.4042 C
  - Narrative: Across 4500 steps of sustained ~2.797 A load, temperature shifted by -6.404 C (dT/dt = -0.0014 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -6.404 C, dT/dt = -0.0014 C/step over 4500 steps at |I| ~ 2.797 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_230337_4

- **Predicted SOH**: 0.9043 (delta = +0.0246 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.2841 | 2.5808 | 4.0005 | 4.8177 | -0.0000 | -0.7627 | +0.2967 | + |
| Voltage | V | 2.2557 | 2.7030 | 3.5983 | 3.5983 | -0.0000 | 1.3596 | +0.4473 | + |
| Temperature | C | 32.3419 | 44.9439 | 55.8867 | 52.7058 | 0.0000 | 30.4285 | +12.6020 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever.
  - Aggregate shift: 55.8867 -> 52.7058 (delta = -3.1808)

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_4_0`, severity = `high`)
  - When: timesteps 0-1435 (1436 steps)
  - Magnitude: 2.2341 V/step
  - Narrative: Voltage curve flattens steeply during 1436 steps of sustained ~1.840 A: |dV/dt| peaks at 2.2341 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2341 V/step, mean = 0.0023 V/step over 1436 sustained steps at |I| ~ 1.840 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_4_1`, severity = `high`)
  - When: timesteps 1500-11847 (10348 steps)
  - Magnitude: 2.2382 V/step
  - Narrative: Voltage curve flattens steeply during 10348 steps of sustained ~2.706 A: |dV/dt| peaks at 2.2382 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2382 V/step, mean = 0.0026 V/step over 10348 sustained steps at |I| ~ 2.706 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_4_2`, severity = `high`)
  - When: timesteps 11988-22347 (10360 steps)
  - Magnitude: 2.2387 V/step
  - Narrative: Voltage curve flattens steeply during 10360 steps of sustained ~2.703 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2387 V/step, mean = 0.0027 V/step over 10360 sustained steps at |I| ~ 2.703 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_4_3`, severity = `high`)
  - When: timesteps 22488-32844 (10357 steps)
  - Magnitude: 2.2387 V/step
  - Narrative: Voltage curve flattens steeply during 10357 steps of sustained ~2.703 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2387 V/step, mean = 0.0027 V/step over 10357 sustained steps at |I| ~ 2.703 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_4_4`, severity = `high`)
  - When: timesteps 32985-37499 (4515 steps)
  - Magnitude: 2.2378 V/step
  - Narrative: Voltage curve flattens steeply during 4515 steps of sustained ~2.785 A: |dV/dt| peaks at 2.2378 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2378 V/step, mean = 0.0024 V/step over 4515 sustained steps at |I| ~ 2.785 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Internal Resistance Growth** (`SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_4_5`, severity = `high`)
  - When: timesteps 916-35999 (35084 steps)
  - Magnitude: 0.5585 Ohm
  - Narrative: At 45 current step transition(s) the cell's effective dV/dI sat at a median of 0.5585 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell.
  - **Observed signal**: |dV/dI| across 45 current step(s): median = 0.5585 Ohm, max = 0.7370 Ohm (threshold 0.0500 Ohm; fresh 18650 ~ 0.03 Ohm)
  - Triggers phenomenon(a): Internal Resistance Growth
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_4_6`, severity = `high`)
  - When: timesteps 0-1381 (1382 steps)
  - Magnitude: -22.2631 C
  - Narrative: Across 1382 steps of sustained ~1.909 A load, temperature shifted by -22.263 C (dT/dt = -0.0161 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.263 C, dT/dt = -0.0161 C/step over 1382 steps at |I| ~ 1.909 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_4_7`, severity = `high`)
  - When: timesteps 1500-11782 (10283 steps)
  - Magnitude: -22.2769 C
  - Narrative: Across 10283 steps of sustained ~2.722 A load, temperature shifted by -22.277 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.277 C, dT/dt = -0.0022 C/step over 10283 steps at |I| ~ 2.722 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_4_8`, severity = `high`)
  - When: timesteps 12000-22282 (10283 steps)
  - Magnitude: -22.2767 C
  - Narrative: Across 10283 steps of sustained ~2.723 A load, temperature shifted by -22.277 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.277 C, dT/dt = -0.0022 C/step over 10283 steps at |I| ~ 2.723 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_4_9`, severity = `high`)
  - When: timesteps 22500-32779 (10280 steps)
  - Magnitude: -22.2765 C
  - Narrative: Across 10280 steps of sustained ~2.722 A load, temperature shifted by -22.276 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.276 C, dT/dt = -0.0022 C/step over 10280 steps at |I| ~ 2.722 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_4_10`, severity = `high`)
  - When: timesteps 33000-37499 (4500 steps)
  - Magnitude: -6.3926 C
  - Narrative: Across 4500 steps of sustained ~2.794 A load, temperature shifted by -6.393 C (dT/dt = -0.0014 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -6.393 C, dT/dt = -0.0014 C/step over 4500 steps at |I| ~ 2.794 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_230337_5

- **Predicted SOH**: 0.9043 (delta = +0.0246 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.2841 | 2.5820 | 4.0005 | 4.8202 | -0.0000 | -0.7625 | +0.2979 | + |
| Voltage | V | 2.2557 | 2.7030 | 3.5983 | 3.5983 | -0.0000 | 1.3596 | +0.4473 | + |
| Temperature | C | 32.3419 | 44.9438 | 55.8867 | 52.7058 | 0.0000 | 30.4285 | +12.6019 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever.
  - Aggregate shift: 55.8867 -> 52.7058 (delta = -3.1808)

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_5_0`, severity = `high`)
  - When: timesteps 0-1435 (1436 steps)
  - Magnitude: 2.2341 V/step
  - Narrative: Voltage curve flattens steeply during 1436 steps of sustained ~1.840 A: |dV/dt| peaks at 2.2341 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2341 V/step, mean = 0.0023 V/step over 1436 sustained steps at |I| ~ 1.840 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_5_1`, severity = `high`)
  - When: timesteps 1500-11847 (10348 steps)
  - Magnitude: 2.2382 V/step
  - Narrative: Voltage curve flattens steeply during 10348 steps of sustained ~2.707 A: |dV/dt| peaks at 2.2382 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2382 V/step, mean = 0.0026 V/step over 10348 sustained steps at |I| ~ 2.707 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_5_2`, severity = `high`)
  - When: timesteps 11988-22346 (10359 steps)
  - Magnitude: 2.2387 V/step
  - Narrative: Voltage curve flattens steeply during 10359 steps of sustained ~2.704 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2387 V/step, mean = 0.0027 V/step over 10359 sustained steps at |I| ~ 2.704 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_5_3`, severity = `high`)
  - When: timesteps 22487-32844 (10358 steps)
  - Magnitude: 2.2387 V/step
  - Narrative: Voltage curve flattens steeply during 10358 steps of sustained ~2.703 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2387 V/step, mean = 0.0027 V/step over 10358 sustained steps at |I| ~ 2.703 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_5_4`, severity = `high`)
  - When: timesteps 32985-37499 (4515 steps)
  - Magnitude: 2.2378 V/step
  - Narrative: Voltage curve flattens steeply during 4515 steps of sustained ~2.786 A: |dV/dt| peaks at 2.2378 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2378 V/step, mean = 0.0024 V/step over 4515 sustained steps at |I| ~ 2.786 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Internal Resistance Growth** (`SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_5_5`, severity = `high`)
  - When: timesteps 916-35999 (35084 steps)
  - Magnitude: 0.5585 Ohm
  - Narrative: At 45 current step transition(s) the cell's effective dV/dI sat at a median of 0.5585 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell.
  - **Observed signal**: |dV/dI| across 45 current step(s): median = 0.5585 Ohm, max = 0.7370 Ohm (threshold 0.0500 Ohm; fresh 18650 ~ 0.03 Ohm)
  - Triggers phenomenon(a): Internal Resistance Growth
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_5_6`, severity = `high`)
  - When: timesteps 0-1381 (1382 steps)
  - Magnitude: -22.2631 C
  - Narrative: Across 1382 steps of sustained ~1.909 A load, temperature shifted by -22.263 C (dT/dt = -0.0161 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.263 C, dT/dt = -0.0161 C/step over 1382 steps at |I| ~ 1.909 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_5_7`, severity = `high`)
  - When: timesteps 1500-11782 (10283 steps)
  - Magnitude: -22.2769 C
  - Narrative: Across 10283 steps of sustained ~2.723 A load, temperature shifted by -22.277 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.277 C, dT/dt = -0.0022 C/step over 10283 steps at |I| ~ 2.723 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_5_8`, severity = `high`)
  - When: timesteps 12000-22281 (10282 steps)
  - Magnitude: -22.2767 C
  - Narrative: Across 10282 steps of sustained ~2.724 A load, temperature shifted by -22.277 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.277 C, dT/dt = -0.0022 C/step over 10282 steps at |I| ~ 2.724 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_5_9`, severity = `high`)
  - When: timesteps 22500-32779 (10280 steps)
  - Magnitude: -22.2765 C
  - Narrative: Across 10280 steps of sustained ~2.723 A load, temperature shifted by -22.276 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.276 C, dT/dt = -0.0022 C/step over 10280 steps at |I| ~ 2.723 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_5_10`, severity = `high`)
  - When: timesteps 33000-37499 (4500 steps)
  - Magnitude: -6.3840 C
  - Narrative: Across 4500 steps of sustained ~2.795 A load, temperature shifted by -6.384 C (dT/dt = -0.0014 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -6.384 C, dT/dt = -0.0014 C/step over 4500 steps at |I| ~ 2.795 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_230337_6

- **Predicted SOH**: 0.9044 (delta = +0.0246 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.2841 | 2.5888 | 4.0005 | 4.8274 | -0.0000 | -0.7627 | +0.3046 | + |
| Voltage | V | 2.2557 | 2.7030 | 3.5983 | 3.5983 | -0.0000 | 1.3596 | +0.4473 | + |
| Temperature | C | 32.3419 | 44.9349 | 55.8867 | 52.7058 | 0.0000 | 30.4285 | +12.5931 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever.
  - Aggregate shift: 55.8867 -> 52.7058 (delta = -3.1808)

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_6_0`, severity = `high`)
  - When: timesteps 0-1435 (1436 steps)
  - Magnitude: 2.2341 V/step
  - Narrative: Voltage curve flattens steeply during 1436 steps of sustained ~1.840 A: |dV/dt| peaks at 2.2341 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2341 V/step, mean = 0.0023 V/step over 1436 sustained steps at |I| ~ 1.840 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_6_1`, severity = `high`)
  - When: timesteps 1500-11844 (10345 steps)
  - Magnitude: 2.2382 V/step
  - Narrative: Voltage curve flattens steeply during 10345 steps of sustained ~2.711 A: |dV/dt| peaks at 2.2382 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2382 V/step, mean = 0.0026 V/step over 10345 sustained steps at |I| ~ 2.711 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_6_2`, severity = `high`)
  - When: timesteps 11984-22343 (10360 steps)
  - Magnitude: 2.2387 V/step
  - Narrative: Voltage curve flattens steeply during 10360 steps of sustained ~2.711 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2387 V/step, mean = 0.0027 V/step over 10360 sustained steps at |I| ~ 2.711 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_6_3`, severity = `high`)
  - When: timesteps 22483-32841 (10359 steps)
  - Magnitude: 2.2387 V/step
  - Narrative: Voltage curve flattens steeply during 10359 steps of sustained ~2.710 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2387 V/step, mean = 0.0027 V/step over 10359 sustained steps at |I| ~ 2.710 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_6_4`, severity = `high`)
  - When: timesteps 32981-37499 (4519 steps)
  - Magnitude: 2.2378 V/step
  - Narrative: Voltage curve flattens steeply during 4519 steps of sustained ~2.793 A: |dV/dt| peaks at 2.2378 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2378 V/step, mean = 0.0024 V/step over 4519 sustained steps at |I| ~ 2.793 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Internal Resistance Growth** (`SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_6_5`, severity = `high`)
  - When: timesteps 916-35999 (35084 steps)
  - Magnitude: 0.5585 Ohm
  - Narrative: At 45 current step transition(s) the cell's effective dV/dI sat at a median of 0.5585 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell.
  - **Observed signal**: |dV/dI| across 45 current step(s): median = 0.5585 Ohm, max = 0.7370 Ohm (threshold 0.0500 Ohm; fresh 18650 ~ 0.03 Ohm)
  - Triggers phenomenon(a): Internal Resistance Growth
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_6_6`, severity = `high`)
  - When: timesteps 0-1381 (1382 steps)
  - Magnitude: -22.2440 C
  - Narrative: Across 1382 steps of sustained ~1.909 A load, temperature shifted by -22.244 C (dT/dt = -0.0161 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.244 C, dT/dt = -0.0161 C/step over 1382 steps at |I| ~ 1.909 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_6_7`, severity = `high`)
  - When: timesteps 1500-11779 (10280 steps)
  - Magnitude: -22.2769 C
  - Narrative: Across 10280 steps of sustained ~2.728 A load, temperature shifted by -22.277 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.277 C, dT/dt = -0.0022 C/step over 10280 steps at |I| ~ 2.728 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_6_8`, severity = `high`)
  - When: timesteps 22500-32776 (10277 steps)
  - Magnitude: -22.2765 C
  - Narrative: Across 10277 steps of sustained ~2.731 A load, temperature shifted by -22.276 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.276 C, dT/dt = -0.0022 C/step over 10277 steps at |I| ~ 2.731 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_6_9`, severity = `high`)
  - When: timesteps 33000-37499 (4500 steps)
  - Magnitude: -6.3692 C
  - Narrative: Across 4500 steps of sustained ~2.805 A load, temperature shifted by -6.369 C (dT/dt = -0.0014 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -6.369 C, dT/dt = -0.0014 C/step over 4500 steps at |I| ~ 2.805 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_230337_7

- **Predicted SOH**: 0.9043 (delta = +0.0246 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.2841 | 2.6402 | 4.0005 | 4.8185 | -0.0000 | -0.5967 | +0.3561 | + |
| Voltage | V | 2.2557 | 2.7030 | 3.5983 | 3.5983 | -0.0000 | 1.3596 | +0.4473 | + |
| Temperature | C | 32.3419 | 44.9637 | 55.8867 | 52.7058 | 0.0000 | 30.4285 | +12.6219 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever.
  - Aggregate shift: 55.8867 -> 52.7058 (delta = -3.1808)

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_7_0`, severity = `high`)
  - When: timesteps 0-10343 (10344 steps)
  - Magnitude: 2.2382 V/step
  - Narrative: Voltage curve flattens steeply during 10344 steps of sustained ~2.708 A: |dV/dt| peaks at 2.2382 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2382 V/step, mean = 0.0026 V/step over 10344 sustained steps at |I| ~ 2.708 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_7_1`, severity = `high`)
  - When: timesteps 10485-20841 (10357 steps)
  - Magnitude: 2.2379 V/step
  - Narrative: Voltage curve flattens steeply during 10357 steps of sustained ~2.710 A: |dV/dt| peaks at 2.2379 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2379 V/step, mean = 0.0027 V/step over 10357 sustained steps at |I| ~ 2.710 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_7_2`, severity = `high`)
  - When: timesteps 20984-31340 (10357 steps)
  - Magnitude: 2.2387 V/step
  - Narrative: Voltage curve flattens steeply during 10357 steps of sustained ~2.709 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2387 V/step, mean = 0.0027 V/step over 10357 sustained steps at |I| ~ 2.709 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_7_3`, severity = `high`)
  - When: timesteps 31483-37499 (6017 steps)
  - Magnitude: 2.2381 V/step
  - Narrative: Voltage curve flattens steeply during 6017 steps of sustained ~2.794 A: |dV/dt| peaks at 2.2381 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2381 V/step, mean = 0.0026 V/step over 6017 sustained steps at |I| ~ 2.794 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Internal Resistance Growth** (`SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_7_4`, severity = `high`)
  - When: timesteps 916-35999 (35084 steps)
  - Magnitude: 0.5585 Ohm
  - Narrative: At 45 current step transition(s) the cell's effective dV/dI sat at a median of 0.5585 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell.
  - **Observed signal**: |dV/dI| across 45 current step(s): median = 0.5585 Ohm, max = 0.7370 Ohm (threshold 0.0500 Ohm; fresh 18650 ~ 0.03 Ohm)
  - Triggers phenomenon(a): Internal Resistance Growth
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_7_5`, severity = `high`)
  - When: timesteps 31500-37499 (6000 steps)
  - Magnitude: -6.5075 C
  - Narrative: Across 6000 steps of sustained ~2.802 A load, temperature shifted by -6.507 C (dT/dt = -0.0011 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -6.507 C, dT/dt = -0.0011 C/step over 6000 steps at |I| ~ 2.802 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_230337_8

- **Predicted SOH**: 0.9043 (delta = +0.0246 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.2841 | 2.6359 | 4.0005 | 4.8134 | -0.0000 | -0.6001 | +0.3518 | + |
| Voltage | V | 2.2557 | 2.7030 | 3.5983 | 3.5983 | -0.0000 | 1.3596 | +0.4473 | + |
| Temperature | C | 32.3419 | 44.9621 | 55.8867 | 52.7058 | 0.0000 | 30.4285 | +12.6202 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever.
  - Aggregate shift: 55.8867 -> 52.7058 (delta = -3.1808)

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_8_0`, severity = `high`)
  - When: timesteps 0-10344 (10345 steps)
  - Magnitude: 2.2382 V/step
  - Narrative: Voltage curve flattens steeply during 10345 steps of sustained ~2.707 A: |dV/dt| peaks at 2.2382 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2382 V/step, mean = 0.0026 V/step over 10345 sustained steps at |I| ~ 2.707 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_8_1`, severity = `high`)
  - When: timesteps 10487-20843 (10357 steps)
  - Magnitude: 2.2379 V/step
  - Narrative: Voltage curve flattens steeply during 10357 steps of sustained ~2.706 A: |dV/dt| peaks at 2.2379 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2379 V/step, mean = 0.0027 V/step over 10357 sustained steps at |I| ~ 2.706 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_8_2`, severity = `high`)
  - When: timesteps 20986-31343 (10358 steps)
  - Magnitude: 2.2387 V/step
  - Narrative: Voltage curve flattens steeply during 10358 steps of sustained ~2.705 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2387 V/step, mean = 0.0027 V/step over 10358 sustained steps at |I| ~ 2.705 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_8_3`, severity = `high`)
  - When: timesteps 31486-37499 (6014 steps)
  - Magnitude: 2.2381 V/step
  - Narrative: Voltage curve flattens steeply during 6014 steps of sustained ~2.789 A: |dV/dt| peaks at 2.2381 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2381 V/step, mean = 0.0026 V/step over 6014 sustained steps at |I| ~ 2.789 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Internal Resistance Growth** (`SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_8_4`, severity = `high`)
  - When: timesteps 916-35999 (35084 steps)
  - Magnitude: 0.5585 Ohm
  - Narrative: At 45 current step transition(s) the cell's effective dV/dI sat at a median of 0.5585 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell.
  - **Observed signal**: |dV/dI| across 45 current step(s): median = 0.5585 Ohm, max = 0.7370 Ohm (threshold 0.0500 Ohm; fresh 18650 ~ 0.03 Ohm)
  - Triggers phenomenon(a): Internal Resistance Growth
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_8_5`, severity = `high`)
  - When: timesteps 0-10278 (10279 steps)
  - Magnitude: -22.2631 C
  - Narrative: Across 10279 steps of sustained ~2.724 A load, temperature shifted by -22.263 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.263 C, dT/dt = -0.0022 C/step over 10279 steps at |I| ~ 2.724 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_8_6`, severity = `high`)
  - When: timesteps 31500-37499 (6000 steps)
  - Magnitude: -6.5222 C
  - Narrative: Across 6000 steps of sustained ~2.795 A load, temperature shifted by -6.522 C (dT/dt = -0.0011 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -6.522 C, dT/dt = -0.0011 C/step over 6000 steps at |I| ~ 2.795 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_230337_9

- **Predicted SOH**: 0.9043 (delta = +0.0246 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.2841 | 2.6345 | 4.0005 | 4.8110 | -0.0000 | -0.6020 | +0.3504 | + |
| Voltage | V | 2.2557 | 2.7030 | 3.5983 | 3.5983 | -0.0000 | 1.3596 | +0.4473 | + |
| Temperature | C | 32.3419 | 44.9619 | 55.8867 | 52.7058 | 0.0000 | 30.4285 | +12.6200 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever.
  - Aggregate shift: 55.8867 -> 52.7058 (delta = -3.1808)

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_9_0`, severity = `high`)
  - When: timesteps 0-10345 (10346 steps)
  - Magnitude: 2.2382 V/step
  - Narrative: Voltage curve flattens steeply during 10346 steps of sustained ~2.705 A: |dV/dt| peaks at 2.2382 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2382 V/step, mean = 0.0026 V/step over 10346 sustained steps at |I| ~ 2.705 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_9_1`, severity = `high`)
  - When: timesteps 10488-20844 (10357 steps)
  - Magnitude: 2.2379 V/step
  - Narrative: Voltage curve flattens steeply during 10357 steps of sustained ~2.705 A: |dV/dt| peaks at 2.2379 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2379 V/step, mean = 0.0027 V/step over 10357 sustained steps at |I| ~ 2.705 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_9_2`, severity = `high`)
  - When: timesteps 20987-31343 (10357 steps)
  - Magnitude: 2.2387 V/step
  - Narrative: Voltage curve flattens steeply during 10357 steps of sustained ~2.704 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2387 V/step, mean = 0.0027 V/step over 10357 sustained steps at |I| ~ 2.704 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_9_3`, severity = `high`)
  - When: timesteps 31486-37499 (6014 steps)
  - Magnitude: 2.2381 V/step
  - Narrative: Voltage curve flattens steeply during 6014 steps of sustained ~2.788 A: |dV/dt| peaks at 2.2381 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2381 V/step, mean = 0.0026 V/step over 6014 sustained steps at |I| ~ 2.788 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Internal Resistance Growth** (`SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_9_4`, severity = `high`)
  - When: timesteps 916-35999 (35084 steps)
  - Magnitude: 0.5585 Ohm
  - Narrative: At 45 current step transition(s) the cell's effective dV/dI sat at a median of 0.5585 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell.
  - **Observed signal**: |dV/dI| across 45 current step(s): median = 0.5585 Ohm, max = 0.7370 Ohm (threshold 0.0500 Ohm; fresh 18650 ~ 0.03 Ohm)
  - Triggers phenomenon(a): Internal Resistance Growth
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_9_5`, severity = `high`)
  - When: timesteps 0-10279 (10280 steps)
  - Magnitude: -22.2631 C
  - Narrative: Across 10280 steps of sustained ~2.722 A load, temperature shifted by -22.263 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.263 C, dT/dt = -0.0022 C/step over 10280 steps at |I| ~ 2.722 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_9_6`, severity = `high`)
  - When: timesteps 10500-20778 (10279 steps)
  - Magnitude: -22.2628 C
  - Narrative: Across 10279 steps of sustained ~2.725 A load, temperature shifted by -22.263 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.263 C, dT/dt = -0.0022 C/step over 10279 steps at |I| ~ 2.725 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_9_7`, severity = `high`)
  - When: timesteps 31500-37499 (6000 steps)
  - Magnitude: -6.5360 C
  - Narrative: Across 6000 steps of sustained ~2.794 A load, temperature shifted by -6.536 C (dT/dt = -0.0011 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -6.536 C, dT/dt = -0.0011 C/step over 6000 steps at |I| ~ 2.794 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_230337_10

- **Predicted SOH**: 0.9043 (delta = +0.0246 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.2841 | 2.6331 | 4.0005 | 4.8107 | -0.0000 | -0.6038 | +0.3490 | + |
| Voltage | V | 2.2557 | 2.7030 | 3.5983 | 3.5983 | -0.0000 | 1.3596 | +0.4473 | + |
| Temperature | C | 32.3419 | 44.9619 | 55.8867 | 52.7058 | 0.0000 | 30.4285 | +12.6200 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever.
  - Aggregate shift: 55.8867 -> 52.7058 (delta = -3.1808)

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_10_0`, severity = `high`)
  - When: timesteps 0-10346 (10347 steps)
  - Magnitude: 2.2382 V/step
  - Narrative: Voltage curve flattens steeply during 10347 steps of sustained ~2.704 A: |dV/dt| peaks at 2.2382 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2382 V/step, mean = 0.0026 V/step over 10347 sustained steps at |I| ~ 2.704 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_10_1`, severity = `high`)
  - When: timesteps 10489-20844 (10356 steps)
  - Magnitude: 2.2379 V/step
  - Narrative: Voltage curve flattens steeply during 10356 steps of sustained ~2.704 A: |dV/dt| peaks at 2.2379 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2379 V/step, mean = 0.0027 V/step over 10356 sustained steps at |I| ~ 2.704 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_10_2`, severity = `high`)
  - When: timesteps 20988-31344 (10357 steps)
  - Magnitude: 2.2387 V/step
  - Narrative: Voltage curve flattens steeply during 10357 steps of sustained ~2.703 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2387 V/step, mean = 0.0027 V/step over 10357 sustained steps at |I| ~ 2.703 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_10_3`, severity = `high`)
  - When: timesteps 31487-37499 (6013 steps)
  - Magnitude: 2.2381 V/step
  - Narrative: Voltage curve flattens steeply during 6013 steps of sustained ~2.787 A: |dV/dt| peaks at 2.2381 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2381 V/step, mean = 0.0026 V/step over 6013 sustained steps at |I| ~ 2.787 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Internal Resistance Growth** (`SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_10_4`, severity = `high`)
  - When: timesteps 916-35999 (35084 steps)
  - Magnitude: 0.5585 Ohm
  - Narrative: At 45 current step transition(s) the cell's effective dV/dI sat at a median of 0.5585 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell.
  - **Observed signal**: |dV/dI| across 45 current step(s): median = 0.5585 Ohm, max = 0.7370 Ohm (threshold 0.0500 Ohm; fresh 18650 ~ 0.03 Ohm)
  - Triggers phenomenon(a): Internal Resistance Growth
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_10_5`, severity = `high`)
  - When: timesteps 0-10280 (10281 steps)
  - Magnitude: -22.2631 C
  - Narrative: Across 10281 steps of sustained ~2.721 A load, temperature shifted by -22.263 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.263 C, dT/dt = -0.0022 C/step over 10281 steps at |I| ~ 2.721 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_10_6`, severity = `high`)
  - When: timesteps 10500-20778 (10279 steps)
  - Magnitude: -22.2628 C
  - Narrative: Across 10279 steps of sustained ~2.724 A load, temperature shifted by -22.263 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.263 C, dT/dt = -0.0022 C/step over 10279 steps at |I| ~ 2.724 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_10_7`, severity = `high`)
  - When: timesteps 21000-31278 (10279 steps)
  - Magnitude: -22.2627 C
  - Narrative: Across 10279 steps of sustained ~2.723 A load, temperature shifted by -22.263 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.263 C, dT/dt = -0.0022 C/step over 10279 steps at |I| ~ 2.723 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_10_8`, severity = `high`)
  - When: timesteps 31500-37499 (6000 steps)
  - Magnitude: -6.5219 C
  - Narrative: Across 6000 steps of sustained ~2.793 A load, temperature shifted by -6.522 C (dT/dt = -0.0011 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -6.522 C, dT/dt = -0.0011 C/step over 6000 steps at |I| ~ 2.793 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_230337_11

- **Predicted SOH**: 0.9043 (delta = +0.0245 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.2841 | 2.6370 | 4.0005 | 4.8150 | -0.0000 | -0.6312 | +0.3528 | + |
| Voltage | V | 2.2557 | 2.7030 | 3.5983 | 3.5983 | -0.0000 | 1.3596 | +0.4473 | + |
| Temperature | C | 32.3419 | 44.9836 | 55.8867 | 52.7058 | 0.0000 | 30.4285 | +12.6418 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever.
  - Aggregate shift: 55.8867 -> 52.7058 (delta = -3.1808)

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_11_0`, severity = `high`)
  - When: timesteps 0-8836 (8837 steps)
  - Magnitude: 2.2382 V/step
  - Narrative: Voltage curve flattens steeply during 8837 steps of sustained ~2.701 A: |dV/dt| peaks at 2.2382 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2382 V/step, mean = 0.0026 V/step over 8837 sustained steps at |I| ~ 2.701 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_11_1`, severity = `high`)
  - When: timesteps 8978-19333 (10356 steps)
  - Magnitude: 2.2379 V/step
  - Narrative: Voltage curve flattens steeply during 10356 steps of sustained ~2.714 A: |dV/dt| peaks at 2.2379 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2379 V/step, mean = 0.0027 V/step over 10356 sustained steps at |I| ~ 2.714 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_11_2`, severity = `high`)
  - When: timesteps 19475-29832 (10358 steps)
  - Magnitude: 2.2387 V/step
  - Narrative: Voltage curve flattens steeply during 10358 steps of sustained ~2.712 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2387 V/step, mean = 0.0027 V/step over 10358 sustained steps at |I| ~ 2.712 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_11_3`, severity = `high`)
  - When: timesteps 29974-37499 (7526 steps)
  - Magnitude: 2.2387 V/step
  - Narrative: Voltage curve flattens steeply during 7526 steps of sustained ~2.787 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2387 V/step, mean = 0.0026 V/step over 7526 sustained steps at |I| ~ 2.787 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Internal Resistance Growth** (`SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_11_4`, severity = `high`)
  - When: timesteps 916-35999 (35084 steps)
  - Magnitude: 0.5585 Ohm
  - Narrative: At 45 current step transition(s) the cell's effective dV/dI sat at a median of 0.5585 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell.
  - **Observed signal**: |dV/dI| across 45 current step(s): median = 0.5585 Ohm, max = 0.7370 Ohm (threshold 0.0500 Ohm; fresh 18650 ~ 0.03 Ohm)
  - Triggers phenomenon(a): Internal Resistance Growth
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_11_5`, severity = `high`)
  - When: timesteps 0-8771 (8772 steps)
  - Magnitude: -22.2631 C
  - Narrative: Across 8772 steps of sustained ~2.721 A load, temperature shifted by -22.263 C (dT/dt = -0.0025 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.263 C, dT/dt = -0.0025 C/step over 8772 steps at |I| ~ 2.721 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_11_6`, severity = `high`)
  - When: timesteps 9000-19268 (10269 steps)
  - Magnitude: -22.2679 C
  - Narrative: Across 10269 steps of sustained ~2.736 A load, temperature shifted by -22.268 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.268 C, dT/dt = -0.0022 C/step over 10269 steps at |I| ~ 2.736 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_11_7`, severity = `high`)
  - When: timesteps 19500-29767 (10268 steps)
  - Magnitude: -22.2678 C
  - Narrative: Across 10268 steps of sustained ~2.735 A load, temperature shifted by -22.268 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.268 C, dT/dt = -0.0022 C/step over 10268 steps at |I| ~ 2.735 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_11_8`, severity = `high`)
  - When: timesteps 30000-37499 (7500 steps)
  - Magnitude: -6.2387 C
  - Narrative: Across 7500 steps of sustained ~2.797 A load, temperature shifted by -6.239 C (dT/dt = -0.0008 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -6.239 C, dT/dt = -0.0008 C/step over 7500 steps at |I| ~ 2.797 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_230337_12

- **Predicted SOH**: 0.9043 (delta = +0.0245 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.2841 | 2.6356 | 4.0005 | 4.8125 | -0.0000 | -0.6311 | +0.3515 | + |
| Voltage | V | 2.2557 | 2.7030 | 3.5983 | 3.5983 | -0.0000 | 1.3596 | +0.4473 | + |
| Temperature | C | 32.3419 | 44.9830 | 55.8867 | 52.7058 | 0.0000 | 30.4285 | +12.6412 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever.
  - Aggregate shift: 55.8867 -> 52.7058 (delta = -3.1808)

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_12_0`, severity = `high`)
  - When: timesteps 0-8836 (8837 steps)
  - Magnitude: 2.2382 V/step
  - Narrative: Voltage curve flattens steeply during 8837 steps of sustained ~2.701 A: |dV/dt| peaks at 2.2382 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2382 V/step, mean = 0.0026 V/step over 8837 sustained steps at |I| ~ 2.701 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_12_1`, severity = `high`)
  - When: timesteps 8978-19334 (10357 steps)
  - Magnitude: 2.2379 V/step
  - Narrative: Voltage curve flattens steeply during 10357 steps of sustained ~2.713 A: |dV/dt| peaks at 2.2379 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2379 V/step, mean = 0.0027 V/step over 10357 sustained steps at |I| ~ 2.713 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_12_2`, severity = `high`)
  - When: timesteps 19476-29833 (10358 steps)
  - Magnitude: 2.2387 V/step
  - Narrative: Voltage curve flattens steeply during 10358 steps of sustained ~2.711 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2387 V/step, mean = 0.0027 V/step over 10358 sustained steps at |I| ~ 2.711 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_12_3`, severity = `high`)
  - When: timesteps 29975-37499 (7525 steps)
  - Magnitude: 2.2387 V/step
  - Narrative: Voltage curve flattens steeply during 7525 steps of sustained ~2.786 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2387 V/step, mean = 0.0026 V/step over 7525 sustained steps at |I| ~ 2.786 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Internal Resistance Growth** (`SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_12_4`, severity = `high`)
  - When: timesteps 916-35999 (35084 steps)
  - Magnitude: 0.5585 Ohm
  - Narrative: At 45 current step transition(s) the cell's effective dV/dI sat at a median of 0.5585 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell.
  - **Observed signal**: |dV/dI| across 45 current step(s): median = 0.5585 Ohm, max = 0.7370 Ohm (threshold 0.0500 Ohm; fresh 18650 ~ 0.03 Ohm)
  - Triggers phenomenon(a): Internal Resistance Growth
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_12_5`, severity = `high`)
  - When: timesteps 0-8771 (8772 steps)
  - Magnitude: -22.2631 C
  - Narrative: Across 8772 steps of sustained ~2.720 A load, temperature shifted by -22.263 C (dT/dt = -0.0025 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.263 C, dT/dt = -0.0025 C/step over 8772 steps at |I| ~ 2.720 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_12_6`, severity = `high`)
  - When: timesteps 9000-19269 (10270 steps)
  - Magnitude: -22.2679 C
  - Narrative: Across 10270 steps of sustained ~2.735 A load, temperature shifted by -22.268 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.268 C, dT/dt = -0.0022 C/step over 10270 steps at |I| ~ 2.735 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_12_7`, severity = `high`)
  - When: timesteps 19500-29767 (10268 steps)
  - Magnitude: -22.2678 C
  - Narrative: Across 10268 steps of sustained ~2.734 A load, temperature shifted by -22.268 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.268 C, dT/dt = -0.0022 C/step over 10268 steps at |I| ~ 2.734 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_12_8`, severity = `high`)
  - When: timesteps 30000-37499 (7500 steps)
  - Magnitude: -6.2249 C
  - Narrative: Across 7500 steps of sustained ~2.795 A load, temperature shifted by -6.225 C (dT/dt = -0.0008 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -6.225 C, dT/dt = -0.0008 C/step over 7500 steps at |I| ~ 2.795 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_230337_13

- **Predicted SOH**: 0.9043 (delta = +0.0245 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.2841 | 2.6341 | 4.0005 | 4.8121 | -0.0000 | -0.6330 | +0.3500 | + |
| Voltage | V | 2.2557 | 2.7030 | 3.5983 | 3.5983 | -0.0000 | 1.3596 | +0.4473 | + |
| Temperature | C | 32.3419 | 44.9822 | 55.8867 | 52.7058 | 0.0000 | 30.4285 | +12.6404 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever.
  - Aggregate shift: 55.8867 -> 52.7058 (delta = -3.1808)

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_13_0`, severity = `high`)
  - When: timesteps 0-8837 (8838 steps)
  - Magnitude: 2.2382 V/step
  - Narrative: Voltage curve flattens steeply during 8838 steps of sustained ~2.699 A: |dV/dt| peaks at 2.2382 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2382 V/step, mean = 0.0026 V/step over 8838 sustained steps at |I| ~ 2.699 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_13_1`, severity = `high`)
  - When: timesteps 8979-19335 (10357 steps)
  - Magnitude: 2.2379 V/step
  - Narrative: Voltage curve flattens steeply during 10357 steps of sustained ~2.711 A: |dV/dt| peaks at 2.2379 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2379 V/step, mean = 0.0027 V/step over 10357 sustained steps at |I| ~ 2.711 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_13_2`, severity = `high`)
  - When: timesteps 19477-29833 (10357 steps)
  - Magnitude: 2.2387 V/step
  - Narrative: Voltage curve flattens steeply during 10357 steps of sustained ~2.710 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2387 V/step, mean = 0.0027 V/step over 10357 sustained steps at |I| ~ 2.710 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_13_3`, severity = `high`)
  - When: timesteps 29975-37499 (7525 steps)
  - Magnitude: 2.2387 V/step
  - Narrative: Voltage curve flattens steeply during 7525 steps of sustained ~2.785 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2387 V/step, mean = 0.0026 V/step over 7525 sustained steps at |I| ~ 2.785 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Internal Resistance Growth** (`SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_13_4`, severity = `high`)
  - When: timesteps 916-35999 (35084 steps)
  - Magnitude: 0.5585 Ohm
  - Narrative: At 45 current step transition(s) the cell's effective dV/dI sat at a median of 0.5585 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell.
  - **Observed signal**: |dV/dI| across 45 current step(s): median = 0.5585 Ohm, max = 0.7370 Ohm (threshold 0.0500 Ohm; fresh 18650 ~ 0.03 Ohm)
  - Triggers phenomenon(a): Internal Resistance Growth
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_13_5`, severity = `high`)
  - When: timesteps 0-8772 (8773 steps)
  - Magnitude: -22.2631 C
  - Narrative: Across 8773 steps of sustained ~2.718 A load, temperature shifted by -22.263 C (dT/dt = -0.0025 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.263 C, dT/dt = -0.0025 C/step over 8773 steps at |I| ~ 2.718 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_13_6`, severity = `high`)
  - When: timesteps 9000-19270 (10271 steps)
  - Magnitude: -22.2679 C
  - Narrative: Across 10271 steps of sustained ~2.733 A load, temperature shifted by -22.268 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.268 C, dT/dt = -0.0022 C/step over 10271 steps at |I| ~ 2.733 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_13_7`, severity = `high`)
  - When: timesteps 19500-29768 (10269 steps)
  - Magnitude: -22.2678 C
  - Narrative: Across 10269 steps of sustained ~2.732 A load, temperature shifted by -22.268 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.268 C, dT/dt = -0.0022 C/step over 10269 steps at |I| ~ 2.732 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_13_8`, severity = `high`)
  - When: timesteps 30000-37499 (7500 steps)
  - Magnitude: -6.2452 C
  - Narrative: Across 7500 steps of sustained ~2.794 A load, temperature shifted by -6.245 C (dT/dt = -0.0008 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -6.245 C, dT/dt = -0.0008 C/step over 7500 steps at |I| ~ 2.794 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_230337_14

- **Predicted SOH**: 0.9043 (delta = +0.0245 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.2841 | 2.6328 | 4.0005 | 4.8097 | -0.0000 | -0.6348 | +0.3487 | + |
| Voltage | V | 2.2557 | 2.7030 | 3.5983 | 3.5983 | -0.0000 | 1.3596 | +0.4473 | + |
| Temperature | C | 32.3419 | 44.9824 | 55.8867 | 52.7058 | 0.0000 | 30.4285 | +12.6406 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever.
  - Aggregate shift: 55.8867 -> 52.7058 (delta = -3.1808)

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_14_0`, severity = `high`)
  - When: timesteps 0-8838 (8839 steps)
  - Magnitude: 2.2382 V/step
  - Narrative: Voltage curve flattens steeply during 8839 steps of sustained ~2.697 A: |dV/dt| peaks at 2.2382 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2382 V/step, mean = 0.0026 V/step over 8839 sustained steps at |I| ~ 2.697 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_14_1`, severity = `high`)
  - When: timesteps 8980-19335 (10356 steps)
  - Magnitude: 2.2379 V/step
  - Narrative: Voltage curve flattens steeply during 10356 steps of sustained ~2.711 A: |dV/dt| peaks at 2.2379 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2379 V/step, mean = 0.0027 V/step over 10356 sustained steps at |I| ~ 2.711 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_14_2`, severity = `high`)
  - When: timesteps 19477-29834 (10358 steps)
  - Magnitude: 2.2387 V/step
  - Narrative: Voltage curve flattens steeply during 10358 steps of sustained ~2.708 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2387 V/step, mean = 0.0027 V/step over 10358 sustained steps at |I| ~ 2.708 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_14_3`, severity = `high`)
  - When: timesteps 29976-37499 (7524 steps)
  - Magnitude: 2.2387 V/step
  - Narrative: Voltage curve flattens steeply during 7524 steps of sustained ~2.784 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2387 V/step, mean = 0.0026 V/step over 7524 sustained steps at |I| ~ 2.784 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Internal Resistance Growth** (`SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_14_4`, severity = `high`)
  - When: timesteps 916-35999 (35084 steps)
  - Magnitude: 0.5585 Ohm
  - Narrative: At 45 current step transition(s) the cell's effective dV/dI sat at a median of 0.5585 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell.
  - **Observed signal**: |dV/dI| across 45 current step(s): median = 0.5585 Ohm, max = 0.7370 Ohm (threshold 0.0500 Ohm; fresh 18650 ~ 0.03 Ohm)
  - Triggers phenomenon(a): Internal Resistance Growth
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_14_5`, severity = `high`)
  - When: timesteps 0-8772 (8773 steps)
  - Magnitude: -22.2631 C
  - Narrative: Across 8773 steps of sustained ~2.717 A load, temperature shifted by -22.263 C (dT/dt = -0.0025 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.263 C, dT/dt = -0.0025 C/step over 8773 steps at |I| ~ 2.717 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_14_6`, severity = `high`)
  - When: timesteps 9000-19270 (10271 steps)
  - Magnitude: -22.2679 C
  - Narrative: Across 10271 steps of sustained ~2.732 A load, temperature shifted by -22.268 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.268 C, dT/dt = -0.0022 C/step over 10271 steps at |I| ~ 2.732 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_14_7`, severity = `high`)
  - When: timesteps 19500-29768 (10269 steps)
  - Magnitude: -22.2678 C
  - Narrative: Across 10269 steps of sustained ~2.731 A load, temperature shifted by -22.268 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.268 C, dT/dt = -0.0022 C/step over 10269 steps at |I| ~ 2.731 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_14_8`, severity = `high`)
  - When: timesteps 30000-37499 (7500 steps)
  - Magnitude: -6.2269 C
  - Narrative: Across 7500 steps of sustained ~2.793 A load, temperature shifted by -6.227 C (dT/dt = -0.0008 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -6.227 C, dT/dt = -0.0008 C/step over 7500 steps at |I| ~ 2.793 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_230337_15

- **Predicted SOH**: 0.9045 (delta = +0.0247 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.2841 | 2.6377 | 4.0005 | 4.8187 | -0.0000 | -0.5464 | +0.3536 | + |
| Voltage | V | 2.2557 | 2.7030 | 3.5983 | 3.5983 | -0.0000 | 1.3596 | +0.4473 | + |
| Temperature | C | 32.3419 | 44.9070 | 55.8867 | 52.7058 | 0.0000 | 30.4285 | +12.5651 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever.
  - Aggregate shift: 55.8867 -> 52.7058 (delta = -3.1808)

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_15_0`, severity = `high`)
  - When: timesteps 0-7382 (7383 steps)
  - Magnitude: 2.2382 V/step
  - Narrative: Voltage curve flattens steeply during 7383 steps of sustained ~2.609 A: |dV/dt| peaks at 2.2382 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2382 V/step, mean = 0.0025 V/step over 7383 sustained steps at |I| ~ 2.609 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_15_1`, severity = `high`)
  - When: timesteps 7500-17880 (10381 steps)
  - Magnitude: 2.2379 V/step
  - Narrative: Voltage curve flattens steeply during 10381 steps of sustained ~2.667 A: |dV/dt| peaks at 2.2379 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2379 V/step, mean = 0.0026 V/step over 10381 sustained steps at |I| ~ 2.667 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_15_2`, severity = `high`)
  - When: timesteps 18000-28377 (10378 steps)
  - Magnitude: 2.2387 V/step
  - Narrative: Voltage curve flattens steeply during 10378 steps of sustained ~2.666 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2387 V/step, mean = 0.0026 V/step over 10378 sustained steps at |I| ~ 2.666 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_15_3`, severity = `high`)
  - When: timesteps 28500-37499 (9000 steps)
  - Magnitude: 2.2387 V/step
  - Narrative: Voltage curve flattens steeply during 9000 steps of sustained ~2.794 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2387 V/step, mean = 0.0026 V/step over 9000 sustained steps at |I| ~ 2.794 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Internal Resistance Growth** (`SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_15_4`, severity = `high`)
  - When: timesteps 916-35999 (35084 steps)
  - Magnitude: 0.5585 Ohm
  - Narrative: At 45 current step transition(s) the cell's effective dV/dI sat at a median of 0.5585 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell.
  - **Observed signal**: |dV/dI| across 45 current step(s): median = 0.5585 Ohm, max = 0.7371 Ohm (threshold 0.0500 Ohm; fresh 18650 ~ 0.03 Ohm)
  - Triggers phenomenon(a): Internal Resistance Growth
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_15_5`, severity = `high`)
  - When: timesteps 0-7321 (7322 steps)
  - Magnitude: -22.2631 C
  - Narrative: Across 7322 steps of sustained ~2.630 A load, temperature shifted by -22.263 C (dT/dt = -0.0030 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.263 C, dT/dt = -0.0030 C/step over 7322 steps at |I| ~ 2.630 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_15_6`, severity = `high`)
  - When: timesteps 7500-17819 (10320 steps)
  - Magnitude: -22.2766 C
  - Narrative: Across 10320 steps of sustained ~2.682 A load, temperature shifted by -22.277 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.277 C, dT/dt = -0.0022 C/step over 10320 steps at |I| ~ 2.682 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_15_7`, severity = `high`)
  - When: timesteps 18000-28317 (10318 steps)
  - Magnitude: -22.2767 C
  - Narrative: Across 10318 steps of sustained ~2.681 A load, temperature shifted by -22.277 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.277 C, dT/dt = -0.0022 C/step over 10318 steps at |I| ~ 2.681 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_15_8`, severity = `high`)
  - When: timesteps 28500-37499 (9000 steps)
  - Magnitude: -6.3846 C
  - Narrative: Across 9000 steps of sustained ~2.794 A load, temperature shifted by -6.385 C (dT/dt = -0.0007 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -6.385 C, dT/dt = -0.0007 C/step over 9000 steps at |I| ~ 2.794 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_230337_16

- **Predicted SOH**: 0.9045 (delta = +0.0247 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.2841 | 2.6363 | 4.0005 | 4.8161 | -0.0000 | -0.5469 | +0.3522 | + |
| Voltage | V | 2.2557 | 2.7030 | 3.5983 | 3.5983 | -0.0000 | 1.3596 | +0.4473 | + |
| Temperature | C | 32.3419 | 44.9068 | 55.8867 | 52.7058 | 0.0000 | 30.4285 | +12.5649 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever.
  - Aggregate shift: 55.8867 -> 52.7058 (delta = -3.1808)

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_16_0`, severity = `high`)
  - When: timesteps 0-7383 (7384 steps)
  - Magnitude: 2.2382 V/step
  - Narrative: Voltage curve flattens steeply during 7384 steps of sustained ~2.607 A: |dV/dt| peaks at 2.2382 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2382 V/step, mean = 0.0025 V/step over 7384 sustained steps at |I| ~ 2.607 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_16_1`, severity = `high`)
  - When: timesteps 7500-17880 (10381 steps)
  - Magnitude: 2.2379 V/step
  - Narrative: Voltage curve flattens steeply during 10381 steps of sustained ~2.665 A: |dV/dt| peaks at 2.2379 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2379 V/step, mean = 0.0026 V/step over 10381 sustained steps at |I| ~ 2.665 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_16_2`, severity = `high`)
  - When: timesteps 18000-28378 (10379 steps)
  - Magnitude: 2.2387 V/step
  - Narrative: Voltage curve flattens steeply during 10379 steps of sustained ~2.664 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2387 V/step, mean = 0.0026 V/step over 10379 sustained steps at |I| ~ 2.664 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_16_3`, severity = `high`)
  - When: timesteps 28500-37499 (9000 steps)
  - Magnitude: 2.2387 V/step
  - Narrative: Voltage curve flattens steeply during 9000 steps of sustained ~2.793 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2387 V/step, mean = 0.0026 V/step over 9000 sustained steps at |I| ~ 2.793 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Internal Resistance Growth** (`SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_16_4`, severity = `high`)
  - When: timesteps 916-35999 (35084 steps)
  - Magnitude: 0.5585 Ohm
  - Narrative: At 45 current step transition(s) the cell's effective dV/dI sat at a median of 0.5585 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell.
  - **Observed signal**: |dV/dI| across 45 current step(s): median = 0.5585 Ohm, max = 0.7371 Ohm (threshold 0.0500 Ohm; fresh 18650 ~ 0.03 Ohm)
  - Triggers phenomenon(a): Internal Resistance Growth
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_16_5`, severity = `high`)
  - When: timesteps 0-7322 (7323 steps)
  - Magnitude: -22.2631 C
  - Narrative: Across 7323 steps of sustained ~2.628 A load, temperature shifted by -22.263 C (dT/dt = -0.0030 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.263 C, dT/dt = -0.0030 C/step over 7323 steps at |I| ~ 2.628 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_16_6`, severity = `high`)
  - When: timesteps 7500-17819 (10320 steps)
  - Magnitude: -22.2766 C
  - Narrative: Across 10320 steps of sustained ~2.681 A load, temperature shifted by -22.277 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.277 C, dT/dt = -0.0022 C/step over 10320 steps at |I| ~ 2.681 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_16_7`, severity = `high`)
  - When: timesteps 18000-28317 (10318 steps)
  - Magnitude: -22.2767 C
  - Narrative: Across 10318 steps of sustained ~2.679 A load, temperature shifted by -22.277 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.277 C, dT/dt = -0.0022 C/step over 10318 steps at |I| ~ 2.679 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_16_8`, severity = `high`)
  - When: timesteps 28500-37499 (9000 steps)
  - Magnitude: -6.3924 C
  - Narrative: Across 9000 steps of sustained ~2.793 A load, temperature shifted by -6.392 C (dT/dt = -0.0007 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -6.392 C, dT/dt = -0.0007 C/step over 9000 steps at |I| ~ 2.793 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_230337_17

- **Predicted SOH**: 0.9045 (delta = +0.0247 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.2841 | 2.6350 | 4.0005 | 4.8160 | -0.0000 | -0.5467 | +0.3508 | + |
| Voltage | V | 2.2557 | 2.7030 | 3.5983 | 3.5983 | -0.0000 | 1.3596 | +0.4473 | + |
| Temperature | C | 32.3419 | 44.9056 | 55.8867 | 52.7058 | 0.0000 | 30.4285 | +12.5637 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever.
  - Aggregate shift: 55.8867 -> 52.7058 (delta = -3.1808)

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_17_0`, severity = `high`)
  - When: timesteps 0-7382 (7383 steps)
  - Magnitude: 2.2382 V/step
  - Narrative: Voltage curve flattens steeply during 7383 steps of sustained ~2.606 A: |dV/dt| peaks at 2.2382 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2382 V/step, mean = 0.0025 V/step over 7383 sustained steps at |I| ~ 2.606 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_17_1`, severity = `high`)
  - When: timesteps 7500-17881 (10382 steps)
  - Magnitude: 2.2379 V/step
  - Narrative: Voltage curve flattens steeply during 10382 steps of sustained ~2.664 A: |dV/dt| peaks at 2.2379 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2379 V/step, mean = 0.0026 V/step over 10382 sustained steps at |I| ~ 2.664 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_17_2`, severity = `high`)
  - When: timesteps 18000-28379 (10380 steps)
  - Magnitude: 2.2387 V/step
  - Narrative: Voltage curve flattens steeply during 10380 steps of sustained ~2.663 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2387 V/step, mean = 0.0026 V/step over 10380 sustained steps at |I| ~ 2.663 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_17_3`, severity = `high`)
  - When: timesteps 28500-37499 (9000 steps)
  - Magnitude: 2.2387 V/step
  - Narrative: Voltage curve flattens steeply during 9000 steps of sustained ~2.791 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2387 V/step, mean = 0.0026 V/step over 9000 sustained steps at |I| ~ 2.791 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Internal Resistance Growth** (`SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_17_4`, severity = `high`)
  - When: timesteps 916-35999 (35084 steps)
  - Magnitude: 0.5585 Ohm
  - Narrative: At 45 current step transition(s) the cell's effective dV/dI sat at a median of 0.5585 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell.
  - **Observed signal**: |dV/dI| across 45 current step(s): median = 0.5585 Ohm, max = 0.7371 Ohm (threshold 0.0500 Ohm; fresh 18650 ~ 0.03 Ohm)
  - Triggers phenomenon(a): Internal Resistance Growth
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_17_5`, severity = `high`)
  - When: timesteps 0-7322 (7323 steps)
  - Magnitude: -22.2631 C
  - Narrative: Across 7323 steps of sustained ~2.627 A load, temperature shifted by -22.263 C (dT/dt = -0.0030 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.263 C, dT/dt = -0.0030 C/step over 7323 steps at |I| ~ 2.627 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_17_6`, severity = `high`)
  - When: timesteps 7500-17820 (10321 steps)
  - Magnitude: -22.2766 C
  - Narrative: Across 10321 steps of sustained ~2.679 A load, temperature shifted by -22.277 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.277 C, dT/dt = -0.0022 C/step over 10321 steps at |I| ~ 2.679 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_17_7`, severity = `high`)
  - When: timesteps 18000-28318 (10319 steps)
  - Magnitude: -22.2767 C
  - Narrative: Across 10319 steps of sustained ~2.678 A load, temperature shifted by -22.277 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.277 C, dT/dt = -0.0022 C/step over 10319 steps at |I| ~ 2.678 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_17_8`, severity = `high`)
  - When: timesteps 28500-37499 (9000 steps)
  - Magnitude: -6.3961 C
  - Narrative: Across 9000 steps of sustained ~2.791 A load, temperature shifted by -6.396 C (dT/dt = -0.0007 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -6.396 C, dT/dt = -0.0007 C/step over 9000 steps at |I| ~ 2.791 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_230337_18

- **Predicted SOH**: 0.9045 (delta = +0.0247 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.2841 | 2.6321 | 4.0005 | 4.8131 | -0.0000 | -0.5479 | +0.3479 | + |
| Voltage | V | 2.2557 | 2.7030 | 3.5983 | 3.5983 | -0.0000 | 1.3596 | +0.4473 | + |
| Temperature | C | 32.3419 | 44.9047 | 55.8867 | 52.7058 | 0.0000 | 30.4285 | +12.5628 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever.
  - Aggregate shift: 55.8867 -> 52.7058 (delta = -3.1808)

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_18_0`, severity = `high`)
  - When: timesteps 0-7384 (7385 steps)
  - Magnitude: 2.2382 V/step
  - Narrative: Voltage curve flattens steeply during 7385 steps of sustained ~2.603 A: |dV/dt| peaks at 2.2382 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2382 V/step, mean = 0.0025 V/step over 7385 sustained steps at |I| ~ 2.603 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_18_1`, severity = `high`)
  - When: timesteps 7500-17882 (10383 steps)
  - Magnitude: 2.2379 V/step
  - Narrative: Voltage curve flattens steeply during 10383 steps of sustained ~2.661 A: |dV/dt| peaks at 2.2379 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2379 V/step, mean = 0.0026 V/step over 10383 sustained steps at |I| ~ 2.661 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_18_2`, severity = `high`)
  - When: timesteps 18000-28380 (10381 steps)
  - Magnitude: 2.2387 V/step
  - Narrative: Voltage curve flattens steeply during 10381 steps of sustained ~2.660 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2387 V/step, mean = 0.0026 V/step over 10381 sustained steps at |I| ~ 2.660 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_18_3`, severity = `high`)
  - When: timesteps 28500-37499 (9000 steps)
  - Magnitude: 2.2387 V/step
  - Narrative: Voltage curve flattens steeply during 9000 steps of sustained ~2.788 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2387 V/step, mean = 0.0026 V/step over 9000 sustained steps at |I| ~ 2.788 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Internal Resistance Growth** (`SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_18_4`, severity = `high`)
  - When: timesteps 916-35999 (35084 steps)
  - Magnitude: 0.5585 Ohm
  - Narrative: At 45 current step transition(s) the cell's effective dV/dI sat at a median of 0.5585 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell.
  - **Observed signal**: |dV/dI| across 45 current step(s): median = 0.5585 Ohm, max = 0.7371 Ohm (threshold 0.0500 Ohm; fresh 18650 ~ 0.03 Ohm)
  - Triggers phenomenon(a): Internal Resistance Growth
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_18_5`, severity = `high`)
  - When: timesteps 0-7323 (7324 steps)
  - Magnitude: -22.2631 C
  - Narrative: Across 7324 steps of sustained ~2.624 A load, temperature shifted by -22.263 C (dT/dt = -0.0030 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.263 C, dT/dt = -0.0030 C/step over 7324 steps at |I| ~ 2.624 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_18_6`, severity = `high`)
  - When: timesteps 7500-17821 (10322 steps)
  - Magnitude: -22.2766 C
  - Narrative: Across 10322 steps of sustained ~2.676 A load, temperature shifted by -22.277 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.277 C, dT/dt = -0.0022 C/step over 10322 steps at |I| ~ 2.676 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_18_7`, severity = `high`)
  - When: timesteps 18000-28319 (10320 steps)
  - Magnitude: -22.2767 C
  - Narrative: Across 10320 steps of sustained ~2.675 A load, temperature shifted by -22.277 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.277 C, dT/dt = -0.0022 C/step over 10320 steps at |I| ~ 2.675 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_18_8`, severity = `high`)
  - When: timesteps 28500-37499 (9000 steps)
  - Magnitude: -6.3916 C
  - Narrative: Across 9000 steps of sustained ~2.788 A load, temperature shifted by -6.392 C (dT/dt = -0.0007 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -6.392 C, dT/dt = -0.0007 C/step over 9000 steps at |I| ~ 2.788 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_230337_19

- **Predicted SOH**: 0.9045 (delta = +0.0247 vs original)
- **Realistic (post-Pellet)**: yes
- **Inferred classes**: RealisticCounterfactual

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 2.2841 | 2.6335 | 4.0005 | 4.8134 | -0.0000 | -0.5473 | +0.3493 | + |
| Voltage | V | 2.2557 | 2.7030 | 3.5983 | 3.5983 | -0.0000 | 1.3596 | +0.4473 | + |
| Temperature | C | 32.3419 | 44.9047 | 55.8867 | 52.7058 | 0.0000 | 30.4285 | +12.5628 | + |

**Modifications represent the following phenomena:**

- **Accelerated SEI Growth** (`Phenomenon_AcceleratedSEIGrowth`)
  - Evidence: Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever.
  - Aggregate shift: 55.8867 -> 52.7058 (delta = -3.1808)

**CF observable episodes (detected on the CF window):**

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_19_0`, severity = `high`)
  - When: timesteps 0-7383 (7384 steps)
  - Magnitude: 2.2382 V/step
  - Narrative: Voltage curve flattens steeply during 7384 steps of sustained ~2.605 A: |dV/dt| peaks at 2.2382 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2382 V/step, mean = 0.0025 V/step over 7384 sustained steps at |I| ~ 2.605 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_19_1`, severity = `high`)
  - When: timesteps 7500-17881 (10382 steps)
  - Magnitude: 2.2379 V/step
  - Narrative: Voltage curve flattens steeply during 10382 steps of sustained ~2.662 A: |dV/dt| peaks at 2.2379 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2379 V/step, mean = 0.0026 V/step over 10382 sustained steps at |I| ~ 2.662 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_19_2`, severity = `high`)
  - When: timesteps 18000-28379 (10380 steps)
  - Magnitude: 2.2387 V/step
  - Narrative: Voltage curve flattens steeply during 10380 steps of sustained ~2.661 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2387 V/step, mean = 0.0026 V/step over 10380 sustained steps at |I| ~ 2.661 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_19_3`, severity = `high`)
  - When: timesteps 28500-37499 (9000 steps)
  - Magnitude: 2.2387 V/step
  - Narrative: Voltage curve flattens steeply during 9000 steps of sustained ~2.790 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 2.2387 V/step, mean = 0.0026 V/step over 9000 sustained steps at |I| ~ 2.790 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
- **Internal Resistance Growth** (`SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_19_4`, severity = `high`)
  - When: timesteps 916-35999 (35084 steps)
  - Magnitude: 0.5585 Ohm
  - Narrative: At 45 current step transition(s) the cell's effective dV/dI sat at a median of 0.5585 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell.
  - **Observed signal**: |dV/dI| across 45 current step(s): median = 0.5585 Ohm, max = 0.7371 Ohm (threshold 0.0500 Ohm; fresh 18650 ~ 0.03 Ohm)
  - Triggers phenomenon(a): Internal Resistance Growth
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_19_5`, severity = `high`)
  - When: timesteps 0-7322 (7323 steps)
  - Magnitude: -22.2631 C
  - Narrative: Across 7323 steps of sustained ~2.626 A load, temperature shifted by -22.263 C (dT/dt = -0.0030 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.263 C, dT/dt = -0.0030 C/step over 7323 steps at |I| ~ 2.626 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_19_6`, severity = `high`)
  - When: timesteps 7500-17820 (10321 steps)
  - Magnitude: -22.2766 C
  - Narrative: Across 10321 steps of sustained ~2.677 A load, temperature shifted by -22.277 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.277 C, dT/dt = -0.0022 C/step over 10321 steps at |I| ~ 2.677 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_19_7`, severity = `high`)
  - When: timesteps 18000-28318 (10319 steps)
  - Magnitude: -22.2767 C
  - Narrative: Across 10319 steps of sustained ~2.677 A load, temperature shifted by -22.277 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -22.277 C, dT/dt = -0.0022 C/step over 10319 steps at |I| ~ 2.677 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_19_8`, severity = `high`)
  - When: timesteps 28500-37499 (9000 steps)
  - Magnitude: -6.3931 C
  - Narrative: Across 9000 steps of sustained ~2.790 A load, temperature shifted by -6.393 C (dT/dt = -0.0007 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -6.393 C, dT/dt = -0.0007 C/step over 9000 steps at |I| ~ 2.790 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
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
| Cell_A123_LFP_18650__300749_006__encoderlstm_25_25_qi0_20260605_230337 | Spec_A123_LFP_18650__300749_006__encoderlstm_25_25_qi0_20260605_230337 | 3.3000 | 1.2000 | 3.6500 | 1.9500 |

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
| CF_encoderlstm_25_25_qi0_20260605_230337_0 | 0.8797 | 0.9042 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_230337_1 | 0.8797 | 0.9043 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_230337_2 | 0.8797 | 0.9043 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_230337_3 | 0.8797 | 0.9043 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_230337_4 | 0.8797 | 0.9043 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_230337_5 | 0.8797 | 0.9043 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_230337_6 | 0.8797 | 0.9044 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_230337_7 | 0.8797 | 0.9043 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_230337_8 | 0.8797 | 0.9043 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_230337_9 | 0.8797 | 0.9043 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_230337_10 | 0.8797 | 0.9043 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_230337_11 | 0.8797 | 0.9043 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_230337_12 | 0.8797 | 0.9043 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_230337_13 | 0.8797 | 0.9043 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_230337_14 | 0.8797 | 0.9043 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_230337_15 | 0.8797 | 0.9045 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_230337_16 | 0.8797 | 0.9045 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_230337_17 | 0.8797 | 0.9045 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_230337_18 | 0.8797 | 0.9045 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_230337_19 | 0.8797 | 0.9045 | SOH |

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
| CF_encoderlstm_25_25_qi0_20260605_230337_0 | 3.5983 | 2.4630 | 52.1201 | 4.8579 |
| CF_encoderlstm_25_25_qi0_20260605_230337_1 | 3.5983 | 2.4630 | 52.0640 | 4.8262 |
| CF_encoderlstm_25_25_qi0_20260605_230337_2 | 3.5983 | 2.4630 | 52.0617 | 4.8229 |
| CF_encoderlstm_25_25_qi0_20260605_230337_3 | 3.5983 | 2.4630 | 52.0608 | 4.8207 |
| CF_encoderlstm_25_25_qi0_20260605_230337_4 | 3.5983 | 2.4630 | 52.0605 | 4.8177 |
| CF_encoderlstm_25_25_qi0_20260605_230337_5 | 3.5983 | 2.4630 | 52.0604 | 4.8202 |
| CF_encoderlstm_25_25_qi0_20260605_230337_6 | 3.5983 | 2.4630 | 52.0472 | 4.8274 |
| CF_encoderlstm_25_25_qi0_20260605_230337_7 | 3.5983 | 2.4630 | 52.0901 | 4.8185 |
| CF_encoderlstm_25_25_qi0_20260605_230337_8 | 3.5983 | 2.4630 | 52.0877 | 4.8134 |
| CF_encoderlstm_25_25_qi0_20260605_230337_9 | 3.5983 | 2.4630 | 52.0873 | 4.8110 |
| CF_encoderlstm_25_25_qi0_20260605_230337_10 | 3.5983 | 2.4630 | 52.0873 | 4.8107 |
| CF_encoderlstm_25_25_qi0_20260605_230337_11 | 3.5983 | 2.4630 | 52.1198 | 4.8150 |
| CF_encoderlstm_25_25_qi0_20260605_230337_12 | 3.5983 | 2.4630 | 52.1189 | 4.8125 |
| CF_encoderlstm_25_25_qi0_20260605_230337_13 | 3.5983 | 2.4630 | 52.1177 | 4.8121 |
| CF_encoderlstm_25_25_qi0_20260605_230337_14 | 3.5983 | 2.4630 | 52.1180 | 4.8097 |
| CF_encoderlstm_25_25_qi0_20260605_230337_15 | 3.5983 | 2.4630 | 52.0055 | 4.8187 |
| CF_encoderlstm_25_25_qi0_20260605_230337_16 | 3.5983 | 2.4630 | 52.0053 | 4.8161 |
| CF_encoderlstm_25_25_qi0_20260605_230337_17 | 3.5983 | 2.4630 | 52.0034 | 4.8160 |
| CF_encoderlstm_25_25_qi0_20260605_230337_18 | 3.5983 | 2.4630 | 52.0021 | 4.8131 |
| CF_encoderlstm_25_25_qi0_20260605_230337_19 | 3.5983 | 2.4630 | 52.0021 | 4.8134 |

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
| CF_encoderlstm_25_25_qi0_20260605_230337_0 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever. |
| CF_encoderlstm_25_25_qi0_20260605_230337_0 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) \°24 a direct SOH-recovery lever. |
| CF_encoderlstm_25_25_qi0_20260605_230337_1 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever. |
| CF_encoderlstm_25_25_qi0_20260605_230337_1 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) \°24 a direct SOH-recovery lever. |
| CF_encoderlstm_25_25_qi0_20260605_230337_2 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever. |
| CF_encoderlstm_25_25_qi0_20260605_230337_2 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) \°24 a direct SOH-recovery lever. |
| CF_encoderlstm_25_25_qi0_20260605_230337_3 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever. |
| CF_encoderlstm_25_25_qi0_20260605_230337_3 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) \°24 a direct SOH-recovery lever. |
| CF_encoderlstm_25_25_qi0_20260605_230337_4 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever. |
| CF_encoderlstm_25_25_qi0_20260605_230337_4 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) \°24 a direct SOH-recovery lever. |
| CF_encoderlstm_25_25_qi0_20260605_230337_5 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever. |
| CF_encoderlstm_25_25_qi0_20260605_230337_5 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) \°24 a direct SOH-recovery lever. |
| CF_encoderlstm_25_25_qi0_20260605_230337_6 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever. |
| CF_encoderlstm_25_25_qi0_20260605_230337_6 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) \°24 a direct SOH-recovery lever. |
| CF_encoderlstm_25_25_qi0_20260605_230337_7 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever. |
| CF_encoderlstm_25_25_qi0_20260605_230337_7 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) \°24 a direct SOH-recovery lever. |
| CF_encoderlstm_25_25_qi0_20260605_230337_8 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever. |
| CF_encoderlstm_25_25_qi0_20260605_230337_8 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) \°24 a direct SOH-recovery lever. |
| CF_encoderlstm_25_25_qi0_20260605_230337_9 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever. |
| CF_encoderlstm_25_25_qi0_20260605_230337_9 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) \°24 a direct SOH-recovery lever. |
| CF_encoderlstm_25_25_qi0_20260605_230337_10 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever. |
| CF_encoderlstm_25_25_qi0_20260605_230337_10 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) \°24 a direct SOH-recovery lever. |
| CF_encoderlstm_25_25_qi0_20260605_230337_11 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever. |
| CF_encoderlstm_25_25_qi0_20260605_230337_11 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) \°24 a direct SOH-recovery lever. |
| CF_encoderlstm_25_25_qi0_20260605_230337_12 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever. |
| CF_encoderlstm_25_25_qi0_20260605_230337_12 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) \°24 a direct SOH-recovery lever. |
| CF_encoderlstm_25_25_qi0_20260605_230337_13 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever. |
| CF_encoderlstm_25_25_qi0_20260605_230337_13 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) \°24 a direct SOH-recovery lever. |
| CF_encoderlstm_25_25_qi0_20260605_230337_14 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever. |
| CF_encoderlstm_25_25_qi0_20260605_230337_14 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) \°24 a direct SOH-recovery lever. |
| CF_encoderlstm_25_25_qi0_20260605_230337_15 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever. |
| CF_encoderlstm_25_25_qi0_20260605_230337_15 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) \°24 a direct SOH-recovery lever. |
| CF_encoderlstm_25_25_qi0_20260605_230337_16 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever. |
| CF_encoderlstm_25_25_qi0_20260605_230337_16 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) \°24 a direct SOH-recovery lever. |
| CF_encoderlstm_25_25_qi0_20260605_230337_17 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever. |
| CF_encoderlstm_25_25_qi0_20260605_230337_17 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) \°24 a direct SOH-recovery lever. |
| CF_encoderlstm_25_25_qi0_20260605_230337_18 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever. |
| CF_encoderlstm_25_25_qi0_20260605_230337_18 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) \°24 a direct SOH-recovery lever. |
| CF_encoderlstm_25_25_qi0_20260605_230337_19 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) — a direct SOH-recovery lever. |
| CF_encoderlstm_25_25_qi0_20260605_230337_19 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Peak temperature lowered 55.89 C -> 52.71 C (-3.18 C). A lower peak temperature slows the Arrhenius-driven SEI growth / thermal aging (Waldmann 2014; Wang 2022, ACS Omega) \°24 a direct SOH-recovery lever. |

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
| Cell_A123_LFP_18650__300749_006__encoderlstm_25_25_qi0_20260605_230337 | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load | Aged cells dissipate more energy as heat under the same applied current because Joule heat scales with I^2*R and R has grown. Wang et al. (ACS Omega 2022) report 'when SOH is degraded significantly, the cell impedance has increased very significantly, resulting in an increase in Joule heating', and 'with further aging the temperature rise rate increases significantly'. Waldmann et al. (J. Power Sources 2014) frame the same phenomenon via an Arrhenius plot on cycled 18650 cells and identify 25 C as the regime boundary between cold-side lithium plating and warm-side SEI / cathode degradation. |
| Cell_A123_LFP_18650__300749_006__encoderlstm_25_25_qi0_20260605_230337 | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load | Aged cells dissipate more energy as heat under the same applied current because Joule heat scales with I^2*R and R has grown. Wang et al. (ACS Omega 2022) report \'when SOH is degraded significantly, the cell impedance has increased very significantly, resulting in an increase in Joule heating\', and \'with further aging the temperature rise rate increases significantly\'. Waldmann et al. (J. Power Sources 2014) frame the same phenomenon via an Arrhenius plot on cycled 18650 cells and identify 25 C as the regime boundary between cold-side lithium plating and warm-side SEI / cathode degradation. |
| Cell_A123_LFP_18650__300749_006__encoderlstm_25_25_qi0_20260605_230337 | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift | As the cell ages, the effective overpotential under a given current grows: the discharge / charge voltage curve flattens earlier and incremental-capacity (ICA) peaks shift toward lower voltages. Wang et al. (ACS Omega 2022) report that at 90% SOH after high-T aging the SEI-film resistance and charge-transfer resistance approximately double versus a fresh cell, which is exactly the observed |dV/dt| / ICA-shift signature. |
| Cell_A123_LFP_18650__300749_006__encoderlstm_25_25_qi0_20260605_230337 | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth | The cell's effective ohmic + interface resistance grows with cycles (SEI thickening, contact loss, electrolyte depletion). At every change in current the terminal voltage shifts by R_internal*dI plus the polarization overpotential, so |dV/dI| at step transitions probes resistance directly. Schmitt et al. (J. Power Sources 2025) report across 814 commercial NMC / NCA / LFP cells that capacity fade and 10-second DC-pulse resistance increase follow a power-law relationship with strong negative Pearson correlation (>97% of cells). |
| Cell_A123_LFP_18650__300749_006__encoderlstm_25_25_qi0_20260605_230337 | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth | The cell\'s effective ohmic + interface resistance grows with cycles (SEI thickening, contact loss, electrolyte depletion). At every change in current the terminal voltage shifts by R_internal*dI plus the polarization overpotential, so |dV/dI| at step transitions probes resistance directly. Schmitt et al. (J. Power Sources 2025) report across 814 commercial NMC / NCA / LFP cells that capacity fade and 10-second DC-pulse resistance increase follow a power-law relationship with strong negative Pearson correlation (>97% of cells). |
| Cell_A123_LFP_18650__300749_006__encoderlstm_25_25_qi0_20260605_230337 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | Temperature-enhanced SEI growth following Arrhenius kinetics. Mean operating temperature is the dominant accelerator. |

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
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_24 | Across 911 steps of sustained ~4.000 A load, temperature shifted by -7.160 C (dT/dt = -0.0079 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_23 | Across 917 steps of sustained ~4.000 A load, temperature shifted by -1.038 C (dT/dt = -0.0011 C/step). Elevated heating under the same current flags grown internal dissipation. | low | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_230337_22 | At 3 current step transition(s) the cell's effective dV/dI sat at a median of 0.3250 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell. | high | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth |
| SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_230337_22 | At 3 current step transition(s) the cell\'s effective dV/dI sat at a median of 0.3250 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell. | high | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_21 | Voltage curve flattens steeply during 1500 steps of sustained ~1.500 A: |dV/dt| peaks at 0.0399 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_20 | Voltage curve flattens steeply during 911 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0497 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_19 | Voltage curve flattens steeply during 908 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0369 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_18 | Voltage curve flattens steeply during 915 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0688 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_17 | Voltage curve flattens steeply during 912 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0495 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_16 | Voltage curve flattens steeply during 908 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0370 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_15 | Voltage curve flattens steeply during 2415 steps of sustained ~2.447 A: |dV/dt| peaks at 0.8123 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_14 | Voltage curve flattens steeply during 912 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0489 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_13 | Voltage curve flattens steeply during 909 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0372 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_12 | Voltage curve flattens steeply during 916 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0687 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_11 | Voltage curve flattens steeply during 912 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0484 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_10 | Voltage curve flattens steeply during 909 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0371 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_9 | Voltage curve flattens steeply during 2416 steps of sustained ~2.448 A: |dV/dt| peaks at 0.8124 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_8 | Voltage curve flattens steeply during 913 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0481 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_7 | Voltage curve flattens steeply during 910 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0373 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_6 | Voltage curve flattens steeply during 916 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0689 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_5 | Voltage curve flattens steeply during 913 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0477 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_4 | Voltage curve flattens steeply during 910 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0374 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_3 | Voltage curve flattens steeply during 2417 steps of sustained ~2.449 A: |dV/dt| peaks at 0.8126 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_2 | Voltage curve flattens steeply during 913 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0474 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_41 | Across 1500 steps of sustained ~1.500 A load, temperature shifted by -3.157 C (dT/dt = -0.0021 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_40 | Across 911 steps of sustained ~4.000 A load, temperature shifted by -2.043 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation. | medium | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_39 | Across 908 steps of sustained ~4.000 A load, temperature shifted by -7.126 C (dT/dt = -0.0079 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_38 | Across 912 steps of sustained ~4.000 A load, temperature shifted by -2.030 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation. | medium | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_37 | Across 908 steps of sustained ~4.000 A load, temperature shifted by -7.149 C (dT/dt = -0.0079 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_36 | Across 2415 steps of sustained ~2.447 A load, temperature shifted by -1.002 C (dT/dt = -0.0004 C/step). Elevated heating under the same current flags grown internal dissipation. | low | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_35 | Across 912 steps of sustained ~4.000 A load, temperature shifted by -2.042 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation. | medium | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_1 | Voltage curve flattens steeply during 911 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0373 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_30 | Across 913 steps of sustained ~4.000 A load, temperature shifted by -2.035 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation. | medium | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_34 | Across 909 steps of sustained ~4.000 A load, temperature shifted by -7.142 C (dT/dt = -0.0079 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_33 | Across 916 steps of sustained ~4.000 A load, temperature shifted by -1.010 C (dT/dt = -0.0011 C/step). Elevated heating under the same current flags grown internal dissipation. | low | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_0 | Voltage curve flattens steeply during 917 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0690 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_32 | Across 912 steps of sustained ~4.000 A load, temperature shifted by -2.008 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation. | medium | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_31 | Across 909 steps of sustained ~4.000 A load, temperature shifted by -7.142 C (dT/dt = -0.0079 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_29 | Across 910 steps of sustained ~4.000 A load, temperature shifted by -7.153 C (dT/dt = -0.0079 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_28 | Across 913 steps of sustained ~4.000 A load, temperature shifted by -2.070 C (dT/dt = -0.0023 C/step). Elevated heating under the same current flags grown internal dissipation. | medium | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_27 | Across 910 steps of sustained ~4.000 A load, temperature shifted by -7.161 C (dT/dt = -0.0079 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_26 | Across 2417 steps of sustained ~2.449 A load, temperature shifted by -1.023 C (dT/dt = -0.0004 C/step). Elevated heating under the same current flags grown internal dissipation. | low | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_25 | Across 913 steps of sustained ~4.000 A load, temperature shifted by -2.080 C (dT/dt = -0.0023 C/step). Elevated heating under the same current flags grown internal dissipation. | medium | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |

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
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_24 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -7.160 C, dT/dt = -0.0079 C/step over 911 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_23 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -1.038 C, dT/dt = -0.0011 C/step over 917 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_230337_22 | Internal Resistance Growth | Find timesteps with |dI| > 0.05 * nominal_capacity (~60 mA for a 1.2 Ah cell) and compute R_eff = |dV / dI|. A fresh quality 18650 (e.g. Samsung 25R) shows ~25-50 mOhm DC-IR (Battery University BU-902); end-of-life cells reach 2-10x the fresh value (Schmitt et al. 2025). The detector emits when median R_eff at step transitions exceeds 0.05 Ohm, i.e. at least doubled vs the fresh-cell baseline. | |dV/dI| across 3 current step(s): median = 0.3250 Ohm, max = 0.3250 Ohm (threshold 0.0500 Ohm; fresh 18650 ~ 0.03 Ohm) | Reduce current step magnitudes; introduce rest periods so the next pulse starts from equilibrium. If R has more than tripled, retire the cell. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_21 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0399 V/step, mean = 0.0006 V/step over 1500 sustained steps at |I| ~ 1.500 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_21 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0399 V/step, mean = 0.0006 V/step over 1500 sustained steps at |I| ~ 1.500 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_20 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0497 V/step, mean = 0.0010 V/step over 911 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_20 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0497 V/step, mean = 0.0010 V/step over 911 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_19 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0369 V/step, mean = 0.0010 V/step over 908 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_19 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0369 V/step, mean = 0.0010 V/step over 908 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_18 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0688 V/step, mean = 0.0011 V/step over 915 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_18 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0688 V/step, mean = 0.0011 V/step over 915 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_17 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0495 V/step, mean = 0.0010 V/step over 912 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_17 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0495 V/step, mean = 0.0010 V/step over 912 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_16 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0370 V/step, mean = 0.0010 V/step over 908 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_16 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0370 V/step, mean = 0.0010 V/step over 908 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_15 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.8123 V/step, mean = 0.0011 V/step over 2415 sustained steps at |I| ~ 2.447 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_15 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.8123 V/step, mean = 0.0011 V/step over 2415 sustained steps at |I| ~ 2.447 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_14 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0489 V/step, mean = 0.0010 V/step over 912 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_14 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0489 V/step, mean = 0.0010 V/step over 912 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_13 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0372 V/step, mean = 0.0010 V/step over 909 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_13 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0372 V/step, mean = 0.0010 V/step over 909 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_12 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0687 V/step, mean = 0.0011 V/step over 916 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_12 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0687 V/step, mean = 0.0011 V/step over 916 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_11 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0484 V/step, mean = 0.0010 V/step over 912 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_11 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0484 V/step, mean = 0.0010 V/step over 912 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_10 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0371 V/step, mean = 0.0010 V/step over 909 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_10 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0371 V/step, mean = 0.0010 V/step over 909 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_9 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.8124 V/step, mean = 0.0011 V/step over 2416 sustained steps at |I| ~ 2.448 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_9 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.8124 V/step, mean = 0.0011 V/step over 2416 sustained steps at |I| ~ 2.448 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_8 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0481 V/step, mean = 0.0010 V/step over 913 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_8 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0481 V/step, mean = 0.0010 V/step over 913 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_7 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0373 V/step, mean = 0.0010 V/step over 910 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_7 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0373 V/step, mean = 0.0010 V/step over 910 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_6 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0689 V/step, mean = 0.0011 V/step over 916 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_6 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0689 V/step, mean = 0.0011 V/step over 916 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_5 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0477 V/step, mean = 0.0010 V/step over 913 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_5 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0477 V/step, mean = 0.0010 V/step over 913 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_4 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0374 V/step, mean = 0.0010 V/step over 910 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_4 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0374 V/step, mean = 0.0010 V/step over 910 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_3 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.8126 V/step, mean = 0.0011 V/step over 2417 sustained steps at |I| ~ 2.449 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_3 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.8126 V/step, mean = 0.0011 V/step over 2417 sustained steps at |I| ~ 2.449 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_2 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0474 V/step, mean = 0.0010 V/step over 913 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_2 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0474 V/step, mean = 0.0010 V/step over 913 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_41 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -3.157 C, dT/dt = -0.0021 C/step over 1500 steps at |I| ~ 1.500 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_40 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -2.043 C, dT/dt = -0.0022 C/step over 911 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_39 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -7.126 C, dT/dt = -0.0079 C/step over 908 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_38 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -2.030 C, dT/dt = -0.0022 C/step over 912 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_37 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -7.149 C, dT/dt = -0.0079 C/step over 908 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_36 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -1.002 C, dT/dt = -0.0004 C/step over 2415 steps at |I| ~ 2.447 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_35 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -2.042 C, dT/dt = -0.0022 C/step over 912 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_1 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0373 V/step, mean = 0.0010 V/step over 911 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_1 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0373 V/step, mean = 0.0010 V/step over 911 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_30 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -2.035 C, dT/dt = -0.0022 C/step over 913 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_34 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -7.142 C, dT/dt = -0.0079 C/step over 909 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_33 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -1.010 C, dT/dt = -0.0011 C/step over 916 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_0 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0690 V/step, mean = 0.0011 V/step over 917 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_0 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0690 V/step, mean = 0.0011 V/step over 917 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_32 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -2.008 C, dT/dt = -0.0022 C/step over 912 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_31 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -7.142 C, dT/dt = -0.0079 C/step over 909 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_29 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -7.153 C, dT/dt = -0.0079 C/step over 910 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_28 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -2.070 C, dT/dt = -0.0023 C/step over 913 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_27 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -7.161 C, dT/dt = -0.0079 C/step over 910 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_26 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -1.023 C, dT/dt = -0.0004 C/step over 2417 steps at |I| ~ 2.449 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_25 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -2.080 C, dT/dt = -0.0023 C/step over 913 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |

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
| CF_encoderlstm_25_25_qi0_20260605_230337_0 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_0_0 | Voltage curve flattens steeply during 2807 steps of sustained ~2.520 A: |dV/dt| peaks at 2.2381 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_0 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_0_1 | Voltage curve flattens steeply during 10379 steps of sustained ~2.702 A: |dV/dt| peaks at 2.2382 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_0 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_0_2 | Voltage curve flattens steeply during 10377 steps of sustained ~2.701 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_0 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_0_3 | Voltage curve flattens steeply during 10378 steps of sustained ~2.700 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_0 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_0_4 | Voltage curve flattens steeply during 3079 steps of sustained ~2.736 A: |dV/dt| peaks at 2.2353 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_0 | SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_0_5 | At 45 current step transition(s) the cell's effective dV/dI sat at a median of 0.5584 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell. | high | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth |
| CF_encoderlstm_25_25_qi0_20260605_230337_0 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_0_6 | Across 2748 steps of sustained ~2.573 A load, temperature shifted by -22.263 C (dT/dt = -0.0081 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_0 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_0_7 | Across 3017 steps of sustained ~2.791 A load, temperature shifted by +16.034 C (dT/dt = +0.0053 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_1 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_1_0 | Voltage curve flattens steeply during 1434 steps of sustained ~1.842 A: |dV/dt| peaks at 2.2341 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_1 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_1_1 | Voltage curve flattens steeply during 10345 steps of sustained ~2.713 A: |dV/dt| peaks at 2.2382 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_1 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_1_2 | Voltage curve flattens steeply during 10360 steps of sustained ~2.710 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_1 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_1_3 | Voltage curve flattens steeply during 10359 steps of sustained ~2.709 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_1 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_1_4 | Voltage curve flattens steeply during 4518 steps of sustained ~2.792 A: |dV/dt| peaks at 2.2378 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_1 | SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_1_5 | At 45 current step transition(s) the cell's effective dV/dI sat at a median of 0.5585 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell. | high | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth |
| CF_encoderlstm_25_25_qi0_20260605_230337_1 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_1_6 | Across 1380 steps of sustained ~1.911 A load, temperature shifted by -22.263 C (dT/dt = -0.0161 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_1 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_1_7 | Across 10281 steps of sustained ~2.729 A load, temperature shifted by -22.277 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_1 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_1_8 | Across 10280 steps of sustained ~2.730 A load, temperature shifted by -22.277 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_1 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_1_9 | Across 10278 steps of sustained ~2.730 A load, temperature shifted by -22.276 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_1 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_1_10 | Across 4500 steps of sustained ~2.803 A load, temperature shifted by -6.383 C (dT/dt = -0.0014 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_2 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_2_0 | Voltage curve flattens steeply during 1435 steps of sustained ~1.841 A: |dV/dt| peaks at 2.2341 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_2 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_2_1 | Voltage curve flattens steeply during 10346 steps of sustained ~2.710 A: |dV/dt| peaks at 2.2382 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_2 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_2_2 | Voltage curve flattens steeply during 10360 steps of sustained ~2.707 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_2 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_2_3 | Voltage curve flattens steeply during 10358 steps of sustained ~2.705 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_2 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_2_4 | Voltage curve flattens steeply during 4516 steps of sustained ~2.788 A: |dV/dt| peaks at 2.2378 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_2 | SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_2_5 | At 45 current step transition(s) the cell's effective dV/dI sat at a median of 0.5585 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell. | high | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth |
| CF_encoderlstm_25_25_qi0_20260605_230337_2 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_2_6 | Across 1381 steps of sustained ~1.910 A load, temperature shifted by -22.263 C (dT/dt = -0.0161 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_2 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_2_7 | Across 10281 steps of sustained ~2.726 A load, temperature shifted by -22.277 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_2 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_2_8 | Across 10281 steps of sustained ~2.727 A load, temperature shifted by -22.277 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_2 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_2_9 | Across 10279 steps of sustained ~2.726 A load, temperature shifted by -22.276 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_2 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_2_10 | Across 4500 steps of sustained ~2.798 A load, temperature shifted by -6.386 C (dT/dt = -0.0014 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_3 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_3_0 | Voltage curve flattens steeply during 1435 steps of sustained ~1.841 A: |dV/dt| peaks at 2.2341 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_3 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_3_1 | Voltage curve flattens steeply during 10347 steps of sustained ~2.708 A: |dV/dt| peaks at 2.2382 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_3 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_3_2 | Voltage curve flattens steeply during 10360 steps of sustained ~2.705 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_3 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_3_3 | Voltage curve flattens steeply during 10357 steps of sustained ~2.705 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_3 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_3_4 | Voltage curve flattens steeply during 4516 steps of sustained ~2.787 A: |dV/dt| peaks at 2.2378 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_3 | SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_3_5 | At 45 current step transition(s) the cell's effective dV/dI sat at a median of 0.5585 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell. | high | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth |
| CF_encoderlstm_25_25_qi0_20260605_230337_3 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_3_6 | Across 1381 steps of sustained ~1.910 A load, temperature shifted by -22.263 C (dT/dt = -0.0161 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_3 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_3_7 | Across 10282 steps of sustained ~2.725 A load, temperature shifted by -22.277 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_3 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_3_8 | Across 10282 steps of sustained ~2.725 A load, temperature shifted by -22.277 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_3 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_3_9 | Across 10279 steps of sustained ~2.724 A load, temperature shifted by -22.276 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_3 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_3_10 | Across 4500 steps of sustained ~2.797 A load, temperature shifted by -6.404 C (dT/dt = -0.0014 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_4 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_4_0 | Voltage curve flattens steeply during 1436 steps of sustained ~1.840 A: |dV/dt| peaks at 2.2341 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_4 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_4_1 | Voltage curve flattens steeply during 10348 steps of sustained ~2.706 A: |dV/dt| peaks at 2.2382 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_4 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_4_2 | Voltage curve flattens steeply during 10360 steps of sustained ~2.703 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_4 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_4_3 | Voltage curve flattens steeply during 10357 steps of sustained ~2.703 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_4 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_4_4 | Voltage curve flattens steeply during 4515 steps of sustained ~2.785 A: |dV/dt| peaks at 2.2378 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_4 | SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_4_5 | At 45 current step transition(s) the cell's effective dV/dI sat at a median of 0.5585 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell. | high | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth |
| CF_encoderlstm_25_25_qi0_20260605_230337_4 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_4_6 | Across 1382 steps of sustained ~1.909 A load, temperature shifted by -22.263 C (dT/dt = -0.0161 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_4 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_4_7 | Across 10283 steps of sustained ~2.722 A load, temperature shifted by -22.277 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_4 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_4_8 | Across 10283 steps of sustained ~2.723 A load, temperature shifted by -22.277 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_4 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_4_9 | Across 10280 steps of sustained ~2.722 A load, temperature shifted by -22.276 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_4 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_4_10 | Across 4500 steps of sustained ~2.794 A load, temperature shifted by -6.393 C (dT/dt = -0.0014 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_5 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_5_0 | Voltage curve flattens steeply during 1436 steps of sustained ~1.840 A: |dV/dt| peaks at 2.2341 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_5 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_5_1 | Voltage curve flattens steeply during 10348 steps of sustained ~2.707 A: |dV/dt| peaks at 2.2382 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_5 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_5_2 | Voltage curve flattens steeply during 10359 steps of sustained ~2.704 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_5 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_5_3 | Voltage curve flattens steeply during 10358 steps of sustained ~2.703 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_5 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_5_4 | Voltage curve flattens steeply during 4515 steps of sustained ~2.786 A: |dV/dt| peaks at 2.2378 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_5 | SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_5_5 | At 45 current step transition(s) the cell's effective dV/dI sat at a median of 0.5585 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell. | high | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth |
| CF_encoderlstm_25_25_qi0_20260605_230337_5 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_5_6 | Across 1382 steps of sustained ~1.909 A load, temperature shifted by -22.263 C (dT/dt = -0.0161 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_5 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_5_7 | Across 10283 steps of sustained ~2.723 A load, temperature shifted by -22.277 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_5 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_5_8 | Across 10282 steps of sustained ~2.724 A load, temperature shifted by -22.277 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_5 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_5_9 | Across 10280 steps of sustained ~2.723 A load, temperature shifted by -22.276 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_5 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_5_10 | Across 4500 steps of sustained ~2.795 A load, temperature shifted by -6.384 C (dT/dt = -0.0014 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_6 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_6_0 | Voltage curve flattens steeply during 1436 steps of sustained ~1.840 A: |dV/dt| peaks at 2.2341 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_6 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_6_1 | Voltage curve flattens steeply during 10345 steps of sustained ~2.711 A: |dV/dt| peaks at 2.2382 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_6 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_6_2 | Voltage curve flattens steeply during 10360 steps of sustained ~2.711 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_6 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_6_3 | Voltage curve flattens steeply during 10359 steps of sustained ~2.710 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_6 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_6_4 | Voltage curve flattens steeply during 4519 steps of sustained ~2.793 A: |dV/dt| peaks at 2.2378 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_6 | SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_6_5 | At 45 current step transition(s) the cell's effective dV/dI sat at a median of 0.5585 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell. | high | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth |
| CF_encoderlstm_25_25_qi0_20260605_230337_6 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_6_6 | Across 1382 steps of sustained ~1.909 A load, temperature shifted by -22.244 C (dT/dt = -0.0161 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_6 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_6_7 | Across 10280 steps of sustained ~2.728 A load, temperature shifted by -22.277 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_6 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_6_8 | Across 10277 steps of sustained ~2.731 A load, temperature shifted by -22.276 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_6 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_6_9 | Across 4500 steps of sustained ~2.805 A load, temperature shifted by -6.369 C (dT/dt = -0.0014 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_7 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_7_0 | Voltage curve flattens steeply during 10344 steps of sustained ~2.708 A: |dV/dt| peaks at 2.2382 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_7 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_7_1 | Voltage curve flattens steeply during 10357 steps of sustained ~2.710 A: |dV/dt| peaks at 2.2379 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_7 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_7_2 | Voltage curve flattens steeply during 10357 steps of sustained ~2.709 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_7 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_7_3 | Voltage curve flattens steeply during 6017 steps of sustained ~2.794 A: |dV/dt| peaks at 2.2381 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_7 | SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_7_4 | At 45 current step transition(s) the cell's effective dV/dI sat at a median of 0.5585 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell. | high | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth |
| CF_encoderlstm_25_25_qi0_20260605_230337_7 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_7_5 | Across 6000 steps of sustained ~2.802 A load, temperature shifted by -6.507 C (dT/dt = -0.0011 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_8 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_8_0 | Voltage curve flattens steeply during 10345 steps of sustained ~2.707 A: |dV/dt| peaks at 2.2382 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_8 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_8_1 | Voltage curve flattens steeply during 10357 steps of sustained ~2.706 A: |dV/dt| peaks at 2.2379 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_8 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_8_2 | Voltage curve flattens steeply during 10358 steps of sustained ~2.705 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_8 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_8_3 | Voltage curve flattens steeply during 6014 steps of sustained ~2.789 A: |dV/dt| peaks at 2.2381 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_8 | SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_8_4 | At 45 current step transition(s) the cell's effective dV/dI sat at a median of 0.5585 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell. | high | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth |
| CF_encoderlstm_25_25_qi0_20260605_230337_8 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_8_5 | Across 10279 steps of sustained ~2.724 A load, temperature shifted by -22.263 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_8 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_8_6 | Across 6000 steps of sustained ~2.795 A load, temperature shifted by -6.522 C (dT/dt = -0.0011 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_9 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_9_0 | Voltage curve flattens steeply during 10346 steps of sustained ~2.705 A: |dV/dt| peaks at 2.2382 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_9 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_9_1 | Voltage curve flattens steeply during 10357 steps of sustained ~2.705 A: |dV/dt| peaks at 2.2379 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_9 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_9_2 | Voltage curve flattens steeply during 10357 steps of sustained ~2.704 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_9 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_9_3 | Voltage curve flattens steeply during 6014 steps of sustained ~2.788 A: |dV/dt| peaks at 2.2381 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_9 | SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_9_4 | At 45 current step transition(s) the cell's effective dV/dI sat at a median of 0.5585 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell. | high | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth |
| CF_encoderlstm_25_25_qi0_20260605_230337_9 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_9_5 | Across 10280 steps of sustained ~2.722 A load, temperature shifted by -22.263 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_9 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_9_6 | Across 10279 steps of sustained ~2.725 A load, temperature shifted by -22.263 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_9 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_9_7 | Across 6000 steps of sustained ~2.794 A load, temperature shifted by -6.536 C (dT/dt = -0.0011 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_10 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_10_0 | Voltage curve flattens steeply during 10347 steps of sustained ~2.704 A: |dV/dt| peaks at 2.2382 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_10 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_10_1 | Voltage curve flattens steeply during 10356 steps of sustained ~2.704 A: |dV/dt| peaks at 2.2379 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_10 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_10_2 | Voltage curve flattens steeply during 10357 steps of sustained ~2.703 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_10 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_10_3 | Voltage curve flattens steeply during 6013 steps of sustained ~2.787 A: |dV/dt| peaks at 2.2381 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_10 | SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_10_4 | At 45 current step transition(s) the cell's effective dV/dI sat at a median of 0.5585 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell. | high | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth |
| CF_encoderlstm_25_25_qi0_20260605_230337_10 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_10_5 | Across 10281 steps of sustained ~2.721 A load, temperature shifted by -22.263 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_10 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_10_6 | Across 10279 steps of sustained ~2.724 A load, temperature shifted by -22.263 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_10 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_10_7 | Across 10279 steps of sustained ~2.723 A load, temperature shifted by -22.263 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_10 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_10_8 | Across 6000 steps of sustained ~2.793 A load, temperature shifted by -6.522 C (dT/dt = -0.0011 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_11 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_11_0 | Voltage curve flattens steeply during 8837 steps of sustained ~2.701 A: |dV/dt| peaks at 2.2382 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_11 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_11_1 | Voltage curve flattens steeply during 10356 steps of sustained ~2.714 A: |dV/dt| peaks at 2.2379 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_11 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_11_2 | Voltage curve flattens steeply during 10358 steps of sustained ~2.712 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_11 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_11_3 | Voltage curve flattens steeply during 7526 steps of sustained ~2.787 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_11 | SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_11_4 | At 45 current step transition(s) the cell's effective dV/dI sat at a median of 0.5585 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell. | high | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth |
| CF_encoderlstm_25_25_qi0_20260605_230337_11 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_11_5 | Across 8772 steps of sustained ~2.721 A load, temperature shifted by -22.263 C (dT/dt = -0.0025 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_11 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_11_6 | Across 10269 steps of sustained ~2.736 A load, temperature shifted by -22.268 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_11 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_11_7 | Across 10268 steps of sustained ~2.735 A load, temperature shifted by -22.268 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_11 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_11_8 | Across 7500 steps of sustained ~2.797 A load, temperature shifted by -6.239 C (dT/dt = -0.0008 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_12 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_12_0 | Voltage curve flattens steeply during 8837 steps of sustained ~2.701 A: |dV/dt| peaks at 2.2382 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_12 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_12_1 | Voltage curve flattens steeply during 10357 steps of sustained ~2.713 A: |dV/dt| peaks at 2.2379 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_12 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_12_2 | Voltage curve flattens steeply during 10358 steps of sustained ~2.711 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_12 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_12_3 | Voltage curve flattens steeply during 7525 steps of sustained ~2.786 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_12 | SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_12_4 | At 45 current step transition(s) the cell's effective dV/dI sat at a median of 0.5585 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell. | high | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth |
| CF_encoderlstm_25_25_qi0_20260605_230337_12 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_12_5 | Across 8772 steps of sustained ~2.720 A load, temperature shifted by -22.263 C (dT/dt = -0.0025 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_12 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_12_6 | Across 10270 steps of sustained ~2.735 A load, temperature shifted by -22.268 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_12 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_12_7 | Across 10268 steps of sustained ~2.734 A load, temperature shifted by -22.268 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_12 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_12_8 | Across 7500 steps of sustained ~2.795 A load, temperature shifted by -6.225 C (dT/dt = -0.0008 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_13 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_13_0 | Voltage curve flattens steeply during 8838 steps of sustained ~2.699 A: |dV/dt| peaks at 2.2382 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_13 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_13_1 | Voltage curve flattens steeply during 10357 steps of sustained ~2.711 A: |dV/dt| peaks at 2.2379 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_13 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_13_2 | Voltage curve flattens steeply during 10357 steps of sustained ~2.710 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_13 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_13_3 | Voltage curve flattens steeply during 7525 steps of sustained ~2.785 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_13 | SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_13_4 | At 45 current step transition(s) the cell's effective dV/dI sat at a median of 0.5585 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell. | high | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth |
| CF_encoderlstm_25_25_qi0_20260605_230337_13 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_13_5 | Across 8773 steps of sustained ~2.718 A load, temperature shifted by -22.263 C (dT/dt = -0.0025 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_13 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_13_6 | Across 10271 steps of sustained ~2.733 A load, temperature shifted by -22.268 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_13 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_13_7 | Across 10269 steps of sustained ~2.732 A load, temperature shifted by -22.268 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_13 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_13_8 | Across 7500 steps of sustained ~2.794 A load, temperature shifted by -6.245 C (dT/dt = -0.0008 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_14 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_14_0 | Voltage curve flattens steeply during 8839 steps of sustained ~2.697 A: |dV/dt| peaks at 2.2382 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_14 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_14_1 | Voltage curve flattens steeply during 10356 steps of sustained ~2.711 A: |dV/dt| peaks at 2.2379 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_14 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_14_2 | Voltage curve flattens steeply during 10358 steps of sustained ~2.708 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_14 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_14_3 | Voltage curve flattens steeply during 7524 steps of sustained ~2.784 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_14 | SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_14_4 | At 45 current step transition(s) the cell's effective dV/dI sat at a median of 0.5585 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell. | high | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth |
| CF_encoderlstm_25_25_qi0_20260605_230337_14 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_14_5 | Across 8773 steps of sustained ~2.717 A load, temperature shifted by -22.263 C (dT/dt = -0.0025 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_14 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_14_6 | Across 10271 steps of sustained ~2.732 A load, temperature shifted by -22.268 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_14 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_14_7 | Across 10269 steps of sustained ~2.731 A load, temperature shifted by -22.268 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_14 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_14_8 | Across 7500 steps of sustained ~2.793 A load, temperature shifted by -6.227 C (dT/dt = -0.0008 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_15 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_15_0 | Voltage curve flattens steeply during 7383 steps of sustained ~2.609 A: |dV/dt| peaks at 2.2382 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_15 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_15_1 | Voltage curve flattens steeply during 10381 steps of sustained ~2.667 A: |dV/dt| peaks at 2.2379 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_15 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_15_2 | Voltage curve flattens steeply during 10378 steps of sustained ~2.666 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_15 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_15_3 | Voltage curve flattens steeply during 9000 steps of sustained ~2.794 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_15 | SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_15_4 | At 45 current step transition(s) the cell's effective dV/dI sat at a median of 0.5585 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell. | high | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth |
| CF_encoderlstm_25_25_qi0_20260605_230337_15 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_15_5 | Across 7322 steps of sustained ~2.630 A load, temperature shifted by -22.263 C (dT/dt = -0.0030 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_15 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_15_6 | Across 10320 steps of sustained ~2.682 A load, temperature shifted by -22.277 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_15 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_15_7 | Across 10318 steps of sustained ~2.681 A load, temperature shifted by -22.277 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_15 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_15_8 | Across 9000 steps of sustained ~2.794 A load, temperature shifted by -6.385 C (dT/dt = -0.0007 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_16 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_16_0 | Voltage curve flattens steeply during 7384 steps of sustained ~2.607 A: |dV/dt| peaks at 2.2382 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_16 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_16_1 | Voltage curve flattens steeply during 10381 steps of sustained ~2.665 A: |dV/dt| peaks at 2.2379 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_16 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_16_2 | Voltage curve flattens steeply during 10379 steps of sustained ~2.664 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_16 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_16_3 | Voltage curve flattens steeply during 9000 steps of sustained ~2.793 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_16 | SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_16_4 | At 45 current step transition(s) the cell's effective dV/dI sat at a median of 0.5585 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell. | high | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth |
| CF_encoderlstm_25_25_qi0_20260605_230337_16 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_16_5 | Across 7323 steps of sustained ~2.628 A load, temperature shifted by -22.263 C (dT/dt = -0.0030 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_16 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_16_6 | Across 10320 steps of sustained ~2.681 A load, temperature shifted by -22.277 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_16 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_16_7 | Across 10318 steps of sustained ~2.679 A load, temperature shifted by -22.277 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_16 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_16_8 | Across 9000 steps of sustained ~2.793 A load, temperature shifted by -6.392 C (dT/dt = -0.0007 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_17 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_17_0 | Voltage curve flattens steeply during 7383 steps of sustained ~2.606 A: |dV/dt| peaks at 2.2382 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_17 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_17_1 | Voltage curve flattens steeply during 10382 steps of sustained ~2.664 A: |dV/dt| peaks at 2.2379 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_17 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_17_2 | Voltage curve flattens steeply during 10380 steps of sustained ~2.663 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_17 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_17_3 | Voltage curve flattens steeply during 9000 steps of sustained ~2.791 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_17 | SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_17_4 | At 45 current step transition(s) the cell's effective dV/dI sat at a median of 0.5585 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell. | high | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth |
| CF_encoderlstm_25_25_qi0_20260605_230337_17 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_17_5 | Across 7323 steps of sustained ~2.627 A load, temperature shifted by -22.263 C (dT/dt = -0.0030 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_17 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_17_6 | Across 10321 steps of sustained ~2.679 A load, temperature shifted by -22.277 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_17 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_17_7 | Across 10319 steps of sustained ~2.678 A load, temperature shifted by -22.277 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_17 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_17_8 | Across 9000 steps of sustained ~2.791 A load, temperature shifted by -6.396 C (dT/dt = -0.0007 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_18 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_18_0 | Voltage curve flattens steeply during 7385 steps of sustained ~2.603 A: |dV/dt| peaks at 2.2382 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_18 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_18_1 | Voltage curve flattens steeply during 10383 steps of sustained ~2.661 A: |dV/dt| peaks at 2.2379 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_18 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_18_2 | Voltage curve flattens steeply during 10381 steps of sustained ~2.660 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_18 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_18_3 | Voltage curve flattens steeply during 9000 steps of sustained ~2.788 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_18 | SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_18_4 | At 45 current step transition(s) the cell's effective dV/dI sat at a median of 0.5585 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell. | high | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth |
| CF_encoderlstm_25_25_qi0_20260605_230337_18 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_18_5 | Across 7324 steps of sustained ~2.624 A load, temperature shifted by -22.263 C (dT/dt = -0.0030 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_18 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_18_6 | Across 10322 steps of sustained ~2.676 A load, temperature shifted by -22.277 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_18 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_18_7 | Across 10320 steps of sustained ~2.675 A load, temperature shifted by -22.277 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_18 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_18_8 | Across 9000 steps of sustained ~2.788 A load, temperature shifted by -6.392 C (dT/dt = -0.0007 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_19 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_19_0 | Voltage curve flattens steeply during 7384 steps of sustained ~2.605 A: |dV/dt| peaks at 2.2382 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_19 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_19_1 | Voltage curve flattens steeply during 10382 steps of sustained ~2.662 A: |dV/dt| peaks at 2.2379 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_19 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_19_2 | Voltage curve flattens steeply during 10380 steps of sustained ~2.661 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_19 | SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_19_3 | Voltage curve flattens steeply during 9000 steps of sustained ~2.790 A: |dV/dt| peaks at 2.2387 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| CF_encoderlstm_25_25_qi0_20260605_230337_19 | SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_19_4 | At 45 current step transition(s) the cell's effective dV/dI sat at a median of 0.5585 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell. | high | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth |
| CF_encoderlstm_25_25_qi0_20260605_230337_19 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_19_5 | Across 7323 steps of sustained ~2.626 A load, temperature shifted by -22.263 C (dT/dt = -0.0030 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_19 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_19_6 | Across 10321 steps of sustained ~2.677 A load, temperature shifted by -22.277 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_19 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_19_7 | Across 10319 steps of sustained ~2.677 A load, temperature shifted by -22.277 C (dT/dt = -0.0022 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| CF_encoderlstm_25_25_qi0_20260605_230337_19 | SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_230337_CF_encoderlstm_25_25_qi0_20260605_230337_19_8 | Across 9000 steps of sustained ~2.790 A load, temperature shifted by -6.393 C (dT/dt = -0.0007 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |

---

## 7. Artefacts

- OWL graph: `encoderlstm_25_25_qi0_20260605_230337_graph.owl`
- JSON context: `encoderlstm_25_25_qi0_20260605_230337_graph.json`
- This summary: `encoderlstm_25_25_qi0_20260605_230337_summary.md`

_Source ontology_: `E:\Counterfactual-explanation\Data\Ontologies\Energetic\battery_xai_ontology.owl`
