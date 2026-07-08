"""
End-to-end battery explainability KG export.

For one (query, [valid CF...]) tuple this builds a self-contained OWL graph
that ties together cell datasheet, time-series aggregates, model
prediction, counterfactual modifications, and the physical phenomena
those modifications represent. SPARQL queries are then executed against
the populated graph and their results embedded into a narrative
`summary.md`.

Output (all written to `output_dir` per use case):
  {run_id}_graph.owl   - RDF/XML of the populated KG
  {run_id}_graph.json  - Plain-JSON snapshot of context for tooling
  {run_id}_summary.md  - Narrative report with executed SPARQL results
"""
from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

import numpy as np
from owlready2 import World

from ontology.code.cell_datasheet import CellDatasheet
from owlready2 import sync_reasoner_pellet

from ontology.code.ontology_injector import (
    _active_charge_mask,
    _compute_aggregates,
    inject_cf,
)


def _run_reasoner_and_tag(world, onto) -> None:
    """Run Pellet on the *given world* (not default_world) and persist each
    CF's realism classification as an *asserted* type.

    Pellet infers the ``Unrealistic*`` subclasses only into the in-memory
    reasoned view; ``onto.save()`` would otherwise drop them, leaving
    rejected CFs indistinguishable from realistic ones in the serialized
    KG. We therefore re-assert the inferred unrealistic tags (and add
    ``RealisticCounterfactual`` to the rest) so the saved graph keeps the
    full, queryable realism breakdown for traceability."""
    sync_reasoner_pellet(
        world,
        infer_property_values=True,
        infer_data_property_values=True,
    )
    CF = onto.CounterfactualExplanation
    Unrealistic = onto.UnrealisticCounterfactual
    Realistic = onto.RealisticCounterfactual
    for ind in CF.instances():
        classes = list(ind.is_a)
        # Most-specific inferred Unrealistic subclasses on this individual
        # (e.g. NotConformToDatasheet / NotRespectingCFProperties / ...).
        unreal_subs = [
            c for c in classes
            if hasattr(c, "mro") and c is not Unrealistic
            and issubclass(c, Unrealistic)
        ]
        if unreal_subs or Unrealistic in classes:
            # Persist the realism verdict as *asserted* types. Pellet leaves
            # the inferred leaf subclasses in the in-memory is_a, but those
            # are not written by onto.save(); appending the parent (which is
            # not inferred-present) writes a triple that survives, and we
            # rebuild the asserted is_a so the specific leaf tags persist too.
            tags = unreal_subs or [Unrealistic]
            new_is_a = [CF, Unrealistic] + [c for c in tags if c is not Unrealistic]
            # Destroy then re-assert so owlready writes fresh asserted triples
            # (reassigning alone is a no-op when Pellet already inferred them).
            ind.is_a = [CF]
            for c in new_is_a:
                if c not in ind.is_a:
                    ind.is_a.append(c)
        elif Realistic not in ind.is_a:
            ind.is_a.append(Realistic)
from ontology.code.phenomenon_mapping import (
    bootstrap_phenomena,
    bootstrap_episode_schema,
    detect_query_episodes,
    infer_phenomena_from_changes,
    inject_cf_episodes,
    inject_episodes,
    link_cf_resolved_episodes,
    link_cf_to_phenomena,
)


_DEFAULT_THRESHOLDS = {
    "validity":      0.5,
    "proximity":     2.0,
    "sparsity":      3.0,
    "actionability": 0.5,
    "plausibility":  0.5,
}

_DEFAULT_FEATURE_NAMES = ["Current", "Voltage", "Temperature"]
_FEATURE_UNITS = {"Current": "A", "Voltage": "V", "Temperature": "C"}


def export_battery_kg(
    use_case: str,
    valid_cfs: List[Any],
    datasheet: CellDatasheet,
    owl_file: Path,
    output_dir: Path,
    target_kind: str,
    query_instance: Optional[np.ndarray] = None,
    original_pred: Optional[float] = None,
    denorm_fn: Optional[Any] = None,
    feature_names: Optional[List[str]] = None,
    model_name: str = "Battery Model",
    method: str = "unknown",
    run_tag: str = "",
    direction: str = "greater",
    cf_thresholds: Optional[Dict[str, float]] = None,
    run_reasoner: bool = True,
) -> Dict[str, Path]:
    """Build, populate, reason over, and serialize the explainability KG.

    Parameters
    ----------
    use_case        : "battery_soc" | "battery_soh" — labels output only.
    valid_cfs       : list of `Counterfactual` objects (from the generator).
    datasheet       : loaded CellDatasheet.
    owl_file        : path to the battery_xai_ontology OWL.
    output_dir      : destination for the three artefacts.
    target_kind     : "SOC" | "SOH" — drives Family-C SWRL rules.
    query_instance  : (T, 3) input window in normalised space.
    original_pred   : the model's prediction on `query_instance`.
    denorm_fn       : optional callable (T, 3) -> (T, 3) physical units.
    feature_names   : usually ["Current", "Voltage", "Temperature"].
    model_name      : human-readable model identifier.
    method          : "genetic" | "nsga2" | "gradient".
    run_tag         : prefix used in the output filenames.
    direction       : "greater" | "less" — what the CF aims to do.
    cf_thresholds   : per-CF property thresholds (defaults to DEFAULT_CF_*).
    run_reasoner    : if False, skip Pellet (faster smoke tests).
    """
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    run_id = f"{run_tag}_{timestamp}" if run_tag else timestamp
    owl_path = output_dir / f"{run_id}_graph.owl"
    json_path = output_dir / f"{run_id}_graph.json"
    summary_path = output_dir / f"{run_id}_summary.md"

    feature_names = feature_names or _DEFAULT_FEATURE_NAMES
    thresholds = dict(cf_thresholds) if cf_thresholds else dict(_DEFAULT_THRESHOLDS)

    # ------------------------------------------------------------- ontology
    # Fresh World per export so triples don't accumulate across multiple
    # exports running in the same process (e.g. SOC iterates over four
    # query indices and would otherwise see all four cells in each save).
    world = World()
    onto = world.get_ontology(str(owl_file)).load()

    cell_safe = "".join(c if c.isalnum() else "_" for c in datasheet.name)
    spec_ind, spec_iri = datasheet.attach_to_ontology(
        onto, ind_name=f"Spec_{cell_safe}_{run_id}"
    )

    with onto:
        cell_ind = onto.BatteryCell(f"Cell_{cell_safe}_{run_id}")
        if hasattr(onto, "hasBatterySpecification"):
            cell_ind.hasBatterySpecification = [spec_ind]

    phenomena_inds = bootstrap_phenomena(onto, target_kind=target_kind)
    bootstrap_episode_schema(onto)

    # ----- physical-unit conversion for narrative + aggregates -----------
    q_phys = None
    if query_instance is not None:
        q_phys = np.asarray(query_instance, dtype=float)
        if denorm_fn is not None:
            try:
                q_phys = np.asarray(denorm_fn(q_phys), dtype=float)
            except Exception:
                pass
    cf_phys_list: List[Optional[np.ndarray]] = []
    for cf in valid_cfs:
        cf_arr = np.asarray(getattr(cf, "data", cf), dtype=float)
        if denorm_fn is not None:
            try:
                cf_arr = np.asarray(denorm_fn(cf_arr), dtype=float)
            except Exception:
                pass
        cf_phys_list.append(cf_arr)

    cutoff_v = float(datasheet.charge_cutoff_v)
    # Active-charge mask derived from the QUERY: zero-padded (V~0) timesteps are
    # not real measurements, so they must be excluded from the min/mean
    # aggregates that feed the semantic explanation + phenomena inference
    # (matches the validator, which masks via inject_cf). Reused for every CF so
    # both are aggregated over the same real timesteps.
    active_mask = (
        _active_charge_mask(q_phys) if q_phys is not None else None
    )
    query_aggs = (
        _compute_aggregates(q_phys, charge_cutoff_voltage=cutoff_v,
                            active_mask=active_mask)
        if q_phys is not None else {}
    )

    # ----- detect operating episodes on the query --------------------
    # We need a QueryInstance individual on the cell side first (in
    # addition to the per-CF QueryInstance the injector creates) so that
    # episodes have a stable parent to point back at.
    cell_query_ind = None
    if q_phys is not None:
        with onto:
            cell_query_ind = onto.QueryInstance(f"CellQuery_{run_id}")
            if hasattr(onto, "referencesCellSpecification"):
                cell_query_ind.referencesCellSpecification = spec_ind
    episodes = (
        detect_query_episodes(q_phys, datasheet, target_kind)
        if q_phys is not None else []
    )
    inject_episodes(
        onto, cell_ind, cell_query_ind, episodes, phenomena_inds, run_id,
    )
    # Make sure each episode-triggered phenomenon also shows up on the
    # cell.exhibits link so Q5 returns a complete picture.
    if episodes and hasattr(onto, "exhibits"):
        existing_exhib = list(getattr(cell_ind, "exhibits", []) or [])
        for ep in episodes:
            for ph_name in ep["phenomena"]:
                ph_ind = phenomena_inds.get(ph_name)
                if ph_ind is not None and ph_ind not in existing_exhib:
                    existing_exhib.append(ph_ind)
        cell_ind.exhibits = existing_exhib

    # ----- inject each CF + link to phenomena -----------------------------
    cf_records: List[dict] = []
    cf_inds: List[Any] = []
    for idx, cf in enumerate(valid_cfs):
        cf_phys = cf_phys_list[idx]
        cf_aggs = _compute_aggregates(cf_phys, charge_cutoff_voltage=cutoff_v,
                                      active_mask=active_mask)

        cf_pred = float(getattr(cf, "prediction", 0.0))
        prop_scores = _extract_property_scores(cf, thresholds)

        cf_id = f"CF_{run_id}_{idx}"
        cf_ind = inject_cf(
            onto=onto,
            cf_id=cf_id,
            cf_array=cf_phys,
            query_array=q_phys if q_phys is not None else cf_phys,
            original_pred=float(original_pred) if original_pred is not None else 0.0,
            target_pred=cf_pred,
            target_kind=target_kind,
            cell_spec_iri=spec_iri,
            thresholds=thresholds,
            property_scores=prop_scores,
            charge_cutoff_voltage=cutoff_v,
            query_id=f"Query_{run_id}_{idx}",
            detailed=False,
        )
        cf_inds.append(cf_ind)

        mapped = infer_phenomena_from_changes(
            query_aggs=query_aggs,
            cf_aggs=cf_aggs,
            target_kind=target_kind,
            direction=direction,
            datasheet=datasheet,
        )
        link_cf_to_phenomena(
            onto, cf_ind, mapped, cell_ind=cell_ind,
            phenomena_inds=phenomena_inds,
        )
        resolved_eps = link_cf_resolved_episodes(
            onto, cf_ind, cf_phys, episodes, datasheet,
        )

        cf_records.append({
            "id": cf_id,
            "prediction": cf_pred,
            "delta_pred": cf_pred - float(original_pred or 0.0),
            "realistic": bool(getattr(cf, "realistic", False)),
            "violations": list(getattr(cf, "violations", []) or []),
            "property_scores": prop_scores,
            "aggregates": cf_aggs,
            "phenomena": [
                {
                    "individual": m["individual"],
                    "label": _phenomenon_label(m["individual"]),
                    "evidence": m["evidence"],
                    "change": m.get("change"),
                }
                for m in mapped
            ],
            "feature_changes": _per_feature_changes(
                q_phys, cf_phys, feature_names,
            ),
            "resolved_episodes": [
                {
                    "individual": ep["individual"],
                    "class": ep["class"],
                    "label": ep["label"],
                    "narrative": ep["narrative"],
                }
                for ep in resolved_eps
            ],
            "cf_episodes": [],
        })

    # ----- reason over the populated graph --------------------------------
    if run_reasoner:
        try:
            _run_reasoner_and_tag(world, onto)
            for rec in cf_records:
                cf_ind = onto.search_one(iri=f"*{rec['id']}")
                if cf_ind is not None:
                    classes = [c.name for c in cf_ind.is_a if hasattr(c, "name")]
                    rec["inferred_classes"] = classes
                    rec["realistic"] = "RealisticCounterfactual" in classes
        except Exception as exc:
            # Pellet is optional for the PoC; record the failure but keep going.
            for rec in cf_records:
                rec.setdefault("inferred_classes", [])
            print(f"  [KG] reasoner skipped: {exc}")

    # ----- detect operating episodes on each realistic CF -------------
    for idx, rec in enumerate(cf_records):
        if not rec.get("realistic"):
            continue
        cf_phys = cf_phys_list[idx]
        if cf_phys is None:
            continue
        cf_eps = detect_query_episodes(cf_phys, datasheet, target_kind)
        inject_cf_episodes(
            onto, cf_inds[idx], cf_eps, phenomena_inds, run_id, rec["id"],
        )
        rec["cf_episodes"] = [
            {k: v for k, v in ep.items() if k != "ind"}
            for ep in cf_eps
        ]

    # ----- save OWL + JSON ------------------------------------------------
    onto.save(file=str(owl_path), format="rdfxml")

    query_stats = _query_statistics(q_phys, feature_names)
    context = {
        "metadata": {
            "use_case": use_case,
            "target_kind": target_kind,
            "direction": direction,
            "method": method,
            "model": model_name,
            "run_id": run_id,
            "generated": datetime.now().isoformat(),
            "owl_file": str(owl_file),
        },
        "cell": {
            "name": datasheet.name,
            "individual": cell_ind.name,
            "spec_iri": spec_iri,
            "nominal_v": float(datasheet.nominal_v),
            "nominal_capacity_ah": float(datasheet.nominal_capacity_ah),
            "charge_cutoff_v": float(datasheet.charge_cutoff_v),
            "discharge_cutoff_v": float(datasheet.discharge_cutoff_v),
            "max_operating_temp": float(datasheet.max_operating_temp),
            "min_operating_temp": float(datasheet.min_operating_temp),
            "max_continuous_current": float(datasheet.max_continuous_current),
            "max_charge_current": float(datasheet.max_charge_current),
            "part_number": datasheet.part_number,
        },
        "prediction": {
            "original_value": (
                float(original_pred) if original_pred is not None else None
            ),
            "target_kind": target_kind,
            "direction": direction,
        },
        "query_statistics": query_stats,
        "query_aggregates": query_aggs,
        "thresholds": thresholds,
        "operating_episodes": [
            {k: v for k, v in ep.items() if k != "ind"}
            for ep in episodes
        ],
        "counterfactuals": cf_records,
    }
    json_path.write_text(
        json.dumps(context, indent=2, default=str), encoding="utf-8"
    )

    sparql_results = _run_sparql_queries(target_kind, world)
    summary_md = _build_summary_md(context, sparql_results)
    summary_path.write_text(summary_md, encoding="utf-8")

    return {
        "kg_file": owl_path,
        "json_file": json_path,
        "summary_file": summary_path,
    }


# --------------------------------------------------------------------- helpers

def _phenomenon_label(individual_name: str) -> str:
    from ontology.code.phenomenon_mapping import (
        CANONICAL_PHENOMENA, OBSERVABLE_PHENOMENA,
    )
    for spec in CANONICAL_PHENOMENA:
        if spec["individual"] == individual_name:
            return spec["label"]
    for entries in OBSERVABLE_PHENOMENA.values():
        for spec in entries:
            if spec["individual"] == individual_name:
                return spec["label"]
    return individual_name


def _observable_lookup_by_individual() -> Dict[str, dict]:
    """Flat {individual_name: spec} index over all OBSERVABLE_PHENOMENA
    so the summary renderer can pull `observability`, `mitigation_hint`
    and `references` for each detected episode."""
    from ontology.code.phenomenon_mapping import OBSERVABLE_PHENOMENA
    out: Dict[str, dict] = {}
    for entries in OBSERVABLE_PHENOMENA.values():
        for spec in entries:
            out[spec["individual"]] = spec
    return out


def _extract_property_scores(cf, thresholds: dict) -> dict:
    """Map a Counterfactual's stored metrics onto the keys the injector
    expects. Falls back to the threshold value (assume "passes") when an
    attribute is missing."""
    scores: Dict[str, float] = {}
    fallback = {
        "validity":      float(thresholds.get("validity", 0.5)),
        "proximity":     float(thresholds.get("proximity", 0.5)),
        "sparsity":      float(thresholds.get("sparsity", 0.5)),
        "actionability": float(thresholds.get("actionability", 0.5)),
        "plausibility":  float(thresholds.get("plausibility", 0.5)),
    }
    for key in fallback:
        scores[key] = float(getattr(cf, key, fallback[key]) or fallback[key])
    return scores


def _query_statistics(
    q_phys: Optional[np.ndarray],
    feature_names: List[str],
) -> Dict[str, dict]:
    if q_phys is None:
        return {}
    stats: Dict[str, dict] = {}
    arr = np.asarray(q_phys, dtype=float)
    if arr.ndim != 2:
        return stats
    n_feat = min(arr.shape[1], len(feature_names))
    for i in range(n_feat):
        col = arr[:, i]
        stats[feature_names[i]] = {
            "min": float(np.min(col)),
            "max": float(np.max(col)),
            "mean": float(np.mean(col)),
            "std": float(np.std(col)),
            "p95": float(np.percentile(col, 95)),
            "p05": float(np.percentile(col, 5)),
            "unit": _FEATURE_UNITS.get(feature_names[i], ""),
        }
    return stats


def _per_feature_changes(
    q_phys: Optional[np.ndarray],
    cf_phys: Optional[np.ndarray],
    feature_names: List[str],
) -> List[dict]:
    if q_phys is None or cf_phys is None:
        return []
    out: List[dict] = []
    n_feat = min(q_phys.shape[1], cf_phys.shape[1], len(feature_names))
    for i in range(n_feat):
        q_col = q_phys[:, i]
        c_col = cf_phys[:, i]
        q_mean = float(np.mean(q_col))
        c_mean = float(np.mean(c_col))
        out.append({
            "feature": feature_names[i],
            "unit": _FEATURE_UNITS.get(feature_names[i], ""),
            "query": {
                "min": float(np.min(q_col)),
                "max": float(np.max(q_col)),
                "mean": q_mean,
                "p95": float(np.percentile(q_col, 95)),
            },
            "cf": {
                "min": float(np.min(c_col)),
                "max": float(np.max(c_col)),
                "mean": c_mean,
                "p95": float(np.percentile(c_col, 95)),
            },
            "delta_mean": c_mean - q_mean,
            "direction": "+" if c_mean > q_mean else ("-" if c_mean < q_mean else "0"),
        })
    return out


# --------------------------------------------------------------------- SPARQL

_BASE_PREFIX = "http://www.semanticweb.org/battery-xai-ontology#"

_SPARQL_QUERIES = {
    "Q1_cell_metadata": (
        "Cell + datasheet specification triples.",
        """
        PREFIX onto: <{base}>
        SELECT ?cell ?spec ?vNominal ?capacity ?vCharge ?vDischarge
        WHERE {{
          ?cell a onto:BatteryCell .
          OPTIONAL {{ ?cell onto:hasBatterySpecification ?spec .
            OPTIONAL {{ ?spec onto:hasNominalVoltageValue ?vNominal }}
            OPTIONAL {{ ?spec onto:hasNominalCapacityValue ?capacity }}
            OPTIONAL {{ ?spec onto:hasChargeCutoffVoltage ?vCharge }}
            OPTIONAL {{ ?spec onto:hasDischargeCutoffVoltage ?vDischarge }}
          }}
        }}
        """
    ),
    "Q2_counterfactuals": (
        "All injected counterfactuals with original/target predictions.",
        """
        PREFIX onto: <{base}>
        SELECT ?cf ?orig ?target ?kind
        WHERE {{
          ?cf a onto:CounterfactualExplanation .
          OPTIONAL {{ ?cf onto:hasOriginalValue ?orig }}
          OPTIONAL {{ ?cf onto:hasTargetValue ?target }}
          OPTIONAL {{ ?cf onto:hasPredictedTarget ?kind }}
        }}
        """
    ),
    "Q3_cf_aggregates": (
        "Aggregate features of each CF time series.",
        """
        PREFIX onto: <{base}>
        SELECT ?cf ?vmax ?vmin ?tmean ?imaxCharge
        WHERE {{
          ?cf a onto:CounterfactualExplanation ;
              onto:hasCounterfactualTimeSeries ?ts .
          OPTIONAL {{ ?ts onto:hasMaxVoltage ?vmax }}
          OPTIONAL {{ ?ts onto:hasMinVoltage ?vmin }}
          OPTIONAL {{ ?ts onto:hasMeanTemperature ?tmean }}
          OPTIONAL {{ ?ts onto:hasMaxChargeCurrentInSeries ?imaxCharge }}
        }}
        """
    ),
    "Q4_cf_phenomena": (
        "Phenomena explaining each CF (CF -> CR -> PE -> Phenomenon).",
        """
        PREFIX onto: <{base}>
        SELECT ?cf ?phenomenon ?label ?evidence
        WHERE {{
          ?cf a onto:CounterfactualExplanation ;
              onto:revealsCausalRelationship ?cr .
          ?cr onto:explainedByPhenomenon ?pe .
          ?pe onto:invokesPhenomenon ?phenomenon .
          OPTIONAL {{ ?phenomenon onto:hasPhenomenonName ?label }}
          OPTIONAL {{ ?pe onto:hasPhenomenonExplanationText ?evidence }}
        }}
        """
    ),
    "Q5_cell_phenomena": (
        "Phenomena exhibited by the cell under investigation.",
        """
        PREFIX onto: <{base}>
        SELECT ?cell ?phenomenon ?label ?description
        WHERE {{
          ?cell a onto:BatteryCell ;
                onto:exhibits ?phenomenon .
          OPTIONAL {{ ?phenomenon onto:hasPhenomenonName ?label }}
          OPTIONAL {{ ?phenomenon onto:hasPhenomenonDescription ?description }}
        }}
        """
    ),
    "Q6_cell_episodes": (
        "Operating episodes detected on the cell -> the phenomenon each "
        "episode triggers (the 'what happened to this cell' chain).",
        """
        PREFIX onto: <{base}>
        SELECT ?episode ?narrative ?severity ?phenomenon ?phLabel
        WHERE {{
          ?cell a onto:BatteryCell ;
                onto:experiencedEpisode ?episode .
          OPTIONAL {{ ?episode onto:hasEpisodeNarrative ?narrative }}
          OPTIONAL {{ ?episode onto:hasEpisodeSeverity ?severity }}
          OPTIONAL {{ ?episode onto:triggersPhenomenon ?phenomenon .
            OPTIONAL {{ ?phenomenon onto:hasPhenomenonName ?phLabel }}
          }}
        }}
        """
    ),
    "Q7_cf_resolves_episodes": (
        "Which episode each counterfactual resolves (CF -> "
        "cfResolvesEpisode -> Episode).",
        """
        PREFIX onto: <{base}>
        SELECT ?cf ?episode ?narrative
        WHERE {{
          ?cf onto:cfResolvesEpisode ?episode .
          OPTIONAL {{ ?episode onto:hasEpisodeNarrative ?narrative }}
        }}
        """
    ),
    "Q8_observable_phenomena": (
        "End-to-end observable-phenomena explainer: for each detected "
        "episode, the phenomenon it triggers, the observability rule "
        "that defines that phenomenon, the actual numeric signal that "
        "fired, and the recommended mitigation.",
        """
        PREFIX onto: <{base}>
        SELECT ?episode ?phLabel ?observability ?signal ?mitigation
        WHERE {{
          ?cell a onto:BatteryCell ;
                onto:experiencedEpisode ?episode .
          ?episode onto:triggersPhenomenon ?ph .
          OPTIONAL {{ ?ph onto:hasPhenomenonName ?phLabel }}
          OPTIONAL {{ ?ph onto:hasObservabilityRule ?observability }}
          OPTIONAL {{ ?episode onto:hasObservedSignal ?signal }}
          OPTIONAL {{ ?ph onto:hasMitigationHint ?mitigation }}
        }}
        """
    ),
    "Q9_cf_episodes": (
        "Operating episodes detected on each CF (Episode -> "
        "episodeOfCF -> CF).",
        """
        PREFIX onto: <{base}>
        SELECT ?cf ?episode ?narrative ?severity ?phenomenon ?phLabel
        WHERE {{
          ?episode onto:episodeOfCF ?cf .
          OPTIONAL {{ ?episode onto:hasEpisodeNarrative ?narrative }}
          OPTIONAL {{ ?episode onto:hasEpisodeSeverity ?severity }}
          OPTIONAL {{ ?episode onto:triggersPhenomenon ?phenomenon .
            OPTIONAL {{ ?phenomenon onto:hasPhenomenonName ?phLabel }}
          }}
        }}
        """
    ),
}


def _run_sparql_queries(target_kind: str, world) -> List[dict]:
    """Execute each query against the populated world and return
    serialisable rows. Failures are caught per-query so one bad query
    doesn't kill the whole report."""
    out: List[dict] = []
    for key, (description, template) in _SPARQL_QUERIES.items():
        query = template.format(base=_BASE_PREFIX).strip()
        try:
            # Properties added at runtime (experiencedEpisode,
            # episodeOfCF, cfResolvesEpisode, triggersPhenomenon)
            # skip owlready2's default IRI-validation pass.
            rows = list(world.sparql(query, error_on_undefined_entities=False))
            rendered = [
                [_render_cell(c) for c in row]
                for row in rows
            ]
            out.append({
                "id": key,
                "description": description,
                "query": query,
                "headers": _extract_select_vars(query),
                "rows": rendered,
                "error": None,
            })
        except Exception as exc:
            out.append({
                "id": key,
                "description": description,
                "query": query,
                "headers": _extract_select_vars(query),
                "rows": [],
                "error": str(exc),
            })
    return out


def _render_cell(value: Any) -> str:
    if value is None:
        return ""
    name = getattr(value, "name", None)
    if name:
        return name
    if isinstance(value, float):
        return f"{value:.4f}"
    return str(value)


def _extract_select_vars(query: str) -> List[str]:
    upper = query.upper()
    sel = upper.find("SELECT")
    where = upper.find("WHERE")
    if sel == -1 or where == -1:
        return []
    raw = query[sel + len("SELECT"):where].strip()
    return [tok.lstrip("?") for tok in raw.split() if tok.startswith("?")]


# --------------------------------------------------------------------- summary

def _md_table(headers: List[str], rows: List[List[str]]) -> str:
    if not headers:
        return "_(no result variables)_"
    head = "| " + " | ".join(headers) + " |"
    sep = "| " + " | ".join("---" for _ in headers) + " |"
    if not rows:
        return "\n".join([head, sep, "| " + " | ".join("_(empty)_" for _ in headers) + " |"])
    body = []
    for row in rows:
        cells = list(row) + [""] * (len(headers) - len(row))
        cells = [str(c) if c != "" else "_(unbound)_" for c in cells[: len(headers)]]
        body.append("| " + " | ".join(cells) + " |")
    return "\n".join([head, sep] + body)


def _build_summary_md(context: dict, sparql_results: List[dict]) -> str:
    meta = context["metadata"]
    cell = context["cell"]
    pred = context["prediction"]
    stats = context.get("query_statistics", {})
    cfs = context.get("counterfactuals", [])
    episodes = context.get("operating_episodes", [])

    lines: List[str] = []
    lines.append(f"# {meta['target_kind']} Knowledge Graph Result")
    lines.append("")
    lines.append(f"- **Use case**: `{meta['use_case']}`")
    lines.append(f"- **Method**: `{meta['method']}`")
    lines.append(f"- **Model**: {meta['model']}")
    lines.append(f"- **Direction**: {meta['direction']} (CF aims to "
                 f"{'increase' if meta['direction'] == 'greater' else 'decrease'} "
                 f"{meta['target_kind']})")
    lines.append(f"- **Run id**: `{meta['run_id']}`")
    lines.append(f"- **Generated**: {meta['generated']}")
    lines.append("")

    # ---- Cell ---------------------------------------------------------
    lines.append("## 1. Cell under investigation")
    lines.append("")
    lines.append(f"- **Name**: {cell['name']}")
    if cell.get("part_number"):
        lines.append(f"- **Part number**: {cell['part_number']}")
    lines.append(f"- **Individual**: `{cell['individual']}`")
    lines.append(f"- **Nominal voltage**: {cell['nominal_v']:.3f} V")
    lines.append(f"- **Nominal capacity**: {cell['nominal_capacity_ah']:.3f} Ah")
    lines.append(f"- **Charge cutoff**: {cell['charge_cutoff_v']:.3f} V")
    lines.append(f"- **Discharge cutoff**: {cell['discharge_cutoff_v']:.3f} V")
    lines.append(f"- **Operating temperature**: "
                 f"{cell['min_operating_temp']:.1f} C to "
                 f"{cell['max_operating_temp']:.1f} C")
    lines.append(f"- **Max charge current (datasheet)**: "
                 f"{cell['max_charge_current']:.3f} A")
    lines.append(f"- **Max continuous current**: "
                 f"{cell['max_continuous_current']:.3f} A")
    lines.append("")

    # ---- Input data summary -------------------------------------------
    lines.append("## 2. Input time-series summary")
    lines.append("")
    if stats:
        headers = ["Feature", "Unit", "Min", "Max", "Mean", "Std", "P05", "P95"]
        rows = []
        for feat, s in stats.items():
            rows.append([
                feat, s["unit"],
                f"{s['min']:.4f}", f"{s['max']:.4f}",
                f"{s['mean']:.4f}", f"{s['std']:.4f}",
                f"{s['p05']:.4f}", f"{s['p95']:.4f}",
            ])
        lines.append(_md_table(headers, rows))
    else:
        lines.append("_(no query data provided)_")
    lines.append("")

    # ---- Prediction ---------------------------------------------------
    lines.append("## 3. Model prediction on the query")
    lines.append("")
    if pred["original_value"] is not None:
        lines.append(f"The model **{meta['model']}** predicts "
                     f"**{meta['target_kind']} = {pred['original_value']:.4f}** "
                     f"for the cell above using the input window summarised in "
                     f"section 2.")
    else:
        lines.append("_(no original prediction available)_")
    lines.append("")
    lines.append(f"The counterfactual generator (`{meta['method']}`) was asked "
                 f"to find inputs whose predicted {meta['target_kind']} would be "
                 f"**{meta['direction']}** than this baseline.")
    lines.append("")

    # ---- What happened to the cell (operating episodes) -------------
    target = meta["target_kind"]
    lines.append("## 4. What happened to this cell (observable phenomena)")
    lines.append("")
    if target == "SOH":
        lines.append(
            "We track a small, scientifically-grounded set of phenomena "
            "that can be detected directly from the I / V / T traces of "
            "this single window. For **SOH** the catalogue is: "
            "polarization-driven voltage curve shift, internal "
            "resistance growth, capacity fade via shortened CC phase, "
            "and temperature rise under load. Each carries an "
            "observability rule, a mitigation hint and the citations "
            "that ground it."
        )
    elif target == "SOC":
        lines.append(
            "We track a small, scientifically-grounded set of phenomena "
            "that can be detected directly from the I / V / T traces of "
            "this single window. For **SOC** the catalogue is: "
            "temperature effect on V<->SOC, voltage hysteresis between "
            "charge and discharge, and polarization overpotential / IR "
            "drop. Each carries an observability rule, a mitigation "
            "hint and the citations that ground it."
        )
    lines.append("")

    if not episodes:
        lines.append(
            f"No phenomenon from the {target} catalogue fired on this "
            f"window: the I / V / T traces stayed inside the healthy "
            f"envelope (no excessive |dV/dt|, no abnormal dV/dI, no "
            f"shortened CC, no excessive heating / hysteresis / "
            f"polarization sag)."
        )
        lines.append("")
    else:
        lines.append(
            f"**{len(episodes)} observable phenomenon event(s)** were "
            f"detected. Each is materialised as an `OperatingEpisode` "
            f"individual in the KG and linked to the underlying "
            f"`BatteryPhenomenon` it instantiates."
        )
        lines.append("")
        catalogue_lookup = _observable_lookup_by_individual()
        for ep in episodes:
            ph_indivs = ep["phenomena"]
            primary_indiv = ph_indivs[0] if ph_indivs else None
            spec = catalogue_lookup.get(primary_indiv) if primary_indiv else None
            ph_labels = ", ".join(
                _phenomenon_label(p) for p in ph_indivs
            ) or "(no phenomenon mapped)"
            lines.append(
                f"- **{ep['label']}** "
                f"(`{ep['individual']}`, severity = `{ep['severity']}`)"
            )
            lines.append(
                f"  - When: timesteps {ep['start_step']}-{ep['end_step']} "
                f"({ep['duration_steps']} steps)"
            )
            lines.append(
                f"  - Magnitude: {ep['magnitude']:.4f} "
                f"{ep['magnitude_unit']}"
            )
            lines.append(f"  - Narrative: {ep['narrative']}")
            if ep.get("observed_signal"):
                lines.append(
                    f"  - **Observed signal**: {ep['observed_signal']}"
                )
            lines.append(f"  - Triggers phenomenon(a): {ph_labels}")
            if spec is not None:
                lines.append(
                    f"  - **Phenomenon class**: `{spec['class_name']}`"
                )
                lines.append(
                    f"  - **Observability rule**: {spec['observability']}"
                )
                lines.append(
                    f"  - **Mitigation hint**: {spec['mitigation_hint']}"
                )
                if spec.get("references"):
                    refs = "; ".join(spec["references"])
                    lines.append(f"  - **References**: {refs}")
        lines.append("")

    # ---- CFs and phenomena -------------------------------------------
    lines.append(f"## 5. Counterfactual explanations ({len(cfs)})")
    lines.append("")
    if not cfs:
        lines.append("_(no valid counterfactuals were produced)_")
    for rec in cfs:
        lines.append(f"### {rec['id']}")
        lines.append("")
        lines.append(f"- **Predicted {meta['target_kind']}**: "
                     f"{rec['prediction']:.4f} "
                     f"(delta = {rec['delta_pred']:+.4f} vs original)")
        lines.append(f"- **Realistic (post-Pellet)**: "
                     f"{'yes' if rec['realistic'] else 'no'}")
        if rec.get("inferred_classes"):
            classes = ", ".join(c for c in rec["inferred_classes"]
                                if c != "CounterfactualExplanation")
            lines.append(f"- **Inferred classes**: {classes}")
        if rec.get("violations"):
            vparts = []
            for v in rec["violations"]:
                if isinstance(v, dict):
                    s = str(v.get("rule", "?"))
                    if v.get("family"):
                        s += f" [Family {v['family']}]"
                    cf_val, lim_val = v.get("cf_value"), v.get("limit_value")
                    if isinstance(cf_val, (int, float)) and \
                       isinstance(lim_val, (int, float)):
                        s += f": {cf_val:.6g} vs limit {lim_val:.6g}"
                    vparts.append(s)
                else:
                    vparts.append(str(v))
            lines.append(f"- **Violations**: {'; '.join(vparts)}")
        lines.append("")

        # feature changes
        fc = rec.get("feature_changes") or []
        if fc:
            lines.append("**Feature modifications (physical units):**")
            lines.append("")
            headers = ["Feature", "Unit",
                       "Q mean", "CF mean",
                       "Q max", "CF max",
                       "Q min", "CF min",
                       "Delta mean", "Direction"]
            rows = []
            for f in fc:
                rows.append([
                    f["feature"], f["unit"],
                    f"{f['query']['mean']:.4f}", f"{f['cf']['mean']:.4f}",
                    f"{f['query']['max']:.4f}", f"{f['cf']['max']:.4f}",
                    f"{f['query']['min']:.4f}", f"{f['cf']['min']:.4f}",
                    f"{f['delta_mean']:+.4f}", f["direction"],
                ])
            lines.append(_md_table(headers, rows))
            lines.append("")

        # phenomena
        phens = rec.get("phenomena") or []
        if phens:
            lines.append("**Modifications represent the following phenomena:**")
            lines.append("")
            for p in phens:
                lines.append(f"- **{p['label']}** (`{p['individual']}`)")
                lines.append(f"  - Evidence: {p['evidence']}")
                if p.get("change"):
                    ch = p["change"]
                    lines.append(f"  - Aggregate shift: "
                                 f"{ch['query']:.4f} -> {ch['cf']:.4f} "
                                 f"(delta = {ch['delta']:+.4f})")
            lines.append("")
        else:
            lines.append("_(no phenomenon mapping triggered for this CF)_")
            lines.append("")

        # CF-specific observable episodes
        cf_eps = rec.get("cf_episodes") or []
        if cf_eps:
            lines.append(
                "**CF observable episodes (detected on the CF window):**"
            )
            lines.append("")
            for ep in cf_eps:
                ph_indivs = ep.get("phenomena", [])
                ph_labels = ", ".join(
                    _phenomenon_label(p) for p in ph_indivs
                ) or "(no phenomenon mapped)"
                lines.append(
                    f"- **{ep['label']}** "
                    f"(`{ep['individual']}`, severity = `{ep['severity']}`)"
                )
                lines.append(
                    f"  - When: timesteps {ep['start_step']}-{ep['end_step']} "
                    f"({ep['duration_steps']} steps)"
                )
                lines.append(
                    f"  - Magnitude: {ep['magnitude']:.4f} "
                    f"{ep['magnitude_unit']}"
                )
                lines.append(f"  - Narrative: {ep['narrative']}")
                if ep.get("observed_signal"):
                    lines.append(
                        f"  - **Observed signal**: {ep['observed_signal']}"
                    )
                lines.append(f"  - Triggers phenomenon(a): {ph_labels}")
            lines.append("")

        # episode resolution
        resolved = rec.get("resolved_episodes") or []
        if resolved:
            lines.append(
                "**This CF resolves the following operating episodes "
                "(from section 4):**"
            )
            lines.append("")
            for ep in resolved:
                lines.append(f"- {ep['label']} (`{ep['individual']}`)")
                lines.append(f"  - {ep['narrative']}")
            lines.append("")
        elif episodes:
            lines.append(
                "_(this CF does not resolve any of the cell's operating "
                "episodes from section 4)_"
            )
            lines.append("")

    # ---- SPARQL section ----------------------------------------------
    lines.append("---")
    lines.append("")
    lines.append("## 6. SPARQL queries and results")
    lines.append("")
    lines.append(
        "The nine queries below were executed against the populated "
        "graph (`*_graph.owl`)."
    )
    lines.append("")
    for q in sparql_results:
        lines.append(f"### {q['id']} - {q['description']}")
        lines.append("")
        lines.append("```sparql")
        lines.append(q["query"])
        lines.append("```")
        lines.append("")
        if q.get("error"):
            lines.append(f"_Query failed_: `{q['error']}`")
        else:
            lines.append(_md_table(q["headers"], q["rows"]))
        lines.append("")

    # ---- Files --------------------------------------------------------
    lines.append("---")
    lines.append("")
    lines.append("## 7. Artefacts")
    lines.append("")
    lines.append(f"- OWL graph: `{meta['run_id']}_graph.owl`")
    lines.append(f"- JSON context: `{meta['run_id']}_graph.json`")
    lines.append(f"- This summary: `{meta['run_id']}_summary.md`")
    lines.append("")
    lines.append(f"_Source ontology_: `{meta['owl_file']}`")
    lines.append("")

    return "\n".join(lines)
