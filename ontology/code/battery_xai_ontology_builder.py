#!/usr/bin/env python3
"""
Battery XAI Ontology - Counterfactual Explanation to Battery Phenomenon Mapping
Complete ontology generation using owlready2.

Modules:
  1. Battery Physical Context (bpc)
  2. Battery Sensing & ML Prediction (bsp)
  3. Battery Phenomena & Degradation (bpd)
  4. Battery Explainable AI (bxai) + CF-to-Phenomenon Bridge

Upper ontologies: EMMO, EMMO Electrochemistry Domain, BattINFO (referenced), W3C SOSA (referenced)
"""

from owlready2 import *
import os
import datetime

OUTPUT_DIR = "./ontology/owlFiles/"
OWL_FILE = os.path.join(OUTPUT_DIR, "battery_xai_ontology.owl")

# ============================================================
# Create the main ontology
# ============================================================
onto = get_ontology("http://www.semanticweb.org/battery-xai-ontology#")

# Reference namespaces for external ontologies
EMMO_IRI = "http://emmo.info/emmo#"
ECHEM_IRI = "https://w3id.org/emmo/domain/electrochemistry#"
BATTERY_IRI = "https://w3id.org/emmo/domain/battery#"
SOSA_IRI = "http://www.w3.org/ns/sosa/"

with onto:

    # ========================================================
    # Ontology Metadata
    # ========================================================
    onto.metadata.comment.append(
        "Battery XAI Ontology: A four-module ontology linking counterfactual XAI explanations "
        "to real electrochemical battery phenomena for SOC/SOH estimation. "
        "Aligned with EMMO, BattINFO, and EMMO Electrochemistry Domain ontologies.")

    class license(AnnotationProperty):
        namespace = onto
    class creator(AnnotationProperty):
        namespace = onto
    class versionInfo(AnnotationProperty):
        namespace = onto
    class issued(AnnotationProperty):
        namespace = onto

    onto.metadata.license.append("https://creativecommons.org/licenses/by/4.0/")
    onto.metadata.creator.append("Battery XAI Research Team")
    onto.metadata.versionInfo.append("1.0.0")
    onto.metadata.issued.append("2025")

    # ========================================================
    # EMMO Top-Level Stubs
    # ========================================================
    class EmmoMaterial(Thing):
        label = ["Material (EMMO)"]
        comment = ["EMMO:Material - A physical entity with mass."]

    class EmmoProcess(Thing):
        label = ["Process (EMMO)"]
        comment = ["EMMO:Process - Occurrent with temporal extent."]

    class EmmoQuantity(Thing):
        label = ["Quantity (EMMO)"]
        comment = ["EMMO:Quantity - Measurable property."]

    class EmmoInformationEntity(Thing):
        label = ["Information Entity (EMMO)"]
        comment = ["EMMO:Information - Generically dependent continuant."]

    class EmmoDevice(Thing):
        label = ["Device (EMMO)"]
        comment = ["EMMO:Device - Engineered artifact with function."]

    class EmmoComponent(Thing):
        label = ["Component (EMMO)"]
        comment = ["EMMO:Component - Part of a device or system."]

    class EmmoPhysicalPhenomenon(Thing):
        label = ["Physical Phenomenon (EMMO)"]
        comment = ["EMMO:PhysicalPhenomenon - Observable physical process."]

    class EmmoModel(Thing):
        label = ["Mathematical Model (EMMO)"]
        comment = ["EMMO:MathematicalModel - Formal representation of a system."]

    # ========================================================
    # EMMO Electrochemistry Domain Stubs
    # ========================================================
    class ElectrochemicalDevice(EmmoDevice):
        label = ["Electrochemical Device"]
        comment = ["echem:ElectrochemicalDevice - Device converting chemical to electrical energy."]

    class ElectrochemicalCell(ElectrochemicalDevice):
        label = ["Electrochemical Cell"]
        comment = ["echem:ElectrochemicalCell - Basic electrochemical unit with electrodes and electrolyte."]

    class ElectrochemicalComponent(EmmoComponent):
        label = ["Electrochemical Component"]
        comment = ["echem:ElectrochemicalComponent - Component of an electrochemical device."]

    class ElectrochemicalMaterial(EmmoMaterial):
        label = ["Electrochemical Material"]
        comment = ["echem:ElectrochemicalMaterial - Material used in electrochemical systems."]

    class Electrode(ElectrochemicalComponent):
        label = ["Electrode"]
        comment = ["echem:Electrode - Electron conductor in contact with electrolyte."]

    class PositiveElectrode(Electrode):
        label = ["Positive Electrode"]
        comment = ["echem:PositiveElectrode - Electrode at higher potential (cathode during discharge)."]

    class NegativeElectrode(Electrode):
        label = ["Negative Electrode"]
        comment = ["echem:NegativeElectrode - Electrode at lower potential (anode during discharge)."]

    class ActiveMaterial(ElectrochemicalComponent):
        label = ["Active Material"]
        comment = ["echem:ActiveMaterial - Material participating in electrochemical reactions."]

    class Electrolyte(ElectrochemicalMaterial):
        label = ["Electrolyte"]
        comment = ["echem:Electrolyte - Ionic conductor between electrodes."]

    class Separator(ElectrochemicalComponent):
        label = ["Separator"]
        comment = ["echem:Separator - Electronically insulating ion-permeable membrane."]

    class CurrentCollector(ElectrochemicalComponent):
        label = ["Current Collector"]
        comment = ["echem:CurrentCollector - Metallic substrate conducting electrons to/from electrode."]

    class ElectrochemicalPhenomenon(EmmoPhysicalPhenomenon):
        label = ["Electrochemical Phenomenon"]
        comment = ["echem:ElectrochemicalPhenomenon - Chemical process accompanied by electric current flow."]

    class ElectrochemicalDegradationPhenomenon(ElectrochemicalPhenomenon):
        label = ["Electrochemical Degradation Phenomenon"]
        comment = ["echem:ElectrochemicalDegradationPhenomenon - Phenomenon causing performance loss."]

    class ElectrochemicalQuantity(EmmoQuantity):
        label = ["Electrochemical Quantity"]
        comment = ["echem:ElectrochemicalQuantity - Physical quantity in electrochemical domain."]

    class ElectrochemicalPerformanceQuantity(ElectrochemicalQuantity):
        label = ["Electrochemical Performance Quantity"]
        comment = ["echem:ElectrochemicalPerformanceQuantity - Performance measure of electrochemical device."]

    class ElectrochemicalReaction(EmmoProcess):
        label = ["Electrochemical Reaction"]
        comment = ["echem:ElectrochemicalReaction - Chemical reaction involving electron transfer."]

    class ElectrochemicalRelation(EmmoInformationEntity):
        label = ["Electrochemical Relation"]
        comment = ["echem:ElectrochemicalRelation - Fundamental equation (Nernst, Butler-Volmer)."]

    class ElectrochemicalInterface(EmmoComponent):
        label = ["Electrochemical Interface"]
        comment = ["echem:ElectrochemicalInterface - Boundary between electrode and electrolyte."]

    class SolidElectrolyteInterphase(ElectrochemicalInterface):
        label = ["Solid Electrolyte Interphase (SEI)"]
        comment = ["echem:SolidElectrolyteInterphase - Passivation layer on anode surface."]

    class Charging(EmmoProcess):
        label = ["Charging"]
        comment = ["echem:Charging - Process of storing electrical energy in a cell."]

    class Discharging(EmmoProcess):
        label = ["Discharging"]
        comment = ["echem:Discharging - Process of releasing stored electrical energy."]

    class CellVoltage(ElectrochemicalQuantity):
        label = ["Cell Voltage"]
        comment = ["echem:CellVoltage - Electric potential difference across cell terminals."]

    class OpenCircuitVoltage(CellVoltage):
        label = ["Open Circuit Voltage"]
        comment = ["echem:OpenCircuitVoltage - Thermodynamic equilibrium voltage at zero current."]

    class ChargingVoltage(CellVoltage):
        label = ["Charging Voltage"]
        comment = ["echem:ChargingVoltage - Voltage applied during charging."]
    class DischargingVoltage(CellVoltage):
        label = ["Discharging Voltage"]
        comment = ["echem:DischargingVoltage - Voltage across cell terminals during discharging."]

    class InstantaneousCurrent(ElectrochemicalQuantity):
        label = ["Instantaneous Current"]
        comment = ["The instantaneous current is usually time-dependent and may have the character of an adsorption current, catalytic current, diffusion current, double-layer current, or kinetic current, and may include a migration current. A plot of the dependence of instantaneous current on time is commonly called an “I-t curve"]

    class CellCurrent(InstantaneousCurrent):
        label = ["Cell Current"]
        comment = ["echem:CellCurrent - Electric current flowing through cell."]

    class Capacity(ElectrochemicalQuantity):
        label = ["Capacity"]
        comment = ["echem:Capacity - Total charge a cell can deliver (Ah)."]

    class ChargingCapacity(Capacity):
        label = ["Charging Capacity"]
        comment = ["echem:ChargingCapacity - Amount of charge a cell can accept during charging."]
    class DischargingCapacity(Capacity):
        label = ["Discharging Capacity"]
        comment = ["echem:DischargingCapacity - Amount of charge a cell can deliver during discharging."]

    class InternalResistance(ElectrochemicalPerformanceQuantity):
        label = ["Internal Resistance"]
        comment = ["echem:InternalResistance - Total ohmic and charge-transfer resistance."]

    class ElectrochemicalEquivalentCircuitModel(EmmoModel):
        label = ["Electrochemical Equivalent Circuit Model"]
        comment = ["echem:ElectrochemicalEquivalentCircuitModel - Lumped parameter circuit model."]

    # ========================================================
    # BattINFO Battery Domain Stubs
    # ========================================================
    class Battery(ElectrochemicalDevice):
        label = ["Battery"]
        comment = ["battery:Battery - One or more cells fitted with devices for use."]

    class BatteryCell(Battery):
        label = ["Battery Cell"]
        comment = ["battery:BatteryCell - Basic functional unit: electrodes, electrolyte, container, terminals."]

    class BatteryPack(Battery):
        label = ["Battery Pack"]
        comment = ["battery:BatteryPack - Battery containing multiple cells and a casing."]

    class BatteryModule(Battery):
        label = ["Battery Module"]
        comment = ["battery:BatteryModule - Modular assembly of cells designed for integration into a pack."]

    class CylindricalBattery(BatteryCell):
        label = ["Cylindrical Battery"]
        comment = ["battery:CylindricalBattery - Cell with cylindrical form (e.g. 18650, 21700)."]

    class PrismaticBattery(BatteryCell):
        label = ["Prismatic Battery"]
        comment = ["battery:PrismaticBattery - Flat rectangular cell form factor."]

    class PouchCell(BatteryCell):
        label = ["Pouch Cell"]
        comment = ["battery:PouchCell - Flexible pouch-based cell."]

    class CoinCell(BatteryCell):
        label = ["Coin Cell"]
        comment = ["battery:CoinCell - Button cell with height less than diameter."]

    class LithiumBattery(BatteryCell):
        label = ["Lithium Battery"]
        comment = ["battery:LithiumBattery - Cell with non-aqueous electrolyte and lithium-containing electrode."]

    class LithiumIonBattery(LithiumBattery):
        label = ["Lithium-Ion Battery"]
        comment = ["battery:LithiumIonBattery - Secondary battery with intercalation electrodes."]

    class BatteryPhenomenon(EmmoPhysicalPhenomenon):
        label = ["Battery Phenomenon"]
        comment = ["battery:BatteryPhenomenon - Physical phenomenon occurring in a battery."]

    class BatteryQuantity(ElectrochemicalQuantity):
        label = ["Battery Quantity"]
        comment = ["battery:BatteryQuantity - Physical quantity defined in battery domain."]

    class StateOfCharge(ElectrochemicalQuantity):
        label = ["State of Charge"]
        comment = ["battery:StateOfCharge - Ratio of remaining charge to total capacity (0-1)."]

    class DepthOfDischarge(ElectrochemicalQuantity):
        label = ["Depth of Discharge"]
        comment = ["battery:DepthOfDischarge - Ratio of discharged capacity to rated capacity."]


    class BatteryTest(EmmoProcess):
        label = ["Battery Test"]
        comment = ["battery:BatteryTest - Test performed on a battery."]

    class BatteryMeasurement(EmmoProcess):
        label = ["Battery Measurement"]
        comment = ["battery:BatteryMeasurement - Measurement performed on a battery."]

    class BatteryCycling(BatteryMeasurement):
        label = ["Battery Cycling"]
        comment = ["battery:BatteryCycling - Process of charging and discharging a battery."]

    class BatteryEquivalentCircuitModel(ElectrochemicalEquivalentCircuitModel):
        label = ["Battery Equivalent Circuit Model"]
        comment = ["battery:BatteryEquivalentCircuitModel - ECM specifically for battery modeling."]

    class BatteryContinuumModel(EmmoModel):
        label = ["Battery Continuum Model"]
        comment = ["battery:BatteryContinuumModel - Physics-based continuum model."]

    class P2DModel(BatteryContinuumModel):
        label = ["P2D Model"]
        comment = ["battery:P2DModel - Pseudo-2D Newman electrochemical model."]

    class BatteryTimeSeriesDataSet(EmmoInformationEntity):
        label = ["Battery Time Series Data Set"]
        comment = ["battery:BatteryTimeSeriesDataSet - Time series dataset from battery measurement."]

    class BatteryInterface(ElectrochemicalInterface):
        label = ["Battery Interface"]
        comment = ["battery:BatteryInterface - Electrochemical interface within a battery cell."]

    # ========================================================
    # SOSA Stubs (re-rooted on EMMO)
    # ========================================================
    class SosaSensor(EmmoDevice):
        label = ["Sensor (SOSA)"]
        comment = ["sosa:Sensor - Device implementing a sensing procedure."]

    class SosaObservation(EmmoProcess):
        label = ["Observation (SOSA)"]
        comment = ["sosa:Observation - Act of carrying out a sensing procedure."]

    class SosaObservableProperty(EmmoQuantity):
        label = ["Observable Property (SOSA)"]
        comment = ["sosa:ObservableProperty - Quality that can be observed."]

    class SosaProcedure(EmmoInformationEntity):
        label = ["Procedure (SOSA)"]
        comment = ["sosa:Procedure - Method for making observations."]

    class SosaResult(EmmoInformationEntity):
        label = ["Result (SOSA)"]
        comment = ["sosa:Result - Output value from observation."]

    # ========================================================
    # MODULE 1: Battery Physical Context (bpc)
    # ========================================================

    # --- Group 1: Lithium-Ion Chemistry Types (from BattINFO) ---
    class LithiumIonIronPhosphateBattery(LithiumIonBattery):
        label = ["LFP Battery"]
        comment = ["battery:LithiumIonIronPhosphateBattery - Li-ion with LiFePO4 cathode."]

    class LithiumIonNickelManganeseCobaltOxideBattery(LithiumIonBattery):
        label = ["NMC Battery"]
        comment = ["battery:LithiumIonNickelManganeseCobaltOxideBattery - Li-ion with NMC cathode."]

    class LithiumIonNickelCobaltAluminiumOxideBattery(LithiumIonBattery):
        label = ["NCA Battery"]
        comment = ["battery:LithiumIonNickelCobaltAluminiumOxideBattery - Li-ion with NCA cathode."]

    class LithiumIonCobaltOxideBattery(LithiumIonBattery):
        label = ["LCO Battery"]
        comment = ["battery:LithiumIonCobaltOxideBattery - Li-ion with LiCoO2 cathode."]

    class LithiumIonManganeseOxideBattery(LithiumIonBattery):
        label = ["LMO Battery"]
        comment = ["battery:LithiumIonManganeseOxideBattery - Li-ion with LiMn2O4 cathode."]

    class LithiumIonTitanateBattery(LithiumIonBattery):
        label = ["LTO Battery"]
        comment = ["battery:LithiumIonTitanateBattery - Li-ion with Li4Ti5O12 anode."]

    class LithiumIonGraphiteBattery(LithiumIonBattery):
        label = ["Graphite Battery"]
        comment = ["battery:LithiumIonGraphiteBattery - Li-ion with graphite anode."]

    class LithiumIonSiliconBattery(LithiumIonBattery):
        label = ["Silicon Battery"]
        comment = ["battery:LithiumIonSiliconBattery - Li-ion with silicon anode."]

    # --- Group 2: Cell Components (from Electrochemistry domain) ---
    class LiquidElectrolyte(Electrolyte):
        label = ["Liquid Electrolyte"]
        comment = ["echem:LiquidElectrolyte - Electrolyte in liquid state."]

    class SolidElectrolyte(Electrolyte):
        label = ["Solid Electrolyte"]
        comment = ["echem:SolidElectrolyte - Electrolyte in solid state."]

    class PolymerElectrolyte(Electrolyte):
        label = ["Polymer Electrolyte"]
        comment = ["echem:PolymerElectrolyte - Solid polymer electrolyte."]

    class Terminal(ElectrochemicalComponent):
        label = ["Terminal"]
        comment = ["echem:Terminal - External connection point of a cell."]

    class PositiveTerminal(Terminal):
        label = ["Positive Terminal"]
        comment = ["echem:PositiveTerminal - Terminal at higher potential."]

    class NegativeTerminal(Terminal):
        label = ["Negative Terminal"]
        comment = ["echem:NegativeTerminal - Terminal at lower potential."]

    # --- Group 3: Electrode Materials (from Electrochemistry domain) ---
    class LithiumIronPhosphateElectrode(PositiveElectrode):
        label = ["LFP Electrode"]
        comment = ["echem:LithiumIronPhosphateElectrode - LiFePO4 cathode."]

    class LithiumNickelManganeseCobaltOxideElectrode(PositiveElectrode):
        label = ["NMC Electrode"]
        comment = ["echem:LithiumNickelManganeseCobaltOxideElectrode - NMC cathode."]

    class LithiumNickelCobaltAluminumOxideElectrode(PositiveElectrode):
        label = ["NCA Electrode"]
        comment = ["echem:LithiumNickelCobaltAluminumOxideElectrode - NCA cathode."]

    class LithiumCobaltOxideElectrode(PositiveElectrode):
        label = ["LCO Electrode"]
        comment = ["echem:LithiumCobaltOxideElectrode - LiCoO2 cathode."]

    class LithiumManganeseOxideElectrode(PositiveElectrode):
        label = ["LMO Electrode"]
        comment = ["echem:LithiumManganeseOxideElectrode - LiMn2O4 cathode."]

    class GraphiteElectrode(NegativeElectrode):
        label = ["Graphite Electrode"]
        comment = ["echem:GraphiteElectrode - Graphite anode."]

    class SiliconBasedElectrode(NegativeElectrode):
        label = ["Silicon-Based Electrode"]
        comment = ["echem:SiliconBasedElectrode - Silicon or Si/C composite anode."]

    class LithiumTitanateElectrode(NegativeElectrode):
        label = ["LTO Electrode"]
        comment = ["echem:LithiumTitanateElectrode - Li4Ti5O12 anode."]

    class LithiumElectrode(NegativeElectrode):
        label = ["Lithium Metal Electrode"]
        comment = ["echem:LithiumElectrode - Metallic lithium anode."]

    # --- Group 4: Operating Conditions & Processes ---
    class ConstantCurrentCharging(Charging):
        label = ["Constant Current Charging"]
        comment = ["echem:ConstantCurrentCharging - CC charging at fixed current."]

    class ConstantCurrentConstantVoltageCharging(Charging):
        label = ["CC-CV Charging"]
        comment = ["echem:ConstantCurrentConstantVoltageCharging - Standard CC-CV protocol."]

    class PulseCharging(ConstantCurrentCharging):
        label = ["Pulse Charging"]
        comment = ["echem:PulseCharging - Charging with current pulses."]

    class ConstantCurrentDischarging(Discharging):
        label = ["Constant Current Discharging"]
        comment = ["echem:ConstantCurrentDischarging - CC discharging at fixed current."]

    class PulseDischarging(ConstantCurrentDischarging):
        label = ["Pulse Discharging"]
        comment = ["echem:PulseDischarging - Discharging with current pulses."]

    class CyclingProfile(EmmoInformationEntity):
        label = ["Cycling Profile"]
        comment = ["Specification of charge-discharge cycling regime."]

    class DriveCycleProfile(CyclingProfile):
        label = ["Drive Cycle Profile"]
        comment = ["Automotive drive cycle profile (e.g. UDDS, FUDS, US06)."]

    class AgingTest(BatteryTest):
        label = ["Aging Test"]
        comment = ["Test for characterizing battery degradation over time."]

    class CalendarAgingTest(AgingTest):
        label = ["Calendar Aging Test"]
        comment = ["Aging test under storage conditions without cycling."]

    class CycleAgingTest(AgingTest):
        label = ["Cycle Aging Test"]
        comment = ["Aging test under repeated charge-discharge cycling."]

    # --- Group 5: Battery States/Quantities ---
    class StateOfHealth(ElectrochemicalPerformanceQuantity):
        label = ["State of Health"]
        comment = ["SOH - Ratio of current capacity to nominal capacity (0-1)."]

    class CycleLife(ElectrochemicalPerformanceQuantity):
        label = ["Cycle Life"]
        comment = ["echem:CycleLife - Number of cycles to end-of-life threshold."]

    class CoulombicEfficiency(ElectrochemicalPerformanceQuantity):
        label = ["Coulombic Efficiency"]
        comment = ["echem:CoulombicEfficiency - Ratio of discharge to charge capacity."]

    class RemainingUsefulLife(ElectrochemicalPerformanceQuantity):
        label = ["Remaining Useful Life"]
        comment = ["RUL - Estimated remaining cycles or time before end-of-life."]

    class DeviceTemperature(ElectrochemicalPerformanceQuantity):
        label = ["Device Temperature"]
        comment = ["echem:DeviceTemperature - Temperature of the battery cell."]

    # --- Group 6: Information Entities ---
    class BatteryCellSpecification(EmmoInformationEntity):
        label = ["Battery Cell Specification"]
        comment = ["Datasheet specification for a cell type."]

    # ========================================================
    # MODULE 1: Object Properties
    # ========================================================
    class hasModule(ObjectProperty):
        domain = [BatteryPack]
        range = [BatteryModule]
        label = ["has module"]
        comment = ["Links a battery pack to its constituent modules."]

    class hasCell(ObjectProperty):
        domain = [BatteryModule]
        range = [BatteryCell]
        label = ["has cell"]
        comment = ["Links a battery module to its constituent cells."]

    class hasPositiveElectrode(ObjectProperty):
        domain = [BatteryCell]
        range = [PositiveElectrode]
        label = ["has positive electrode"]
        comment = ["Links a cell to its cathode (positive electrode)."]

    class hasNegativeElectrode(ObjectProperty):
        domain = [BatteryCell]
        range = [NegativeElectrode]
        label = ["has negative electrode"]
        comment = ["Links a cell to its anode (negative electrode)."]

    class hasElectrolyte(ObjectProperty):
        domain = [BatteryCell]
        range = [Electrolyte]
        label = ["has electrolyte"]
        comment = ["Links a cell to its electrolyte."]

    class hasSeparator(ObjectProperty):
        domain = [BatteryCell]
        range = [Separator]
        label = ["has separator"]
        comment = ["Links a cell to its separator membrane."]

    class hasCurrentCollector(ObjectProperty):
        domain = [Electrode]
        range = [CurrentCollector]
        label = ["has current collector"]
        comment = ["Links an electrode to its metallic current collector."]

    class hasTerminal(ObjectProperty):
        domain = [BatteryCell]
        range = [Terminal]
        label = ["has terminal"]
        comment = ["Links a cell to its external terminals."]

    class hasActiveMaterial(ObjectProperty):
        domain = [Electrode]
        range = [ActiveMaterial]
        label = ["has active material"]
        comment = ["Links an electrode to its electrochemically active material."]

    class hasState(ObjectProperty):
        domain = [BatteryCell]
        range = [BatteryQuantity | ElectrochemicalPerformanceQuantity]
        label = ["has state"]
        comment = ["Links a cell to its current state quantities (SOC, SOH, etc.)."]

    class testedUnder(ObjectProperty):
        domain = [BatteryCell]
        range = [AgingTest]
        label = ["tested under"]
        comment = ["Links a cell to the aging test it undergoes."]

    class hasCyclingProfile(ObjectProperty):
        domain = [AgingTest | BatteryCycling]
        range = [CyclingProfile]
        label = ["has cycling profile"]
        comment = ["Links a test or cycling process to its cycling specification."]

    class hasBatterySpecification(ObjectProperty):
        domain = [BatteryCell]
        range = [BatteryCellSpecification]
        label = ["has battery specification"]
        comment = ["Links a cell to its datasheet specification."]

    class exhibits(ObjectProperty):
        domain = [BatteryCell]
        range = [BatteryPhenomenon]
        label = ["exhibits"]
        comment = ["Links a cell to a phenomenon it exhibits."]

    # ========================================================
    # MODULE 1: Data Properties
    # ========================================================
    class hasIdentifier(DataProperty):
        domain = [Thing]
        range = [str]
        label = ["has identifier"]
        comment = ["Unique identifier string for any entity."]

    class hasName(DataProperty):
        domain = [Thing]
        range = [str]
        label = ["has name"]
        comment = ["Human-readable name."]

    class hasDescription(DataProperty):
        domain = [Thing]
        range = [str]
        label = ["has description"]
        comment = ["Free-text description."]

    class hasNominalVoltageValue(DataProperty):
        domain = [BatteryCell | BatteryCellSpecification]
        range = [float]
        label = ["has nominal voltage value"]
        comment = ["Nominal voltage in Volts."]

    class hasNominalCapacityValue(DataProperty):
        domain = [BatteryCell | BatteryCellSpecification]
        range = [float]
        label = ["has nominal capacity value"]
        comment = ["Nominal capacity in Ah."]

    class hasChargeCutoffVoltage(DataProperty):
        domain = [BatteryCell | BatteryCellSpecification]
        range = [float]
        label = ["has charge cutoff voltage"]
        comment = ["Upper voltage limit for charging (V)."]

    class hasDischargeCutoffVoltage(DataProperty):
        domain = [BatteryCell | BatteryCellSpecification]
        range = [float]
        label = ["has discharge cutoff voltage"]
        comment = ["Lower voltage limit for discharging (V)."]

    class hasMaxContinuousCurrent(DataProperty):
        domain = [BatteryCell | BatteryCellSpecification]
        range = [float]
        label = ["has max continuous current"]
        comment = ["Maximum continuous discharge current (A)."]

    class hasMaxOperatingTemperature(DataProperty):
        domain = [BatteryCell | BatteryCellSpecification]
        range = [float]
        label = ["has max operating temperature"]
        comment = ["Manufacturer maximum operating temperature (degC)."]

    class hasMinOperatingTemperature(DataProperty):
        domain = [BatteryCell | BatteryCellSpecification]
        range = [float]
        label = ["has min operating temperature"]
        comment = ["Manufacturer minimum operating temperature (degC)."]

    class hasMaxPeakDischargeCurrent(DataProperty):
        domain = [BatteryCell | BatteryCellSpecification]
        range = [float]
        label = ["has max peak discharge current"]
        comment = ["Manufacturer peak (short-duration) discharge current (A)."]

    class hasMaxChargeCurrent(DataProperty):
        domain = [BatteryCell | BatteryCellSpecification]
        range = [float]
        label = ["has max charge current"]
        comment = ["Manufacturer maximum charging current (A)."]

    class hasFormFactor(DataProperty):
        domain = [BatteryCell]
        range = [str]
        label = ["has form factor"]
        comment = ["Cell form factor designation (18650, 21700, pouch, etc.)."]

    class hasCellMass(DataProperty):
        domain = [BatteryCell]
        range = [float]
        label = ["has cell mass"]
        comment = ["Mass of a single cell in grams."]

    class hasSOCValue(DataProperty):
        domain = [StateOfCharge]
        range = [float]
        label = ["has SOC value"]
        comment = ["State of charge value (0.0 to 1.0)."]

    class hasSOHValue(DataProperty):
        domain = [StateOfHealth]
        range = [float]
        label = ["has SOH value"]
        comment = ["State of health value (0.0 to 1.0)."]

    class hasTemperatureValue(DataProperty):
        domain = [DeviceTemperature]
        range = [float]
        label = ["has temperature value"]
        comment = ["Temperature in degrees Celsius."]

    class hasVoltageValue(DataProperty):
        domain = [CellVoltage]
        range = [float]
        label = ["has voltage value"]
        comment = ["Voltage in Volts."]

    class hasCurrentValue(DataProperty):
        domain = [CellCurrent]
        range = [float]
        label = ["has current value"]
        comment = ["Current in Amperes."]

    class hasResistanceValue(DataProperty):
        domain = [InternalResistance]
        range = [float]
        label = ["has resistance value"]
        comment = ["Resistance in Ohms."]

    class hasOCVValue(DataProperty):
        domain = [OpenCircuitVoltage]
        range = [float]
        label = ["has OCV value"]
        comment = ["Open circuit voltage in Volts."]

    class hasCRateValue(DataProperty):
        domain = [CyclingProfile]
        range = [float]
        label = ["has C-rate value"]
        comment = ["Charge/discharge rate relative to nominal capacity."]

    class hasUpperVoltageLimit(DataProperty):
        domain = [CyclingProfile]
        range = [float]
        label = ["has upper voltage limit"]
        comment = ["Upper voltage cutoff for cycling (V)."]

    class hasLowerVoltageLimit(DataProperty):
        domain = [CyclingProfile]
        range = [float]
        label = ["has lower voltage limit"]
        comment = ["Lower voltage cutoff for cycling (V)."]

    class hasTemperatureSetpoint(DataProperty):
        domain = [AgingTest]
        range = [float]
        label = ["has temperature setpoint"]
        comment = ["Ambient temperature setpoint for test (Celsius)."]

    class hasCycleCount(DataProperty):
        domain = [AgingTest | BatteryCycling]
        range = [int]
        label = ["has cycle count"]
        comment = ["Number of charge-discharge cycles."]

    class hasUnit(DataProperty):
        domain = [EmmoQuantity]
        range = [str]
        label = ["has unit"]
        comment = ["Unit of measurement."]

    # ========================================================
    # MODULE 2: Battery Sensing & ML Prediction (bsp)
    # ========================================================

    # --- Group 1: Sensors ---
    class BatterySensor(SosaSensor):
        label = ["Battery Sensor"]
        comment = ["Sensor mounted on battery equipment for monitoring."]

    class VoltageSensor(BatterySensor):
        label = ["Voltage Sensor"]
        comment = ["Sensor measuring terminal voltage."]

    class CurrentSensor(BatterySensor):
        label = ["Current Sensor"]
        comment = ["Sensor measuring cell current."]

    class TemperatureSensor(BatterySensor):
        label = ["Temperature Sensor"]
        comment = ["Sensor measuring cell surface or ambient temperature."]

    class ImpedanceSensor(BatterySensor):
        label = ["Impedance Sensor"]
        comment = ["EIS equipment measuring electrochemical impedance."]

    class StrainSensor(BatterySensor):
        label = ["Strain Sensor"]
        comment = ["Sensor measuring cell swelling/strain."]

    # --- Group 2: Signals & Measurements ---
    class Signal(SosaResult):
        label = ["Signal"]
        comment = ["Time-indexed sequence of sensor measurements."]

    class RawSignal(Signal):
        label = ["Raw Signal"]
        comment = ["Unprocessed observation result."]

    class ProcessedSignal(Signal):
        label = ["Processed Signal"]
        comment = ["Filtered or transformed signal."]

    class Measurement(EmmoInformationEntity):
        label = ["Measurement"]
        comment = ["Single value observation at a time point."]

    class SignalProcessingMethod(EmmoInformationEntity):
        label = ["Signal Processing Method"]
        comment = ["Algorithm for transforming signals."]

    # --- Group 3: Features & Engineering ---
    class Feature(EmmoInformationEntity):
        label = ["Feature (ML)"]
        comment = ["Computed characteristic extracted from signals for ML input."]

    class TimeDomainFeature(Feature):
        label = ["Time Domain Feature"]
        comment = ["Statistical feature from temporal signal (mean, std, RMS, etc.)."]

    class FrequencyDomainFeature(Feature):
        label = ["Frequency Domain Feature"]
        comment = ["Feature from spectral analysis (FFT coefficients, etc.)."]

    class ImpedanceFeature(Feature):
        label = ["Impedance Feature"]
        comment = ["Feature from EIS data (Nyquist plot parameters, R_ct, etc.)."]

    class IncrementalCapacityFeature(Feature):
        label = ["Incremental Capacity Feature"]
        comment = ["Feature from dQ/dV incremental capacity analysis."]

    class DifferentialVoltageFeature(Feature):
        label = ["Differential Voltage Feature"]
        comment = ["Feature from dV/dQ differential voltage analysis."]

    class FeatureExtractionProcess(EmmoProcess):
        label = ["Feature Extraction Process"]
        comment = ["Computational process generating features from signals."]

    class Algorithm(EmmoInformationEntity):
        label = ["Algorithm"]
        comment = ["Reusable computational specification for feature extraction."]

    # --- Group 4: Datasets & Training ---
    class Dataset(EmmoInformationEntity):
        label = ["Dataset"]
        comment = ["Organized collection of features and labels."]

    class DataInstance(EmmoInformationEntity):
        label = ["Data Instance"]
        comment = ["Single example with features and label."]

    class Label(EmmoInformationEntity):
        label = ["Label"]
        comment = ["Ground truth target value for supervision."]

    class SOCLabel(Label):
        label = ["SOC Label"]
        comment = ["Ground truth SOC value as training label."]

    class SOHLabel(Label):
        label = ["SOH Label"]
        comment = ["Ground truth SOH value as training label."]

    class RULLabel(Label):
        label = ["RUL Label"]
        comment = ["Ground truth remaining useful life as training label."]

    # --- Group 5: Models & Predictions ---
    class MLModel(EmmoInformationEntity):
        label = ["ML Model"]
        comment = ["Trained machine learning model with versioning and lifecycle."]

    class ClassificationModel(MLModel):
        label = ["Classification Model"]
        comment = ["Model for categorical prediction."]

    class RegressionModel(MLModel):
        label = ["Regression Model"]
        comment = ["Model for continuous value estimation."]

    class SOCEstimationModel(RegressionModel):
        label = ["SOC Estimation Model"]
        comment = ["Regression model estimating state of charge."]

    class SOHEstimationModel(RegressionModel):
        label = ["SOH Estimation Model"]
        comment = ["Regression model estimating state of health."]

    class RULPredictionModel(RegressionModel):
        label = ["RUL Prediction Model"]
        comment = ["Regression model predicting remaining useful life."]

    class AnomalyDetectionModel(MLModel):
        label = ["Anomaly Detection Model"]
        comment = ["Model for detecting abnormal battery behavior."]

    class TimeSeriesInput(EmmoInformationEntity):
        label = ["Time Series Input"]
        comment = ["Multivariate time series input to model."]

    class TimeTemporalEntity(Thing):
        label = ["Temporal Entity (OWL-Time)"]
        comment = ["time:TemporalEntity - Temporal interval or instant."]

    class TimeInstant(TimeTemporalEntity):
        label = ["Instant (OWL-Time)"]
        comment = ["time:Instant - Single point in time."]

    class TimeInterval(TimeTemporalEntity):
        label = ["Interval (OWL-Time)"]
        comment = ["time:Interval - Duration between two instants."]

    class TimeSeriesCollection(EmmoInformationEntity):
        label = ["Time Series Collection"]
        comment = ["Ordered collection of time-stamped feature vectors within a TimeSeriesInput."]

    class ModelTrainingProcess(EmmoProcess):
        label = ["Model Training Process"]
        comment = ["Process of model learning from data."]

    class ModelType(EmmoInformationEntity):
        label = ["Model Type"]
        comment = ["Category of ML algorithm (LSTM, CNN, Transformer, XGBoost, etc.)."]

    class Prediction(EmmoInformationEntity):
        label = ["Prediction"]
        comment = ["Model output for a given input."]

    class SOCPrediction(Prediction):
        label = ["SOC Prediction"]
        comment = ["Predicted state of charge value."]

    class SOHPrediction(Prediction):
        label = ["SOH Prediction"]
        comment = ["Predicted state of health value."]

    class RULPrediction(Prediction):
        label = ["RUL Prediction"]
        comment = ["Predicted remaining useful life value."]

    class PredictionProcess(EmmoProcess):
        label = ["Prediction Process"]
        comment = ["Inference execution process."]

    class PerformanceMetric(EmmoInformationEntity):
        label = ["Performance Metric"]
        comment = ["Model evaluation measure (generic triple design)."]

    # ========================================================
    # MODULE 2: Object Properties
    # ========================================================

    # SOSA core
    class sosaObserves(ObjectProperty):
        domain = [SosaSensor]
        range = [SosaObservableProperty]
        label = ["observes (SOSA)"]
        comment = ["Links a sensor to the observable property it detects."]

    class sosaIsHostedBy(ObjectProperty):
        domain = [SosaSensor]
        range = [BatteryCell | BatteryModule | BatteryPack]
        label = ["is hosted by (SOSA)"]
        comment = ["Links a sensor to the battery equipment hosting it."]

    class sosaHosts(ObjectProperty):
        domain = [BatteryCell | BatteryModule | BatteryPack]
        range = [SosaSensor]
        label = ["hosts (SOSA)"]
        comment = ["Inverse of isHostedBy; battery equipment hosts sensors."]
        inverse_property = sosaIsHostedBy

    class sosaMadeObservation(ObjectProperty):
        domain = [SosaSensor]
        range = [SosaObservation]
        label = ["made observation (SOSA)"]
        comment = ["Links a sensor to observations it has made."]

    class sosaMadeBySensor(ObjectProperty):
        domain = [SosaObservation]
        range = [SosaSensor]
        label = ["made by sensor (SOSA)"]
        inverse_property = sosaMadeObservation

    class sosaObservedProperty(ObjectProperty):
        domain = [SosaObservation]
        range = [SosaObservableProperty]
        label = ["observed property (SOSA)"]
        comment = ["The observable property measured during an observation."]

    class sosaHasFeatureOfInterest(ObjectProperty):
        domain = [SosaObservation]
        range = [BatteryCell | BatteryQuantity|ElectrochemicalQuantity]
        label = ["has feature of interest (SOSA)"]
        comment = ["The real-world entity being observed."]

    class sosaUsedProcedure(ObjectProperty):
        domain = [SosaObservation]
        range = [SosaProcedure]
        label = ["used procedure (SOSA)"]
        comment = ["The sensing procedure used for an observation."]

    class sosaHasResult(ObjectProperty):
        domain = [SosaObservation]
        range = [SosaResult | Signal]
        label = ["has result (SOSA)"]
        comment = ["Links an observation to its result."]

    # SOSA extensions
    class observesDuring(ObjectProperty):
        domain = [SosaObservation]
        range = [AgingTest | BatteryCycling]
        label = ["observes during"]
        comment = ["Temporal link: observation occurs during a battery test or cycling."]

    # Signal relationships
    class resultOf(ObjectProperty):
        domain = [Signal]
        range = [SosaObservation]
        label = ["result of"]
        comment = ["Links a signal to the observation that generated it."]

    class fromSensor(ObjectProperty):
        domain = [Signal]
        range = [SosaSensor]
        label = ["from sensor"]
        comment = ["Convenience property: signal source sensor."]

    class representsPhysicalQuantity(ObjectProperty):
        domain = [Signal]
        range = [SosaObservableProperty]
        label = ["represents physical quantity"]
        comment = ["Semantic grounding of a signal in a physical property."]

    class capturedDuring(ObjectProperty):
        domain = [Signal]
        range = [AgingTest | BatteryCycling]
        label = ["captured during"]
        comment = ["Convenience property: signal captured during test/cycling."]

    class derivedFrom(ObjectProperty):
        domain = [ProcessedSignal]
        range = [RawSignal]
        label = ["derived from"]
        comment = ["Signal processing lineage."]

    class hasProcessingMethod(ObjectProperty):
        domain = [ProcessedSignal]
        range = [SignalProcessingMethod]
        label = ["has processing method"]
        comment = ["Transformation method applied to a signal."]

    class consistsOf(ObjectProperty):
        domain = [Signal]
        range = [Measurement]
        label = ["consists of"]
        comment = ["Links signal to individual measurements (use selectively)."]

    class relatedToCell(ObjectProperty):
        domain = [Signal]
        range = [BatteryCell]
        label = ["related to cell"]
        comment = ["Convenience property: signal relates to specific cell."]

    # Feature engineering
    class extractedFrom(ObjectProperty):
        domain = [Feature]
        range = [Signal]
        label = ["extracted from"]
        comment = ["Links a feature to the source signal."]

    class extractedBy(ObjectProperty):
        domain = [Feature]
        range = [FeatureExtractionProcess]
        label = ["extracted by"]
        comment = ["Links a feature to the process that generated it."]

    class characterizes(ObjectProperty):
        domain = [Feature]
        range = [BatteryCell | AgingTest]
        label = ["characterizes"]
        comment = ["Indicates which cell or test a feature describes."]

    class processesSignal(ObjectProperty):
        domain = [FeatureExtractionProcess]
        range = [Signal]
        label = ["processes signal"]
        comment = ["Input signal to feature extraction."]

    class produces(ObjectProperty):
        domain = [FeatureExtractionProcess]
        range = [Feature]
        label = ["produces"]
        comment = ["Output features from extraction."]

    class usesAlgorithm(ObjectProperty):
        domain = [FeatureExtractionProcess]
        range = [Algorithm]
        label = ["uses algorithm"]
        comment = ["Algorithm used for feature extraction."]

    # Dataset organization
    class contains(ObjectProperty):
        domain = [Dataset]
        range = [DataInstance]
        label = ["contains"]
        comment = ["Links a dataset to its data instances."]

    class hasMLFeature(ObjectProperty):
        domain = [DataInstance]
        range = [Feature]
        label = ["has ML feature"]
        comment = ["Links a data instance to its features."]

    class hasLabel(ObjectProperty):
        domain = [DataInstance]
        range = [Label]
        label = ["has label"]
        comment = ["Links a data instance to its ground truth label."]

    class representsCell(ObjectProperty):
        domain = [DataInstance]
        range = [BatteryCell]
        label = ["represents cell"]
        comment = ["Links a data instance to the battery cell it represents."]

    # ML Model lifecycle
    class hasModelType(ObjectProperty):
        domain = [MLModel]
        range = [ModelType]
        label = ["has model type"]
        comment = ["Categorizes an ML model by algorithm type."]

    class acceptsInput(ObjectProperty):
        domain = [MLModel]
        range = [TimeSeriesInput]
        label = ["accepts input"]
        comment = ["Specifies the time series input format for a model."]

    class trainedOn(ObjectProperty):
        domain = [MLModel]
        range = [Dataset]
        label = ["trained on"]
        comment = ["Links a model to its training dataset."]

    class trainedBy(ObjectProperty):
        domain = [MLModel]
        range = [ModelTrainingProcess]
        label = ["trained by"]
        comment = ["Links a model to the training process."]

    class usesFeatures(ObjectProperty):
        domain = [MLModel]
        range = [Feature]
        label = ["uses features"]
        comment = ["Input feature schema for feature-based models."]

    class hasPerformance(ObjectProperty):
        domain = [MLModel]
        range = [PerformanceMetric]
        label = ["has performance"]
        comment = ["Links a model to its evaluation metrics."]

    class supersedes(ObjectProperty):
        domain = [MLModel]
        range = [MLModel]
        label = ["supersedes"]
        comment = ["Links newer model version to previous version."]

    # TimeSeriesInput structure
    class hasCollection(ObjectProperty):
        domain = [TimeSeriesInput]
        range = [TimeSeriesCollection]
        label = ["has collection"]
        comment = ["Links a TimeSeriesInput to its collections."]

    class hasSourceSensor(ObjectProperty):
        domain = [TimeSeriesInput]
        range = [SosaSensor]
        label = ["has source sensor"]
        comment = ["Direct link from a TimeSeriesInput to the sensors used to generate it."]

    class collectionHasFeature(ObjectProperty):
        domain = [TimeSeriesCollection]
        range = [Feature]
        label = ["collection has feature"]
        comment = ["Links a collection to its sensor channels/features."]

    class collectionHasTimestamp(ObjectProperty):
        domain = [TimeSeriesCollection]
        range = [TimeInstant]
        label = ["collection has timestamp"]
        comment = ["Links a collection to its time axis."]

    class collectionSpansInterval(ObjectProperty):
        domain = [TimeSeriesCollection]
        range = [TimeInterval]
        label = ["collection spans interval"]
        comment = ["Links a collection to its time interval."]

    class hasBeginning(ObjectProperty):
        domain = [TimeInterval]
        range = [TimeInstant]
        label = ["has beginning"]
        comment = ["Start instant of a time interval (OWL-Time)."]

    class hasEnd(ObjectProperty):
        domain = [TimeInterval]
        range = [TimeInstant]
        label = ["has end"]
        comment = ["End instant of a time interval (OWL-Time)."]

    # Predictions
    class generatedBy(ObjectProperty):
        domain = [Prediction]
        range = [PredictionProcess]
        label = ["generated by"]
        comment = ["Links prediction to inference process."]

    class predictionProducedBy(ObjectProperty):
        domain = [Prediction]
        range = [MLModel]
        label = ["produced by (prediction)"]
        comment = ["Links prediction to specific model version."]

    class basedOnInput(ObjectProperty):
        domain = [Prediction]
        range = [TimeSeriesInput]
        label = ["based on input"]
        comment = ["Input time series used for prediction."]

    class basedOnFeatures(ObjectProperty):
        domain = [Prediction]
        range = [Feature]
        label = ["based on features"]
        comment = ["Input features used for prediction."]

    class predictsBatteryState(ObjectProperty):
        domain = [Prediction]
        label = ["predicts battery state"]
        comment = ["Links prediction to battery state. Range set in deferred block."]

    class appliedToCell(ObjectProperty):
        domain = [Prediction]
        range = [BatteryCell]
        label = ["applied to cell"]
        comment = ["Links prediction to the battery cell context."]

    # ========================================================
    # MODULE 2: Data Properties
    # ========================================================
    class hasSensitivity(DataProperty):
        domain = [SosaSensor]
        range = [float]
        label = ["has sensitivity"]
        comment = ["Measurement sensitivity of a sensor (e.g., mV/g)."]

    class hasMeasurementRange(DataProperty):
        domain = [SosaSensor]
        range = [str]
        label = ["has measurement range"]
        comment = ["Measurement range of a sensor (e.g., +/-50g)."]

    class hasAccuracy(DataProperty):
        domain = [SosaSensor]
        range = [float]
        label = ["has accuracy"]
        comment = ["Measurement accuracy as percentage."]

    class hasSamplingRate(DataProperty):
        domain = [SosaProcedure]
        range = [float]
        label = ["has sampling rate"]
        comment = ["Sampling frequency in Hz."]

    class resultTime(DataProperty):
        domain = [SosaObservation]
        range = [datetime.datetime]
        label = ["result time"]
        comment = ["Timestamp when observation result was generated."]

    class hasCalibrationDate(DataProperty):
        domain = [SosaSensor]
        range = [datetime.datetime]
        label = ["has calibration date"]
        comment = ["Date of last calibration."]

    class hasSignalIdentifier(DataProperty):
        domain = [Signal]
        range = [str]
        label = ["has signal identifier"]
        comment = ["Unique identifier for a signal instance."]

    class hasLength(DataProperty):
        domain = [Signal]
        range = [int]
        label = ["has length"]
        comment = ["Number of samples in a signal."]

    class hasDataLocation(DataProperty):
        domain = [Signal]
        range = [str]
        label = ["has data location"]
        comment = ["URI or file path where signal data is stored."]

    class hasStartTime(DataProperty):
        domain = [AgingTest | BatteryCycling | Signal]
        range = [datetime.datetime]
        label = ["has start time"]
        comment = ["Start timestamp."]

    class hasEndTime(DataProperty):
        domain = [AgingTest | BatteryCycling | Signal]
        range = [datetime.datetime]
        label = ["has end time"]
        comment = ["End timestamp."]

    class hasDuration(DataProperty):
        domain = [AgingTest | BatteryCycling | Signal]
        range = [str]
        label = ["has duration"]
        comment = ["Duration in ISO 8601 format."]

    class hasMLFeatureName(DataProperty):
        domain = [Feature]
        range = [str]
        label = ["has feature name (ML)"]
        comment = ["Name identifier for a machine learning feature."]

    class hasFeatureValue(DataProperty):
        domain = [Feature]
        range = [float]
        label = ["has feature value"]
        comment = ["Numeric value of a computed feature."]

    class hasFeatureUnit(DataProperty):
        domain = [Feature]
        range = [str]
        label = ["has feature unit"]
        comment = ["Unit of measurement for a feature value."]

    class hasComputationMethod(DataProperty):
        domain = [Feature]
        range = [str]
        label = ["has computation method"]
        comment = ["Algorithm or method name used for computation."]

    class hasWindowSize(DataProperty):
        domain = [FeatureExtractionProcess]
        range = [int]
        label = ["has window size"]
        comment = ["Number of samples in sliding window."]

    class hasDatasetName(DataProperty):
        domain = [Dataset]
        range = [str]
        label = ["has dataset name"]
        comment = ["Human-readable name for a dataset."]

    class hasDatasetSize(DataProperty):
        domain = [Dataset]
        range = [int]
        label = ["has dataset size"]
        comment = ["Number of data instances."]

    class hasDatasetSplit(DataProperty):
        domain = [Dataset]
        range = [str]
        label = ["has dataset split"]
        comment = ["Partition role: train, validation, or test."]

    class hasCreationDate(DataProperty):
        domain = [Dataset | MLModel]
        range = [datetime.datetime]
        label = ["has creation date"]
        comment = ["Date when dataset or model was created."]

    class hasLabelValue(DataProperty):
        domain = [Label]
        range = [str]
        label = ["has label value"]
        comment = ["String value of a label."]

    class hasNumericLabelValue(DataProperty):
        domain = [Label]
        range = [float]
        label = ["has numeric label value"]
        comment = ["Numeric value for regression label."]

    class hasModelName(DataProperty):
        domain = [MLModel]
        range = [str]
        label = ["has model name"]
        comment = ["Human-readable name for an ML model."]

    class hasAlgorithmName(DataProperty):
        domain = [MLModel]
        range = [str]
        label = ["has algorithm name"]
        comment = ["Algorithm name (LSTM, CNN, Transformer, XGBoost, etc.)."]

    class hasTrainingDate(DataProperty):
        domain = [MLModel]
        range = [datetime.datetime]
        label = ["has training date"]
        comment = ["Date when model training was performed."]

    class hasVersion(DataProperty):
        domain = [MLModel | BatteryCellSpecification]
        range = [str]
        label = ["has version"]
        comment = ["Version identifier."]

    class hasStatus(DataProperty):
        domain = [MLModel | Prediction | BatteryCell]
        range = [str]
        label = ["has status"]
        comment = ["Lifecycle or workflow status."]

    class hasInputDimension(DataProperty):
        domain = [TimeSeriesInput]
        range = [int]
        label = ["has input dimension"]
        comment = ["Number of input channels."]

    class hasSequenceLength(DataProperty):
        domain = [TimeSeriesInput]
        range = [int]
        label = ["has sequence length"]
        comment = ["Number of timesteps."]

    class hasCollectionIndex(DataProperty):
        domain = [TimeSeriesCollection]
        range = [int]
        label = ["has collection index"]
        comment = ["Ordinal index within parent TimeSeriesInput."]

    class inXSDDateTimeStamp(DataProperty):
        domain = [TimeInstant]
        range = [datetime.datetime]
        label = ["in XSD dateTime stamp"]
        comment = ["xsd:dateTime value of a time:Instant."]

    class hasDurationDescription(DataProperty):
        domain = [TimeInterval]
        range = [str]
        label = ["has duration description"]
        comment = ["Duration of interval in ISO 8601 format."]

    # Performance metric generic triple
    class hasMetricName(DataProperty):
        domain = [PerformanceMetric]
        range = [str]
        label = ["has metric name"]
        comment = ["Name of metric (MAE, RMSE, accuracy, etc.)."]

    class hasMetricValue(DataProperty):
        domain = [PerformanceMetric]
        range = [float]
        label = ["has metric value"]
        comment = ["Numeric value of metric."]

    class hasMetricUnit(DataProperty):
        domain = [PerformanceMetric]
        range = [str]
        label = ["has metric unit"]
        comment = ["Unit of measurement for metric."]

    # Prediction data properties
    class hasPredictedValue(DataProperty):
        domain = [Prediction]
        range = [float]
        label = ["has predicted value"]
        comment = ["Numeric predicted value."]

    class hasPredictedClass(DataProperty):
        domain = [Prediction]
        range = [str]
        label = ["has predicted class"]
        comment = ["Categorical predicted class."]

    class hasConfidence(DataProperty):
        domain = [Prediction]
        range = [float]
        label = ["has confidence"]
        comment = ["Confidence probability."]

    class hasPredictionTime(DataProperty):
        domain = [Prediction]
        range = [datetime.datetime]
        label = ["has prediction time"]
        comment = ["Timestamp when prediction was generated."]

    class hasPredictedSOC(DataProperty):
        domain = [SOCPrediction]
        range = [float]
        label = ["has predicted SOC"]
        comment = ["Predicted SOC value (0-1)."]

    class hasPredictedSOH(DataProperty):
        domain = [SOHPrediction]
        range = [float]
        label = ["has predicted SOH"]
        comment = ["Predicted SOH value (0-1)."]

    class hasPredictedRUL(DataProperty):
        domain = [RULPrediction]
        range = [float]
        label = ["has predicted RUL"]
        comment = ["Predicted remaining useful life in cycles or hours."]

    # ========================================================
    # MODULE 3: Battery Phenomena & Degradation (bpd)
    # ========================================================

    # --- Group 1: Phenomenon Taxonomy ---
    class ElectrochemicalBatteryPhenomenon(BatteryPhenomenon, ElectrochemicalPhenomenon):
        label = ["Electrochemical Battery Phenomenon"]
        comment = ["Electrochemical phenomenon specific to batteries."]

    class ThermalBatteryPhenomenon(BatteryPhenomenon):
        label = ["Thermal Battery Phenomenon"]
        comment = ["Thermal phenomenon in batteries."]

    class MechanicalBatteryPhenomenon(BatteryPhenomenon):
        label = ["Mechanical Battery Phenomenon"]
        comment = ["Mechanical phenomenon in batteries."]

    class ElectricalBatteryPhenomenon(BatteryPhenomenon):
        label = ["Electrical Battery Phenomenon"]
        comment = ["Electrical phenomenon in batteries."]

    # --- Group 2: Electrochemical Phenomena ---
    class SEI_Growth(ElectrochemicalDegradationPhenomenon):
        label = ["SEI Growth"]
        comment = ["Formation and growth of Solid Electrolyte Interphase on anode surface."]

    class SEI_Decomposition(ElectrochemicalDegradationPhenomenon):
        label = ["SEI Decomposition"]
        comment = ["Breakdown of SEI layer exposing fresh anode surface."]

    class LithiumPlating(ElectrochemicalDegradationPhenomenon):
        label = ["Lithium Plating"]
        comment = ["Deposition of metallic lithium on anode during charging."]

    class DendriteFormation(ElectrochemicalDegradationPhenomenon):
        label = ["Dendrite Formation"]
        comment = ["Growth of lithium dendrites from plated lithium, risk of short circuit."]

    class ElectrolyteDecomposition(ElectrochemicalDegradationPhenomenon):
        label = ["Electrolyte Decomposition"]
        comment = ["Degradation of electrolyte through oxidation or reduction."]

    class TransitionMetalDissolution(ElectrochemicalDegradationPhenomenon):
        label = ["Transition Metal Dissolution"]
        comment = ["Dissolution of Mn, Ni, Co from cathode into electrolyte."]

    class LithiumInventoryLoss(ElectrochemicalDegradationPhenomenon):
        label = ["Lithium Inventory Loss"]
        comment = ["Irreversible consumption of cyclable lithium by side reactions."]

    class ActiveMaterialLoss(ElectrochemicalDegradationPhenomenon):
        label = ["Active Material Loss"]
        comment = ["Loss of electrochemically active material."]

    class PhaseTransition(ElectrochemicalBatteryPhenomenon):
        label = ["Phase Transition"]
        comment = ["Structural phase change in electrode material during cycling."]

    class OCV_SOC_Relationship(ElectrochemicalBatteryPhenomenon):
        label = ["OCV-SOC Relationship"]
        comment = ["Thermodynamic relationship between open-circuit voltage and SOC."]

    class ChargeTransferKinetics(ElectrochemicalBatteryPhenomenon):
        label = ["Charge Transfer Kinetics"]
        comment = ["Butler-Volmer kinetics governing electrode reaction rates."]

    class IonDiffusion(ElectrochemicalBatteryPhenomenon):
        label = ["Ion Diffusion"]
        comment = ["Lithium ion diffusion through solid electrode or liquid electrolyte."]

    class ElectrolyteDrying(ElectrochemicalDegradationPhenomenon):
        label = ["Electrolyte Drying"]
        comment = ["Gradual loss of electrolyte through consumption and evaporation."]

    class CopperDissolution(ElectrochemicalDegradationPhenomenon):
        label = ["Copper Dissolution"]
        comment = ["Dissolution of copper current collector at low voltage."]

    # --- Group 3: Thermal Phenomena ---
    class JouleHeating(ThermalBatteryPhenomenon):
        label = ["Joule Heating"]
        comment = ["Resistive heat generation (I^2*R) during current flow."]

    class EntropyHeating(ThermalBatteryPhenomenon):
        label = ["Entropy Heating"]
        comment = ["Reversible heat from entropy change during electrochemical reactions."]

    class ThermalRunaway(ThermalBatteryPhenomenon, ElectrochemicalDegradationPhenomenon):
        label = ["Thermal Runaway"]
        comment = ["Self-accelerating exothermic failure cascade."]

    class AcceleratedSEIGrowth(ThermalBatteryPhenomenon):
        label = ["Accelerated SEI Growth"]
        comment = ["Temperature-enhanced SEI growth following Arrhenius kinetics."]

    class ElectrolyteThermalDecomposition(ThermalBatteryPhenomenon):
        label = ["Electrolyte Thermal Decomposition"]
        comment = ["Thermal breakdown of electrolyte at elevated temperatures."]

    class ThermalGradient(ThermalBatteryPhenomenon):
        label = ["Thermal Gradient"]
        comment = ["Non-uniform temperature distribution causing heterogeneous aging."]

    class LowTemperatureDegradation(ThermalBatteryPhenomenon):
        label = ["Low Temperature Degradation"]
        comment = ["Enhanced lithium plating and reduced kinetics at low temperature."]

    # --- Group 4: Mechanical Phenomena ---
    class ElectrodeParticleCracking(MechanicalBatteryPhenomenon, ElectrochemicalDegradationPhenomenon):
        label = ["Electrode Particle Cracking"]
        comment = ["Fracture of active material particles due to volume change."]

    class BinderDecomposition(MechanicalBatteryPhenomenon):
        label = ["Binder Decomposition"]
        comment = ["Degradation of polymeric binder."]

    class GraphiteExfoliation(MechanicalBatteryPhenomenon):
        label = ["Graphite Exfoliation"]
        comment = ["Peeling of graphite layers due to solvent co-intercalation."]

    class SeparatorDegradation(MechanicalBatteryPhenomenon):
        label = ["Separator Degradation"]
        comment = ["Mechanical degradation or shrinkage of separator."]

    class ContactLoss(MechanicalBatteryPhenomenon):
        label = ["Contact Loss"]
        comment = ["Loss of electrical contact between particles, binder, or collector."]

    class ElectrodeDelamination(MechanicalBatteryPhenomenon):
        label = ["Electrode Delamination"]
        comment = ["Separation of electrode coating from current collector."]

    class CellSwelling(MechanicalBatteryPhenomenon):
        label = ["Cell Swelling"]
        comment = ["Volume expansion due to gas generation or lithium plating."]

    class GasGeneration(MechanicalBatteryPhenomenon):
        label = ["Gas Generation"]
        comment = ["Production of gases from electrolyte decomposition or overcharge."]

    # --- Group 5: Electrical Phenomena ---
    class InternalShortCircuit(ElectricalBatteryPhenomenon):
        label = ["Internal Short Circuit"]
        comment = ["Direct electrical path between anode and cathode."]

    class ResistanceIncrease(ElectricalBatteryPhenomenon):
        label = ["Resistance Increase"]
        comment = ["General increase in cell impedance from degradation."]

    class Overcharging(ElectricalBatteryPhenomenon):
        label = ["Overcharging"]
        comment = ["Charging beyond upper voltage limit."]

    class Overdischarging(ElectricalBatteryPhenomenon):
        label = ["Overdischarging"]
        comment = ["Discharging below lower voltage limit."]

    class CapacityFade(ElectricalBatteryPhenomenon, ElectrochemicalDegradationPhenomenon):
        label = ["Capacity Fade"]
        comment = ["Gradual reduction in available capacity over cycles."]

    class PowerFade(ElectricalBatteryPhenomenon):
        label = ["Power Fade"]
        comment = ["Gradual reduction in available power due to impedance growth."]

    class SelfDischarge(ElectricalBatteryPhenomenon, ElectrochemicalDegradationPhenomenon):
        label = ["Self Discharge"]
        comment = ["Spontaneous loss of charge during storage."]

    # --- Group 6: Degradation Modes (Birkl taxonomy) ---
    class DegradationMode(EmmoInformationEntity):
        label = ["Degradation Mode"]
        comment = ["High-level categorization of battery performance loss."]

    class LossOfLithiumInventory(DegradationMode):
        label = ["Loss of Lithium Inventory (LLI)"]
        comment = ["Cyclable lithium consumed by side reactions."]

    class LossOfActiveMaterialAnode(DegradationMode):
        label = ["Loss of Active Material - Anode (LAM_NE)"]
        comment = ["Anode active material becomes electrochemically inactive."]

    class LossOfActiveMaterialCathode(DegradationMode):
        label = ["Loss of Active Material - Cathode (LAM_PE)"]
        comment = ["Cathode active material becomes electrochemically inactive."]

    class ConductivityLoss(DegradationMode):
        label = ["Conductivity Loss"]
        comment = ["Loss of ionic or electronic conductivity pathways."]

    # --- Group 7: Degradation Consequences ---
    class DegradationConsequence(EmmoInformationEntity):
        label = ["Degradation Consequence"]
        comment = ["Observable effect of degradation on battery performance."]

    class CapacityDegradation(DegradationConsequence):
        label = ["Capacity Degradation"]
        comment = ["Measurable reduction in available capacity."]

    class InternalResistanceIncrease(DegradationConsequence):
        label = ["Internal Resistance Increase"]
        comment = ["Measurable increase in cell impedance."]

    class PowerCapabilityReduction(DegradationConsequence):
        label = ["Power Capability Reduction"]
        comment = ["Reduction in deliverable power."]

    class ThermalFailure(DegradationConsequence):
        label = ["Thermal Failure"]
        comment = ["Catastrophic thermal event."]

    class SafetyHazard(DegradationConsequence):
        label = ["Safety Hazard"]
        comment = ["Condition posing safety risk."]

    class VoltageProfileChange(DegradationConsequence):
        label = ["Voltage Profile Change"]
        comment = ["Change in shape/slope of voltage vs. capacity curve."]

    class ICPeakShift(DegradationConsequence):
        label = ["IC Peak Shift"]
        comment = ["Shift or disappearance of peaks in dQ/dV incremental capacity curve."]

    class ImpedanceSpectrumChange(DegradationConsequence):
        label = ["Impedance Spectrum Change"]
        comment = ["Change in EIS Nyquist/Bode plot features."]

    # --- Group 8: Electrochemical Models ---
    class ElectrochemicalModel(EmmoModel):
        label = ["Electrochemical Model"]
        comment = ["Mathematical or empirical model formalizing battery behavior."]

    class OCVCurve(ElectrochemicalModel):
        label = ["OCV Curve"]
        comment = ["Open Circuit Voltage as function of SOC: V_OCV = f(SOC)."]

    class SingleParticleModel(BatteryContinuumModel):
        label = ["Single Particle Model"]
        comment = ["Physics-based model of lithium diffusion in single particle."]

    class ArrheniusModel(ElectrochemicalModel):
        label = ["Arrhenius Model"]
        comment = ["Temperature dependence model: k = A*exp(-Ea/RT)."]

    class EmpiricalDegradationModel(ElectrochemicalModel):
        label = ["Empirical Degradation Model"]
        comment = ["Fitted degradation trajectory (power law, sqrt(t), etc.)."]

    # --- Group 9: Electrochemical Laws ---
    class NernstEquation(ElectrochemicalRelation):
        label = ["Nernst Equation"]
        comment = ["echem:NernstEquation - Relates OCV to ion activities and temperature."]

    class ButlerVolmerEquation(ElectrochemicalRelation):
        label = ["Butler-Volmer Equation"]
        comment = ["echem:ButlerVolmerEquation - Charge transfer kinetics."]

    # ========================================================
    # MODULE 3: Object Properties
    # ========================================================
    class causesDegradation(ObjectProperty):
        domain = [BatteryPhenomenon | ElectrochemicalDegradationPhenomenon]
        range = [DegradationMode]
        label = ["causes degradation"]
        comment = ["Links a phenomenon to the degradation mode it contributes to."]

    class hasConsequence(ObjectProperty):
        domain = [BatteryPhenomenon | ElectrochemicalDegradationPhenomenon]
        range = [DegradationConsequence]
        label = ["has consequence"]
        comment = ["Links a phenomenon to its observable consequence."]

    class leadsTo(ObjectProperty):
        domain = [BatteryPhenomenon]
        range = [BatteryPhenomenon]
        label = ["leads to"]
        comment = ["Causal chain: one phenomenon triggers another."]

    class triggeredBy(ObjectProperty):
        domain = [BatteryPhenomenon]
        range = [CyclingProfile | AgingTest]
        label = ["triggered by"]
        comment = ["Links phenomenon to the operating condition that triggers it."]

    class occursAt(ObjectProperty):
        domain = [BatteryPhenomenon]
        range = [Electrode | Electrolyte | Separator | CurrentCollector | ElectrochemicalInterface]
        label = ["occurs at"]
        comment = ["Links phenomenon to cell component where it occurs."]

    class affectsComponent(ObjectProperty):
        domain = [BatteryPhenomenon]
        range = [Electrode | Electrolyte | Separator | CurrentCollector]
        label = ["affects component"]
        comment = ["Links phenomenon to the component it damages."]

    class affectsBatteryState(ObjectProperty):
        domain = [BatteryPhenomenon | DegradationConsequence]
        range = [BatteryQuantity | ElectrochemicalPerformanceQuantity]
        label = ["affects battery state"]
        comment = ["Links phenomenon to the battery state it influences."]

    class modeledBy(ObjectProperty):
        domain = [BatteryPhenomenon]
        range = [ElectrochemicalModel | BatteryEquivalentCircuitModel | BatteryContinuumModel]
        label = ["modeled by"]
        comment = ["Links phenomenon to the mathematical model that describes it."]

    class manifestsAsConsequence(ObjectProperty):
        domain = [DegradationMode]
        range = [DegradationConsequence]
        label = ["manifests as consequence"]
        comment = ["Links degradation mode to observable effect."]

    class observableVia(ObjectProperty):
        domain = [DegradationConsequence]
        range = [BatteryQuantity | ElectrochemicalPerformanceQuantity]
        label = ["observable via"]
        comment = ["Battery state that reveals this consequence."]

    class detectedByFeature(ObjectProperty):
        domain = [DegradationConsequence]
        range = [Feature]
        label = ["detected by feature"]
        comment = ["ML feature that can detect this consequence."]

    class hasMitigationRecommendation(ObjectProperty):
        domain = [BatteryPhenomenon]
        range = [EmmoInformationEntity]
        label = ["has mitigation recommendation"]
        comment = ["Links phenomenon to mitigation strategy."]

    # ========================================================
    # MODULE 3: Data Properties
    # ========================================================
    class hasPhenomenonName(DataProperty):
        domain = [BatteryPhenomenon | ElectrochemicalDegradationPhenomenon]
        range = [str]
        label = ["has phenomenon name"]
        comment = ["Name of a battery phenomenon."]

    class hasPhenomenonDescription(DataProperty):
        domain = [BatteryPhenomenon | ElectrochemicalDegradationPhenomenon]
        range = [str]
        label = ["has phenomenon description"]
        comment = ["Detailed description of the phenomenon."]

    class hasTemperatureSensitivity(DataProperty):
        domain = [BatteryPhenomenon]
        range = [str]
        label = ["has temperature sensitivity"]
        comment = ["How temperature affects this phenomenon (Arrhenius, etc.)."]

    class hasRateExpression(DataProperty):
        domain = [BatteryPhenomenon]
        range = [str]
        label = ["has rate expression"]
        comment = ["Mathematical rate expression (sqrt(t), exponential, etc.)."]

    class hasTypicalTimescale(DataProperty):
        domain = [BatteryPhenomenon]
        range = [str]
        label = ["has typical timescale"]
        comment = ["Characteristic timescale (seconds, hours, months, years)."]

    class isReversible(DataProperty):
        domain = [BatteryPhenomenon]
        range = [bool]
        label = ["is reversible"]
        comment = ["Whether the phenomenon can be reversed."]

    class hasActivationEnergy(DataProperty):
        domain = [BatteryPhenomenon]
        range = [float]
        label = ["has activation energy"]
        comment = ["Activation energy in eV for Arrhenius-governed phenomena."]

    class hasDegradationModeName(DataProperty):
        domain = [DegradationMode]
        range = [str]
        label = ["has degradation mode name"]

    class hasDegradationModeAbbreviation(DataProperty):
        domain = [DegradationMode]
        range = [str]
        label = ["has degradation mode abbreviation"]
        comment = ["Short abbreviation (LLI, LAM_NE, LAM_PE)."]

    class hasConsequenceDescription(DataProperty):
        domain = [DegradationConsequence]
        range = [str]
        label = ["has consequence description"]

    class hasSeverityLevel(DataProperty):
        domain = [DegradationConsequence]
        range = [str]
        label = ["has severity level"]
        comment = ["Severity: Critical, Major, Minor."]

    class hasModelEquationText(DataProperty):
        domain = [ElectrochemicalModel]
        range = [str]
        label = ["has model equation text"]
        comment = ["Mathematical equation as text (e.g. V = OCV(SOC) - I*R0)."]

    class hasModelAssumptions(DataProperty):
        domain = [ElectrochemicalModel]
        range = [str]
        label = ["has model assumptions"]
        comment = ["Key assumptions of the model."]

    # ========================================================
    # MODULE 4: Battery Explainable AI (bxai)
    # ========================================================

    # --- Group 1: Explanation Taxonomy ---
    class Explanation(EmmoInformationEntity):
        label = ["Explanation"]
        comment = ["Base class for all explanation types."]

    class PostHocExplanation(Explanation):
        label = ["Post-Hoc Explanation"]
        comment = ["Explanation generated by analyzing trained model."]

    class IntrinsicExplanation(Explanation):
        label = ["Intrinsic Explanation"]
        comment = ["Explanation built into model architecture."]

    class LocalExplanation(PostHocExplanation):
        label = ["Local Explanation"]
        comment = ["Instance-specific post-hoc explanation."]

    class GlobalExplanation(PostHocExplanation):
        label = ["Global Explanation"]
        comment = ["Model-level post-hoc explanation."]

    class ContrastiveExplanation(PostHocExplanation):
        label = ["Contrastive Explanation"]
        comment = ["Comparative post-hoc explanation."]

    class FeatureBasedExplanation(PostHocExplanation):
        label = ["Feature-Based Explanation"]
        comment = ["Post-hoc explanation via feature importance."]

    class SaliencyBasedExplanation(PostHocExplanation):
        label = ["Saliency-Based Explanation"]
        comment = ["Post-hoc explanation via saliency/attention."]

    class CounterfactualBasedExplanation(PostHocExplanation):
        label = ["Counterfactual-Based Explanation"]
        comment = ["Post-hoc explanation via alternative scenarios."]

    class ExplanationGenerationProcess(EmmoProcess):
        label = ["Explanation Generation Process"]
        comment = ["Computational process creating an explanation."]

    class ExplanationMethod(EmmoInformationEntity):
        label = ["Explanation Method"]
        comment = ["Technique for generating explanations."]

    # --- Group 2: Feature Importance ---
    class FeatureImportance(EmmoInformationEntity):
        label = ["Feature Importance"]
        comment = ["Quantified contribution of a feature to predictions."]

    class GlobalFeatureImportance(FeatureImportance):
        label = ["Global Feature Importance"]
        comment = ["Model-level importance across all predictions."]

    class LocalFeatureImportance(FeatureImportance):
        label = ["Local Feature Importance"]
        comment = ["Instance-specific feature contributions."]

    class FeatureContribution(EmmoInformationEntity):
        label = ["Feature Contribution"]
        comment = ["Detailed attribution of feature impact on outcome."]

    class ImportanceComputationProcess(EmmoProcess):
        label = ["Importance Computation Process"]
        comment = ["Process for calculating feature importance scores."]

    # --- Group 3: Counterfactual Explanations ---
    class CounterfactualExplanation(CounterfactualBasedExplanation, LocalExplanation, ContrastiveExplanation):
        label = ["Counterfactual Explanation"]
        comment = ["Alternative time series achieving desired prediction. "
                   "Triple inheritance: CounterfactualBased + Local + Contrastive."]

    class QueryInstance(EmmoInformationEntity):
        label = ["Query Instance"]
        comment = ["Original time series input to be explained."]

    class CounterfactualSet(EmmoInformationEntity):
        label = ["Counterfactual Set"]
        comment = ["Collection of diverse counterfactual alternatives."]

    class TimeSeriesModification(EmmoInformationEntity):
        label = ["Time Series Modification"]
        comment = ["Specific change to time series at particular timesteps/channels."]

    class BatteryChangeMapping(EmmoInformationEntity):
        label = ["Battery Change Mapping"]
        comment = ["Mapping from signal modification to battery operating condition change."]

    class CounterfactualGenerationMethod(EmmoInformationEntity):
        label = ["Counterfactual Generation Method"]
        comment = ["Technique for generating counterfactual explanations."]

    class ProximityBasedMethod(CounterfactualGenerationMethod):
        label = ["Proximity-Based Method"]
        comment = ["Finding nearest instances with different predictions."]

    class GradientBasedMethod(CounterfactualGenerationMethod):
        label = ["Gradient-Based Method"]
        comment = ["Using model gradients to guide modifications."]

    class OptimizationBasedMethod(CounterfactualGenerationMethod):
        label = ["Optimization-Based Method"]
        comment = ["Constrained optimization approach."]

    class GeneticBasedMethod(CounterfactualGenerationMethod):
        label = ["Genetic-Based Method"]
        comment = ["Evolutionary multi-objective optimization (e.g. NSGA-II)."]

    class ReinforcementLearningMethod(CounterfactualGenerationMethod):
        label = ["Reinforcement Learning Method"]
        comment = ["RL-based counterfactual generation."]

    class CounterfactualGenerationProcess(EmmoProcess):
        label = ["Counterfactual Generation Process"]
        comment = ["Execution producing a counterfactual set."]

    class DesiredPrediction(EmmoInformationEntity):
        label = ["Desired Prediction"]
        comment = ["Target prediction outcome for counterfactual."]

    class CounterfactualProperty(EmmoInformationEntity):
        label = ["Counterfactual Property"]
        comment = ["Quality attribute of a counterfactual explanation."]

    class Validity(CounterfactualProperty):
        label = ["Validity"]
        comment = ["Whether CF achieves desired prediction change."]

    class Proximity(CounterfactualProperty):
        label = ["Proximity"]
        comment = ["Closeness of CF to original instance."]

    class Sparsity(CounterfactualProperty):
        label = ["Sparsity"]
        comment = ["Proportion of timesteps/features modified."]

    class Diversity(CounterfactualProperty):
        label = ["Diversity"]
        comment = ["Difference from others in the set."]

    class Plausibility(CounterfactualProperty):
        label = ["Plausibility"]
        comment = ["Whether CF lies within observed data distribution."]

    class Actionability(CounterfactualProperty):
        label = ["Actionability"]
        comment = ["Whether CF maps to feasible operating condition changes."]

    class PhysicalConsistency(CounterfactualProperty):
        label = ["Physical Consistency"]
        comment = ["Whether CF respects known battery physics constraints."]

    class CounterfactualMethodMetric(EmmoInformationEntity):
        label = ["Counterfactual Method Metric"]
        comment = ["Evaluation metric for a CF generation method."]

    # --- Realistic vs Unrealistic CF classification ---
    class RealisticCounterfactual(CounterfactualExplanation):
        label = ["Realistic Counterfactual"]
        comment = ["CF that passes every threshold, datasheet, and physical-law check. "
                   "Assigned by a Python post-reasoner pass since OWA + SWRL cannot cleanly "
                   "express 'no violation rule fired'."]

    class UnrealisticCounterfactual(CounterfactualExplanation):
        label = ["Unrealistic Counterfactual"]
        comment = ["CF that fails at least one realism check. "
                   "Inferred by Pellet from any of the three violation subclasses."]

    class NotRespectingCFProperties(UnrealisticCounterfactual):
        label = ["Not Respecting CF Properties"]
        comment = ["CF whose quality metric (validity, proximity, sparsity, diversity, "
                   "plausibility, actionability, physical-consistency) violates the "
                   "user-supplied threshold."]

    class NotConformToDatasheet(UnrealisticCounterfactual):
        label = ["Not Conform To Datasheet"]
        comment = ["CF whose time-series aggregate values exceed manufacturer datasheet "
                   "limits (voltage cutoffs, operating temperature, current limits)."]

    class ViolatesPhysicalLaw(UnrealisticCounterfactual):
        label = ["Violates Physical Law"]
        comment = ["CF whose time-series aggregates contradict battery input-output physics "
                   "(e.g. SOC increase while mean voltage decreases; SOH increase while "
                   "mean temperature rises)."]

    class CFPropertyThreshold(EmmoInformationEntity):
        label = ["CF Property Threshold"]
        comment = ["Per-CF bundle of user-supplied threshold values for the seven CF "
                   "quality metrics. Linked to its CF via hasCFPropertyThreshold."]

    # --- Group 4: CF-to-Phenomenon Bridge (NOVEL) ---
    class CausalRelationship(EmmoInformationEntity):
        label = ["Causal Relationship"]
        comment = ["Cause-effect relationship between measurable battery features, "
                   "detected by analyzing counterfactual modifications."]

    class DirectCausalRelationship(CausalRelationship):
        label = ["Direct Causal Relationship"]
        comment = ["Feature A directly causes change in target B (e.g. OCV -> SOC)."]

    class IndirectCausalRelationship(CausalRelationship):
        label = ["Indirect Causal Relationship"]
        comment = ["Feature A causes change in B through intermediary phenomena."]

    class CorrelationalRelationship(CausalRelationship):
        label = ["Correlational Relationship"]
        comment = ["Features co-vary but causation direction is uncertain."]

    class PhenomenonExplanation(EmmoInformationEntity):
        label = ["Phenomenon Explanation"]
        comment = ["Expert-provided scientific explanation linking a causal relationship "
                   "detected by counterfactual analysis to a real battery phenomenon. "
                   "The bridge between data-driven XAI and domain physics."]

    class ScientificReference(EmmoInformationEntity):
        label = ["Scientific Reference"]
        comment = ["Published scientific paper, textbook, or standard supporting an explanation."]

    class JournalArticle(ScientificReference):
        label = ["Journal Article"]
        comment = ["Peer-reviewed journal publication."]

    class ConferencePaper(ScientificReference):
        label = ["Conference Paper"]
        comment = ["Conference proceedings paper."]

    class Textbook(ScientificReference):
        label = ["Textbook"]
        comment = ["Published textbook reference."]

    class TechnicalReport(ScientificReference):
        label = ["Technical Report"]
        comment = ["Technical report or white paper."]

    class StandardDocument(ScientificReference):
        label = ["Standard Document"]
        comment = ["Industry or regulatory standard."]

    class ExpertAnnotation(EmmoInformationEntity):
        label = ["Expert Annotation"]
        comment = ["Record of expert validation of a phenomenon explanation."]

    class DomainExpert(EmmoInformationEntity):
        label = ["Domain Expert"]
        comment = ["Battery domain expert who provides or validates explanations."]

    class PhysicalConstraint(EmmoInformationEntity):
        label = ["Physical Constraint"]
        comment = ["Physical law or constraint governing a causal relationship "
                   "(e.g. Nernst equation, Arrhenius law)."]

    class ExplanationChain(EmmoInformationEntity):
        label = ["Explanation Chain"]
        comment = ["Complete provenance chain: CounterfactualExplanation -> CausalRelationship "
                   "-> PhenomenonExplanation -> BatteryPhenomenon -> ScientificReference."]

    # --- Group 5: Actionable Recommendations ---
    class ActionableRecommendation(EmmoInformationEntity):
        label = ["Actionable Recommendation"]
        comment = ["Battery management intervention from CF + phenomenon analysis."]

    class ChargingRecommendation(ActionableRecommendation):
        label = ["Charging Recommendation"]
        comment = ["Recommendation to modify charging protocol."]

    class OperatingRecommendation(ActionableRecommendation):
        label = ["Operating Recommendation"]
        comment = ["Recommendation to modify operating conditions."]

    class MaintenanceRecommendation(ActionableRecommendation):
        label = ["Maintenance Recommendation"]
        comment = ["Recommendation for cell replacement or maintenance."]

    # --- Group 6: Trust & Validation ---
    class ExplanationValidation(EmmoInformationEntity):
        label = ["Explanation Validation"]
        comment = ["Assessment of explanation quality."]

    class ValidationMethod(EmmoInformationEntity):
        label = ["Validation Method"]
        comment = ["Technique for validating explanation correctness."]

    class ValidationResult(EmmoInformationEntity):
        label = ["Validation Result"]
        comment = ["Outcome of validation with quality scores."]

    class TrustMetric(EmmoInformationEntity):
        label = ["Trust Metric"]
        comment = ["Measure of trustworthiness for model or method."]

    class UncertaintyEstimate(EmmoInformationEntity):
        label = ["Uncertainty Estimate"]
        comment = ["Quantification of prediction uncertainty."]

    class AuditTrail(EmmoInformationEntity):
        label = ["Audit Trail"]
        comment = ["Provenance documentation for regulatory compliance."]

    # ========================================================
    # MODULE 4: Object Properties
    # ========================================================

    # Explanations & Generation
    class explains(ObjectProperty):
        domain = [Explanation]
        range = [Prediction]
        label = ["explains"]
        comment = ["An explanation makes a prediction understandable."]

    class explanationGeneratedBy(ObjectProperty):
        domain = [Explanation]
        range = [ExplanationGenerationProcess]
        label = ["generated by (explanation)"]

    class explanationUsesMethod(ObjectProperty):
        domain = [ExplanationGenerationProcess]
        range = [ExplanationMethod]
        label = ["uses method (XAI)"]

    class analyzes(ObjectProperty):
        domain = [ExplanationGenerationProcess]
        range = [MLModel]
        label = ["analyzes"]

    class processesInput(ObjectProperty):
        domain = [ExplanationGenerationProcess]
        range = [Feature | TimeSeriesInput]
        label = ["processes input"]

    class referencesBattery(ObjectProperty):
        domain = [Explanation]
        range = [BatteryCell | AgingTest]
        label = ["references (battery)"]
        comment = ["Links explanation to battery physical context."]

    class linksTo(ObjectProperty):
        domain = [Explanation]
        label = ["links to"]
        comment = ["Links explanation to phenomena. Range set in deferred block."]

    # Feature Importance
    class forFeature(ObjectProperty):
        domain = [FeatureImportance]
        range = [Feature]
        label = ["for feature"]

    class forPrediction(ObjectProperty):
        domain = [LocalFeatureImportance]
        range = [Prediction]
        label = ["for prediction"]

    class forModel(ObjectProperty):
        domain = [GlobalFeatureImportance]
        range = [MLModel]
        label = ["for model"]

    class partOfExplanation(ObjectProperty):
        domain = [FeatureImportance]
        range = [Explanation]
        label = ["part of explanation"]

    class contributesTo(ObjectProperty):
        domain = [FeatureContribution]
        range = [Prediction]
        label = ["contributes to"]

    class tracesToBatteryState(ObjectProperty):
        domain = [FeatureImportance]
        range = [BatteryQuantity | ElectrochemicalPerformanceQuantity]
        label = ["traces to battery state"]
        comment = ["Links important features to battery state quantities."]

    class importanceComputedBy(ObjectProperty):
        domain = [FeatureImportance]
        range = [ImportanceComputationProcess]
        label = ["computed by (importance)"]

    # Counterfactual Explanations
    class explainsQueryInstance(ObjectProperty):
        domain = [CounterfactualExplanation]
        range = [QueryInstance]
        label = ["explains query instance"]

    class hasQueryInstance(ObjectProperty):
        domain = [CounterfactualGenerationProcess]
        range = [QueryInstance]
        label = ["has query instance"]

    class targetsDesiredPrediction(ObjectProperty):
        domain = [CounterfactualExplanation]
        range = [DesiredPrediction]
        label = ["targets desired prediction"]

    class hasDesiredPrediction(ObjectProperty):
        domain = [CounterfactualGenerationProcess]
        range = [DesiredPrediction]
        label = ["has desired prediction"]

    class cfUsesMethod(ObjectProperty):
        domain = [CounterfactualGenerationProcess]
        range = [CounterfactualGenerationMethod]
        label = ["uses method (counterfactual)"]

    class cfProduces(ObjectProperty):
        domain = [CounterfactualGenerationProcess]
        range = [CounterfactualSet]
        label = ["produces (counterfactual set)"]

    class cfContains(ObjectProperty):
        domain = [CounterfactualSet]
        range = [CounterfactualExplanation]
        label = ["contains (counterfactual)"]

    class hasModification(ObjectProperty):
        domain = [CounterfactualExplanation]
        range = [TimeSeriesModification]
        label = ["has modification"]

    class modifiesFeature(ObjectProperty):
        domain = [TimeSeriesModification]
        range = [Feature]
        label = ["modifies feature"]

    class modifiesSignal(ObjectProperty):
        domain = [TimeSeriesModification]
        range = [Signal]
        label = ["modifies signal"]

    class hasBatteryChangeMapping(ObjectProperty):
        domain = [TimeSeriesModification]
        range = [BatteryChangeMapping]
        label = ["has battery change mapping"]

    class mapsToCondition(ObjectProperty):
        domain = [BatteryChangeMapping]
        range = [CyclingProfile | AgingTest]
        label = ["maps to condition"]
        comment = ["Links mapping to battery operating condition change."]

    class mapsToState(ObjectProperty):
        domain = [BatteryChangeMapping]
        range = [BatteryQuantity | ElectrochemicalPerformanceQuantity]
        label = ["maps to state"]
        comment = ["Links mapping to battery state change."]

    class hasCounterfactualProperty(ObjectProperty):
        domain = [CounterfactualExplanation]
        range = [CounterfactualProperty]
        label = ["has property (counterfactual)"]

    class methodEvaluatedBy(ObjectProperty):
        domain = [CounterfactualGenerationMethod]
        range = [CounterfactualMethodMetric]
        label = ["evaluated by"]

    class validatedAgainst(ObjectProperty):
        domain = [CounterfactualExplanation]
        range = [Prediction]
        label = ["validated against"]

    class appliesToModel(ObjectProperty):
        domain = [CounterfactualGenerationMethod]
        range = [MLModel]
        label = ["applies to model"]

    # Object properties supporting realistic-CF classification
    class hasCounterfactualTimeSeries(ObjectProperty):
        domain = [CounterfactualExplanation]
        range = [TimeSeriesInput]
        label = ["has counterfactual time series"]
        comment = ["Links a CF to its own modified TimeSeriesInput "
                   "(the counterfactual signal itself, distinct from the query's signal)."]

    class hasQueryTimeSeries(ObjectProperty):
        domain = [QueryInstance]
        range = [TimeSeriesInput]
        label = ["has query time series"]
        comment = ["Links a QueryInstance to its original TimeSeriesInput "
                   "(the unmodified signal being explained)."]

    class hasMeasurement(ObjectProperty):
        domain = [TimeSeriesInput]
        range = [Measurement]
        label = ["has measurement"]
        comment = ["Links a TimeSeriesInput to one of its per-timestep Measurement individuals."]

    class atTime(ObjectProperty):
        domain = [Measurement]
        range = [TimeInstant]
        label = ["at time"]
        comment = ["Optional wall-clock timestamp of a Measurement "
                   "(complements the integer atTimestep ordering)."]

    class hasCFPropertyThreshold(ObjectProperty):
        domain = [CounterfactualExplanation]
        range = [CFPropertyThreshold]
        label = ["has CF property threshold"]
        comment = ["Links a CF to its user-supplied CFPropertyThreshold bundle."]

    class referencesCellSpecification(ObjectProperty):
        domain = [QueryInstance]
        range = [BatteryCellSpecification]
        label = ["references cell specification"]
        comment = ["Links a QueryInstance to the BatteryCellSpecification whose datasheet "
                   "limits its CFs must respect."]

    # CF-to-Phenomenon Bridge Properties (THE CORE NOVEL PROPERTIES)
    class revealsCausalRelationship(ObjectProperty):
        domain = [CounterfactualExplanation]
        range = [CausalRelationship]
        label = ["reveals causal relationship"]
        comment = ["A CF reveals an underlying causal relationship between features."]

    class hasCauseFeature(ObjectProperty):
        domain = [CausalRelationship]
        range = [Feature | BatteryQuantity | ElectrochemicalPerformanceQuantity]
        label = ["has cause feature"]
        comment = ["Feature/state identified as the cause."]

    class hasEffectFeature(ObjectProperty):
        domain = [CausalRelationship]
        range = [Feature | BatteryQuantity | ElectrochemicalPerformanceQuantity]
        label = ["has effect feature"]
        comment = ["Feature/state identified as the effect."]

    class explainedByPhenomenon(ObjectProperty):
        domain = [CausalRelationship]
        range = [PhenomenonExplanation]
        label = ["explained by phenomenon"]
        comment = ["Expert phenomenon explanation grounding this causal relationship."]

    class invokesPhenomenon(ObjectProperty):
        domain = [PhenomenonExplanation]
        range = [BatteryPhenomenon | ElectrochemicalDegradationPhenomenon]
        label = ["invokes phenomenon"]
        comment = ["Specific battery phenomenon invoked to explain the causal relationship."]

    class invokesModel(ObjectProperty):
        domain = [PhenomenonExplanation]
        range = [ElectrochemicalModel | BatteryEquivalentCircuitModel | BatteryContinuumModel]
        label = ["invokes model"]
        comment = ["Electrochemical model formalizing why the causal relationship holds."]

    class invokesLaw(ObjectProperty):
        domain = [PhenomenonExplanation]
        range = [ElectrochemicalRelation]
        label = ["invokes law"]
        comment = ["Electrochemical law governing the relationship (Nernst, Butler-Volmer)."]

    class supportedByReference(ObjectProperty):
        domain = [PhenomenonExplanation]
        range = [ScientificReference]
        label = ["supported by reference"]
        comment = ["Published scientific evidence supporting explanation."]

    class providedByExpert(ObjectProperty):
        domain = [PhenomenonExplanation]
        range = [DomainExpert]
        label = ["provided by expert"]
        comment = ["Domain expert who provided this explanation."]

    class governedByConstraint(ObjectProperty):
        domain = [PhenomenonExplanation]
        range = [PhysicalConstraint]
        label = ["governed by constraint"]
        comment = ["Physical law/constraint governing the explained relationship."]

    class hasExpertAnnotation(ObjectProperty):
        domain = [PhenomenonExplanation]
        range = [ExpertAnnotation]
        label = ["has expert annotation"]

    # ExplanationChain convenience
    class hasCounterfactualSource(ObjectProperty):
        domain = [ExplanationChain]
        range = [CounterfactualExplanation]
        label = ["has counterfactual source"]

    class hasCausalLink(ObjectProperty):
        domain = [ExplanationChain]
        range = [CausalRelationship]
        label = ["has causal link"]

    class hasPhenomenonLink(ObjectProperty):
        domain = [ExplanationChain]
        range = [PhenomenonExplanation]
        label = ["has phenomenon link"]

    class hasPhenomenonTarget(ObjectProperty):
        domain = [ExplanationChain]
        range = [BatteryPhenomenon | ElectrochemicalDegradationPhenomenon]
        label = ["has phenomenon target"]

    class hasReferenceSupport(ObjectProperty):
        domain = [ExplanationChain]
        range = [ScientificReference]
        label = ["has reference support"]

    # Actionable Recommendations
    class derivedFromCounterfactual(ObjectProperty):
        domain = [ActionableRecommendation]
        range = [CounterfactualExplanation]
        label = ["derived from counterfactual"]

    class derivedFromPhenomenonExplanation(ObjectProperty):
        domain = [ActionableRecommendation]
        range = [PhenomenonExplanation]
        label = ["derived from phenomenon explanation"]
        comment = ["Links recommendation to phenomenon-grounded reasoning."]

    class recommendsConditionChange(ObjectProperty):
        domain = [ActionableRecommendation]
        range = [CyclingProfile | AgingTest]
        label = ["recommends condition change"]

    class targetsBatteryState(ObjectProperty):
        domain = [ActionableRecommendation]
        range = [BatteryQuantity | ElectrochemicalPerformanceQuantity]
        label = ["targets battery state"]

    class mitigatesPhenomenon(ObjectProperty):
        domain = [ActionableRecommendation]
        range = [BatteryPhenomenon | ElectrochemicalDegradationPhenomenon]
        label = ["mitigates phenomenon"]
        comment = ["The phenomenon that the recommendation aims to mitigate."]

    # Trust & Validation
    class validates(ObjectProperty):
        domain = [ExplanationValidation]
        range = [Explanation]
        label = ["validates"]

    class usesValidationMethod(ObjectProperty):
        domain = [ExplanationValidation]
        range = [ValidationMethod]
        label = ["uses validation method"]

    class producesResult(ObjectProperty):
        domain = [ExplanationValidation]
        range = [ValidationResult]
        label = ["produces result"]

    class assessesModelTrust(ObjectProperty):
        domain = [TrustMetric]
        range = [MLModel]
        label = ["assesses model trust"]

    class assessesMethodTrust(ObjectProperty):
        domain = [TrustMetric]
        range = [ExplanationMethod | CounterfactualGenerationMethod]
        label = ["assesses method trust"]

    class quantifiesUncertainty(ObjectProperty):
        domain = [UncertaintyEstimate]
        range = [Prediction]
        label = ["quantifies uncertainty"]

    class auditDocuments(ObjectProperty):
        domain = [AuditTrail]
        range = [Explanation | Prediction | ExplanationGenerationProcess]
        label = ["documents"]

    class explanationVerifiedByExpert(ObjectProperty):
        domain = [Explanation]
        range = [ExpertAnnotation]
        label = ["verified by expert"]

    # ========================================================
    # MODULE 4: Data Properties
    # ========================================================

    # Explanation metadata
    class hasExplanationID(DataProperty):
        domain = [Explanation]
        range = [str]
        label = ["has explanation ID"]

    class hasExplanationType(DataProperty):
        domain = [Explanation]
        range = [str]
        label = ["has explanation type"]
        comment = ["Presentation format: textual, visual, numerical."]

    class hasConfidenceScore(DataProperty):
        domain = [Explanation]
        range = [float]
        label = ["has confidence score"]

    class targetAudience(DataProperty):
        domain = [Explanation]
        range = [str]
        label = ["target audience"]
        comment = ["Intended audience: operator, engineer, researcher."]

    class hasGenerationTime(DataProperty):
        domain = [ExplanationGenerationProcess]
        range = [datetime.datetime]
        label = ["has generation time"]

    class hasComputationTime(DataProperty):
        domain = [ExplanationGenerationProcess]
        range = [float]
        label = ["has computation time"]
        comment = ["Wall-clock time in seconds."]

    # Feature importance
    class hasImportanceValue(DataProperty):
        domain = [FeatureImportance]
        range = [float]
        label = ["has importance value"]

    class hasRank(DataProperty):
        domain = [FeatureImportance]
        range = [int]
        label = ["has rank"]

    class hasContributionDirection(DataProperty):
        domain = [FeatureImportance]
        range = [str]
        label = ["has contribution direction"]
        comment = ["Direction: positive or negative."]

    class hasSHAPValue(DataProperty):
        domain = [LocalFeatureImportance]
        range = [float]
        label = ["has SHAP value"]

    class hasContributionMagnitude(DataProperty):
        domain = [FeatureContribution]
        range = [float]
        label = ["has contribution magnitude"]

    # Counterfactual data properties
    class hasOriginalSequence(DataProperty):
        domain = [TimeSeriesModification]
        range = [str]
        label = ["has original sequence"]

    class hasCounterfactualSequence(DataProperty):
        domain = [TimeSeriesModification]
        range = [str]
        label = ["has counterfactual sequence"]

    class modifiesTimestep(DataProperty):
        domain = [TimeSeriesModification]
        range = [int]
        label = ["modifies timestep"]

    class modifiesChannel(DataProperty):
        domain = [TimeSeriesModification]
        range = [int]
        label = ["modifies channel"]

    class hasTimestepRange(DataProperty):
        domain = [TimeSeriesModification]
        range = [str]
        label = ["has timestep range"]
        comment = ["e.g. 100-200"]

    class hasOriginalClass(DataProperty):
        domain = [CounterfactualExplanation]
        range = [str]
        label = ["has original class"]

    class hasTargetClass(DataProperty):
        domain = [CounterfactualExplanation | DesiredPrediction]
        range = [str]
        label = ["has target class"]

    class hasOriginalValue(DataProperty):
        domain = [CounterfactualExplanation]
        range = [float]
        label = ["has original value"]

    class hasTargetValue(DataProperty):
        domain = [CounterfactualExplanation | DesiredPrediction]
        range = [float]
        label = ["has target value"]

    class hasValueChange(DataProperty):
        domain = [CounterfactualExplanation]
        range = [float]
        label = ["has value change"]

    class hasChangeDirection(DataProperty):
        domain = [CounterfactualExplanation | DesiredPrediction]
        range = [str]
        label = ["has change direction"]
        comment = ["increase or decrease."]

    # CF property scores
    class hasValidityScore(DataProperty):
        domain = [Validity]
        range = [float]
        label = ["has validity score"]

    class hasProximityScore(DataProperty):
        domain = [Proximity]
        range = [float]
        label = ["has proximity score"]

    class hasSparsityScore(DataProperty):
        domain = [Sparsity]
        range = [float]
        label = ["has sparsity score"]

    class hasDiversityScore(DataProperty):
        domain = [Diversity]
        range = [float]
        label = ["has diversity score"]

    class hasPlausibilityScore(DataProperty):
        domain = [Plausibility]
        range = [float]
        label = ["has plausibility score"]

    class hasActionabilityScore(DataProperty):
        domain = [Actionability]
        range = [float]
        label = ["has actionability score"]

    class hasPhysicalConsistencyScore(DataProperty):
        domain = [PhysicalConsistency]
        range = [float]
        label = ["has physical consistency score"]
        comment = ["Does the CF respect known battery physics?"]

    # --- Measurement per-point data properties (for iterating over individual timesteps) ---
    class atTimestep(DataProperty):
        domain = [Measurement]
        range = [int]
        label = ["at timestep"]
        comment = ["Index of this measurement in its parent TimeSeriesInput."]

    class hasMeasurementVoltage(DataProperty):
        domain = [Measurement]
        range = [float]
        label = ["has measurement voltage"]
        comment = ["Voltage at this single timestep (V)."]

    class hasMeasurementCurrent(DataProperty):
        domain = [Measurement]
        range = [float]
        label = ["has measurement current"]
        comment = ["Signed current at this single timestep (A; negative = discharge)."]

    class hasMeasurementTemperature(DataProperty):
        domain = [Measurement]
        range = [float]
        label = ["has measurement temperature"]
        comment = ["Temperature at this single timestep (degC)."]

    # --- TimeSeriesInput aggregate data properties (used by SWRL rules) ---
    class hasMaxVoltage(DataProperty):
        domain = [TimeSeriesInput]
        range = [float]
        label = ["has max voltage"]
        comment = ["Max voltage across all measurements in this TimeSeriesInput (V)."]

    class hasMinVoltage(DataProperty):
        domain = [TimeSeriesInput]
        range = [float]
        label = ["has min voltage"]
        comment = ["Min voltage across all measurements in this TimeSeriesInput (V)."]

    class hasMeanVoltage(DataProperty):
        domain = [TimeSeriesInput]
        range = [float]
        label = ["has mean voltage"]
        comment = ["Mean voltage across all measurements in this TimeSeriesInput (V)."]

    class hasMaxTemperature(DataProperty):
        domain = [TimeSeriesInput]
        range = [float]
        label = ["has max temperature"]
        comment = ["Max temperature across all measurements in this TimeSeriesInput (degC)."]

    class hasMinTemperature(DataProperty):
        domain = [TimeSeriesInput]
        range = [float]
        label = ["has min temperature"]
        comment = ["Min temperature across all measurements in this TimeSeriesInput (degC)."]

    class hasMeanTemperature(DataProperty):
        domain = [TimeSeriesInput]
        range = [float]
        label = ["has mean temperature"]
        comment = ["Mean temperature across all measurements in this TimeSeriesInput (degC)."]

    class hasMaxChargeCurrentInSeries(DataProperty):
        domain = [TimeSeriesInput]
        range = [float]
        label = ["has max charge current in series"]
        comment = ["Max positive (charge-direction) current across this TimeSeriesInput (A)."]

    class hasMaxDischargeCurrent(DataProperty):
        domain = [TimeSeriesInput]
        range = [float]
        label = ["has max discharge current"]
        comment = ["Max absolute magnitude of negative (discharge) current across this TimeSeriesInput (A)."]

    class hasMeanDischargeCurrent(DataProperty):
        domain = [TimeSeriesInput]
        range = [float]
        label = ["has mean discharge current"]
        comment = ["Mean absolute magnitude of negative (discharge) current across this TimeSeriesInput (A)."]

    class hasMeanCurrentSigned(DataProperty):
        domain = [TimeSeriesInput]
        range = [float]
        label = ["has mean current signed"]
        comment = ["Mean of signed current (A): positive = net charge accumulation, "
                   "negative = net discharge. SOC Coulomb-counting proxy."]

    class hasTimeAboveChargeCutoff(DataProperty):
        domain = [TimeSeriesInput]
        range = [int]
        label = ["has time above charge cutoff"]
        comment = ["Count of timesteps where voltage is at or above the cell's charge cutoff "
                   "(proxy for voltage-stress dwell)."]

    # --- CFPropertyThreshold data properties (user-supplied thresholds) ---
    class hasValidityThreshold(DataProperty):
        domain = [CFPropertyThreshold]
        range = [float]
        label = ["has validity threshold"]
        comment = ["Minimum validity score required for the CF to be realistic (pass if score >= threshold)."]

    class hasProximityThreshold(DataProperty):
        domain = [CFPropertyThreshold]
        range = [float]
        label = ["has proximity threshold"]
        comment = ["Maximum proximity score allowed for the CF (pass if score <= threshold)."]

    class hasSparsityThreshold(DataProperty):
        domain = [CFPropertyThreshold]
        range = [float]
        label = ["has sparsity threshold"]
        comment = ["Maximum sparsity score allowed for the CF (pass if score <= threshold)."]

    class hasDiversityThreshold(DataProperty):
        domain = [CFPropertyThreshold]
        range = [float]
        label = ["has diversity threshold"]
        comment = ["Minimum diversity score required (pass if score >= threshold)."]

    class hasPlausibilityThreshold(DataProperty):
        domain = [CFPropertyThreshold]
        range = [float]
        label = ["has plausibility threshold"]
        comment = ["Minimum plausibility score required (pass if score >= threshold)."]

    class hasActionabilityThreshold(DataProperty):
        domain = [CFPropertyThreshold]
        range = [float]
        label = ["has actionability threshold"]
        comment = ["Minimum actionability score required (pass if score >= threshold)."]

    class hasPhysicalConsistencyThreshold(DataProperty):
        domain = [CFPropertyThreshold]
        range = [float]
        label = ["has physical consistency threshold"]
        comment = ["Minimum physical-consistency score required (pass if score >= threshold)."]

    # --- Violation flags (only the `false` value is ever asserted, by SWRL rules) ---
    class isValidityRespected(DataProperty):
        domain = [CounterfactualExplanation]
        range = [bool]
        label = ["is validity respected"]

    class isProximityRespected(DataProperty):
        domain = [CounterfactualExplanation]
        range = [bool]
        label = ["is proximity respected"]

    class isSparsityRespected(DataProperty):
        domain = [CounterfactualExplanation]
        range = [bool]
        label = ["is sparsity respected"]

    class isDiversityRespected(DataProperty):
        domain = [CounterfactualExplanation]
        range = [bool]
        label = ["is diversity respected"]

    class isPlausibilityRespected(DataProperty):
        domain = [CounterfactualExplanation]
        range = [bool]
        label = ["is plausibility respected"]

    class isActionabilityRespected(DataProperty):
        domain = [CounterfactualExplanation]
        range = [bool]
        label = ["is actionability respected"]

    class isPhysicalConsistencyRespected(DataProperty):
        domain = [CounterfactualExplanation]
        range = [bool]
        label = ["is physical consistency respected"]

    class isVoltageUpperLimitRespected(DataProperty):
        domain = [CounterfactualExplanation]
        range = [bool]
        label = ["is voltage upper limit respected"]

    class isVoltageLowerLimitRespected(DataProperty):
        domain = [CounterfactualExplanation]
        range = [bool]
        label = ["is voltage lower limit respected"]

    class isMaxTemperatureRespected(DataProperty):
        domain = [CounterfactualExplanation]
        range = [bool]
        label = ["is max temperature respected"]

    class isMinTemperatureRespected(DataProperty):
        domain = [CounterfactualExplanation]
        range = [bool]
        label = ["is min temperature respected"]

    class isContinuousDischargeCurrentRespected(DataProperty):
        domain = [CounterfactualExplanation]
        range = [bool]
        label = ["is continuous discharge current respected"]

    class isPeakDischargeCurrentRespected(DataProperty):
        domain = [CounterfactualExplanation]
        range = [bool]
        label = ["is peak discharge current respected"]

    class isChargeCurrentLimitRespected(DataProperty):
        domain = [CounterfactualExplanation]
        range = [bool]
        label = ["is charge current limit respected"]

    # SOC physical-law flags
    class isCoulombCountingLawRespected(DataProperty):
        domain = [CounterfactualExplanation]
        range = [bool]
        label = ["is Coulomb-counting law respected"]

    class isOCVSOCEndpointLawRespected(DataProperty):
        domain = [CounterfactualExplanation]
        range = [bool]
        label = ["is OCV-SOC endpoint law respected"]

    # SOH physical-law flags
    class isArrheniusSOHLawRespected(DataProperty):
        domain = [CounterfactualExplanation]
        range = [bool]
        label = ["is Arrhenius SOH law respected"]

    class isChargeCRateSOHLawRespected(DataProperty):
        domain = [CounterfactualExplanation]
        range = [bool]
        label = ["is charge C-rate SOH law respected"]

    class isDischargeCurrentSOHLawRespected(DataProperty):
        domain = [CounterfactualExplanation]
        range = [bool]
        label = ["is discharge-current SOH law respected"]

    class isVoltageStressSOHLawRespected(DataProperty):
        domain = [CounterfactualExplanation]
        range = [bool]
        label = ["is voltage-stress SOH law respected"]

    class isLowTempChargingSOHLawRespected(DataProperty):
        domain = [CounterfactualExplanation]
        range = [bool]
        label = ["is low-temperature charging SOH law respected"]

    class isVoltageWindowSOHLawRespected(DataProperty):
        domain = [CounterfactualExplanation]
        range = [bool]
        label = ["is voltage-window SOH law respected"]

    # --- CF prediction context (gates Family C rules) ---
    class hasPredictedTarget(DataProperty):
        domain = [CounterfactualExplanation]
        range = [str]
        label = ["has predicted target"]
        comment = ["One of SOC, SOH, or EOL. Used by physical-law SWRL rules."]

    # CF method metrics
    class hasSuccessRate(DataProperty):
        domain = [CounterfactualMethodMetric]
        range = [float]
        label = ["has success rate"]

    class hasAvgComputationTime(DataProperty):
        domain = [CounterfactualMethodMetric]
        range = [float]
        label = ["has avg computation time"]

    class hasCoverageScore(DataProperty):
        domain = [CounterfactualMethodMetric]
        range = [float]
        label = ["has coverage score"]

    # Battery change mapping
    class hasMappingConfidence(DataProperty):
        domain = [BatteryChangeMapping]
        range = [float]
        label = ["has mapping confidence"]

    class hasSuggestedValue(DataProperty):
        domain = [BatteryChangeMapping]
        range = [float]
        label = ["has suggested value"]

    class hasCurrentMappingValue(DataProperty):
        domain = [BatteryChangeMapping]
        range = [float]
        label = ["has current value"]

    # Recommendation data properties
    class hasRecommendationDescription(DataProperty):
        domain = [ActionableRecommendation]
        range = [str]
        label = ["has recommendation description"]

    class hasFeasibility(DataProperty):
        domain = [ActionableRecommendation]
        range = [str]
        label = ["has feasibility"]
        comment = ["high, medium, or low."]

    class hasPriority(DataProperty):
        domain = [ActionableRecommendation]
        range = [str]
        label = ["has priority"]

    class hasExpectedImpact(DataProperty):
        domain = [ActionableRecommendation]
        range = [str]
        label = ["has expected impact"]

    # CausalRelationship data properties
    class hasCausalDirection(DataProperty):
        domain = [CausalRelationship]
        range = [str]
        label = ["has causal direction"]
        comment = ["positive (increase cause -> increase effect), negative, or nonlinear."]

    class hasCausalStrength(DataProperty):
        domain = [CausalRelationship]
        range = [float]
        label = ["has causal strength"]
        comment = ["Strength of detected causal relationship (0-1)."]

    class hasCauseFeatureName(DataProperty):
        domain = [CausalRelationship]
        range = [str]
        label = ["has cause feature name"]

    class hasEffectFeatureName(DataProperty):
        domain = [CausalRelationship]
        range = [str]
        label = ["has effect feature name"]

    class hasCausalDescription(DataProperty):
        domain = [CausalRelationship]
        range = [str]
        label = ["has causal description"]
        comment = ["Natural language description of the causal link."]

    class hasDetectionConfidence(DataProperty):
        domain = [CausalRelationship]
        range = [float]
        label = ["has detection confidence"]

    # PhenomenonExplanation data properties
    class hasPhenomenonExplanationText(DataProperty):
        domain = [PhenomenonExplanation]
        range = [str]
        label = ["has phenomenon explanation text"]
        comment = ["Expert narrative explaining why the causal relationship maps to the phenomenon."]

    class hasExplanationConfidence(DataProperty):
        domain = [PhenomenonExplanation]
        range = [float]
        label = ["has explanation confidence"]

    class hasExplanationDate(DataProperty):
        domain = [PhenomenonExplanation]
        range = [datetime.datetime]
        label = ["has explanation date"]

    class hasValidationStatus(DataProperty):
        domain = [PhenomenonExplanation]
        range = [str]
        label = ["has validation status"]
        comment = ["validated, pending, or disputed."]

    class hasChemistrySpecificity(DataProperty):
        domain = [PhenomenonExplanation]
        range = [str]
        label = ["has chemistry specificity"]
        comment = ["Whether explanation is chemistry-specific (NMC, LFP) or general."]

    class hasTemperatureRange(DataProperty):
        domain = [PhenomenonExplanation]
        range = [str]
        label = ["has temperature range"]
        comment = ["Temperature range where explanation holds."]

    class hasSOCRange(DataProperty):
        domain = [PhenomenonExplanation]
        range = [str]
        label = ["has SOC range"]
        comment = ["SOC range where explanation holds."]

    # ScientificReference data properties
    class hasDOI(DataProperty):
        domain = [ScientificReference]
        range = [str]
        label = ["has DOI"]

    class hasAuthors(DataProperty):
        domain = [ScientificReference]
        range = [str]
        label = ["has authors"]

    class hasTitle_ref(DataProperty):
        domain = [ScientificReference]
        range = [str]
        label = ["has title (reference)"]

    class hasJournal(DataProperty):
        domain = [JournalArticle]
        range = [str]
        label = ["has journal"]

    class hasYear(DataProperty):
        domain = [ScientificReference]
        range = [int]
        label = ["has year"]

    class hasPublisher(DataProperty):
        domain = [ScientificReference]
        range = [str]
        label = ["has publisher"]

    class hasAbstract(DataProperty):
        domain = [ScientificReference]
        range = [str]
        label = ["has abstract"]

    # ExpertAnnotation data properties
    class hasAnnotationText(DataProperty):
        domain = [ExpertAnnotation]
        range = [str]
        label = ["has annotation text"]

    class hasAnnotationDate(DataProperty):
        domain = [ExpertAnnotation]
        range = [datetime.datetime]
        label = ["has annotation date"]

    class hasAgreementLevel(DataProperty):
        domain = [ExpertAnnotation]
        range = [str]
        label = ["has agreement level"]
        comment = ["strong_agree, agree, neutral, disagree, strong_disagree."]

    # DomainExpert data properties
    class hasExpertName(DataProperty):
        domain = [DomainExpert]
        range = [str]
        label = ["has expert name"]

    class hasExpertAffiliation(DataProperty):
        domain = [DomainExpert]
        range = [str]
        label = ["has expert affiliation"]

    class hasExpertise(DataProperty):
        domain = [DomainExpert]
        range = [str]
        label = ["has expertise"]
        comment = ["electrochemistry, battery_modeling, degradation, etc."]

    class hasORCID(DataProperty):
        domain = [DomainExpert]
        range = [str]
        label = ["has ORCID"]

    # PhysicalConstraint data properties
    class hasConstraintName(DataProperty):
        domain = [PhysicalConstraint]
        range = [str]
        label = ["has constraint name"]
        comment = ["e.g. Nernst equation, Arrhenius law, Fick's law."]

    class hasConstraintExpression(DataProperty):
        domain = [PhysicalConstraint]
        range = [str]
        label = ["has constraint expression"]
        comment = ["Mathematical expression as text."]

    class hasConstraintDescription(DataProperty):
        domain = [PhysicalConstraint]
        range = [str]
        label = ["has constraint description"]

    # ExplanationChain data properties
    class hasChainDescription(DataProperty):
        domain = [ExplanationChain]
        range = [str]
        label = ["has chain description"]

    class hasChainConfidence(DataProperty):
        domain = [ExplanationChain]
        range = [float]
        label = ["has chain confidence"]
        comment = ["Combined confidence across the full chain."]

    # Trust & Validation data properties
    class hasValidationScore(DataProperty):
        domain = [ValidationResult]
        range = [float]
        label = ["has validation score"]

    class hasConsistencyScore(DataProperty):
        domain = [ValidationResult]
        range = [float]
        label = ["has consistency score"]

    class hasHumanAgreement(DataProperty):
        domain = [ValidationResult]
        range = [float]
        label = ["has human agreement"]

    class hasReliabilityScore(DataProperty):
        domain = [TrustMetric]
        range = [float]
        label = ["has reliability score"]

    class hasRobustnessScore(DataProperty):
        domain = [TrustMetric]
        range = [float]
        label = ["has robustness score"]

    class hasEpistemicUncertainty(DataProperty):
        domain = [UncertaintyEstimate]
        range = [float]
        label = ["has epistemic uncertainty"]
        comment = ["Reducible uncertainty."]

    class hasAleatoricUncertainty(DataProperty):
        domain = [UncertaintyEstimate]
        range = [float]
        label = ["has aleatoric uncertainty"]
        comment = ["Irreducible uncertainty."]

    class hasAuditTimestamp(DataProperty):
        domain = [AuditTrail]
        range = [datetime.datetime]
        label = ["has audit timestamp"]

# ============================================================
# isDefinedBy annotations for upper ontology stubs
# ============================================================
with onto:
    class isDefinedBy(AnnotationProperty):
        namespace = onto

    # EMMO stubs
    EmmoMaterial.isDefinedBy.append("http://emmo.info/emmo#EMMO_4207e895_8b83_4318_996a_72cfb32acd94")
    EmmoProcess.isDefinedBy.append("http://emmo.info/emmo#EMMO_43e9a05d_98af_41b4_92f6_00f79a09bfce")
    EmmoQuantity.isDefinedBy.append("http://emmo.info/emmo#EMMO_b081b346_7bf6_47ec_b366_2aef7de266f0")
    EmmoInformationEntity.isDefinedBy.append("http://emmo.info/emmo#EMMO_0f795e3e_c602_4577_9a43_a5a1820dc15e")
    EmmoDevice.isDefinedBy.append("http://emmo.info/emmo#EMMO_494b372c_cfdf_47d3_a4de_5e037c540de8")
    EmmoPhysicalPhenomenon.isDefinedBy.append("http://emmo.info/emmo#EMMO_38b579de_4331_40e0_803e_396392cc77ac")

    # Electrochemistry domain stubs
    ElectrochemicalDevice.isDefinedBy.append(ECHEM_IRI + "ElectrochemicalDevice")
    Electrode.isDefinedBy.append(ECHEM_IRI + "Electrode")
    Electrolyte.isDefinedBy.append(ECHEM_IRI + "Electrolyte")
    ActiveMaterial.isDefinedBy.append(ECHEM_IRI + "ActiveMaterial")
    Separator.isDefinedBy.append(ECHEM_IRI + "Separator")
    CurrentCollector.isDefinedBy.append(ECHEM_IRI + "CurrentCollector")
    ElectrochemicalPhenomenon.isDefinedBy.append(ECHEM_IRI + "ElectrochemicalPhenomenon")
    ElectrochemicalDegradationPhenomenon.isDefinedBy.append(ECHEM_IRI + "ElectrochemicalDegradationPhenomenon")
    SolidElectrolyteInterphase.isDefinedBy.append(ECHEM_IRI + "SolidElectrolyteInterphase")
    NernstEquation.isDefinedBy.append(ECHEM_IRI + "NernstEquation")
    ButlerVolmerEquation.isDefinedBy.append(ECHEM_IRI + "ButlerVolmerEquation")

    # BattINFO stubs
    Battery.isDefinedBy.append(BATTERY_IRI + "Battery")
    BatteryCell.isDefinedBy.append(BATTERY_IRI + "BatteryCell")
    BatteryPack.isDefinedBy.append(BATTERY_IRI + "BatteryPack")
    BatteryModule.isDefinedBy.append(BATTERY_IRI + "BatteryModule")
    LithiumIonBattery.isDefinedBy.append(BATTERY_IRI + "LithiumIonBattery")
    BatteryPhenomenon.isDefinedBy.append(BATTERY_IRI + "BatteryPhenomenon")
    StateOfCharge.isDefinedBy.append(BATTERY_IRI + "StateOfCharge")
    BatteryEquivalentCircuitModel.isDefinedBy.append(BATTERY_IRI + "BatteryEquivalentCircuitModel")
    P2DModel.isDefinedBy.append(BATTERY_IRI + "P2DModel")

    # SOSA stubs
    SosaSensor.isDefinedBy.append(SOSA_IRI + "Sensor")
    SosaObservation.isDefinedBy.append(SOSA_IRI + "Observation")
    SosaObservableProperty.isDefinedBy.append(SOSA_IRI + "ObservableProperty")
    SosaProcedure.isDefinedBy.append(SOSA_IRI + "Procedure")
    SosaResult.isDefinedBy.append(SOSA_IRI + "Result")

# ============================================================
# Deferred Fixes: cross-module ranges, inverses, disjointness
# ============================================================
with onto:

    # -- Deferred range assignments --
    predictsBatteryState.range = [BatteryQuantity | ElectrochemicalPerformanceQuantity]
    linksTo.range = [BatteryPhenomenon | ElectrochemicalDegradationPhenomenon | DegradationConsequence]

    # -- P13 Fix: Inverse properties --
    class isModuleOf(ObjectProperty):
        domain = [BatteryModule]
        range = [BatteryPack]
        inverse_property = hasModule
        label = ["is module of"]

    class isCellOf(ObjectProperty):
        domain = [BatteryCell]
        range = [BatteryModule]
        inverse_property = hasCell
        label = ["is cell of"]

    class explainedBy(ObjectProperty):
        domain = [Prediction]
        range = [Explanation]
        inverse_property = explains
        label = ["explained by"]

    class labelOfInstance(ObjectProperty):
        domain = [Label]
        range = [DataInstance]
        inverse_property = hasLabel
        label = ["is label of"]

    class featureOfInstance(ObjectProperty):
        domain = [Feature]
        range = [DataInstance]
        inverse_property = hasMLFeature
        label = ["is ML feature of"]

    class instanceOfDataset(ObjectProperty):
        domain = [DataInstance]
        range = [Dataset]
        inverse_property = contains
        label = ["is instance of dataset"]

    class datasetOfModel(ObjectProperty):
        domain = [Dataset]
        range = [MLModel]
        inverse_property = trainedOn
        label = ["is training data for"]

    class modelProducesPrediction(ObjectProperty):
        domain = [MLModel]
        range = [Prediction]
        inverse_property = predictionProducedBy
        label = ["model produces prediction"]

    class signalExtractedFeature(ObjectProperty):
        domain = [Signal]
        range = [Feature]
        inverse_property = extractedFrom
        label = ["has extracted feature"]

    class processProducesFeature(ObjectProperty):
        domain = [FeatureExtractionProcess]
        range = [Feature]
        inverse_property = extractedBy
        label = ["extraction produces feature"]

    class observationHasSignal(ObjectProperty):
        domain = [SosaObservation]
        range = [Signal]
        inverse_property = resultOf
        label = ["observation has signal"]

    class consequenceOf(ObjectProperty):
        domain = [DegradationConsequence]
        range = [BatteryPhenomenon | ElectrochemicalDegradationPhenomenon]
        inverse_property = hasConsequence
        label = ["consequence of"]

    class causalRelationshipRevealedBy(ObjectProperty):
        domain = [CausalRelationship]
        range = [CounterfactualExplanation]
        inverse_property = revealsCausalRelationship
        label = ["revealed by"]

    class groundsCausalRelationship(ObjectProperty):
        domain = [PhenomenonExplanation]
        range = [CausalRelationship]
        inverse_property = explainedByPhenomenon
        label = ["grounds causal relationship"]

    class phenomenonInvokedBy(ObjectProperty):
        domain = [BatteryPhenomenon | ElectrochemicalDegradationPhenomenon]
        range = [PhenomenonExplanation]
        inverse_property = invokesPhenomenon
        label = ["invoked by explanation"]

    class referenceSupports(ObjectProperty):
        domain = [ScientificReference]
        range = [PhenomenonExplanation]
        inverse_property = supportedByReference
        label = ["supports explanation"]

    class modificationOfCF(ObjectProperty):
        domain = [TimeSeriesModification]
        range = [CounterfactualExplanation]
        inverse_property = hasModification
        label = ["modification of counterfactual"]

    class cfFromSet(ObjectProperty):
        domain = [CounterfactualExplanation]
        range = [CounterfactualSet]
        inverse_property = cfContains
        label = ["belongs to counterfactual set"]

    class validationOfExplanation(ObjectProperty):
        domain = [Explanation]
        range = [ExplanationValidation]
        inverse_property = validates
        label = ["has validation"]

    class importanceOfFeature(ObjectProperty):
        domain = [Feature]
        range = [FeatureImportance]
        inverse_property = forFeature
        label = ["has importance score"]

    # -- P24 Fix: Transitive and irreflexive --
    leadsTo.is_a.append(IrreflexiveProperty)
    leadsTo.is_a.append(TransitiveProperty)
    supersedes.is_a.append(IrreflexiveProperty)
    supersedes.is_a.append(AsymmetricProperty)

    # -- P10 Fix: Disjointness axioms --
    # Cell form factors
    AllDisjoint([CylindricalBattery, PrismaticBattery, PouchCell, CoinCell])

    # Electrode polarity
    AllDisjoint([PositiveElectrode, NegativeElectrode])

    # Electrolyte types
    AllDisjoint([LiquidElectrolyte, SolidElectrolyte])

    # Phenomenon taxonomy (top level)
    AllDisjoint([ElectrochemicalBatteryPhenomenon, ThermalBatteryPhenomenon,
                 MechanicalBatteryPhenomenon, ElectricalBatteryPhenomenon])

    # Degradation modes
    AllDisjoint([LossOfLithiumInventory, LossOfActiveMaterialAnode,
                 LossOfActiveMaterialCathode, ConductivityLoss])

    # ML model subtypes
    AllDisjoint([ClassificationModel, RegressionModel, AnomalyDetectionModel])
    AllDisjoint([SOCEstimationModel, SOHEstimationModel, RULPredictionModel])

    # Prediction subtypes
    AllDisjoint([SOCPrediction, SOHPrediction, RULPrediction])

    # Signal subtypes
    AllDisjoint([RawSignal, ProcessedSignal])

    # Feature domain subtypes
    AllDisjoint([TimeDomainFeature, FrequencyDomainFeature, ImpedanceFeature,
                 IncrementalCapacityFeature, DifferentialVoltageFeature])

    # Explanation scope
    AllDisjoint([LocalExplanation, GlobalExplanation])

    # CF generation methods
    AllDisjoint([ProximityBasedMethod, GradientBasedMethod, OptimizationBasedMethod,
                 GeneticBasedMethod, ReinforcementLearningMethod])

    # CF properties
    AllDisjoint([Validity, Proximity, Sparsity, Diversity,
                 Plausibility, Actionability, PhysicalConsistency])

    # Causal relationship types
    AllDisjoint([DirectCausalRelationship, IndirectCausalRelationship, CorrelationalRelationship])

    # Scientific reference types
    AllDisjoint([JournalArticle, ConferencePaper, Textbook, TechnicalReport, StandardDocument])

    # Label subtypes
    AllDisjoint([SOCLabel, SOHLabel, RULLabel])

    # Counterfactual realism classification (terminal polarity)
    AllDisjoint([RealisticCounterfactual, UnrealisticCounterfactual])

    # -- Functional properties for CF / time-series / threshold bundle --
    hasCounterfactualTimeSeries.is_a.append(FunctionalProperty)
    hasQueryTimeSeries.is_a.append(FunctionalProperty)
    hasCFPropertyThreshold.is_a.append(FunctionalProperty)
    referencesCellSpecification.is_a.append(FunctionalProperty)

# ============================================================
# Named individuals: causal-relation singletons (Family D)
# ============================================================
# One DirectCausalRelationship individual per mechanism encoded by the
# Family C rules, pre-wired through a PhenomenonExplanation to the
# corresponding electrochemical phenomenon / model / law. Family D
# SWRL rules below assign these individuals to a CF via
# revealsCausalRelationship when the CF's aggregates move in the
# causally-consistent direction.
with onto:

    # ---- Phenomenon instances (concrete instances of phenomenon classes) ----
    Phenomenon_OCV_SOC                = OCV_SOC_Relationship("Phenomenon_OCV_SOC")
    Phenomenon_ChargeTransferKinetics = ChargeTransferKinetics("Phenomenon_ChargeTransferKinetics")
    Phenomenon_AcceleratedSEIGrowth   = AcceleratedSEIGrowth("Phenomenon_AcceleratedSEIGrowth")
    Phenomenon_LithiumPlating         = LithiumPlating("Phenomenon_LithiumPlating")
    Phenomenon_ParticleCracking       = ElectrodeParticleCracking("Phenomenon_ParticleCracking")
    Phenomenon_SEIGrowth              = SEI_Growth("Phenomenon_SEIGrowth")
    Phenomenon_LowTempDegradation     = LowTemperatureDegradation("Phenomenon_LowTempDegradation")
    Phenomenon_CapacityFade           = CapacityFade("Phenomenon_CapacityFade")

    # ---- Model / law instances ----
    Model_OCVCurve        = OCVCurve("Model_OCVCurve")
    Model_ArrheniusModel  = ArrheniusModel("Model_ArrheniusModel")
    Law_NernstEquation    = NernstEquation("Law_NernstEquation")
    Law_ButlerVolmer      = ButlerVolmerEquation("Law_ButlerVolmer")

    # ---- Feature / Quantity instances (cause/effect anchors) ----
    Feature_MaxVoltage                 = Feature("Feature_MaxVoltage")
    Feature_MeanCurrentSigned          = Feature("Feature_MeanCurrentSigned")
    Feature_MaxChargeCurrentInSeries   = Feature("Feature_MaxChargeCurrentInSeries")
    Feature_MeanDischargeCurrent       = Feature("Feature_MeanDischargeCurrent")
    Feature_MeanTemperature            = Feature("Feature_MeanTemperature")
    Feature_MinTemperature             = Feature("Feature_MinTemperature")
    Feature_TimeAboveChargeCutoff      = Feature("Feature_TimeAboveChargeCutoff")
    Feature_VoltageWindow              = Feature("Feature_VoltageWindow")

    Quantity_StateOfCharge = StateOfCharge("Quantity_StateOfCharge")
    Quantity_StateOfHealth = StateOfHealth("Quantity_StateOfHealth")

    # ---- PhenomenonExplanation instances ----
    Explanation_OCVSOC = PhenomenonExplanation("Explanation_OCVSOC")
    Explanation_OCVSOC.invokesPhenomenon = [Phenomenon_OCV_SOC]
    Explanation_OCVSOC.invokesModel      = [Model_OCVCurve]
    Explanation_OCVSOC.invokesLaw        = [Law_NernstEquation]

    Explanation_CoulombCounting = PhenomenonExplanation("Explanation_CoulombCounting")
    Explanation_CoulombCounting.invokesPhenomenon = [Phenomenon_ChargeTransferKinetics]
    Explanation_CoulombCounting.invokesLaw        = [Law_ButlerVolmer]

    Explanation_ArrheniusAging = PhenomenonExplanation("Explanation_ArrheniusAging")
    Explanation_ArrheniusAging.invokesPhenomenon = [Phenomenon_AcceleratedSEIGrowth]
    Explanation_ArrheniusAging.invokesModel      = [Model_ArrheniusModel]

    Explanation_ChargeCRatePlating = PhenomenonExplanation("Explanation_ChargeCRatePlating")
    Explanation_ChargeCRatePlating.invokesPhenomenon = [Phenomenon_LithiumPlating]

    Explanation_DischargeStress = PhenomenonExplanation("Explanation_DischargeStress")
    Explanation_DischargeStress.invokesPhenomenon = [Phenomenon_ParticleCracking]

    Explanation_VoltageStressSEI = PhenomenonExplanation("Explanation_VoltageStressSEI")
    Explanation_VoltageStressSEI.invokesPhenomenon = [Phenomenon_SEIGrowth]

    Explanation_LowTempPlating = PhenomenonExplanation("Explanation_LowTempPlating")
    Explanation_LowTempPlating.invokesPhenomenon = [Phenomenon_LowTempDegradation,
                                                    Phenomenon_LithiumPlating]

    Explanation_DODAging = PhenomenonExplanation("Explanation_DODAging")
    Explanation_DODAging.invokesPhenomenon = [Phenomenon_CapacityFade]

    # ---- DirectCausalRelationship instances ----
    Relation_OCVSOCEndpoint = DirectCausalRelationship("Relation_OCVSOCEndpoint")
    Relation_OCVSOCEndpoint.hasCauseFeature       = [Feature_MaxVoltage]
    Relation_OCVSOCEndpoint.hasEffectFeature      = [Quantity_StateOfCharge]
    Relation_OCVSOCEndpoint.explainedByPhenomenon = [Explanation_OCVSOC]

    Relation_CoulombCounting = DirectCausalRelationship("Relation_CoulombCounting")
    Relation_CoulombCounting.hasCauseFeature       = [Feature_MeanCurrentSigned]
    Relation_CoulombCounting.hasEffectFeature      = [Quantity_StateOfCharge]
    Relation_CoulombCounting.explainedByPhenomenon = [Explanation_CoulombCounting]

    Relation_ArrheniusAging = DirectCausalRelationship("Relation_ArrheniusAging")
    Relation_ArrheniusAging.hasCauseFeature       = [Feature_MeanTemperature]
    Relation_ArrheniusAging.hasEffectFeature      = [Quantity_StateOfHealth]
    Relation_ArrheniusAging.explainedByPhenomenon = [Explanation_ArrheniusAging]

    Relation_ChargeCRatePlating = DirectCausalRelationship("Relation_ChargeCRatePlating")
    Relation_ChargeCRatePlating.hasCauseFeature       = [Feature_MaxChargeCurrentInSeries]
    Relation_ChargeCRatePlating.hasEffectFeature      = [Quantity_StateOfHealth]
    Relation_ChargeCRatePlating.explainedByPhenomenon = [Explanation_ChargeCRatePlating]

    Relation_DischargeStress = DirectCausalRelationship("Relation_DischargeStress")
    Relation_DischargeStress.hasCauseFeature       = [Feature_MeanDischargeCurrent]
    Relation_DischargeStress.hasEffectFeature      = [Quantity_StateOfHealth]
    Relation_DischargeStress.explainedByPhenomenon = [Explanation_DischargeStress]

    Relation_VoltageStressSEI = DirectCausalRelationship("Relation_VoltageStressSEI")
    Relation_VoltageStressSEI.hasCauseFeature       = [Feature_TimeAboveChargeCutoff]
    Relation_VoltageStressSEI.hasEffectFeature      = [Quantity_StateOfHealth]
    Relation_VoltageStressSEI.explainedByPhenomenon = [Explanation_VoltageStressSEI]

    Relation_LowTempPlating = DirectCausalRelationship("Relation_LowTempPlating")
    Relation_LowTempPlating.hasCauseFeature       = [Feature_MinTemperature]
    Relation_LowTempPlating.hasEffectFeature      = [Quantity_StateOfHealth]
    Relation_LowTempPlating.explainedByPhenomenon = [Explanation_LowTempPlating]

    Relation_DODAging = DirectCausalRelationship("Relation_DODAging")
    Relation_DODAging.hasCauseFeature       = [Feature_VoltageWindow]
    Relation_DODAging.hasEffectFeature      = [Quantity_StateOfHealth]
    Relation_DODAging.explainedByPhenomenon = [Explanation_DODAging]


# ============================================================
# SWRL rules: CF realism classification
# ============================================================
# Rules fire on individuals created by ontology_injector.inject_cf(...).
# Aggregation of *Unrealistic* subclasses is via OWL subclass inference
# (Pellet). Tagging as *Realistic* is a Python post-reasoner pass that
# runs in ontology_injector.run_reasoner_and_tag_realistic.
with onto:

    # ---------- Family A: CF property thresholds (R1) ----------
    # Five rules — one per CF property the framework computes:
    #   Validity, Proximity, Sparsity, Actionability, Plausibility.
    # Polarity differs by property:
    #   - validity / actionability / plausibility  (higher-is-better):
    #       fail if score < threshold.
    #   - proximity / sparsity                     (lower-is-better):
    #       fail if score > threshold.

    rule_a_validity = Imp()
    rule_a_validity.set_as_rule(
        "CounterfactualExplanation(?cf) ^ "
        "hasCounterfactualProperty(?cf, ?p) ^ Validity(?p) ^ "
        "hasValidityScore(?p, ?v) ^ "
        "hasCFPropertyThreshold(?cf, ?t) ^ "
        "hasValidityThreshold(?t, ?th) ^ "
        "lessThan(?v, ?th) "
        "-> isValidityRespected(?cf, false) ^ NotRespectingCFProperties(?cf)"
    )

    rule_a_proximity = Imp()
    rule_a_proximity.set_as_rule(
        "CounterfactualExplanation(?cf) ^ "
        "hasCounterfactualProperty(?cf, ?p) ^ Proximity(?p) ^ "
        "hasProximityScore(?p, ?v) ^ "
        "hasCFPropertyThreshold(?cf, ?t) ^ "
        "hasProximityThreshold(?t, ?th) ^ "
        "greaterThan(?v, ?th) "
        "-> isProximityRespected(?cf, false) ^ NotRespectingCFProperties(?cf)"
    )

    rule_a_sparsity = Imp()
    rule_a_sparsity.set_as_rule(
        "CounterfactualExplanation(?cf) ^ "
        "hasCounterfactualProperty(?cf, ?p) ^ Sparsity(?p) ^ "
        "hasSparsityScore(?p, ?v) ^ "
        "hasCFPropertyThreshold(?cf, ?t) ^ "
        "hasSparsityThreshold(?t, ?th) ^ "
        "greaterThan(?v, ?th) "
        "-> isSparsityRespected(?cf, false) ^ NotRespectingCFProperties(?cf)"
    )

    rule_a_actionability = Imp()
    rule_a_actionability.set_as_rule(
        "CounterfactualExplanation(?cf) ^ "
        "hasCounterfactualProperty(?cf, ?p) ^ Actionability(?p) ^ "
        "hasActionabilityScore(?p, ?v) ^ "
        "hasCFPropertyThreshold(?cf, ?t) ^ "
        "hasActionabilityThreshold(?t, ?th) ^ "
        "lessThan(?v, ?th) "
        "-> isActionabilityRespected(?cf, false) ^ NotRespectingCFProperties(?cf)"
    )

    rule_a_plausibility = Imp()
    rule_a_plausibility.set_as_rule(
        "CounterfactualExplanation(?cf) ^ "
        "hasCounterfactualProperty(?cf, ?p) ^ Plausibility(?p) ^ "
        "hasPlausibilityScore(?p, ?v) ^ "
        "hasCFPropertyThreshold(?cf, ?t) ^ "
        "hasPlausibilityThreshold(?t, ?th) ^ "
        "lessThan(?v, ?th) "
        "-> isPlausibilityRespected(?cf, false) ^ NotRespectingCFProperties(?cf)"
    )

    # ---------- Family B: datasheet limits (R2) ----------
    # Shared preamble: CF -> its TimeSeriesInput aggregates; CF -> query ->
    # BatteryCellSpecification datasheet limits.

    rule_b_voltage_upper = Imp()
    rule_b_voltage_upper.set_as_rule(
        "CounterfactualExplanation(?cf) ^ "
        "hasCounterfactualTimeSeries(?cf, ?cfts) ^ "
        "explainsQueryInstance(?cf, ?qi) ^ "
        "referencesCellSpecification(?qi, ?spec) ^ "
        "hasChargeCutoffVoltage(?spec, ?vmax) ^ "
        "hasMaxVoltage(?cfts, ?vcf) ^ "
        "greaterThan(?vcf, ?vmax) "
        "-> isVoltageUpperLimitRespected(?cf, false) ^ NotConformToDatasheet(?cf)"
    )

    rule_b_voltage_lower = Imp()
    rule_b_voltage_lower.set_as_rule(
        "CounterfactualExplanation(?cf) ^ "
        "hasCounterfactualTimeSeries(?cf, ?cfts) ^ "
        "explainsQueryInstance(?cf, ?qi) ^ "
        "referencesCellSpecification(?qi, ?spec) ^ "
        "hasDischargeCutoffVoltage(?spec, ?vmin) ^ "
        "hasMinVoltage(?cfts, ?vcf) ^ "
        "lessThan(?vcf, ?vmin) "
        "-> isVoltageLowerLimitRespected(?cf, false) ^ NotConformToDatasheet(?cf)"
    )

    rule_b_temp_max = Imp()
    rule_b_temp_max.set_as_rule(
        "CounterfactualExplanation(?cf) ^ "
        "hasCounterfactualTimeSeries(?cf, ?cfts) ^ "
        "explainsQueryInstance(?cf, ?qi) ^ "
        "referencesCellSpecification(?qi, ?spec) ^ "
        "hasMaxOperatingTemperature(?spec, ?tmax) ^ "
        "hasMaxTemperature(?cfts, ?tcf) ^ "
        "greaterThan(?tcf, ?tmax) "
        "-> isMaxTemperatureRespected(?cf, false) ^ NotConformToDatasheet(?cf)"
    )

    rule_b_temp_min = Imp()
    rule_b_temp_min.set_as_rule(
        "CounterfactualExplanation(?cf) ^ "
        "hasCounterfactualTimeSeries(?cf, ?cfts) ^ "
        "explainsQueryInstance(?cf, ?qi) ^ "
        "referencesCellSpecification(?qi, ?spec) ^ "
        "hasMinOperatingTemperature(?spec, ?tmin) ^ "
        "hasMinTemperature(?cfts, ?tcf) ^ "
        "lessThan(?tcf, ?tmin) "
        "-> isMinTemperatureRespected(?cf, false) ^ NotConformToDatasheet(?cf)"
    )

    rule_b_current_continuous = Imp()
    rule_b_current_continuous.set_as_rule(
        "CounterfactualExplanation(?cf) ^ "
        "hasCounterfactualTimeSeries(?cf, ?cfts) ^ "
        "explainsQueryInstance(?cf, ?qi) ^ "
        "referencesCellSpecification(?qi, ?spec) ^ "
        "hasMaxContinuousCurrent(?spec, ?imax) ^ "
        "hasMeanDischargeCurrent(?cfts, ?icf) ^ "
        "greaterThan(?icf, ?imax) "
        "-> isContinuousDischargeCurrentRespected(?cf, false) ^ NotConformToDatasheet(?cf)"
    )

    rule_b_current_peak = Imp()
    rule_b_current_peak.set_as_rule(
        "CounterfactualExplanation(?cf) ^ "
        "hasCounterfactualTimeSeries(?cf, ?cfts) ^ "
        "explainsQueryInstance(?cf, ?qi) ^ "
        "referencesCellSpecification(?qi, ?spec) ^ "
        "hasMaxPeakDischargeCurrent(?spec, ?ipeak) ^ "
        "hasMaxDischargeCurrent(?cfts, ?icf) ^ "
        "greaterThan(?icf, ?ipeak) "
        "-> isPeakDischargeCurrentRespected(?cf, false) ^ NotConformToDatasheet(?cf)"
    )

    rule_b_current_charge = Imp()
    rule_b_current_charge.set_as_rule(
        "CounterfactualExplanation(?cf) ^ "
        "hasCounterfactualTimeSeries(?cf, ?cfts) ^ "
        "explainsQueryInstance(?cf, ?qi) ^ "
        "referencesCellSpecification(?qi, ?spec) ^ "
        "hasMaxChargeCurrent(?spec, ?imax) ^ "
        "hasMaxChargeCurrentInSeries(?cfts, ?icf) ^ "
        "greaterThan(?icf, ?imax) "
        "-> isChargeCurrentLimitRespected(?cf, false) ^ NotConformToDatasheet(?cf)"
    )

    # ---------- Family C: physical laws (R3) ----------
    # Prediction direction inferred via swrlb on hasOriginalValue /
    # hasTargetValue; target kind gated by hasPredictedTarget string.
    #
    # Tolerance bands: each rule fires only when the CF aggregate moves
    # against the physical direction by more than a small noise band, so
    # generator jitter (sub-degree, sub-mA, sub-mV) doesn't blanket-reject
    # otherwise-valid candidates. Bands are encoded via swrlb:subtract +
    # swrlb:greaterThan: the rule fires iff (cf_value - query_value) > band.

    # ---- SOC laws ----------------------------------------------------
    # C1 — Coulomb counting (signed mean current is the SOC driver).
    # SOC ↑ requires net positive (charge) current; SOC ↓ requires net
    # negative (discharge). hasMeanCurrentSigned aggregates this.
    rule_c_coulomb_soc_up = Imp()
    rule_c_coulomb_soc_up.set_as_rule(
        "CounterfactualExplanation(?cf) ^ "
        "hasPredictedTarget(?cf, \"SOC\") ^ "
        "hasOriginalValue(?cf, ?orig) ^ hasTargetValue(?cf, ?target) ^ "
        "greaterThan(?target, ?orig) ^ "
        "hasCounterfactualTimeSeries(?cf, ?cfts) ^ hasMeanCurrentSigned(?cfts, ?icf) ^ "
        "explainsQueryInstance(?cf, ?qi) ^ "
        "hasQueryTimeSeries(?qi, ?qts) ^ hasMeanCurrentSigned(?qts, ?iq) ^ "
        "subtract(?diff, ?iq, ?icf) ^ greaterThan(?diff, 2) "
        "-> isCoulombCountingLawRespected(?cf, false) ^ ViolatesPhysicalLaw(?cf)"
    )

    rule_c_coulomb_soc_down = Imp()
    rule_c_coulomb_soc_down.set_as_rule(
        "CounterfactualExplanation(?cf) ^ "
        "hasPredictedTarget(?cf, \"SOC\") ^ "
        "hasOriginalValue(?cf, ?orig) ^ hasTargetValue(?cf, ?target) ^ "
        "lessThan(?target, ?orig) ^ "
        "hasCounterfactualTimeSeries(?cf, ?cfts) ^ hasMeanCurrentSigned(?cfts, ?icf) ^ "
        "explainsQueryInstance(?cf, ?qi) ^ "
        "hasQueryTimeSeries(?qi, ?qts) ^ hasMeanCurrentSigned(?qts, ?iq) ^ "
        "subtract(?diff, ?icf, ?iq) ^ greaterThan(?diff, 2) "
        "-> isCoulombCountingLawRespected(?cf, false) ^ ViolatesPhysicalLaw(?cf)"
    )

    # C2 — OCV-SOC endpoint law: max-voltage proxy. Mean voltage is a
    # poor SOC indicator on LFP because of the flat OCV plateau, so we
    # compare end-of-charge max V instead.
    rule_c_ocv_endpoint_soc_up = Imp()
    rule_c_ocv_endpoint_soc_up.set_as_rule(
        "CounterfactualExplanation(?cf) ^ "
        "hasPredictedTarget(?cf, \"SOC\") ^ "
        "hasOriginalValue(?cf, ?orig) ^ hasTargetValue(?cf, ?target) ^ "
        "greaterThan(?target, ?orig) ^ "
        "hasCounterfactualTimeSeries(?cf, ?cfts) ^ hasMaxVoltage(?cfts, ?vcf) ^ "
        "explainsQueryInstance(?cf, ?qi) ^ "
        "hasQueryTimeSeries(?qi, ?qts) ^ hasMaxVoltage(?qts, ?vq) ^ "
        "subtract(?diff, ?vq, ?vcf) ^ greaterThan(?diff, 0.05) "
        "-> isOCVSOCEndpointLawRespected(?cf, false) ^ ViolatesPhysicalLaw(?cf)"
    )

    rule_c_ocv_endpoint_soc_down = Imp()
    rule_c_ocv_endpoint_soc_down.set_as_rule(
        "CounterfactualExplanation(?cf) ^ "
        "hasPredictedTarget(?cf, \"SOC\") ^ "
        "hasOriginalValue(?cf, ?orig) ^ hasTargetValue(?cf, ?target) ^ "
        "lessThan(?target, ?orig) ^ "
        "hasCounterfactualTimeSeries(?cf, ?cfts) ^ hasMaxVoltage(?cfts, ?vcf) ^ "
        "explainsQueryInstance(?cf, ?qi) ^ "
        "hasQueryTimeSeries(?qi, ?qts) ^ hasMaxVoltage(?qts, ?vq) ^ "
        "subtract(?diff, ?vcf, ?vq) ^ greaterThan(?diff, 0.07) "
        "-> isOCVSOCEndpointLawRespected(?cf, false) ^ ViolatesPhysicalLaw(?cf)"
    )

    # ---- SOH laws ----------------------------------------------------
    # All SOH rules gate on target SOH > original SOH: a CF asking for
    # better health must not crank up an aging-driving stress factor.

    # C3 — Arrhenius mean-temperature law (calendar + cycle aging
    # rate ∝ exp(-Ea/RT) → strictly monotone in T).
    rule_c_arrhenius_soh = Imp()
    rule_c_arrhenius_soh.set_as_rule(
        "CounterfactualExplanation(?cf) ^ "
        "hasPredictedTarget(?cf, \"SOH\") ^ "
        "hasOriginalValue(?cf, ?orig) ^ hasTargetValue(?cf, ?target) ^ "
        "greaterThan(?target, ?orig) ^ "
        "hasCounterfactualTimeSeries(?cf, ?cfts) ^ hasMeanTemperature(?cfts, ?tcf) ^ "
        "explainsQueryInstance(?cf, ?qi) ^ "
        "hasQueryTimeSeries(?qi, ?qts) ^ hasMeanTemperature(?qts, ?tq) ^ "
        "subtract(?diff, ?tcf, ?tq) ^ greaterThan(?diff,5) "
        "-> isArrheniusSOHLawRespected(?cf, false) ^ ViolatesPhysicalLaw(?cf)"
    )

    # C4 — Charge C-rate law (high peak charge current → lithium
    # plating on the graphite anode → permanent capacity loss).
    rule_c_charge_crate_soh = Imp()
    rule_c_charge_crate_soh.set_as_rule(
        "CounterfactualExplanation(?cf) ^ "
        "hasPredictedTarget(?cf, \"SOH\") ^ "
        "hasOriginalValue(?cf, ?orig) ^ hasTargetValue(?cf, ?target) ^ "
        "greaterThan(?target, ?orig) ^ "
        "hasCounterfactualTimeSeries(?cf, ?cfts) ^ hasMaxChargeCurrentInSeries(?cfts, ?icf) ^ "
        "explainsQueryInstance(?cf, ?qi) ^ "
        "hasQueryTimeSeries(?qi, ?qts) ^ hasMaxChargeCurrentInSeries(?qts, ?iq) ^ "
        "subtract(?diff, ?icf, ?iq) ^ greaterThan(?diff, 1.0) "
        "-> isChargeCRateSOHLawRespected(?cf, false) ^ ViolatesPhysicalLaw(?cf)"
    )

    # C5 — Discharge stress (high mean |I_discharge| → particle
    # cracking + impedance growth).
    rule_c_discharge_current_soh = Imp()
    rule_c_discharge_current_soh.set_as_rule(
        "CounterfactualExplanation(?cf) ^ "
        "hasPredictedTarget(?cf, \"SOH\") ^ "
        "hasOriginalValue(?cf, ?orig) ^ hasTargetValue(?cf, ?target) ^ "
        "greaterThan(?target, ?orig) ^ "
        "hasCounterfactualTimeSeries(?cf, ?cfts) ^ hasMeanDischargeCurrent(?cfts, ?icf) ^ "
        "explainsQueryInstance(?cf, ?qi) ^ "
        "hasQueryTimeSeries(?qi, ?qts) ^ hasMeanDischargeCurrent(?qts, ?iq) ^ "
        "subtract(?diff, ?icf, ?iq) ^ greaterThan(?diff, 0.5) "
        "-> isDischargeCurrentSOHLawRespected(?cf, false) ^ ViolatesPhysicalLaw(?cf)"
    )

    # C6 — Voltage stress dwell (time at/above charge cutoff drives
    # SEI growth + cathode dissolution).
    rule_c_voltage_stress_soh = Imp()
    rule_c_voltage_stress_soh.set_as_rule(
        "CounterfactualExplanation(?cf) ^ "
        "hasPredictedTarget(?cf, \"SOH\") ^ "
        "hasOriginalValue(?cf, ?orig) ^ hasTargetValue(?cf, ?target) ^ "
        "greaterThan(?target, ?orig) ^ "
        "hasCounterfactualTimeSeries(?cf, ?cfts) ^ hasTimeAboveChargeCutoff(?cfts, ?scf) ^ "
        "explainsQueryInstance(?cf, ?qi) ^ "
        "hasQueryTimeSeries(?qi, ?qts) ^ hasTimeAboveChargeCutoff(?qts, ?sq) ^ "
        "subtract(?diff, ?scf, ?sq) ^ greaterThan(?diff, 5) "
        "-> isVoltageStressSOHLawRespected(?cf, false) ^ ViolatesPhysicalLaw(?cf)"
    )

    # C7 — Low-temperature charging law (charging at low T drives
    # lithium plating even at moderate currents).
    rule_c_low_temp_charging_soh = Imp()
    rule_c_low_temp_charging_soh.set_as_rule(
        "CounterfactualExplanation(?cf) ^ "
        "hasPredictedTarget(?cf, \"SOH\") ^ "
        "hasOriginalValue(?cf, ?orig) ^ hasTargetValue(?cf, ?target) ^ "
        "greaterThan(?target, ?orig) ^ "
        "hasCounterfactualTimeSeries(?cf, ?cfts) ^ hasMinTemperature(?cfts, ?tcf) ^ "
        "explainsQueryInstance(?cf, ?qi) ^ "
        "hasQueryTimeSeries(?qi, ?qts) ^ hasMinTemperature(?qts, ?tq) ^ "
        "subtract(?diff, ?tq, ?tcf) ^ greaterThan(?diff, 5.0) "
        "-> isLowTempChargingSOHLawRespected(?cf, false) ^ ViolatesPhysicalLaw(?cf)"
    )

    # C8 — Voltage-window / DOD law (wider voltage window over a window
    # → more cycle-life loss). DOD-proxy = max V − min V.
    rule_c_voltage_window_soh = Imp()
    rule_c_voltage_window_soh.set_as_rule(
        "CounterfactualExplanation(?cf) ^ "
        "hasPredictedTarget(?cf, \"SOH\") ^ "
        "hasOriginalValue(?cf, ?orig) ^ hasTargetValue(?cf, ?target) ^ "
        "greaterThan(?target, ?orig) ^ "
        "hasCounterfactualTimeSeries(?cf, ?cfts) ^ "
        "hasMaxVoltage(?cfts, ?vmax_cf) ^ hasMinVoltage(?cfts, ?vmin_cf) ^ "
        "subtract(?win_cf, ?vmax_cf, ?vmin_cf) ^ "
        "explainsQueryInstance(?cf, ?qi) ^ "
        "hasQueryTimeSeries(?qi, ?qts) ^ "
        "hasMaxVoltage(?qts, ?vmax_q) ^ hasMinVoltage(?qts, ?vmin_q) ^ "
        "subtract(?win_q, ?vmax_q, ?vmin_q) ^ "
        "subtract(?diff, ?win_cf, ?win_q) ^ greaterThan(?diff, 0.1) "
        "-> isVoltageWindowSOHLawRespected(?cf, false) ^ ViolatesPhysicalLaw(?cf)"
    )

    # ============================================================
    # Family D — CF mechanism summary (positive direction)
    # ============================================================
    # Mirrors Family C: when the CF moves an aggregate in the
    # *causally-consistent* direction for the requested target,
    # tag the CF with the singleton causal-relation individual.
    # Same tolerance bands as Family C, so a CF that doesn't trip
    # Family C and clears the band here gets a phenomenon link.

    # ---- SOC mechanisms ----------------------------------------------
    # D1 — OCV-SOC endpoint (max voltage as proxy for SOC).
    rule_d_ocv_soc_up = Imp()
    rule_d_ocv_soc_up.set_as_rule(
        "CounterfactualExplanation(?cf) ^ "
        "hasPredictedTarget(?cf, \"SOC\") ^ "
        "hasOriginalValue(?cf, ?orig) ^ hasTargetValue(?cf, ?target) ^ "
        "greaterThan(?target, ?orig) ^ "
        "hasCounterfactualTimeSeries(?cf, ?cfts) ^ hasMaxVoltage(?cfts, ?vcf) ^ "
        "explainsQueryInstance(?cf, ?qi) ^ "
        "hasQueryTimeSeries(?qi, ?qts) ^ hasMaxVoltage(?qts, ?vq) ^ "
        "subtract(?diff, ?vcf, ?vq) ^ greaterThan(?diff, 0.05) "
        "-> revealsCausalRelationship(?cf, Relation_OCVSOCEndpoint)"
    )

    rule_d_ocv_soc_down = Imp()
    rule_d_ocv_soc_down.set_as_rule(
        "CounterfactualExplanation(?cf) ^ "
        "hasPredictedTarget(?cf, \"SOC\") ^ "
        "hasOriginalValue(?cf, ?orig) ^ hasTargetValue(?cf, ?target) ^ "
        "lessThan(?target, ?orig) ^ "
        "hasCounterfactualTimeSeries(?cf, ?cfts) ^ hasMaxVoltage(?cfts, ?vcf) ^ "
        "explainsQueryInstance(?cf, ?qi) ^ "
        "hasQueryTimeSeries(?qi, ?qts) ^ hasMaxVoltage(?qts, ?vq) ^ "
        "subtract(?diff, ?vq, ?vcf) ^ greaterThan(?diff, 0.05) "
        "-> revealsCausalRelationship(?cf, Relation_OCVSOCEndpoint)"
    )

    # D2 — Coulomb counting (signed mean current drives net SOC change).
    rule_d_coulomb_up = Imp()
    rule_d_coulomb_up.set_as_rule(
        "CounterfactualExplanation(?cf) ^ "
        "hasPredictedTarget(?cf, \"SOC\") ^ "
        "hasOriginalValue(?cf, ?orig) ^ hasTargetValue(?cf, ?target) ^ "
        "greaterThan(?target, ?orig) ^ "
        "hasCounterfactualTimeSeries(?cf, ?cfts) ^ hasMeanCurrentSigned(?cfts, ?icf) ^ "
        "explainsQueryInstance(?cf, ?qi) ^ "
        "hasQueryTimeSeries(?qi, ?qts) ^ hasMeanCurrentSigned(?qts, ?iq) ^ "
        "subtract(?diff, ?icf, ?iq) ^ greaterThan(?diff, 2) "
        "-> revealsCausalRelationship(?cf, Relation_CoulombCounting)"
    )

    rule_d_coulomb_down = Imp()
    rule_d_coulomb_down.set_as_rule(
        "CounterfactualExplanation(?cf) ^ "
        "hasPredictedTarget(?cf, \"SOC\") ^ "
        "hasOriginalValue(?cf, ?orig) ^ hasTargetValue(?cf, ?target) ^ "
        "lessThan(?target, ?orig) ^ "
        "hasCounterfactualTimeSeries(?cf, ?cfts) ^ hasMeanCurrentSigned(?cfts, ?icf) ^ "
        "explainsQueryInstance(?cf, ?qi) ^ "
        "hasQueryTimeSeries(?qi, ?qts) ^ hasMeanCurrentSigned(?qts, ?iq) ^ "
        "subtract(?diff, ?iq, ?icf) ^ greaterThan(?diff, 2) "
        "-> revealsCausalRelationship(?cf, Relation_CoulombCounting)"
    )

    # ---- SOH mechanisms ----------------------------------------------
    # D3 — Arrhenius aging: cooler mean T at higher target SOH.
    rule_d_arrhenius = Imp()
    rule_d_arrhenius.set_as_rule(
        "CounterfactualExplanation(?cf) ^ "
        "hasPredictedTarget(?cf, \"SOH\") ^ "
        "hasOriginalValue(?cf, ?orig) ^ hasTargetValue(?cf, ?target) ^ "
        "greaterThan(?target, ?orig) ^ "
        "hasCounterfactualTimeSeries(?cf, ?cfts) ^ hasMeanTemperature(?cfts, ?tcf) ^ "
        "explainsQueryInstance(?cf, ?qi) ^ "
        "hasQueryTimeSeries(?qi, ?qts) ^ hasMeanTemperature(?qts, ?tq) ^ "
        "subtract(?diff, ?tq, ?tcf) ^ greaterThan(?diff, 5) "
        "-> revealsCausalRelationship(?cf, Relation_ArrheniusAging)"
    )

    # D4 — Charge C-rate (lithium plating): lower peak charge current at higher SOH.
    rule_d_charge_crate = Imp()
    rule_d_charge_crate.set_as_rule(
        "CounterfactualExplanation(?cf) ^ "
        "hasPredictedTarget(?cf, \"SOH\") ^ "
        "hasOriginalValue(?cf, ?orig) ^ hasTargetValue(?cf, ?target) ^ "
        "greaterThan(?target, ?orig) ^ "
        "hasCounterfactualTimeSeries(?cf, ?cfts) ^ hasMaxChargeCurrentInSeries(?cfts, ?icf) ^ "
        "explainsQueryInstance(?cf, ?qi) ^ "
        "hasQueryTimeSeries(?qi, ?qts) ^ hasMaxChargeCurrentInSeries(?qts, ?iq) ^ "
        "subtract(?diff, ?iq, ?icf) ^ greaterThan(?diff, 1.0) "
        "-> revealsCausalRelationship(?cf, Relation_ChargeCRatePlating)"
    )

    # D5 — Discharge stress (particle cracking): lower mean |I_dis| at higher SOH.
    rule_d_discharge = Imp()
    rule_d_discharge.set_as_rule(
        "CounterfactualExplanation(?cf) ^ "
        "hasPredictedTarget(?cf, \"SOH\") ^ "
        "hasOriginalValue(?cf, ?orig) ^ hasTargetValue(?cf, ?target) ^ "
        "greaterThan(?target, ?orig) ^ "
        "hasCounterfactualTimeSeries(?cf, ?cfts) ^ hasMeanDischargeCurrent(?cfts, ?icf) ^ "
        "explainsQueryInstance(?cf, ?qi) ^ "
        "hasQueryTimeSeries(?qi, ?qts) ^ hasMeanDischargeCurrent(?qts, ?iq) ^ "
        "subtract(?diff, ?iq, ?icf) ^ greaterThan(?diff, 0.5) "
        "-> revealsCausalRelationship(?cf, Relation_DischargeStress)"
    )

    # D6 — Voltage-stress dwell (SEI growth): less time above cutoff at higher SOH.
    rule_d_voltage_stress = Imp()
    rule_d_voltage_stress.set_as_rule(
        "CounterfactualExplanation(?cf) ^ "
        "hasPredictedTarget(?cf, \"SOH\") ^ "
        "hasOriginalValue(?cf, ?orig) ^ hasTargetValue(?cf, ?target) ^ "
        "greaterThan(?target, ?orig) ^ "
        "hasCounterfactualTimeSeries(?cf, ?cfts) ^ hasTimeAboveChargeCutoff(?cfts, ?scf) ^ "
        "explainsQueryInstance(?cf, ?qi) ^ "
        "hasQueryTimeSeries(?qi, ?qts) ^ hasTimeAboveChargeCutoff(?qts, ?sq) ^ "
        "subtract(?diff, ?sq, ?scf) ^ greaterThan(?diff, 5) "
        "-> revealsCausalRelationship(?cf, Relation_VoltageStressSEI)"
    )

    # D7 — Low-temperature charging (lithium plating): warmer min T at higher SOH.
    rule_d_low_temp = Imp()
    rule_d_low_temp.set_as_rule(
        "CounterfactualExplanation(?cf) ^ "
        "hasPredictedTarget(?cf, \"SOH\") ^ "
        "hasOriginalValue(?cf, ?orig) ^ hasTargetValue(?cf, ?target) ^ "
        "greaterThan(?target, ?orig) ^ "
        "hasCounterfactualTimeSeries(?cf, ?cfts) ^ hasMinTemperature(?cfts, ?tcf) ^ "
        "explainsQueryInstance(?cf, ?qi) ^ "
        "hasQueryTimeSeries(?qi, ?qts) ^ hasMinTemperature(?qts, ?tq) ^ "
        "subtract(?diff, ?tcf, ?tq) ^ greaterThan(?diff, 5) "
        "-> revealsCausalRelationship(?cf, Relation_LowTempPlating)"
    )

    # D8 — DOD / voltage window: narrower CF window at higher SOH.
    rule_d_dod = Imp()
    rule_d_dod.set_as_rule(
        "CounterfactualExplanation(?cf) ^ "
        "hasPredictedTarget(?cf, \"SOH\") ^ "
        "hasOriginalValue(?cf, ?orig) ^ hasTargetValue(?cf, ?target) ^ "
        "greaterThan(?target, ?orig) ^ "
        "hasCounterfactualTimeSeries(?cf, ?cfts) ^ "
        "hasMaxVoltage(?cfts, ?vmax_cf) ^ hasMinVoltage(?cfts, ?vmin_cf) ^ "
        "subtract(?win_cf, ?vmax_cf, ?vmin_cf) ^ "
        "explainsQueryInstance(?cf, ?qi) ^ "
        "hasQueryTimeSeries(?qi, ?qts) ^ "
        "hasMaxVoltage(?qts, ?vmax_q) ^ hasMinVoltage(?qts, ?vmin_q) ^ "
        "subtract(?win_q, ?vmax_q, ?vmin_q) ^ "
        "subtract(?diff, ?win_q, ?win_cf) ^ greaterThan(?diff, 0.1) "
        "-> revealsCausalRelationship(?cf, Relation_DODAging)"
    )

# ============================================================
# Save the ontology
# ============================================================
onto.save(file=OWL_FILE, format="rdfxml")
print(f"Ontology saved to {OWL_FILE}")

# Print summary statistics
classes = list(onto.classes())
obj_props = list(onto.object_properties())
data_props = list(onto.data_properties())

print(f"\n=== Battery XAI Ontology Summary ===")
print(f"Total classes:            {len(classes)}")
print(f"Total object properties:  {len(obj_props)}")
print(f"Total data properties:    {len(data_props)}")

# Count by module
stub_names = {
    'EmmoMaterial','EmmoProcess','EmmoQuantity','EmmoInformationEntity','EmmoDevice',
    'EmmoComponent','EmmoPhysicalPhenomenon','EmmoModel',
    'ElectrochemicalDevice','ElectrochemicalCell','ElectrochemicalComponent',
    'ElectrochemicalMaterial','Electrode','PositiveElectrode','NegativeElectrode',
    'ActiveMaterial','Electrolyte','Separator','CurrentCollector',
    'ElectrochemicalPhenomenon','ElectrochemicalDegradationPhenomenon',
    'ElectrochemicalQuantity','ElectrochemicalPerformanceQuantity',
    'ElectrochemicalReaction','ElectrochemicalRelation',
    'ElectrochemicalInterface','SolidElectrolyteInterphase',
    'Charging','Discharging','CellVoltage','OpenCircuitVoltage','ChargingVoltage','DischargingVoltage',
    'CellCurrent','Capacity','ChargingCapacity','DischargingCapacity','InternalResistance',
    'ElectrochemicalEquivalentCircuitModel',
    'Battery','BatteryCell','BatteryPack','BatteryModule',
    'CylindricalBattery','PrismaticBattery','PouchCell','CoinCell',
    'LithiumBattery','LithiumIonBattery','BatteryPhenomenon','BatteryQuantity',
    'StateOfCharge','DepthOfDischarge',
    'BatteryTest','BatteryMeasurement','BatteryCycling',
    'BatteryEquivalentCircuitModel','BatteryContinuumModel','P2DModel',
    'BatteryTimeSeriesDataSet','BatteryInterface',
    'SosaSensor','SosaObservation','SosaObservableProperty','SosaProcedure','SosaResult'
}

m1_names = {
    'LithiumIonIronPhosphateBattery','LithiumIonNickelManganeseCobaltOxideBattery',
    'LithiumIonNickelCobaltAluminiumOxideBattery','LithiumIonCobaltOxideBattery',
    'LithiumIonManganeseOxideBattery','LithiumIonTitanateBattery',
    'LithiumIonGraphiteBattery','LithiumIonSiliconBattery',
    'LiquidElectrolyte','SolidElectrolyte','PolymerElectrolyte',
    'Terminal','PositiveTerminal','NegativeTerminal',
    'LithiumIronPhosphateElectrode','LithiumNickelManganeseCobaltOxideElectrode',
    'LithiumNickelCobaltAluminumOxideElectrode','LithiumCobaltOxideElectrode',
    'LithiumManganeseOxideElectrode','GraphiteElectrode','SiliconBasedElectrode',
    'LithiumTitanateElectrode','LithiumElectrode',
    'ConstantCurrentCharging',
    'ConstantCurrentConstantVoltageCharging','PulseCharging',
    'ConstantCurrentDischarging','PulseDischarging',
    'CyclingProfile','DriveCycleProfile','AgingTest','CalendarAgingTest','CycleAgingTest',
    'StateOfHealth','CycleLife','CoulombicEfficiency','RemainingUsefulLife','DeviceTemperature',
    'BatteryCellSpecification','BatteryDatasheet'
}

m2_names = {
    'BatterySensor','VoltageSensor','CurrentSensor','TemperatureSensor',
    'ImpedanceSensor','StrainSensor',
    'Signal','RawSignal','ProcessedSignal','Measurement','SignalProcessingMethod',
    'Feature','TimeDomainFeature','FrequencyDomainFeature','ImpedanceFeature',
    'IncrementalCapacityFeature','DifferentialVoltageFeature',
    'FeatureExtractionProcess','Algorithm',
    'Dataset','DataInstance','Label','SOCLabel','SOHLabel','RULLabel',
    'MLModel','ClassificationModel','RegressionModel','SOCEstimationModel',
    'SOHEstimationModel','RULPredictionModel','AnomalyDetectionModel',
    'TimeSeriesInput','TimeTemporalEntity','TimeInstant','TimeInterval',
    'TimeSeriesCollection','ModelTrainingProcess','ModelType',
    'Prediction','SOCPrediction','SOHPrediction','RULPrediction',
    'PredictionProcess','PerformanceMetric'
}

m3_names = {
    'ElectrochemicalBatteryPhenomenon','ThermalBatteryPhenomenon',
    'MechanicalBatteryPhenomenon','ElectricalBatteryPhenomenon',
    'SEI_Growth','SEI_Decomposition','LithiumPlating','DendriteFormation',
    'ElectrolyteDecomposition','TransitionMetalDissolution','LithiumInventoryLoss',
    'ActiveMaterialLoss','PhaseTransition','OCV_SOC_Relationship',
    'ChargeTransferKinetics','IonDiffusion','ElectrolyteDrying','CopperDissolution',
    'JouleHeating','EntropyHeating','ThermalRunaway','AcceleratedSEIGrowth',
    'ElectrolyteThermalDecomposition','ThermalGradient','LowTemperatureDegradation',
    'ElectrodeParticleCracking','BinderDecomposition','GraphiteExfoliation',
    'SeparatorDegradation','ContactLoss','ElectrodeDelamination','CellSwelling','GasGeneration',
    'InternalShortCircuit','ResistanceIncrease','Overcharging','Overdischarging',
    'CapacityFade','PowerFade','SelfDischarge',
    'DegradationMode','LossOfLithiumInventory','LossOfActiveMaterialAnode',
    'LossOfActiveMaterialCathode','ConductivityLoss',
    'DegradationConsequence','CapacityDegradation','InternalResistanceIncrease',
    'PowerCapabilityReduction','ThermalFailure','SafetyHazard',
    'VoltageProfileChange','ICPeakShift','ImpedanceSpectrumChange',
    'ElectrochemicalModel','OCVCurve','SingleParticleModel','ArrheniusModel',
    'EmpiricalDegradationModel','NernstEquation','ButlerVolmerEquation'
}

m4_names = {
    'Explanation','PostHocExplanation','IntrinsicExplanation',
    'LocalExplanation','GlobalExplanation','ContrastiveExplanation',
    'FeatureBasedExplanation','SaliencyBasedExplanation','CounterfactualBasedExplanation',
    'ExplanationGenerationProcess','ExplanationMethod',
    'FeatureImportance','GlobalFeatureImportance','LocalFeatureImportance',
    'FeatureContribution','ImportanceComputationProcess',
    'CounterfactualExplanation','QueryInstance','CounterfactualSet','TimeSeriesModification',
    'BatteryChangeMapping','CounterfactualGenerationMethod','ProximityBasedMethod',
    'GradientBasedMethod','OptimizationBasedMethod','GeneticBasedMethod',
    'ReinforcementLearningMethod','CounterfactualGenerationProcess','DesiredPrediction',
    'CounterfactualProperty','Validity','Proximity','Sparsity','Diversity',
    'Plausibility','Actionability','PhysicalConsistency','CounterfactualMethodMetric',
    'CausalRelationship','DirectCausalRelationship','IndirectCausalRelationship',
    'CorrelationalRelationship','PhenomenonExplanation','ScientificReference',
    'JournalArticle','ConferencePaper','Textbook','TechnicalReport','StandardDocument',
    'ExpertAnnotation','DomainExpert','PhysicalConstraint','ExplanationChain',
    'ActionableRecommendation','ChargingRecommendation','OperatingRecommendation',
    'MaintenanceRecommendation',
    'ExplanationValidation','ValidationMethod','ValidationResult',
    'TrustMetric','UncertaintyEstimate','AuditTrail'
}

m1_count = len([c for c in classes if c.name in m1_names])
m2_count = len([c for c in classes if c.name in m2_names])
m3_count = len([c for c in classes if c.name in m3_names])
m4_count = len([c for c in classes if c.name in m4_names])
stub_count = len([c for c in classes if c.name in stub_names])

print(f"\nUpper-level stubs (EMMO/BattINFO/SOSA): {stub_count} classes")
print(f"Module 1 (Battery Physical Context):    {m1_count} classes")
print(f"Module 2 (Sensing & ML Prediction):     {m2_count} classes")
print(f"Module 3 (Phenomena & Degradation):     {m3_count} classes")
print(f"Module 4 (Explainable AI + Bridge):     {m4_count} classes")
