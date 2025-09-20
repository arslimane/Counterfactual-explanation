from owlready2 import *
CEVO=get_ontology(".//RDF_files//CEVO_onto.rdf").load()
def init_Onto(o,name):
    while (len(list(o.classes()))!=0):
        if(o):
            o.destroy()
        o=get_ontology(name)
    o=get_ontology(name).load()
    return o


CEVO=init_Onto(CEVO,".//RDF_files//CEVO_onto.rdf")
from owlready2 import *

# Create an ontology
onto2 = get_ontology("http://example.org/manufacturing_ontology.owl")

with CEVO:
    # Define Classes
    class AssemblyLine(Thing): pass
    class Equipment(Thing): pass
    class Product(Thing): pass
    class Part(Thing): pass
    class RoboticArm(Equipment): pass
    class ConveyorSystem(Equipment): pass
    class ManufactureSpecification(Thing): pass
    class TemperatureRangeSpecificationForR1(ManufactureSpecification): pass
    
    # Define Object Properties
    class hasEquipment(ObjectProperty): 
        domain = [AssemblyLine]
        range = [Equipment]
    
    class generatesProduct(ObjectProperty): 
        domain = [AssemblyLine]
        range = [Product]
    
    class hasParts(ObjectProperty): 
        domain = [Product]
        range = [Part]
    
    class handlesPart(ObjectProperty): 
        domain = [RoboticArm]
        range = [Part]
    
    class transportsPart(ObjectProperty): 
        domain = [ConveyorSystem]
        range = [Part]
    
    class hasData(ObjectProperty):
        domain = [AssemblyLine]  
        range = [CEVO.TimeSeriesData]  # Adjusted to Thing or relevant class
    
    class followsManufactureSpecification(ObjectProperty):
        domain = [AssemblyLine]  
        range = [ManufactureSpecification]
    
    # Define Datatype Properties
    class IsValide(DataProperty):
        domain = [ManufactureSpecification]  
        range = [bool]
    
    class hasDescription(DataProperty):
        domain = [AssemblyLine]  
        range = [str]
    
    class hasMark(DataProperty):
        domain = [Equipment]  
        range = [str]
    
    class isDefected(DataProperty):
        domain = [Product]  
        range = [bool]
    
    class hasType(DataProperty):
        domain = [Part]  
        range = [str]

    class isMissing(DataProperty):
        domain = [Part]  
        range = [bool]

    # Define Rules (ensure the logic is correct)
    rule1 = Imp()  
    rule2 = Imp() 
    rule3 = Imp()
    rule4 = Imp() 
    rule5 = Imp()   
    
    rule1.set_as_rule("""
        AssemblyLine(?e) ^ Counterfactual(?cf) ^ hasData(?e, ?cf) ^
        TemperatureRangeSpecificationForR1(?trsp) ^ followsManufactureSpecification(?e, ?trsp) ^
        TimeSeriesCollection(?c) ^ hasDataCollection(?cf, ?c) ^ hasFeature(?c, ?f) ^ 
        hasName(?f, 'Q_VFD1_Temperature') ^ hasValue(?f, ?v) ^ 
        lessThanOrEqual(?v, 94) ^ greaterThanOrEqual(?v, 50) -> 
        IsValide(?trsp, true)
    """)

    rule2.set_as_rule("""
        AssemblyLine(?e) ^ Counterfactual(?cf) ^ hasData(?e, ?cf) ^
        TemperatureRangeSpecificationForR1(?trsp) ^ followsManufactureSpecification(?e, ?trsp) ^
        TimeSeriesCollection(?c) ^ hasDataCollection(?cf, ?c) ^ hasFeature(?c, ?f) ^ 
        hasName(?f, 'Q_VFD1_Temperature') ^ hasValue(?f, ?v) ^ 
        lessThan(?v, 50) -> 
        IsValide(?trsp, false)
    """)

    rule3.set_as_rule("""
        AssemblyLine(?e) ^ Counterfactual(?cf) ^ hasData(?e, ?cf) ^
        TemperatureRangeSpecificationForR1(?trsp) ^ followsManufactureSpecification(?e, ?trsp) ^
        TimeSeriesCollection(?c) ^ hasDataCollection(?cf, ?c) ^ hasFeature(?c, ?f) ^ 
        hasName(?f, 'Q_VFD1_Temperature') ^ hasValue(?f, ?v) ^ 
        greaterThan(?v, 94) -> 
        IsValide(?trsp, false)
    """)

    rule4.set_as_rule("""
        AssemblyLine(?e) ^ Counterfactual(?cf) ^ hasData(?e, ?cf) ^
        DomainSpecification(?ds) ^ Follow(?cf, ?ds) ^
        TemperatureRangeSpecificationForR1(?trsp) ^ followsManufactureSpecification(?e, ?trsp) ^
        IsValide(?trsp, true) -> 
        IsRespected(?ds, true)
    """)

    rule5.set_as_rule("""
        AssemblyLine(?e) ^ Counterfactual(?cf) ^ hasData(?e, ?cf) ^
        DomainSpecification(?ds) ^ Follow(?cf, ?ds) ^
        TemperatureRangeSpecificationForR1(?trsp) ^ followsManufactureSpecification(?e, ?trsp) ^
        IsValide(?trsp, false) -> 
        IsRespected(?ds, false)
    """)

   
   
# Save and Test the Ontology
CEVO.save(".//RDF_files//manufacturing_ontology.owl")