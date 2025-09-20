from owlready2 import *
Time = get_ontology("https://www.w3.org/2006/time#")
Time.load()
onto = get_ontology("./counterfactualValidationOntology.owl")

with onto:
    # Define classes
    #Time----------------------------------
    class TimeSeriesData(Thing):
        pass
    class TimeSeriesCollection(Thing):
        pass
    class hasDataCollection(ObjectProperty):
        domain = [TimeSeriesData]
        range = [TimeSeriesCollection]
    class hasTimeStamp(ObjectProperty):
        domain = [TimeSeriesCollection]
        range = [Time.Instant]    
    class Feature(Thing):
        pass
    class hasName(DataProperty):
        domain=[Feature]
        range=[str]

    class hasFeature(ObjectProperty):
        domain = [TimeSeriesCollection]
        range = [Feature]    
    class hasValue(DataProperty):
        domain = [Feature]
        range = [float]
    #Inputs---------------------------------

    #Main classes --------------------------

    #Battery Classes -----------------------

    class LFPBattery(Thing):
            #equivalent_to=onto[Point_of_interest]
            pass

    class hasNominalCapacity(DataProperty):
            domain=[LFPBattery]
            range=[float]
    class hasNominalVoltage(DataProperty):
            domain=[LFPBattery]
            range=[float]
    class hasChargingCutOfVoltage(DataProperty):
            domain=[LFPBattery]
            range=[float]
    class hasDischargingCutOfVoltage(DataProperty):
            domain=[LFPBattery]
            range=[float]
    class DataSpecification(Thing):
            pass
    class IsValide(DataProperty):
            domain=[DataSpecification]
            range=[bool]
            functional = True
    class NominalVoltageSpecification(DataSpecification):
            pass
    class NominalCapacitySpecification(DataSpecification):
            pass
    class ChargingCutOffVoltageSpecification(DataSpecification):
            pass
    class DischargingCutOffVoltageSpecification(DataSpecification):
            pass
    class CurrentRangeSpecification(DataSpecification):
            pass
    class VoltageRangeSpecification(DataSpecification):
            pass
    
    class TemperatureRangeSpecification(DataSpecification):
            pass

    class VoltageSOCSpecification(DataSpecification):
           pass
    class isConstrainedBy(ObjectProperty):
        domain = [LFPBattery]
        range = [DataSpecification]
    class hasData(ObjectProperty):
                        domain = [LFPBattery]  
                        range = [TimeSeriesData]
    class followsDataSpecification(ObjectProperty):
            domain=[TimeSeriesData]
            range=[DataSpecification]    


    #Counterfactual explanation classes -------------------------
    class QueryInstance(TimeSeriesData):
        pass

    class Counterfactual(TimeSeriesData):
        disjoint:QueryInstance
        pass

    class SelectedCounterfactual(Counterfactual):
        pass

    class RejectedCounterfactual(Counterfactual):
        disjoint:SelectedCounterfactual
        pass

    class hasProximityDistance(DataProperty):
        domain=[Counterfactual]
        range=[float]
      

    class hasDiversityValue(DataProperty):
        domain=[Counterfactual]
        range=[float]
       

    class hasSparsityValue(DataProperty):
        domain=[Counterfactual]
        range=[float]
        
    class hasValidityValue(DataProperty):
        domain=[Counterfactual]
        range=[float]
        
    class QueryInstancePrediction(TimeSeriesData):
        pass
    class CounterfactualPrediction(TimeSeriesData):
        pass
    #----------------------------------------
    #Outputs--------------------------------

    class hasQueryInstancePrediction(ObjectProperty):
        domain=[QueryInstance]
        range=[QueryInstancePrediction]
      
    class hasCFPrediction(ObjectProperty):
        domain=[Counterfactual]
        range=[CounterfactualPrediction]
    #----------------------------------------
    #Link------------------------------------
    class hasCounterfactuals(ObjectProperty):
        domain = [QueryInstance]
        range = [Counterfactual]
    class isGeneratedBasedOn(ObjectProperty):
        domain=[Counterfactual]
        range=[QueryInstance]
        inverse_property = hasCounterfactuals

   
    #----------------------------------------

    # Properties-----------------------------

    class ValidityCriterion(Thing):
        pass
    class IsRespected(DataProperty):
        domain = [ValidityCriterion]
        range = [bool]
        functional = True
    class CounterfactualProperties(ValidityCriterion):
        pass
    class DomainSpecification(ValidityCriterion):
        pass
    class DiversityProperty(CounterfactualProperties):
        pass
    
    class SparsityProperty(CounterfactualProperties):
        pass
    class ValidityProperty(CounterfactualProperties):
        pass
    class ProximityProperty(CounterfactualProperties):
        pass

    class hasDiversityThresholdValue(DataProperty):
        domain=[DiversityProperty]
        range=[float]

    class hasProximityThresholdValue(DataProperty):
        domain=[ProximityProperty]
        range=[float]

    class hasSparsityThresholdValue(DataProperty):
        domain=[SparsityProperty]
        range=[float]

    class hasValidityThresholdValue(DataProperty):
        domain=[ValidityProperty]
        range=[float]

    class hasDesiredDirection(DataProperty):
        domain=[ValidityProperty]
        range=[str]
        

    class Follow(ObjectProperty):
        domain=[Counterfactual]
        range=[ValidityCriterion]
    #---------------------------------------------

#Rule1: A couterfactual condiate generated based on a given query instance should be selected if and only if  he respect both DomainSpecification and Couterfactaul properties. 
#Rule2: Couterfactual condidate respect couterfactual properties if and only if all the Cf properties calculated based on this CF are respected
#Rule4: Cf condidate generated based on a given query instance repect the proximity property if and only if the distance between this condiate and the given query is very small.
#Rule5: Cf condidate generated based on a given query instance repect the validity property if and only if the distance between this CounterfactualPrediction  and the QueryInstancePrediction is very big respected to the desired direction given by the user.
#Rule6: Cf condidate generated based on a given query instance repect the sparcity property if and only if the number of features that has been changed is small.
#Rule7: Cf condidate generated based on a given query instance repect the divercity property if and only if the distance between this condiate and the nearest condidate in the generated population is very big.

#cell1=Point_of_interest("LFP1")
    rule1d = Imp()  
    rule2d = Imp()
    rule3d = Imp()
    rule4d = Imp()    
    rule5d = Imp()   
    rule7d = Imp()       
    rule1d.set_as_rule("""LFPBattery(?bc)^hasNominalVoltage(?bc,?nv)^
                       NominalVoltageSpecification(?nvs)^isConstrainedBy(?bc,?nvs)->IsValide(?nvs, true)""")
    rule2d.set_as_rule("""LFPBattery(?bc)^hasNominalCapacity(?bc,?nc)^NominalCapacitySpecification(?ncs)
                       ^isConstrainedBy(?bc,?ncs)->IsValide(?ncs, true)""")
    #current range specification
    rule3d.set_as_rule("""LFPBattery(?bc)^Counterfactual(?cf)^hasData(?bc,?cf)^CurrentRangeSpecification(?crsp)^CurrentRangeSpecification(?crspCf)
                       ^isConstrainedBy(?bc,?crsp)^followsDataSpecification(?cf,?crspCf)^TimeSeriesCollection(?c)^hasDataCollection(?cf,?c)^hasFeature(?c,?f)^
                       hasName(?f,"Current")^hasValue(?f,?current)^lessThanOrEqual(?current, 20) ^ greaterThanOrEqual(?current, -30)->IsValide(?crspCf,true) """)
    #Voltage range specification
    rule4d.set_as_rule("""LFPBattery(?bc)^hasChargingCutOfVoltage(?bc,?ccv)^hasDischargingCutOfVoltage(?bc,?dcv)^Counterfactual(?cf)^hasData(?bc,?cf)^VoltageRangeSpecification(?vrsp)^VoltageRangeSpecification(?vrspCf)^
                       isConstrainedBy(?bc,?vrsp)^followsDataSpecification(?cf,?vrspCf)^TimeSeriesCollection(?c)^hasDataCollection(?cf,?c)^hasFeature(?c,?f)^
                       hasName(?f,"Voltage")^hasValue(?f,?voltage)^lessThanOrEqual(?voltage,?ccv) ^ greaterThanOrEqual(?voltage, ?dcv)->IsValide(?vrspCf,true) """)
    #Temperature range specification
    rule5d.set_as_rule("""LFPBattery(?bc)^Counterfactual(?cf)^hasData(?bc,?cf)^TemperatureRangeSpecification(?trsp)^TemperatureRangeSpecification(?trspCf)^
                       isConstrainedBy(?bc,?trsp)^followsDataSpecification(?cf,?trspCf)^
                       TimeSeriesCollection(?c)^hasDataCollection(?cf,?c)^hasFeature(?c,?f)^
                       hasName(?f,"Temperature")^hasValue(?f,?temperature)^lessThanOrEqual(?temperature, 60) ^ 
                       greaterThanOrEqual(?temperature, -30)->IsValide(?trspCf,true) """)
    rule7d.set_as_rule("""LFPBattery(?bc)^Counterfactual(?cf)^hasData(?bc,?cf)^DomainSpecification(?ds)^Follow(?cf,?ds)^
                       TemperatureRangeSpecification(?trsp)^VoltageRangeSpecification(?vrsp)^CurrentRangeSpecification(?crsp)^
                       VoltageSOCSpecification(?vcs)^followsDataSpecification(?cf,?vrsp)^followsDataSpecification(?cf,?trsp)^
                       followsDataSpecification(?cf,?crsp)^followsDataSpecification(?cf,?vcs)^
                       IsValide(?vcs,true)^IsValide(?crsp,true)^IsValide(?vrsp,true)^IsValide(?trsp,true)->IsRespected(?ds,true)""")
    #rule7d.set_as_rule("""LFPBattery(?bc)^Counterfactual(?cf)^hasData(?bc,?cf)^DomainSpecification(?ds)^Follow(?cf,?ds)^TemperatureRangeSpecification(?trsp)^VoltageRangeSpecification(?vrsp)^CurrentRangeSpecification(?crsp)^followsDataSpecification(?bc,?vrsp)^followsDataSpecification(?bc,?trsp)^followsDataSpecification(?bc,?crsp)^IsValide(?crsp,true)^IsValide(?vrsp,true)^IsValide(?trsp,true)->IsRespected(?ds,true)""")

    rule1d_neg = Imp()
    rule2d_neg = Imp()
    rule3d_neg = Imp()
    rule31d_neg = Imp()
    rule4d_neg = Imp()
    rule41d_neg = Imp()
    rule5d_neg = Imp()
    rule51d_neg = Imp()
    rule6d_neg = Imp()
    rule61d_neg = Imp()
    rule62d_neg = Imp()
# Current Range Specification - Negative Rule (current out of range)
    rule3d_neg.set_as_rule("""LFPBattery(?bc)^Counterfactual(?cf)^hasData(?bc,?cf)^CurrentRangeSpecification(?crsp)^CurrentRangeSpecification(?crspCf)^
                           isConstrainedBy(?bc,?crsp)^followsDataSpecification(?cf,?crspCf)^TimeSeriesCollection(?c)^hasDataCollection(?cf,?c)^
                           hasFeature(?c,?f)^hasName(?f,"Current")^hasValue(?f,?current)^lessThan(?current, -30)->IsValide(?crspCf, false)""")
    rule31d_neg.set_as_rule("""LFPBattery(?bc)^Counterfactual(?cf)^hasData(?bc,?cf)^CurrentRangeSpecification(?crsp)^CurrentRangeSpecification(?crspCf)^
                            isConstrainedBy(?bc,?crsp)^followsDataSpecification(?cf,?crspCf)^TimeSeriesCollection(?c)^hasDataCollection(?cf,?c)^
                            hasFeature(?c,?f)^hasName(?f,"Current")^hasValue(?f,?current)^greaterThan(?current, 20)->IsValide(?crspCf, false)""")

# Voltage Range Specification - Negative Rule (voltage out of range)
    rule4d_neg.set_as_rule("""LFPBattery(?bc)^hasChargingCutOfVoltage(?bc,?ccv)^hasDischargingCutOfVoltage(?bc,?dcv)^Counterfactual(?cf)^
                           hasData(?bc,?cf)^VoltageRangeSpecification(?vrsp)^VoltageRangeSpecification(?vrspCf)^
                          isConstrainedBy(?bc,?vrsp)^followsDataSpecification(?cf,?vrspCf)^TimeSeriesCollection(?c)^
                           hasDataCollection(?cf,?c)^hasFeature(?c,?f)^hasName(?f,"Voltage")^hasValue(?f,?voltage)^lessThan(?voltage,?dcv)->IsValide(?vrspCf, false)""")
    rule41d_neg.set_as_rule("""LFPBattery(?bc)^hasChargingCutOfVoltage(?bc,?ccv)^hasDischargingCutOfVoltage(?bc,?dcv)^Counterfactual(?cf)^
                            hasData(?bc,?cf)^VoltageRangeSpecification(?vrsp)^VoltageRangeSpecification(?vrspCf)^
                            isConstrainedBy(?bc,?vrsp)^followsDataSpecification(?cf,?vrspCf)^TimeSeriesCollection(?c)^
                            hasDataCollection(?cf,?c)^hasFeature(?c,?f)^hasName(?f,"Voltage")^hasValue(?f,?voltage)^greaterThan(?voltage, ?ccv)->IsValide(?vrspCf, false)""")
        
        # Invalid: High voltage with too low SOC
    rule12 = Imp()
    rule12.set_as_rule("""
    LFPBattery(?bc) ^ Counterfactual(?cf) ^ hasData(?bc,?cf) ^
    VoltageSOCSpecification(?vss) ^ VoltageSOCSpecification(?vssCf)^
    isConstrainedBy(?bc,?vss)^followsDataSpecification(?cf,?vssCf) ^
    TimeSeriesCollection(?c1) ^ hasDataCollection(?cf,?c1) ^
    hasFeature(?c1,?f1) ^ hasName(?f1,"Voltage") ^ hasValue(?f1,?voltage) ^

    hasCFPrediction(?cf, ?cfp) ^ CounterfactualPrediction(?cfp) ^
    TimeSeriesCollection(?c2) ^ hasDataCollection(?cfp,?c2) ^
    hasFeature(?c2,?f2) ^ hasName(?f2,"SOC") ^ hasValue(?f2,?soc) ^

    greaterThanOrEqual(?voltage, 3.5) ^ lessThanOrEqual(?soc, 0.6)
    -> IsValide(?vssCf, false)
    """)

    # Invalid: Low voltage with too high SOC
    rule13 = Imp()
    rule13.set_as_rule("""
    LFPBattery(?bc) ^ Counterfactual(?cf) ^ hasData(?bc,?cf) ^
    VoltageSOCSpecification(?vss) ^ VoltageSOCSpecification(?vssCf)^
    isConstrainedBy(?bc,?vss)^followsDataSpecification(?cf,?vssCf) ^
    TimeSeriesCollection(?c1) ^ hasDataCollection(?cf,?c1) ^
    hasFeature(?c1,?f1) ^ hasName(?f1,"Voltage") ^ hasValue(?f1,?voltage) ^

    hasCFPrediction(?cf, ?cfp) ^ CounterfactualPrediction(?cfp) ^
    TimeSeriesCollection(?c2) ^ hasDataCollection(?cfp,?c2) ^
    hasFeature(?c2,?f2) ^ hasName(?f2,"SOC") ^ hasValue(?f2,?soc) ^

    lessThanOrEqual(?voltage, 2.7) ^ greaterThanOrEqual(?soc, 0.4)
    -> IsValide(?vssCf, false)
    """)

    # Valid: Middle plateau region
    rule14 = Imp()
    rule14.set_as_rule("""
    LFPBattery(?bc) ^ Counterfactual(?cf) ^ hasData(?bc,?cf) ^
    VoltageSOCSpecification(?vss) ^ VoltageSOCSpecification(?vssCf)^
    isConstrainedBy(?bc,?vss)^followsDataSpecification(?cf,?vssCf) ^
    TimeSeriesCollection(?c1) ^ hasDataCollection(?cf,?c1) ^
    hasFeature(?c1,?f1) ^ hasName(?f1,"Voltage") ^ hasValue(?f1,?voltage) ^

    hasCFPrediction(?cf, ?cfp) ^ CounterfactualPrediction(?cfp) ^
    TimeSeriesCollection(?c2) ^ hasDataCollection(?cfp,?c2) ^
    hasFeature(?c2,?f2) ^ hasName(?f2,"SOC") ^ hasValue(?f2,?soc) ^

    greaterThan(?voltage, 2.7) ^ lessThan(?voltage, 3.5) ^
    greaterThanOrEqual(?soc, 0.2) ^ lessThanOrEqual(?soc, 0.8)
    -> IsValide(?vssCf, true)
    """)

    # Valid: Low-voltage/low-SOC consistency
    rule148 = Imp()
    rule148.set_as_rule("""
    LFPBattery(?bc) ^ Counterfactual(?cf) ^ hasData(?bc,?cf) ^
    VoltageSOCSpecification(?vss) ^ VoltageSOCSpecification(?vssCf)^
    isConstrainedBy(?bc,?vss)^followsDataSpecification(?cf,?vssCf) ^
    TimeSeriesCollection(?c1) ^ hasDataCollection(?cf,?c1) ^
    hasFeature(?c1,?f1) ^ hasName(?f1,"Voltage") ^ hasValue(?f1,?voltage) ^

    hasCFPrediction(?cf, ?cfp) ^ CounterfactualPrediction(?cfp) ^
    TimeSeriesCollection(?c2) ^ hasDataCollection(?cfp,?c2) ^
    hasFeature(?c2,?f2) ^ hasName(?f2,"SOC") ^ hasValue(?f2,?soc) ^

    lessThanOrEqual(?voltage, 2.7) ^ lessThan(?soc, 0.4)
    -> IsValide(?vssCf, true)
    """)

    # Valid: High-voltage/high-SOC consistency
    rule149 = Imp()
    rule149.set_as_rule("""
    LFPBattery(?bc) ^ Counterfactual(?cf) ^ hasData(?bc,?cf) ^
    VoltageSOCSpecification(?vss) ^ VoltageSOCSpecification(?vssCf)^
    isConstrainedBy(?bc,?vss)^followsDataSpecification(?cf,?vssCf) ^
    TimeSeriesCollection(?c1) ^ hasDataCollection(?cf,?c1) ^
    hasFeature(?c1,?f1) ^ hasName(?f1,"Voltage") ^ hasValue(?f1,?voltage) ^

    hasCFPrediction(?cf, ?cfp) ^ CounterfactualPrediction(?cfp) ^
    TimeSeriesCollection(?c2) ^ hasDataCollection(?cfp,?c2) ^
    hasFeature(?c2,?f2) ^ hasName(?f2,"SOC") ^ hasValue(?f2,?soc) ^

    greaterThanOrEqual(?voltage, 3.5) ^ greaterThan(?soc, 0.6)
    -> IsValide(?vssCf, true)
    """)
   

    
    
   

# Temperature Range Specification - Negative Rule (temperature out of range)
    rule5d_neg.set_as_rule("""LFPBattery(?bc)^Counterfactual(?cf)^hasData(?bc,?cf)^TemperatureRangeSpecification(?trsp)^TemperatureRangeSpecification(?trspCf)^
                           isConstrainedBy(?bc,?trsp)^followsDataSpecification(?cf,?trspCf)^TimeSeriesCollection(?c)^hasDataCollection(?cf,?c)^
                           hasFeature(?c,?f)^hasName(?f,"Temperature")^hasValue(?f,?temperature)^lessThan(?temperature, -30) ->IsValide(?trspCf, false)""")
    rule51d_neg.set_as_rule("""LFPBattery(?bc)^Counterfactual(?cf)^hasData(?bc,?cf)^TemperatureRangeSpecification(?trsp)^TemperatureRangeSpecification(?trspCf)^
                           isConstrainedBy(?bc,?trsp)^followsDataSpecification(?cf,?trspCf)^TimeSeriesCollection(?c)^hasDataCollection(?cf,?c)^
                            hasFeature(?c,?f)^hasName(?f,"Temperature")^hasValue(?f,?temperature)^greaterThan(?temperature, 60)->IsValide(?trspCf, false)""")

# Domain Specification - Negative Rule (any invalid condition)
    rule6d_neg.set_as_rule("""LFPBattery(?bc)^Counterfactual(?cf)^hasData(?bc,?cf)^DomainSpecification(?ds)^Follow(?cf,?ds)
                           ^CurrentRangeSpecification(?crsp)^followsDataSpecification(?cf,?crsp)^ IsValide(?crsp, false)->IsRespected(?ds, false)""")
    rule61d_neg.set_as_rule("""LFPBattery(?bc)^Counterfactual(?cf)^hasData(?bc,?cf)^DomainSpecification(?ds)^Follow(?cf,?ds)^
                            VoltageRangeSpecification(?vrsp)^followsDataSpecification(?cf,?vrsp)^IsValide(?vrsp, false)->IsRespected(?ds, false)""")
    rule123 = Imp() 
    rule123.set_as_rule("""LFPBattery(?bc)^Counterfactual(?cf)^hasData(?bc,?cf)^DomainSpecification(?ds)^Follow(?cf,?ds)^
                            TemperatureRangeSpecification(?trsp)^followsDataSpecification(?cf,?trsp)^IsValide(?trsp, false)->IsRespected(?ds, false)""")
    
    rule125 = Imp() 
    rule125.set_as_rule("""LFPBattery(?bc)^Counterfactual(?cf)^hasData(?bc,?cf)^DomainSpecification(?ds)^Follow(?cf,?ds)^
                            VoltageSOCSpecification(?vsc)^followsDataSpecification(?cf,?vsc)^IsValide(?vsc, false)->IsRespected(?ds, false)""")
    rule1 = Imp()  
    rule2 = Imp()
    rule3 = Imp()    
    rule1.set_as_rule("""Counterfactual(?cf)^ Follow(?cf, ?criterion1)^ DomainSpecification(?criterion1)^ IsRespected(?criterion1, true)^ 
                      Follow(?cf, ?criterion2)^ ProximityProperty(?criterion2)^ IsRespected(?criterion2, true)^ Follow(?cf, ?criterion3)^ 
                      ValidityProperty(?criterion3)^ IsRespected(?criterion3, true)^ Follow(?cf, ?criterion4)^ SparsityProperty(?criterion4)^
                       IsRespected(?criterion4, true)^ Follow(?cf, ?criterion5)^ DiversityProperty(?criterion5)^ IsRespected(?criterion5, true)->SelectedCounterfactual(?cf)""")
    rule2.set_as_rule("""Counterfactual(?cf)^Follow(?cf, ?criterion1)^ DomainSpecification(?criterion1)^ IsRespected(?criterion1, false)-> RejectedCounterfactual(?cf)""")
    rule3.set_as_rule("""Counterfactual(?cf)^Follow(?cf, ?criterion2)^ CounterfactualProperties(?criterion2)^ IsRespected(?criterion2, false)-> RejectedCounterfactual(?cf)""")
    #---------------------------------------------------------------------------------
    #proximity
    rule4=Imp()
    rule4.set_as_rule("""Counterfactual(?cf)^Follow(?cf, ?criterion) ^ ProximityProperty(?criterion) ^ hasProximityDistance(?cf, ?distance) ^ hasProximityThresholdValue(?criterion, ?threshold) ^ lessThan(?distance, ?threshold) -> IsRespected(?criterion, true)""")

    rule5=Imp()
    rule5.set_as_rule("""Counterfactual(?cf)^Follow(?cf, ?criterion) ^ ProximityProperty(?criterion) ^ hasProximityDistance(?cf, ?distance) ^ hasProximityThresholdValue(?criterion, ?threshold) ^ greaterThan(?distance, ?threshold) -> IsRespected(?criterion, false)""")
    #---------------------------------------------------------------------------------
    #validity
    rule6=Imp()
    rule6.set_as_rule("""Counterfactual(?cf) ^ Follow(?cf, ?criterion) ^ ValidityProperty(?criterion) ^ hasValidityValue(?cf, ?v)^hasValidityThresholdValue(?criterion, ?threshold) ^ greaterThan(?v, ?threshold)-> IsRespected(?criterion, true)""")

    rule7=Imp()
    rule7.set_as_rule("""Counterfactual(?cf) ^ Follow(?cf, ?criterion) ^ ValidityProperty(?criterion) ^ hasValidityValue(?cf, ?v) ^hasValidityThresholdValue(?criterion, ?threshold)  ^ lessThan(?v, ?threshold)  -> IsRespected(?criterion, false)""")

    #-----------------------------------------------------------------------------------
    #sparsity
    rule8=Imp()
    rule8.set_as_rule("""Counterfactual(?cf)^ SparsityProperty(?criterion) ^Follow(?cf, ?criterion) ^ hasSparsityThresholdValue(?criterion,?threshold) ^ hasSparsityValue(?cf,?sv) ^lessThanOrEqual(?sv, ?threshold) ->IsRespected(?criterion, true)""")
    rule9=Imp()
    rule9.set_as_rule("""Counterfactual(?cf)^ SparsityProperty(?criterion) ^Follow(?cf, ?criterion) ^ hasSparsityThresholdValue(?criterion,?threshold) ^ hasSparsityValue(?cf,?sv) ^greaterThan(?sv, ?threshold) ->IsRespected(?criterion, false)""")
    #-----------------------------------------------------------------------------------
    rule10=Imp()
    rule10.set_as_rule("""Counterfactual(?cf)^ DiversityProperty(?criterion) ^Follow(?cf, ?criterion) ^ hasDiversityThresholdValue(?criterion,?threshold) ^ hasDiversityValue(?cf,?dv) ^greaterThan(?dv, ?threshold) ->IsRespected(?criterion, true)""")
    rule11=Imp()
    rule11.set_as_rule("""Counterfactual(?cf)^ DiversityProperty(?criterion) ^Follow(?cf, ?criterion) ^ hasDiversityThresholdValue(?criterion,?threshold) ^ hasDiversityValue(?cf,?dv) ^lessThan(?dv, ?threshold) ->IsRespected(?criterion, false)""") 
onto.imported_ontologies.append(Time)
onto.save(file = "CounterfactualValidationOntology", format = "rdfxml")
cv=get_ontology("C:\\Users\\sarbaoui01\\Counterfactual-explanation\\CounterfactualValidationOntology").load()
print(list(cv.classes()))