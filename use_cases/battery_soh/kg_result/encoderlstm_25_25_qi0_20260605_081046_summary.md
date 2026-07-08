# SOH Knowledge Graph Result

- **Use case**: `battery_soh`
- **Method**: `gradient`
- **Model**: SOH ENCODERLSTM Model (25_25)
- **Direction**: greater (CF aims to increase SOH)
- **Run id**: `encoderlstm_25_25_qi0_20260605_081046`
- **Generated**: 2026-06-05T08:10:48.626481

## 1. Cell under investigation

- **Name**: A123 LFP 18650 (300749-006)
- **Part number**: 300749-006
- **Individual**: `Cell_A123_LFP_18650__300749_006__encoderlstm_25_25_qi0_20260605_081046`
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
| Current | A | -0.0000 | 4.0005 | 1.7958 | 1.8731 | -0.0000 | 4.0003 |
| Voltage | V | -0.0000 | 3.5995 | 1.7690 | 1.6881 | -0.0000 | 3.4688 |
| Temperature | C | 0.0000 | 53.5907 | 25.6498 | 24.4760 | 0.0000 | 51.1997 |

## 3. Model prediction on the query

The model **SOH ENCODERLSTM Model (25_25)** predicts **SOH = 0.6999** for the cell above using the input window summarised in section 2.

The counterfactual generator (`gradient`) was asked to find inputs whose predicted SOH would be **greater** than this baseline.

## 4. What happened to this cell (observable phenomena)

We track a small, scientifically-grounded set of phenomena that can be detected directly from the I / V / T traces of this single window. For **SOH** the catalogue is: polarization-driven voltage curve shift, internal resistance growth, capacity fade via shortened CC phase, and temperature rise under load. Each carries an observability rule, a mitigation hint and the citations that ground it.

**45 observable phenomenon event(s)** were detected. Each is materialised as an `OperatingEpisode` individual in the KG and linked to the underlying `BatteryPhenomenon` it instantiates.

- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_0`, severity = `high`)
  - When: timesteps 0-683 (684 steps)
  - Magnitude: 0.0291 V/step
  - Narrative: Voltage curve flattens steeply during 684 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0291 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0291 V/step, mean = 0.0011 V/step over 684 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_1`, severity = `high`)
  - When: timesteps 1500-2201 (702 steps)
  - Magnitude: 0.0486 V/step
  - Narrative: Voltage curve flattens steeply during 702 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0486 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0486 V/step, mean = 0.0013 V/step over 702 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_2`, severity = `high`)
  - When: timesteps 3000-3700 (701 steps)
  - Magnitude: 0.0522 V/step
  - Narrative: Voltage curve flattens steeply during 701 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0522 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0522 V/step, mean = 0.0013 V/step over 701 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_3`, severity = `high`)
  - When: timesteps 4500-5181 (682 steps)
  - Magnitude: 0.0292 V/step
  - Narrative: Voltage curve flattens steeply during 682 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0292 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0292 V/step, mean = 0.0011 V/step over 682 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_4`, severity = `high`)
  - When: timesteps 6000-6699 (700 steps)
  - Magnitude: 0.0499 V/step
  - Narrative: Voltage curve flattens steeply during 700 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0499 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0499 V/step, mean = 0.0013 V/step over 700 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_5`, severity = `high`)
  - When: timesteps 7500-9699 (2200 steps)
  - Magnitude: 0.7295 V/step
  - Narrative: Voltage curve flattens steeply during 2200 steps of sustained ~2.296 A: |dV/dt| peaks at 0.7295 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.7295 V/step, mean = 0.0011 V/step over 2200 sustained steps at |I| ~ 2.296 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_6`, severity = `high`)
  - When: timesteps 10500-11179 (680 steps)
  - Magnitude: 0.0293 V/step
  - Narrative: Voltage curve flattens steeply during 680 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0293 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0293 V/step, mean = 0.0011 V/step over 680 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_7`, severity = `high`)
  - When: timesteps 12000-12697 (698 steps)
  - Magnitude: 0.0510 V/step
  - Narrative: Voltage curve flattens steeply during 698 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0510 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0510 V/step, mean = 0.0013 V/step over 698 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_8`, severity = `high`)
  - When: timesteps 13500-14195 (696 steps)
  - Magnitude: 0.0510 V/step
  - Narrative: Voltage curve flattens steeply during 696 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0510 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0510 V/step, mean = 0.0013 V/step over 696 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_9`, severity = `high`)
  - When: timesteps 15000-15677 (678 steps)
  - Magnitude: 0.0294 V/step
  - Narrative: Voltage curve flattens steeply during 678 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0294 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0294 V/step, mean = 0.0011 V/step over 678 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_10`, severity = `high`)
  - When: timesteps 16500-17195 (696 steps)
  - Magnitude: 0.0526 V/step
  - Narrative: Voltage curve flattens steeply during 696 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0526 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0526 V/step, mean = 0.0013 V/step over 696 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_11`, severity = `high`)
  - When: timesteps 18000-20195 (2196 steps)
  - Magnitude: 0.7275 V/step
  - Narrative: Voltage curve flattens steeply during 2196 steps of sustained ~2.293 A: |dV/dt| peaks at 0.7275 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.7275 V/step, mean = 0.0011 V/step over 2196 sustained steps at |I| ~ 2.293 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_12`, severity = `high`)
  - When: timesteps 21000-21675 (676 steps)
  - Magnitude: 0.0296 V/step
  - Narrative: Voltage curve flattens steeply during 676 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0296 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0296 V/step, mean = 0.0011 V/step over 676 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_13`, severity = `high`)
  - When: timesteps 22500-23193 (694 steps)
  - Magnitude: 0.0545 V/step
  - Narrative: Voltage curve flattens steeply during 694 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0545 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0545 V/step, mean = 0.0013 V/step over 694 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_14`, severity = `high`)
  - When: timesteps 24000-24689 (690 steps)
  - Magnitude: 0.0476 V/step
  - Narrative: Voltage curve flattens steeply during 690 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0476 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0476 V/step, mean = 0.0013 V/step over 690 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_15`, severity = `high`)
  - When: timesteps 25500-26173 (674 steps)
  - Magnitude: 0.0299 V/step
  - Narrative: Voltage curve flattens steeply during 674 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0299 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0299 V/step, mean = 0.0011 V/step over 674 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_16`, severity = `high`)
  - When: timesteps 27000-27691 (692 steps)
  - Magnitude: 0.0570 V/step
  - Narrative: Voltage curve flattens steeply during 692 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0570 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0570 V/step, mean = 0.0014 V/step over 692 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_17`, severity = `high`)
  - When: timesteps 28500-30690 (2191 steps)
  - Magnitude: 0.7255 V/step
  - Narrative: Voltage curve flattens steeply during 2191 steps of sustained ~2.289 A: |dV/dt| peaks at 0.7255 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.7255 V/step, mean = 0.0011 V/step over 2191 sustained steps at |I| ~ 2.289 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_18`, severity = `high`)
  - When: timesteps 31500-32171 (672 steps)
  - Magnitude: 0.0297 V/step
  - Narrative: Voltage curve flattens steeply during 672 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0297 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0297 V/step, mean = 0.0011 V/step over 672 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_19`, severity = `high`)
  - When: timesteps 33000-33690 (691 steps)
  - Magnitude: 0.0603 V/step
  - Narrative: Voltage curve flattens steeply during 691 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0603 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0603 V/step, mean = 0.0014 V/step over 691 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_20`, severity = `high`)
  - When: timesteps 34500-35184 (685 steps)
  - Magnitude: 0.0458 V/step
  - Narrative: Voltage curve flattens steeply during 685 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0458 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0458 V/step, mean = 0.0013 V/step over 685 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Polarization-Driven Voltage Curve Shift** (`SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_21`, severity = `high`)
  - When: timesteps 36000-36669 (670 steps)
  - Magnitude: 0.0299 V/step
  - Narrative: Voltage curve flattens steeply during 670 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0299 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown.
  - **Observed signal**: max |dV/dt| = 0.0299 V/step, mean = 0.0011 V/step over 670 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step)
  - Triggers phenomenon(a): Polarization-Driven Voltage Curve Shift
  - **Phenomenon class**: `ChargeTransferKinetics`
  - **Observability rule**: On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope.
  - **Mitigation hint**: Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Eddahech et al. 2014, J. Power Sources 258, 218-227 - Determination of Li-ion battery SOH based on constant-voltage charge phase - https://doi.org/10.1016/j.jpowsour.2013.11.052
- **Internal Resistance Growth** (`SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_081046_22`, severity = `high`)
  - When: timesteps 683-36669 (35987 steps)
  - Magnitude: 0.8990 Ohm
  - Narrative: At 46 current step transition(s) the cell's effective dV/dI sat at a median of 0.8990 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell.
  - **Observed signal**: |dV/dI| across 46 current step(s): median = 0.8990 Ohm, max = 1.7594 Ohm (threshold 0.0500 Ohm; fresh 18650 ~ 0.03 Ohm)
  - Triggers phenomenon(a): Internal Resistance Growth
  - **Phenomenon class**: `ResistanceIncrease`
  - **Observability rule**: Find timesteps with |dI| > 0.05 * nominal_capacity (~60 mA for a 1.2 Ah cell) and compute R_eff = |dV / dI|. A fresh quality 18650 (e.g. Samsung 25R) shows ~25-50 mOhm DC-IR (Battery University BU-902); end-of-life cells reach 2-10x the fresh value (Schmitt et al. 2025). The detector emits when median R_eff at step transitions exceeds 0.05 Ohm, i.e. at least doubled vs the fresh-cell baseline.
  - **Mitigation hint**: Reduce current step magnitudes; introduce rest periods so the next pulse starts from equilibrium. If R has more than tripled, retire the cell.
  - **References**: Schmitt et al. 2025, J. Power Sources 645, 237907 - How degradation of Li-ion batteries impacts capacity fade and resistance increase - https://doi.org/10.1016/j.jpowsour.2025.237907; Battery University BU-902 - How does internal resistance affect performance? - https://batteryuniversity.com/article/how-does-internal-resistance-affect-performance
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_23`, severity = `high`)
  - When: timesteps 0-683 (684 steps)
  - Magnitude: -4.1136 C
  - Narrative: Across 684 steps of sustained ~4.000 A load, temperature shifted by -4.114 C (dT/dt = -0.0060 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -4.114 C, dT/dt = -0.0060 C/step over 684 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_24`, severity = `high`)
  - When: timesteps 1500-2201 (702 steps)
  - Magnitude: -4.0712 C
  - Narrative: Across 702 steps of sustained ~4.000 A load, temperature shifted by -4.071 C (dT/dt = -0.0058 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -4.071 C, dT/dt = -0.0058 C/step over 702 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_25`, severity = `high`)
  - When: timesteps 3000-3700 (701 steps)
  - Magnitude: -3.2890 C
  - Narrative: Across 701 steps of sustained ~4.000 A load, temperature shifted by -3.289 C (dT/dt = -0.0047 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -3.289 C, dT/dt = -0.0047 C/step over 701 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_26`, severity = `high`)
  - When: timesteps 4500-5181 (682 steps)
  - Magnitude: -4.0519 C
  - Narrative: Across 682 steps of sustained ~4.000 A load, temperature shifted by -4.052 C (dT/dt = -0.0059 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -4.052 C, dT/dt = -0.0059 C/step over 682 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_27`, severity = `high`)
  - When: timesteps 6000-6699 (700 steps)
  - Magnitude: -4.1140 C
  - Narrative: Across 700 steps of sustained ~4.000 A load, temperature shifted by -4.114 C (dT/dt = -0.0059 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -4.114 C, dT/dt = -0.0059 C/step over 700 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_28`, severity = `high`)
  - When: timesteps 7500-9699 (2200 steps)
  - Magnitude: -3.4040 C
  - Narrative: Across 2200 steps of sustained ~2.296 A load, temperature shifted by -3.404 C (dT/dt = -0.0015 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -3.404 C, dT/dt = -0.0015 C/step over 2200 steps at |I| ~ 2.296 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_29`, severity = `high`)
  - When: timesteps 10500-11179 (680 steps)
  - Magnitude: -4.0376 C
  - Narrative: Across 680 steps of sustained ~4.000 A load, temperature shifted by -4.038 C (dT/dt = -0.0059 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -4.038 C, dT/dt = -0.0059 C/step over 680 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_30`, severity = `high`)
  - When: timesteps 12000-12697 (698 steps)
  - Magnitude: -4.1539 C
  - Narrative: Across 698 steps of sustained ~4.000 A load, temperature shifted by -4.154 C (dT/dt = -0.0060 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -4.154 C, dT/dt = -0.0060 C/step over 698 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_31`, severity = `high`)
  - When: timesteps 13500-14195 (696 steps)
  - Magnitude: -3.3214 C
  - Narrative: Across 696 steps of sustained ~4.000 A load, temperature shifted by -3.321 C (dT/dt = -0.0048 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -3.321 C, dT/dt = -0.0048 C/step over 696 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_32`, severity = `high`)
  - When: timesteps 15000-15677 (678 steps)
  - Magnitude: -3.9584 C
  - Narrative: Across 678 steps of sustained ~4.000 A load, temperature shifted by -3.958 C (dT/dt = -0.0058 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -3.958 C, dT/dt = -0.0058 C/step over 678 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_33`, severity = `high`)
  - When: timesteps 16500-17195 (696 steps)
  - Magnitude: -4.2207 C
  - Narrative: Across 696 steps of sustained ~4.000 A load, temperature shifted by -4.221 C (dT/dt = -0.0061 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -4.221 C, dT/dt = -0.0061 C/step over 696 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_34`, severity = `high`)
  - When: timesteps 18000-20195 (2196 steps)
  - Magnitude: -3.4694 C
  - Narrative: Across 2196 steps of sustained ~2.293 A load, temperature shifted by -3.469 C (dT/dt = -0.0016 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -3.469 C, dT/dt = -0.0016 C/step over 2196 steps at |I| ~ 2.293 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_35`, severity = `high`)
  - When: timesteps 21000-21675 (676 steps)
  - Magnitude: -3.9721 C
  - Narrative: Across 676 steps of sustained ~4.000 A load, temperature shifted by -3.972 C (dT/dt = -0.0059 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -3.972 C, dT/dt = -0.0059 C/step over 676 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_36`, severity = `high`)
  - When: timesteps 22500-23193 (694 steps)
  - Magnitude: -4.2813 C
  - Narrative: Across 694 steps of sustained ~4.000 A load, temperature shifted by -4.281 C (dT/dt = -0.0062 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -4.281 C, dT/dt = -0.0062 C/step over 694 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_37`, severity = `high`)
  - When: timesteps 24000-24689 (690 steps)
  - Magnitude: -3.2748 C
  - Narrative: Across 690 steps of sustained ~4.000 A load, temperature shifted by -3.275 C (dT/dt = -0.0048 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -3.275 C, dT/dt = -0.0048 C/step over 690 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_38`, severity = `high`)
  - When: timesteps 25500-26173 (674 steps)
  - Magnitude: -3.9053 C
  - Narrative: Across 674 steps of sustained ~4.000 A load, temperature shifted by -3.905 C (dT/dt = -0.0058 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -3.905 C, dT/dt = -0.0058 C/step over 674 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_39`, severity = `high`)
  - When: timesteps 27000-27691 (692 steps)
  - Magnitude: -4.3514 C
  - Narrative: Across 692 steps of sustained ~4.000 A load, temperature shifted by -4.351 C (dT/dt = -0.0063 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -4.351 C, dT/dt = -0.0063 C/step over 692 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_40`, severity = `high`)
  - When: timesteps 28500-30690 (2191 steps)
  - Magnitude: -3.4261 C
  - Narrative: Across 2191 steps of sustained ~2.289 A load, temperature shifted by -3.426 C (dT/dt = -0.0016 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -3.426 C, dT/dt = -0.0016 C/step over 2191 steps at |I| ~ 2.289 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_41`, severity = `high`)
  - When: timesteps 31500-32171 (672 steps)
  - Magnitude: -3.8578 C
  - Narrative: Across 672 steps of sustained ~4.000 A load, temperature shifted by -3.858 C (dT/dt = -0.0057 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -3.858 C, dT/dt = -0.0057 C/step over 672 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_42`, severity = `high`)
  - When: timesteps 33000-33690 (691 steps)
  - Magnitude: -4.3715 C
  - Narrative: Across 691 steps of sustained ~4.000 A load, temperature shifted by -4.371 C (dT/dt = -0.0063 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -4.371 C, dT/dt = -0.0063 C/step over 691 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_43`, severity = `high`)
  - When: timesteps 34500-35184 (685 steps)
  - Magnitude: -3.2978 C
  - Narrative: Across 685 steps of sustained ~4.000 A load, temperature shifted by -3.298 C (dT/dt = -0.0048 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -3.298 C, dT/dt = -0.0048 C/step over 685 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112
- **Temperature Rise Under Load** (`SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_44`, severity = `high`)
  - When: timesteps 36000-36669 (670 steps)
  - Magnitude: -3.8018 C
  - Narrative: Across 670 steps of sustained ~4.000 A load, temperature shifted by -3.802 C (dT/dt = -0.0057 C/step). Elevated heating under the same current flags grown internal dissipation.
  - **Observed signal**: dT = -3.802 C, dT/dt = -0.0057 C/step over 670 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C)
  - Triggers phenomenon(a): Temperature Rise Under Load
  - **Phenomenon class**: `JouleHeating`
  - **Observability rule**: Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge.
  - **Mitigation hint**: Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal.
  - **References**: Wang et al. 2022, ACS Omega - Heat Generation and Degradation Mechanism of Li-ion Batteries during High-Temperature Aging - https://doi.org/10.1021/acsomega.2c04093; Waldmann et al. 2014, J. Power Sources 262, 129-135 - Temperature dependent ageing mechanisms - https://doi.org/10.1016/j.jpowsour.2014.03.112

## 5. Counterfactual explanations (20)

### CF_encoderlstm_25_25_qi0_20260605_081046_0

- **Predicted SOH**: 0.7452 (delta = +0.0453 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotRespectingCFProperties

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 1.7958 | 1.7960 | 4.0005 | 4.0219 | -0.0000 | -0.0140 | +0.0001 | + |
| Voltage | V | 1.7690 | 2.1554 | 3.5995 | 3.6003 | -0.0000 | 0.7940 | +0.3864 | + |
| Temperature | C | 25.6498 | 32.2340 | 53.5907 | 51.7548 | 0.0000 | 14.4030 | +6.5842 | + |

_(no phenomenon mapping triggered for this CF)_

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_081046_1

- **Predicted SOH**: 0.7450 (delta = +0.0451 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotRespectingCFProperties

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 1.7958 | 1.7958 | 4.0005 | 4.0195 | -0.0000 | -0.0164 | +0.0000 | + |
| Voltage | V | 1.7690 | 2.1554 | 3.5995 | 3.6003 | -0.0000 | 0.7940 | +0.3864 | + |
| Temperature | C | 25.6498 | 32.2613 | 53.5907 | 51.5841 | 0.0000 | 14.4030 | +6.6114 | + |

_(no phenomenon mapping triggered for this CF)_

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_081046_2

- **Predicted SOH**: 0.7450 (delta = +0.0451 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotRespectingCFProperties

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 1.7958 | 1.7957 | 4.0005 | 4.0193 | -0.0000 | -0.0147 | -0.0001 | - |
| Voltage | V | 1.7690 | 2.1554 | 3.5995 | 3.6003 | -0.0000 | 0.7940 | +0.3864 | + |
| Temperature | C | 25.6498 | 32.2793 | 53.5907 | 51.9019 | 0.0000 | 14.4030 | +6.6295 | + |

_(no phenomenon mapping triggered for this CF)_

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_081046_3

- **Predicted SOH**: 0.7450 (delta = +0.0450 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotRespectingCFProperties

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 1.7958 | 1.7958 | 4.0005 | 4.0194 | -0.0000 | -0.0134 | -0.0000 | - |
| Voltage | V | 1.7690 | 2.1554 | 3.5995 | 3.6003 | -0.0000 | 0.7940 | +0.3864 | + |
| Temperature | C | 25.6498 | 32.2659 | 53.5907 | 51.8158 | 0.0000 | 14.4030 | +6.6161 | + |

_(no phenomenon mapping triggered for this CF)_

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_081046_4

- **Predicted SOH**: 0.7449 (delta = +0.0450 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, NotRespectingCFProperties

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 1.7958 | 1.7957 | 4.0005 | 4.0212 | -0.0000 | -0.0156 | -0.0001 | - |
| Voltage | V | 1.7690 | 2.1554 | 3.5995 | 3.6003 | -0.0000 | 0.7940 | +0.3864 | + |
| Temperature | C | 25.6498 | 32.2537 | 53.5907 | 51.7973 | 0.0000 | 14.4030 | +6.6039 | + |

_(no phenomenon mapping triggered for this CF)_

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_081046_5

- **Predicted SOH**: 0.7508 (delta = +0.0508 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, ViolatesPhysicalLaw, NotRespectingCFProperties

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 1.7958 | 1.7570 | 4.0005 | 3.9829 | -0.0000 | -0.0611 | -0.0388 | - |
| Voltage | V | 1.7690 | 1.9939 | 3.5995 | 3.2941 | -0.0000 | 0.7940 | +0.2249 | + |
| Temperature | C | 25.6498 | 29.1427 | 53.5907 | 45.3808 | 0.0000 | 14.4030 | +3.4928 | + |

_(no phenomenon mapping triggered for this CF)_

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_081046_6

- **Predicted SOH**: 0.7506 (delta = +0.0507 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, ViolatesPhysicalLaw, NotRespectingCFProperties

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 1.7958 | 1.7571 | 4.0005 | 3.9777 | -0.0000 | -0.0585 | -0.0388 | - |
| Voltage | V | 1.7690 | 1.9939 | 3.5995 | 3.2941 | -0.0000 | 0.7940 | +0.2249 | + |
| Temperature | C | 25.6498 | 29.1718 | 53.5907 | 45.7123 | 0.0000 | 14.4030 | +3.5219 | + |

_(no phenomenon mapping triggered for this CF)_

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_081046_7

- **Predicted SOH**: 0.7188 (delta = +0.0188 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, ViolatesPhysicalLaw, NotConformToDatasheet, NotRespectingCFProperties

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 1.7958 | 1.8346 | 4.0005 | 4.0628 | -0.0000 | 0.0182 | +0.0388 | + |
| Voltage | V | 1.7690 | 1.9867 | 3.5995 | 3.2935 | -0.0000 | 0.7940 | +0.2176 | + |
| Temperature | C | 25.6498 | 35.5002 | 53.5907 | 57.0587 | 0.0000 | 14.4030 | +9.8504 | + |

_(no phenomenon mapping triggered for this CF)_

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_081046_8

- **Predicted SOH**: 0.7187 (delta = +0.0188 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, ViolatesPhysicalLaw, NotConformToDatasheet, NotRespectingCFProperties

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 1.7958 | 1.8346 | 4.0005 | 4.0716 | -0.0000 | 0.0169 | +0.0388 | + |
| Voltage | V | 1.7690 | 1.9867 | 3.5995 | 3.2935 | -0.0000 | 0.7940 | +0.2176 | + |
| Temperature | C | 25.6498 | 35.5054 | 53.5907 | 57.0587 | 0.0000 | 14.4030 | +9.8556 | + |

_(no phenomenon mapping triggered for this CF)_

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_081046_9

- **Predicted SOH**: 0.7188 (delta = +0.0189 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, ViolatesPhysicalLaw, NotConformToDatasheet, NotRespectingCFProperties

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 1.7958 | 1.8347 | 4.0005 | 4.0643 | -0.0000 | 0.0179 | +0.0389 | + |
| Voltage | V | 1.7690 | 1.9867 | 3.5995 | 3.2935 | -0.0000 | 0.7940 | +0.2176 | + |
| Temperature | C | 25.6498 | 35.4996 | 53.5907 | 57.0587 | 0.0000 | 14.4030 | +9.8498 | + |

_(no phenomenon mapping triggered for this CF)_

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_081046_10

- **Predicted SOH**: 0.7188 (delta = +0.0189 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, ViolatesPhysicalLaw, NotConformToDatasheet, NotRespectingCFProperties

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 1.7958 | 1.8348 | 4.0005 | 4.0639 | -0.0000 | 0.0226 | +0.0389 | + |
| Voltage | V | 1.7690 | 1.9867 | 3.5995 | 3.2935 | -0.0000 | 0.7940 | +0.2176 | + |
| Temperature | C | 25.6498 | 35.4991 | 53.5907 | 57.0587 | 0.0000 | 14.4030 | +9.8493 | + |

_(no phenomenon mapping triggered for this CF)_

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_081046_11

- **Predicted SOH**: 0.7187 (delta = +0.0188 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, ViolatesPhysicalLaw, NotConformToDatasheet, NotRespectingCFProperties

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 1.7958 | 1.8346 | 4.0005 | 4.0634 | -0.0000 | 0.0198 | +0.0388 | + |
| Voltage | V | 1.7690 | 1.9867 | 3.5995 | 3.2935 | -0.0000 | 0.7940 | +0.2176 | + |
| Temperature | C | 25.6498 | 35.5159 | 53.5907 | 57.0587 | 0.0000 | 14.4030 | +9.8661 | + |

_(no phenomenon mapping triggered for this CF)_

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_081046_12

- **Predicted SOH**: 0.7188 (delta = +0.0189 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, ViolatesPhysicalLaw, NotConformToDatasheet, NotRespectingCFProperties

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 1.7958 | 1.8347 | 4.0005 | 4.0632 | -0.0000 | 0.0199 | +0.0389 | + |
| Voltage | V | 1.7690 | 1.9867 | 3.5995 | 3.2935 | -0.0000 | 0.7940 | +0.2176 | + |
| Temperature | C | 25.6498 | 35.4993 | 53.5907 | 57.0587 | 0.0000 | 14.4030 | +9.8495 | + |

_(no phenomenon mapping triggered for this CF)_

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_081046_13

- **Predicted SOH**: 0.7187 (delta = +0.0188 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, ViolatesPhysicalLaw, NotConformToDatasheet, NotRespectingCFProperties

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 1.7958 | 1.8347 | 4.0005 | 4.0636 | -0.0000 | 0.0169 | +0.0389 | + |
| Voltage | V | 1.7690 | 1.9867 | 3.5995 | 3.2935 | -0.0000 | 0.7940 | +0.2176 | + |
| Temperature | C | 25.6498 | 35.5093 | 53.5907 | 57.0587 | 0.0000 | 14.4030 | +9.8595 | + |

_(no phenomenon mapping triggered for this CF)_

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_081046_14

- **Predicted SOH**: 0.7187 (delta = +0.0188 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, ViolatesPhysicalLaw, NotConformToDatasheet, NotRespectingCFProperties

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 1.7958 | 1.8348 | 4.0005 | 4.0629 | -0.0000 | 0.0199 | +0.0390 | + |
| Voltage | V | 1.7690 | 1.9867 | 3.5995 | 3.2935 | -0.0000 | 0.7940 | +0.2176 | + |
| Temperature | C | 25.6498 | 35.5015 | 53.5907 | 57.0587 | 0.0000 | 14.4030 | +9.8517 | + |

_(no phenomenon mapping triggered for this CF)_

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_081046_15

- **Predicted SOH**: 0.7187 (delta = +0.0188 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, ViolatesPhysicalLaw, NotConformToDatasheet, NotRespectingCFProperties

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 1.7958 | 1.8347 | 4.0005 | 4.0661 | -0.0000 | 0.0149 | +0.0388 | + |
| Voltage | V | 1.7690 | 1.9867 | 3.5995 | 3.2935 | -0.0000 | 0.7940 | +0.2176 | + |
| Temperature | C | 25.6498 | 35.4961 | 53.5907 | 57.0587 | 0.0000 | 14.4030 | +9.8462 | + |

_(no phenomenon mapping triggered for this CF)_

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_081046_16

- **Predicted SOH**: 0.7188 (delta = +0.0188 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, ViolatesPhysicalLaw, NotConformToDatasheet, NotRespectingCFProperties

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 1.7958 | 1.8347 | 4.0005 | 4.0639 | -0.0000 | 0.0163 | +0.0389 | + |
| Voltage | V | 1.7690 | 1.9867 | 3.5995 | 3.2935 | -0.0000 | 0.7940 | +0.2176 | + |
| Temperature | C | 25.6498 | 35.5004 | 53.5907 | 57.0587 | 0.0000 | 14.4030 | +9.8506 | + |

_(no phenomenon mapping triggered for this CF)_

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_081046_17

- **Predicted SOH**: 0.7188 (delta = +0.0188 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, ViolatesPhysicalLaw, NotConformToDatasheet, NotRespectingCFProperties

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 1.7958 | 1.8346 | 4.0005 | 4.0641 | -0.0000 | 0.0167 | +0.0388 | + |
| Voltage | V | 1.7690 | 1.9867 | 3.5995 | 3.2935 | -0.0000 | 0.7940 | +0.2176 | + |
| Temperature | C | 25.6498 | 35.5198 | 53.5907 | 57.0587 | 0.0000 | 14.4030 | +9.8700 | + |

_(no phenomenon mapping triggered for this CF)_

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_081046_18

- **Predicted SOH**: 0.7188 (delta = +0.0189 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, ViolatesPhysicalLaw, NotConformToDatasheet, NotRespectingCFProperties

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 1.7958 | 1.8348 | 4.0005 | 4.0641 | -0.0000 | 0.0201 | +0.0389 | + |
| Voltage | V | 1.7690 | 1.9867 | 3.5995 | 3.2935 | -0.0000 | 0.7940 | +0.2176 | + |
| Temperature | C | 25.6498 | 35.4947 | 53.5907 | 57.0587 | 0.0000 | 14.4030 | +9.8448 | + |

_(no phenomenon mapping triggered for this CF)_

_(this CF does not resolve any of the cell's operating episodes from section 4)_

### CF_encoderlstm_25_25_qi0_20260605_081046_19

- **Predicted SOH**: 0.7188 (delta = +0.0189 vs original)
- **Realistic (post-Pellet)**: no
- **Inferred classes**: UnrealisticCounterfactual, ViolatesPhysicalLaw, NotConformToDatasheet, NotRespectingCFProperties

**Feature modifications (physical units):**

| Feature | Unit | Q mean | CF mean | Q max | CF max | Q min | CF min | Delta mean | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | A | 1.7958 | 1.8347 | 4.0005 | 4.0677 | -0.0000 | 0.0213 | +0.0389 | + |
| Voltage | V | 1.7690 | 1.9867 | 3.5995 | 3.2935 | -0.0000 | 0.7940 | +0.2176 | + |
| Temperature | C | 25.6498 | 35.4983 | 53.5907 | 57.0587 | 0.0000 | 14.4030 | +9.8485 | + |

_(no phenomenon mapping triggered for this CF)_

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
| Cell_A123_LFP_18650__300749_006__encoderlstm_25_25_qi0_20260605_081046 | Spec_A123_LFP_18650__300749_006__encoderlstm_25_25_qi0_20260605_081046 | 3.3000 | 1.2000 | 3.6500 | 1.9500 |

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
| CF_encoderlstm_25_25_qi0_20260605_081046_0 | 0.6999 | 0.7452 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_081046_1 | 0.6999 | 0.7450 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_081046_2 | 0.6999 | 0.7450 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_081046_3 | 0.6999 | 0.7450 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_081046_4 | 0.6999 | 0.7449 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_081046_5 | 0.6999 | 0.7508 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_081046_6 | 0.6999 | 0.7506 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_081046_7 | 0.6999 | 0.7188 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_081046_8 | 0.6999 | 0.7187 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_081046_9 | 0.6999 | 0.7188 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_081046_10 | 0.6999 | 0.7188 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_081046_11 | 0.6999 | 0.7187 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_081046_12 | 0.6999 | 0.7188 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_081046_13 | 0.6999 | 0.7187 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_081046_14 | 0.6999 | 0.7187 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_081046_15 | 0.6999 | 0.7187 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_081046_16 | 0.6999 | 0.7188 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_081046_17 | 0.6999 | 0.7188 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_081046_18 | 0.6999 | 0.7188 | SOH |
| CF_encoderlstm_25_25_qi0_20260605_081046_19 | 0.6999 | 0.7188 | SOH |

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
| CF_encoderlstm_25_25_qi0_20260605_081046_0 | 3.6003 | 2.6236 | 48.4351 | 4.0219 |
| CF_encoderlstm_25_25_qi0_20260605_081046_1 | 3.6003 | 2.6236 | 48.4871 | 4.0195 |
| CF_encoderlstm_25_25_qi0_20260605_081046_2 | 3.6003 | 2.6236 | 48.5216 | 4.0193 |
| CF_encoderlstm_25_25_qi0_20260605_081046_3 | 3.6003 | 2.6236 | 48.4961 | 4.0194 |
| CF_encoderlstm_25_25_qi0_20260605_081046_4 | 3.6003 | 2.6236 | 48.4727 | 4.0212 |
| CF_encoderlstm_25_25_qi0_20260605_081046_5 | 3.2941 | 2.3154 | 42.5350 | 3.9829 |
| CF_encoderlstm_25_25_qi0_20260605_081046_6 | 3.2941 | 2.3154 | 42.5906 | 3.9777 |
| CF_encoderlstm_25_25_qi0_20260605_081046_7 | 3.2935 | 2.3015 | 54.6690 | 4.0628 |
| CF_encoderlstm_25_25_qi0_20260605_081046_8 | 3.2935 | 2.3015 | 54.6789 | 4.0716 |
| CF_encoderlstm_25_25_qi0_20260605_081046_9 | 3.2935 | 2.3015 | 54.6678 | 4.0643 |
| CF_encoderlstm_25_25_qi0_20260605_081046_10 | 3.2935 | 2.3015 | 54.6669 | 4.0639 |
| CF_encoderlstm_25_25_qi0_20260605_081046_11 | 3.2935 | 2.3015 | 54.6990 | 4.0634 |
| CF_encoderlstm_25_25_qi0_20260605_081046_12 | 3.2935 | 2.3015 | 54.6673 | 4.0632 |
| CF_encoderlstm_25_25_qi0_20260605_081046_13 | 3.2935 | 2.3015 | 54.6864 | 4.0636 |
| CF_encoderlstm_25_25_qi0_20260605_081046_14 | 3.2935 | 2.3015 | 54.6715 | 4.0629 |
| CF_encoderlstm_25_25_qi0_20260605_081046_15 | 3.2935 | 2.3015 | 54.6611 | 4.0661 |
| CF_encoderlstm_25_25_qi0_20260605_081046_16 | 3.2935 | 2.3015 | 54.6693 | 4.0639 |
| CF_encoderlstm_25_25_qi0_20260605_081046_17 | 3.2935 | 2.3015 | 54.7063 | 4.0641 |
| CF_encoderlstm_25_25_qi0_20260605_081046_18 | 3.2935 | 2.3015 | 54.6584 | 4.0641 |
| CF_encoderlstm_25_25_qi0_20260605_081046_19 | 3.2935 | 2.3015 | 54.6654 | 4.0677 |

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
| CF_encoderlstm_25_25_qi0_20260605_081046_5 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | _(unbound)_ |
| CF_encoderlstm_25_25_qi0_20260605_081046_6 | Phenomenon_AcceleratedSEIGrowth | Accelerated SEI Growth | _(unbound)_ |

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
| Cell_A123_LFP_18650__300749_006__encoderlstm_25_25_qi0_20260605_081046 | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load | Aged cells dissipate more energy as heat under the same applied current because Joule heat scales with I^2*R and R has grown. Wang et al. (ACS Omega 2022) report 'when SOH is degraded significantly, the cell impedance has increased very significantly, resulting in an increase in Joule heating', and 'with further aging the temperature rise rate increases significantly'. Waldmann et al. (J. Power Sources 2014) frame the same phenomenon via an Arrhenius plot on cycled 18650 cells and identify 25 C as the regime boundary between cold-side lithium plating and warm-side SEI / cathode degradation. |
| Cell_A123_LFP_18650__300749_006__encoderlstm_25_25_qi0_20260605_081046 | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load | Aged cells dissipate more energy as heat under the same applied current because Joule heat scales with I^2*R and R has grown. Wang et al. (ACS Omega 2022) report \'when SOH is degraded significantly, the cell impedance has increased very significantly, resulting in an increase in Joule heating\', and \'with further aging the temperature rise rate increases significantly\'. Waldmann et al. (J. Power Sources 2014) frame the same phenomenon via an Arrhenius plot on cycled 18650 cells and identify 25 C as the regime boundary between cold-side lithium plating and warm-side SEI / cathode degradation. |
| Cell_A123_LFP_18650__300749_006__encoderlstm_25_25_qi0_20260605_081046 | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth | The cell's effective ohmic + interface resistance grows with cycles (SEI thickening, contact loss, electrolyte depletion). At every change in current the terminal voltage shifts by R_internal*dI plus the polarization overpotential, so |dV/dI| at step transitions probes resistance directly. Schmitt et al. (J. Power Sources 2025) report across 814 commercial NMC / NCA / LFP cells that capacity fade and 10-second DC-pulse resistance increase follow a power-law relationship with strong negative Pearson correlation (>97% of cells). |
| Cell_A123_LFP_18650__300749_006__encoderlstm_25_25_qi0_20260605_081046 | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth | The cell\'s effective ohmic + interface resistance grows with cycles (SEI thickening, contact loss, electrolyte depletion). At every change in current the terminal voltage shifts by R_internal*dI plus the polarization overpotential, so |dV/dI| at step transitions probes resistance directly. Schmitt et al. (J. Power Sources 2025) report across 814 commercial NMC / NCA / LFP cells that capacity fade and 10-second DC-pulse resistance increase follow a power-law relationship with strong negative Pearson correlation (>97% of cells). |
| Cell_A123_LFP_18650__300749_006__encoderlstm_25_25_qi0_20260605_081046 | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift | As the cell ages, the effective overpotential under a given current grows: the discharge / charge voltage curve flattens earlier and incremental-capacity (ICA) peaks shift toward lower voltages. Wang et al. (ACS Omega 2022) report that at 90% SOH after high-T aging the SEI-film resistance and charge-transfer resistance approximately double versus a fresh cell, which is exactly the observed |dV/dt| / ICA-shift signature. |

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
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_16 | Voltage curve flattens steeply during 692 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0570 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_31 | Across 696 steps of sustained ~4.000 A load, temperature shifted by -3.321 C (dT/dt = -0.0048 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_2 | Voltage curve flattens steeply during 701 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0522 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_15 | Voltage curve flattens steeply during 674 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0299 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_33 | Across 696 steps of sustained ~4.000 A load, temperature shifted by -4.221 C (dT/dt = -0.0061 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_3 | Voltage curve flattens steeply during 682 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0292 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_34 | Across 2196 steps of sustained ~2.293 A load, temperature shifted by -3.469 C (dT/dt = -0.0016 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_12 | Voltage curve flattens steeply during 676 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0296 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_17 | Voltage curve flattens steeply during 2191 steps of sustained ~2.289 A: |dV/dt| peaks at 0.7255 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_4 | Voltage curve flattens steeply during 700 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0499 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_5 | Voltage curve flattens steeply during 2200 steps of sustained ~2.296 A: |dV/dt| peaks at 0.7295 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_6 | Voltage curve flattens steeply during 680 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0293 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_36 | Across 694 steps of sustained ~4.000 A load, temperature shifted by -4.281 C (dT/dt = -0.0062 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_7 | Voltage curve flattens steeply during 698 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0510 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_21 | Voltage curve flattens steeply during 670 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0299 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_23 | Across 684 steps of sustained ~4.000 A load, temperature shifted by -4.114 C (dT/dt = -0.0060 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_35 | Across 676 steps of sustained ~4.000 A load, temperature shifted by -3.972 C (dT/dt = -0.0059 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_20 | Voltage curve flattens steeply during 685 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0458 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_10 | Voltage curve flattens steeply during 696 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0526 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_11 | Voltage curve flattens steeply during 2196 steps of sustained ~2.293 A: |dV/dt| peaks at 0.7275 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_32 | Across 678 steps of sustained ~4.000 A load, temperature shifted by -3.958 C (dT/dt = -0.0058 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_0 | Voltage curve flattens steeply during 684 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0291 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_37 | Across 690 steps of sustained ~4.000 A load, temperature shifted by -3.275 C (dT/dt = -0.0048 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_081046_22 | At 46 current step transition(s) the cell's effective dV/dI sat at a median of 0.8990 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell. | high | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth |
| SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_081046_22 | At 46 current step transition(s) the cell\'s effective dV/dI sat at a median of 0.8990 Ohm (threshold 0.0500 Ohm). This is the direct ohmic + interface resistance signature of an aged cell. | high | Phenomenon_SOH_InternalResistanceGrowth | Internal Resistance Growth |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_38 | Across 674 steps of sustained ~4.000 A load, temperature shifted by -3.905 C (dT/dt = -0.0058 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_39 | Across 692 steps of sustained ~4.000 A load, temperature shifted by -4.351 C (dT/dt = -0.0063 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_40 | Across 2191 steps of sustained ~2.289 A load, temperature shifted by -3.426 C (dT/dt = -0.0016 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_24 | Across 702 steps of sustained ~4.000 A load, temperature shifted by -4.071 C (dT/dt = -0.0058 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_25 | Across 701 steps of sustained ~4.000 A load, temperature shifted by -3.289 C (dT/dt = -0.0047 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_41 | Across 672 steps of sustained ~4.000 A load, temperature shifted by -3.858 C (dT/dt = -0.0057 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_1 | Voltage curve flattens steeply during 702 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0486 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_26 | Across 682 steps of sustained ~4.000 A load, temperature shifted by -4.052 C (dT/dt = -0.0059 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_19 | Voltage curve flattens steeply during 691 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0603 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_42 | Across 691 steps of sustained ~4.000 A load, temperature shifted by -4.371 C (dT/dt = -0.0063 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_27 | Across 700 steps of sustained ~4.000 A load, temperature shifted by -4.114 C (dT/dt = -0.0059 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_43 | Across 685 steps of sustained ~4.000 A load, temperature shifted by -3.298 C (dT/dt = -0.0048 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_9 | Voltage curve flattens steeply during 678 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0294 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_18 | Voltage curve flattens steeply during 672 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0297 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_8 | Voltage curve flattens steeply during 696 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0510 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_28 | Across 2200 steps of sustained ~2.296 A load, temperature shifted by -3.404 C (dT/dt = -0.0015 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_44 | Across 670 steps of sustained ~4.000 A load, temperature shifted by -3.802 C (dT/dt = -0.0057 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_29 | Across 680 steps of sustained ~4.000 A load, temperature shifted by -4.038 C (dT/dt = -0.0059 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_30 | Across 698 steps of sustained ~4.000 A load, temperature shifted by -4.154 C (dT/dt = -0.0060 C/step). Elevated heating under the same current flags grown internal dissipation. | high | Phenomenon_SOH_TemperatureRiseUnderLoad | Temperature Rise Under Load |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_13 | Voltage curve flattens steeply during 694 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0545 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_14 | Voltage curve flattens steeply during 690 steps of sustained ~4.000 A: |dV/dt| peaks at 0.0476 V/step (healthy 1C baseline ~ 0.001 V/step). The polarization overpotential has grown. | high | Phenomenon_SOH_PolarizationVoltageShift | Polarization-Driven Voltage Curve Shift |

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
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_16 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0570 V/step, mean = 0.0014 V/step over 692 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_16 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0570 V/step, mean = 0.0014 V/step over 692 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_31 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -3.321 C, dT/dt = -0.0048 C/step over 696 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_2 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0522 V/step, mean = 0.0013 V/step over 701 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_2 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0522 V/step, mean = 0.0013 V/step over 701 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_15 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0299 V/step, mean = 0.0011 V/step over 674 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_15 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0299 V/step, mean = 0.0011 V/step over 674 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_33 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -4.221 C, dT/dt = -0.0061 C/step over 696 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_3 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0292 V/step, mean = 0.0011 V/step over 682 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_3 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0292 V/step, mean = 0.0011 V/step over 682 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_34 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -3.469 C, dT/dt = -0.0016 C/step over 2196 steps at |I| ~ 2.293 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_12 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0296 V/step, mean = 0.0011 V/step over 676 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_12 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0296 V/step, mean = 0.0011 V/step over 676 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_17 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.7255 V/step, mean = 0.0011 V/step over 2191 sustained steps at |I| ~ 2.289 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_17 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.7255 V/step, mean = 0.0011 V/step over 2191 sustained steps at |I| ~ 2.289 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_4 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0499 V/step, mean = 0.0013 V/step over 700 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_4 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0499 V/step, mean = 0.0013 V/step over 700 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_5 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.7295 V/step, mean = 0.0011 V/step over 2200 sustained steps at |I| ~ 2.296 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_5 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.7295 V/step, mean = 0.0011 V/step over 2200 sustained steps at |I| ~ 2.296 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_6 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0293 V/step, mean = 0.0011 V/step over 680 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_6 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0293 V/step, mean = 0.0011 V/step over 680 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_36 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -4.281 C, dT/dt = -0.0062 C/step over 694 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_7 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0510 V/step, mean = 0.0013 V/step over 698 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_7 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0510 V/step, mean = 0.0013 V/step over 698 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_21 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0299 V/step, mean = 0.0011 V/step over 670 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_21 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0299 V/step, mean = 0.0011 V/step over 670 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_23 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -4.114 C, dT/dt = -0.0060 C/step over 684 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_35 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -3.972 C, dT/dt = -0.0059 C/step over 676 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_20 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0458 V/step, mean = 0.0013 V/step over 685 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_20 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0458 V/step, mean = 0.0013 V/step over 685 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_10 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0526 V/step, mean = 0.0013 V/step over 696 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_10 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0526 V/step, mean = 0.0013 V/step over 696 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_11 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.7275 V/step, mean = 0.0011 V/step over 2196 sustained steps at |I| ~ 2.293 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_11 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.7275 V/step, mean = 0.0011 V/step over 2196 sustained steps at |I| ~ 2.293 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_32 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -3.958 C, dT/dt = -0.0058 C/step over 678 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_0 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0291 V/step, mean = 0.0011 V/step over 684 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_0 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0291 V/step, mean = 0.0011 V/step over 684 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_37 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -3.275 C, dT/dt = -0.0048 C/step over 690 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHInternalResistanceGrowthEpisode_encoderlstm_25_25_qi0_20260605_081046_22 | Internal Resistance Growth | Find timesteps with |dI| > 0.05 * nominal_capacity (~60 mA for a 1.2 Ah cell) and compute R_eff = |dV / dI|. A fresh quality 18650 (e.g. Samsung 25R) shows ~25-50 mOhm DC-IR (Battery University BU-902); end-of-life cells reach 2-10x the fresh value (Schmitt et al. 2025). The detector emits when median R_eff at step transitions exceeds 0.05 Ohm, i.e. at least doubled vs the fresh-cell baseline. | |dV/dI| across 46 current step(s): median = 0.8990 Ohm, max = 1.7594 Ohm (threshold 0.0500 Ohm; fresh 18650 ~ 0.03 Ohm) | Reduce current step magnitudes; introduce rest periods so the next pulse starts from equilibrium. If R has more than tripled, retire the cell. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_38 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -3.905 C, dT/dt = -0.0058 C/step over 674 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_39 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -4.351 C, dT/dt = -0.0063 C/step over 692 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_40 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -3.426 C, dT/dt = -0.0016 C/step over 2191 steps at |I| ~ 2.289 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_24 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -4.071 C, dT/dt = -0.0058 C/step over 702 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_25 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -3.289 C, dT/dt = -0.0047 C/step over 701 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_41 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -3.858 C, dT/dt = -0.0057 C/step over 672 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_1 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0486 V/step, mean = 0.0013 V/step over 702 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_1 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0486 V/step, mean = 0.0013 V/step over 702 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_26 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -4.052 C, dT/dt = -0.0059 C/step over 682 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_19 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0603 V/step, mean = 0.0014 V/step over 691 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_19 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0603 V/step, mean = 0.0014 V/step over 691 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_42 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -4.371 C, dT/dt = -0.0063 C/step over 691 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_27 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -4.114 C, dT/dt = -0.0059 C/step over 700 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_43 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -3.298 C, dT/dt = -0.0048 C/step over 685 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_9 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0294 V/step, mean = 0.0011 V/step over 678 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_9 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0294 V/step, mean = 0.0011 V/step over 678 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_18 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0297 V/step, mean = 0.0011 V/step over 672 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_18 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0297 V/step, mean = 0.0011 V/step over 672 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_8 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0510 V/step, mean = 0.0013 V/step over 696 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_8 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0510 V/step, mean = 0.0013 V/step over 696 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_28 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -3.404 C, dT/dt = -0.0015 C/step over 2200 steps at |I| ~ 2.296 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_44 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -3.802 C, dT/dt = -0.0057 C/step over 670 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_29 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -4.038 C, dT/dt = -0.0059 C/step over 680 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHTemperatureRiseUnderLoadEpisode_encoderlstm_25_25_qi0_20260605_081046_30 | Temperature Rise Under Load | Pick sustained-load windows (|I| > 0.1 * nominal_capacity for >= 10 steps). Compute dT = T_end - T_start and dT/dt. Detector thresholds (dT/dt > 0.05 C/step OR |dT| > 1.0 C over the loaded window) are calibrated against the ACS Omega 2022 finding that aged-cell temperature rise per discharge segment is several times the fresh-cell baseline; well-cooled fresh 18650s typically rise < 1 C during a few-minute 1C continuous discharge. | dT = -4.154 C, dT/dt = -0.0060 C/step over 698 steps at |I| ~ 4.000 A (thresholds dT/dt=0.05 C/step, |dT|=1.0 C) | Lower the load amplitude, improve cooling, or shorten the load window. Persistent dT > 5 C at 1C rate is a clear retirement signal. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_13 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0545 V/step, mean = 0.0013 V/step over 694 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_13 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0545 V/step, mean = 0.0013 V/step over 694 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_14 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the 'doubled-polarization' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0476 V/step, mean = 0.0013 V/step over 690 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |
| SOHPolarizationVoltageShiftEpisode_encoderlstm_25_25_qi0_20260605_081046_14 | Polarization-Driven Voltage Curve Shift | On any sustained-current window (|I| > 0.05 * nominal_capacity for >= 5 consecutive steps), compute max |dV/dt|. The 0.005 V/step detector threshold is set at the \'doubled-polarization\' regime documented for ~90% SOH in Wang et al. 2022, so the rule fires only on cells that have left the fresh-cell envelope. | max |dV/dt| = 0.0476 V/step, mean = 0.0013 V/step over 690 sustained steps at |I| ~ 4.000 A (threshold 0.0050 V/step) | Lower the applied current or operate in a narrower voltage band so the polarization overpotential stays small. |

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

- OWL graph: `encoderlstm_25_25_qi0_20260605_081046_graph.owl`
- JSON context: `encoderlstm_25_25_qi0_20260605_081046_graph.json`
- This summary: `encoderlstm_25_25_qi0_20260605_081046_summary.md`

_Source ontology_: `E:\Counterfactual-explanation\Data\Ontologies\Energetic\battery_xai_ontology.owl`
