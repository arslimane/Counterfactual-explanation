"""
Complete Module III (phenomena and degradation) of BattXAI-O so that the
deployed ontology matches the design described in the article.

Input : Data/Ontologies/Energetic/battery_xai_ontology.owl      (v1, used for
        all published runs; left untouched)
Output: Data/Ontologies/Energetic/battery_xai_ontology_v2.owl

Only Module III content and the explanation layer change. Rule Families A-D,
the classes they read and every data property used for a verdict are left
as they are, so accept/reject verdicts and Family D relation assignments are
identical under v1 and v2; v2 only adds what a chain retrieves:

  * governing laws: Law_Arrhenius (Arrhenius ageing), Law_ChargeConservation
    (Coulomb counting, replacing a Butler-Volmer link), Butler-Volmer kinetics
    for the two lithium-plating chains;
  * the Coulomb-counting chain is re-explained by charge balance instead of
    charge-transfer kinetics;
  * Relation_ArrheniusAging is typed indirect (temperature acts through the
    mediating SEI-growth mechanism);
  * leadsTo links from the degradation mechanisms to capacity fade
    (degradation-mode mapping of Birkl et al. 2017);
  * ScientificReference individuals (DOI-verified) attached to every
    PhenomenonExplanation through supportedByReference.
"""
from __future__ import annotations

from pathlib import Path

from owlready2 import get_ontology, sync_reasoner_pellet, types

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "Data" / "Ontologies" / "Energetic" / "battery_xai_ontology.owl"
DST = SRC.with_name("battery_xai_ontology_v2.owl")

REFERENCES = {
    "Ref_Birkl2017": ("10.1016/j.jpowsour.2016.12.011", 2017,
                      "Birkl, Roberts, McTurk, Bruce, Howey",
                      "Degradation diagnostics for lithium ion cells"),
    "Ref_Waldmann2014": ("10.1016/j.jpowsour.2014.03.112", 2014,
                         "Waldmann, Wilka, Kasper, Fleischhammer, Wohlfahrt-Mehrens",
                         "Temperature dependent ageing mechanisms in Lithium-ion "
                         "batteries - A Post-Mortem study"),
    "Ref_How2019": ("10.1109/ACCESS.2019.2942213", 2019, "How, Hannan, Hossain Lipu, Ker",
                    "State of Charge Estimation for Lithium-Ion Batteries Using "
                    "Model-Based and Data-Driven Methods: A Review"),
    "Ref_Preger2020": ("10.1149/1945-7111/abae37", 2020,
                       "Preger, Barkholtz, Fresquez, Campbell, Juba, Roman-Kustas, "
                       "Ferreira, Chalamala",
                       "Degradation of Commercial Lithium-Ion Cells as a Function of "
                       "Chemistry and Cycling Conditions"),
}
SUPPORT = {
    "Explanation_OCVSOC": ["Ref_How2019"],
    "Explanation_CoulombCounting": ["Ref_How2019"],
    "Explanation_ArrheniusAging": ["Ref_Waldmann2014", "Ref_Birkl2017"],
    "Explanation_LowTempPlating": ["Ref_Waldmann2014"],
    "Explanation_ChargeCRatePlating": ["Ref_Birkl2017"],
    "Explanation_VoltageStressSEI": ["Ref_Birkl2017"],
    "Explanation_DischargeStress": ["Ref_Preger2020"],
    "Explanation_DODAging": ["Ref_Preger2020"],
}
LEADS_TO = [
    ("Phenomenon_AcceleratedSEIGrowth", "Phenomenon_CapacityFade"),
    ("Phenomenon_SEIGrowth", "Phenomenon_CapacityFade"),
    ("Phenomenon_LithiumPlating", "Phenomenon_CapacityFade"),
    ("Phenomenon_ParticleCracking", "Phenomenon_CapacityFade"),
    ("Phenomenon_LowTempDegradation", "Phenomenon_LithiumPlating"),
]


def main(check: bool = True) -> None:
    onto = get_ontology("file://" + SRC.as_posix()).load()
    ind = lambda n: onto.search_one(iri=f"*#{n}")
    cls = lambda n: onto.search_one(iri=f"*#{n}")
    with onto:
        rel_cls = cls("ElectrochemicalRelation")
        Arr = types.new_class("ArrheniusEquation", (rel_cls,))
        Far = types.new_class("ChargeConservationLaw", (rel_cls,))
        law_arr = Arr("Law_Arrhenius")
        law_q = Far("Law_ChargeConservation")
        law_bv = ind("Law_ButlerVolmer")
        Bal = types.new_class("ChargeBalance", (cls("ElectrochemicalBatteryPhenomenon"),))
        ph_bal = Bal("Phenomenon_ChargeBalance")

        ind("Explanation_ArrheniusAging").invokesLaw = [law_arr]
        ex_c = ind("Explanation_CoulombCounting")
        ex_c.invokesPhenomenon = [ph_bal]
        ex_c.invokesLaw = [law_q]
        for n in ("Explanation_ChargeCRatePlating", "Explanation_LowTempPlating"):
            ind(n).invokesLaw = [law_bv]

        r = ind("Relation_ArrheniusAging")
        r.is_a = [c for c in r.is_a if getattr(c, "name", "") != "DirectCausalRelationship"]
        r.is_a.append(cls("IndirectCausalRelationship"))

        for a, b in LEADS_TO:
            ind(a).leadsTo.append(ind(b))

        Ref = cls("ScientificReference")
        refs = {}
        for name, (doi, year, authors, title) in REFERENCES.items():
            x = Ref(name)
            x.hasDOI = [doi]; x.hasYear = [year]
            x.hasAuthors = [authors]; x.hasTitle_ref = [title]
            refs[name] = x
        for ex, rs in SUPPORT.items():
            ind(ex).supportedByReference = [refs[k] for k in rs]

    onto.save(file=str(DST), format="rdfxml")
    print("written", DST)
    if check:
        v2 = get_ontology("file://" + DST.as_posix()).load()
        with v2:
            sync_reasoner_pellet(infer_property_values=True, infer_data_property_values=True)
        print("Pellet: consistent")


if __name__ == "__main__":
    main()
