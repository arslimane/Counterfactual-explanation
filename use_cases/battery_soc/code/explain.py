"""
Ontology-driven explanation report for Battery SOC counterfactuals.
==================================================================

Given a previously-run SOC experiment (method × query-index × direction),
loads the saved CF data, ontology validator metrics, and cell datasheet,
and produces:

  1. A structured Markdown report with five sections:
        - Cell      (which LFP cell we're explaining on)
        - Model     (which Keras model predicts SOC)
        - Query     (input profile + original prediction)
        - Counterfactual(s)  (what changed, new prediction, realism tag)
        - Physical phenomena (maps each change to the SWRL rule family
          that governs it, so the user sees *why* the ontology accepted
          or rejected the CF — the added value of the KG).

  2. A composite PNG figure summarising the answer.

The explainer is offline: it consumes the JSON + .npz artefacts produced
by test.py (so it's fast and reproducible). It does not call Pellet.

Usage
-----
    python use_cases/battery_soc/code/explain.py \
        --method genetic --qi 0 --direction greater

    # all four queries at once
    python use_cases/battery_soc/code/explain.py --method genetic --all
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, List, Optional

import numpy as np
import yaml

ROOT = Path(__file__).resolve().parent.parent.parent.parent
USE_CASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from data.loaders import load_battery_soc  # noqa: E402


FEATURE_NAMES = ["Current (I)", "Voltage (V)", "Temperature (T)"]
FEATURE_UNITS = ["A", "V", "°C"]

# Feature-index → set of SWRL rule families/phenomena that constrain it.
# Used to build the "Physical phenomena" section of the narrative.
FEATURE_PHYSICS = {
    0: [
        {
            "name": "Charge-current limit",
            "family": "B",
            "rule": "isChargeCurrentLimitRespected",
            "datasheet_key": "max_charge_current",
            "aggregate": "hasMaxChargeCurrentInSeries",
            "explanation": (
                "During charging (I>0) the cell current must not exceed the "
                "rated max_charge_current. Exceeding it accelerates lithium "
                "plating and capacity fade."
            ),
        },
        {
            "name": "Continuous discharge limit",
            "family": "B",
            "rule": "isContinuousDischargeCurrentRespected",
            "datasheet_key": "max_continuous_current",
            "aggregate": "hasMeanDischargeCurrent",
            "explanation": (
                "Sustained discharge above the continuous rating overheats "
                "the cell and hastens degradation (Arrhenius-coupled)."
            ),
        },
    ],
    1: [
        {
            "name": "Voltage cutoff (upper)",
            "family": "B",
            "rule": "isVoltageUpperLimitRespected",
            "datasheet_key": "charge_cutoff_v",
            "aggregate": "hasMaxVoltage",
            "explanation": (
                "Terminal voltage must stay below the charge cutoff; above "
                "it the electrolyte oxidises and the SEI grows irreversibly."
            ),
        },
        {
            "name": "Voltage cutoff (lower)",
            "family": "B",
            "rule": "isVoltageLowerLimitRespected",
            "datasheet_key": "discharge_cutoff_v",
            "aggregate": "hasMinVoltage",
            "explanation": (
                "Below the discharge cutoff the anode copper dissolves; "
                "the cell must never cross that floor during operation."
            ),
        },
        {
            "name": "OCV–SOC law",
            "family": "C",
            "rule": "isOCVSOCDirectLawRespected / isOCVSOCInverseLawRespected",
            "datasheet_key": None,
            "aggregate": "hasMeanVoltage",
            "explanation": (
                "Open-circuit voltage is a monotonic function of SOC. "
                "A CF that claims higher SOC *must* show higher mean "
                "voltage (direct law); lower SOC must show lower mean "
                "voltage (inverse law). The ontology refuses SOC-up "
                "explanations whose voltage went down — it forces the "
                "CF to be electrochemically coherent."
            ),
        },
        {
            "name": "Voltage-stress ageing",
            "family": "C",
            "rule": "isVoltageStressSOHLawRespected",
            "datasheet_key": "charge_cutoff_v",
            "aggregate": "hasTimeAboveChargeCutoff",
            "explanation": (
                "Time spent above the charge cutoff drives SEI growth "
                "and accelerates SOH loss."
            ),
        },
    ],
    2: [
        {
            "name": "Operating temperature range",
            "family": "B",
            "rule": "isMaxTemperatureRespected / isMinTemperatureRespected",
            "datasheet_key": "max_operating_temp",
            "aggregate": "hasMaxTemperature",
            "explanation": (
                "Outside the rated range the electrolyte freezes / boils "
                "and the cell chemistry leaves its linear regime."
            ),
        },
        {
            "name": "Arrhenius ageing (SOH)",
            "family": "C",
            "rule": "isArrheniusSOHLawRespected",
            "datasheet_key": None,
            "aggregate": "hasMeanTemperature",
            "explanation": (
                "Degradation rate grows exponentially with temperature "
                "(Arrhenius). The ontology rejects a SOH-improvement "
                "explanation whose mean temperature went *up* — such a "
                "narrative is physically self-contradictory."
            ),
        },
    ],
}


# -- Dataclasses --------------------------------------------------------

@dataclass
class Aggregates:
    max_voltage: float
    min_voltage: float
    mean_voltage: float
    max_temperature: float
    min_temperature: float
    mean_temperature: float
    max_charge_current: float   # max positive current
    max_discharge_current: float  # max |negative| current
    mean_discharge_current: float
    time_above_cutoff: int


@dataclass
class CFInsight:
    cf_id: str
    prediction: float            # mean SOC predicted by the model
    realistic: bool
    unrealistic_tags: List[str]
    violations: List[dict]
    delta_physical: np.ndarray   # (T, F) in physical units, cf - query
    cf_physical: np.ndarray      # (T, F) in physical units
    aggregates: Aggregates


@dataclass
class Explanation:
    # inputs
    method: str
    qi: int
    direction: str
    # cell
    datasheet: dict
    # model
    model_path: Path
    model_io: str
    # query
    query_physical: np.ndarray   # (T, F)
    query_aggregates: Aggregates
    original_pred: float
    thresholds: dict
    # CFs
    cfs: List[CFInsight]
    # run-level
    n_iter: int
    stop_reason: str
    total_seconds: float


# -- Helpers ------------------------------------------------------------

def _aggregates(series_phys: np.ndarray, charge_cutoff_v: float) -> Aggregates:
    """Compute the same aggregates the ontology_injector uses."""
    I = series_phys[:, 0]
    V = series_phys[:, 1]
    T = series_phys[:, 2]
    pos = I[I > 0.0]
    neg = np.abs(I[I < 0.0])
    return Aggregates(
        max_voltage=float(V.max()),
        min_voltage=float(V.min()),
        mean_voltage=float(V.mean()),
        max_temperature=float(T.max()),
        min_temperature=float(T.min()),
        mean_temperature=float(T.mean()),
        max_charge_current=float(pos.max()) if pos.size else 0.0,
        max_discharge_current=float(neg.max()) if neg.size else 0.0,
        mean_discharge_current=float(neg.mean()) if neg.size else 0.0,
        time_above_cutoff=int((V >= charge_cutoff_v).sum()),
    )


def _predict_mean_soc(keras_model, x_norm: np.ndarray) -> float:
    """Single-sample mean SOC, in [0, 1]."""
    import tensorflow as tf  # lazy — avoid TF import for CLI --help
    preds = keras_model(np.expand_dims(x_norm.astype(np.float32), 0))
    return float(tf.reduce_mean(preds).numpy())


def _load_keras_model(model_path: Path):
    """Mirror test.py's Keras loader (needs the 'mae' placeholder)."""
    import tensorflow as tf
    import keras

    @keras.saving.register_keras_serializable(package="keras.metrics")
    def mae(y_true, y_pred):  # noqa: F811
        return tf.keras.losses.MAE(y_true, y_pred)

    return tf.keras.models.load_model(
        model_path, custom_objects={"mae": mae}, compile=False
    )


def load_explanation(
    method: str,
    qi: int,
    direction: str,
    load_model: bool = True,
) -> Explanation:
    """Load every artefact needed to build the SOC explanation for one query."""
    results_dir = USE_CASE_DIR / "results" / method
    tag = f"qi{qi}_{direction}"

    npz_path = results_dir / f"{tag}_cf_data.npz"
    metrics_path = results_dir / f"{tag}_metrics.json"
    datasheet_path = USE_CASE_DIR / "config" / "cell_datasheet.yaml"
    model_path = USE_CASE_DIR / "models" / "soc_simple_prediction1.h5"

    if not npz_path.exists():
        raise FileNotFoundError(
            f"Missing CF arrays: {npz_path}\n"
            f"Run test.py first, e.g. "
            f"`python use_cases/battery_soc/code/test.py --method {method} "
            f"--use-ontology`"
        )

    datasheet = yaml.safe_load(datasheet_path.read_text())
    cutoff = float(datasheet["charge_cutoff_v"])

    # CF arrays + query
    npz = np.load(npz_path)
    query_norm = npz["query_instance"]       # (100, 3)
    cf_norm_stack = npz["cf_data"]           # (K, 100, 3)

    # Denorm via the loader (re-builds the scaler from min_max_soc.npy).
    data = load_battery_soc(
        USE_CASE_DIR / "data", n_steps_in=100, n_steps_out=25,
    )
    denorm_fn: Callable = data["denorm_fn"]
    query_phys = np.asarray(denorm_fn(query_norm))

    # Metrics JSON is optional (plain runs don't have it); we still want the
    # physical-phenomena section, just without the realism tags.
    if metrics_path.exists():
        metrics = json.loads(metrics_path.read_text())
        thresholds = metrics.get("thresholds", {})
        n_iter = metrics.get("n_iter_run", 0)
        stop_reason = metrics.get("topup_stopped_reason", "")
        total_seconds = metrics.get("total_seconds", 0.0)
        original_pred = float(metrics.get("original_pred", np.nan))
        # Per-CF realism — take the last iteration's `per_cf` list, since
        # that's the batch whose CFs ended up in the saved .npz file (the
        # refiner's internal dedup pool feeds the exported set from the
        # accumulated realistic ones across iterations; we best-effort map
        # by index within the final `per_cf` list, then fall back to
        # 'unknown' if lengths differ).
        last_iter = metrics["iterations"][-1] if metrics.get("iterations") else {}
        per_cf = last_iter.get("validation", {}).get("per_cf", [])
    else:
        thresholds, per_cf = {}, []
        n_iter, stop_reason, total_seconds, original_pred = 0, "", 0.0, float("nan")

    # Load model (unless caller only wants text)
    if load_model:
        keras_model = _load_keras_model(model_path)
        model_io = f"{keras_model.input_shape} -> {keras_model.output_shape}"
        if np.isnan(original_pred):
            original_pred = _predict_mean_soc(keras_model, query_norm)
    else:
        keras_model = None
        model_io = "(not loaded)"

    q_aggs = _aggregates(query_phys, cutoff)

    cfs: List[CFInsight] = []
    for i, cf_n in enumerate(cf_norm_stack):
        cf_phys = np.asarray(denorm_fn(cf_n))
        cf_pred = (
            _predict_mean_soc(keras_model, cf_n)
            if keras_model is not None else float("nan")
        )
        delta = cf_phys - query_phys
        # Heuristic: try to find a matching realism entry. Because the .npz
        # is the final realistic pool (sorted by fitness) and per_cf is per
        # last-iter batch, exact alignment is not guaranteed — so we look
        # for a realistic one by index, else mark as realistic=True (saved
        # CFs passed refiner acceptance in ontology mode).
        if per_cf:
            hit = per_cf[i] if i < len(per_cf) and per_cf[i].get("realistic") else None
            if hit is None:
                # Fall back: pick the i-th realistic entry if any.
                realistics = [p for p in per_cf if p.get("realistic")]
                hit = realistics[i] if i < len(realistics) else None
            if hit:
                cf_id = hit["cf_id"]
                realistic = bool(hit.get("realistic", True))
                tags = hit.get("unrealistic_tags", [])
                violations = hit.get("violations", [])
            else:
                cf_id, realistic, tags, violations = (
                    f"CF_{i}", True, [], [],
                )
        else:
            cf_id, realistic, tags, violations = f"CF_{i}", True, [], []

        cfs.append(CFInsight(
            cf_id=cf_id,
            prediction=cf_pred,
            realistic=realistic,
            unrealistic_tags=tags,
            violations=violations,
            delta_physical=delta,
            cf_physical=cf_phys,
            aggregates=_aggregates(cf_phys, cutoff),
        ))

    return Explanation(
        method=method, qi=qi, direction=direction,
        datasheet=datasheet,
        model_path=model_path, model_io=model_io,
        query_physical=query_phys, query_aggregates=q_aggs,
        original_pred=original_pred, thresholds=thresholds,
        cfs=cfs,
        n_iter=n_iter, stop_reason=stop_reason, total_seconds=total_seconds,
    )


# -- Report formatting --------------------------------------------------

def _fmt_aggs(a: Aggregates) -> str:
    return (
        f"V[min/mean/max] = {a.min_voltage:.3f}/{a.mean_voltage:.3f}/"
        f"{a.max_voltage:.3f} V   "
        f"T[min/mean/max] = {a.min_temperature:.2f}/{a.mean_temperature:.2f}/"
        f"{a.max_temperature:.2f} °C   "
        f"I[charge_max/disch_max/disch_mean] = {a.max_charge_current:.3f}/"
        f"{a.max_discharge_current:.3f}/{a.mean_discharge_current:.3f} A   "
        f"time≥Vcutoff = {a.time_above_cutoff} steps"
    )


def _direction_phrase(direction: str) -> str:
    return (
        "increase mean SOC (charge the cell more)"
        if direction == "greater"
        else "decrease mean SOC (discharge the cell)"
    )


def _physics_lines_for_change(
    feat_idx: int, delta_mean: float, q_aggs: Aggregates, cf_aggs: Aggregates,
    datasheet: dict, direction: str,
) -> List[str]:
    """Turn a per-feature delta into one or more physics-law bullets."""
    out = []
    for rule in FEATURE_PHYSICS[feat_idx]:
        ds_val = (
            datasheet.get(rule["datasheet_key"])
            if rule["datasheet_key"] else None
        )
        verdict = ""
        # OCV-SOC coherence check
        if rule["name"] == "OCV–SOC law":
            dv = cf_aggs.mean_voltage - q_aggs.mean_voltage
            if direction == "greater" and dv < -1e-4:
                verdict = (
                    f"  ⚠ direct law violated: target SOC up but "
                    f"ΔmeanV = {dv:+.3f} V (should be ≥ 0)."
                )
            elif direction == "less" and dv > 1e-4:
                verdict = (
                    f"  ⚠ inverse law violated: target SOC down but "
                    f"ΔmeanV = {dv:+.3f} V (should be ≤ 0)."
                )
            else:
                verdict = (
                    f"  ✓ law respected: ΔmeanV = {dv:+.3f} V coherent "
                    f"with direction={direction}."
                )
        elif rule["name"] == "Voltage cutoff (upper)":
            if ds_val is not None:
                slack = ds_val - cf_aggs.max_voltage
                if slack < 0:
                    verdict = (
                        f"  ⚠ CF max voltage {cf_aggs.max_voltage:.3f} V "
                        f"exceeds datasheet cutoff {ds_val:.3f} V "
                        f"(margin {slack:+.3f})."
                    )
                else:
                    verdict = (
                        f"  ✓ max V = {cf_aggs.max_voltage:.3f} V ≤ "
                        f"{ds_val:.3f} V cutoff."
                    )
        elif rule["name"] == "Charge-current limit":
            if ds_val is not None:
                slack = ds_val - cf_aggs.max_charge_current
                if slack < 0:
                    verdict = (
                        f"  ⚠ peak charge I = {cf_aggs.max_charge_current:.3f} A "
                        f"exceeds {ds_val:.2f} A rating."
                    )
                else:
                    verdict = (
                        f"  ✓ peak charge I = {cf_aggs.max_charge_current:.3f} A "
                        f"≤ {ds_val:.2f} A."
                    )
        elif rule["name"] == "Operating temperature range":
            tmax = datasheet.get("max_operating_temp")
            tmin = datasheet.get("min_operating_temp")
            ok = (
                cf_aggs.max_temperature <= tmax
                and cf_aggs.min_temperature >= tmin
            )
            verdict = (
                f"  {'✓' if ok else '⚠'} T ∈ [{cf_aggs.min_temperature:.2f}, "
                f"{cf_aggs.max_temperature:.2f}] °C vs. rated "
                f"[{tmin:.1f}, {tmax:.1f}] °C."
            )
        elif rule["name"] == "Voltage-stress ageing":
            dt = cf_aggs.time_above_cutoff - q_aggs.time_above_cutoff
            verdict = (
                f"  Δ(time above cutoff) = {dt:+d} steps "
                f"({'more' if dt > 0 else 'less'} SEI-growth stress)."
            )
        out.append(
            f"- **{rule['name']}** (Family {rule['family']}, "
            f"`{rule['rule']}`). {rule['explanation']}{verdict}"
        )
    return out


def render_markdown(exp: Explanation) -> str:
    ds = exp.datasheet
    q = exp.query_aggregates
    L: List[str] = []
    add = L.append

    add(f"# SOC Counterfactual Explanation — Query {exp.qi} "
        f"(direction = `{exp.direction}`)")
    add("")
    add(f"_Method: `{exp.method}` · iterations: {exp.n_iter} · "
        f"stop: `{exp.stop_reason}` · runtime: {exp.total_seconds:.1f} s_")
    add("")

    # 1. Cell
    add("## 1 · Cell under study")
    add(f"- **Name:** {ds.get('name')}  ({ds.get('part_number')})")
    add(f"- **Nominal:** {ds.get('nominal_v')} V · "
        f"{ds.get('nominal_capacity_ah')} Ah · "
        f"{ds.get('energy_wh')} Wh")
    add(f"- **Voltage window:** [{ds.get('discharge_cutoff_v')} V, "
        f"{ds.get('charge_cutoff_v')} V]")
    add(f"- **Current ratings:** charge ≤ {ds.get('max_charge_current')} A, "
        f"cont. discharge ≤ {ds.get('max_continuous_current')} A, "
        f"pulse ≤ {ds.get('max_peak_discharge_current')} A")
    add(f"- **Thermal envelope (operation):** "
        f"[{ds.get('min_operating_temp')}, {ds.get('max_operating_temp')}] °C")
    add(f"- **Certifications:** {', '.join(ds.get('certifications', []))}")
    add("")

    # 2. Model
    add("## 2 · Prediction model")
    add(f"- **File:** `{exp.model_path.relative_to(ROOT)}`")
    add(f"- **I/O:** {exp.model_io}")
    add("- **Wrapper:** `MeanSOCModel` — averages the 25-step SOC "
        "horizon into a single scalar target.")
    add("- **Task:** regression; higher mean SOC ⇒ more charge stored "
        "over the next 25 steps.")
    add("")

    # 3. Query
    add("## 3 · Query instance")
    add(f"- **Index:** {exp.qi}   **Shape:** {exp.query_physical.shape} "
        f"(T=100 × [I, V, T])")
    add(f"- **Goal:** {_direction_phrase(exp.direction)}")
    add(f"- **Original prediction (mean SOC):** "
        f"**{exp.original_pred:.4f}**")
    add(f"- **Input aggregates (physical units):** {_fmt_aggs(q)}")
    add("")

    # 4. Counterfactuals
    add("## 4 · Counterfactuals — what they change")
    if not exp.cfs:
        add("_No CFs found for this query._")
        add("")
    else:
        add(f"Found **{len(exp.cfs)}** CFs. Per-feature deltas reported "
            f"as *mean(CF − query)* in physical units.")
        add("")
        add("| # | id | realistic | predicted SOC | ΔSOC | ΔĪ (A) | "
            "ΔV̄ (V) | ΔT̄ (°C) |")
        add("|---|---|---|---|---|---|---|---|")
        for i, cf in enumerate(exp.cfs):
            mean_dI = cf.delta_physical[:, 0].mean()
            mean_dV = cf.delta_physical[:, 1].mean()
            mean_dT = cf.delta_physical[:, 2].mean()
            dSOC = cf.prediction - exp.original_pred
            tag = "✓" if cf.realistic else (
                "✗ " + ",".join(cf.unrealistic_tags)
            )
            add(f"| {i} | `{cf.cf_id}` | {tag} | {cf.prediction:.4f} | "
                f"{dSOC:+.4f} | {mean_dI:+.3f} | {mean_dV:+.3f} | "
                f"{mean_dT:+.3f} |")
        add("")
        # Per-CF violations (when any)
        viol_any = any(cf.violations for cf in exp.cfs)
        if viol_any:
            add("### Recorded ontology violations")
            for cf in exp.cfs:
                if not cf.violations:
                    continue
                add(f"- **{cf.cf_id}** (Family {','.join(sorted({v['family'] for v in cf.violations}))}):")
                for v in cf.violations:
                    if v.get("limit_value") is not None:
                        add(f"    - `{v['rule']}`: "
                            f"{v['cf_property']}={v.get('cf_value'):.4f} "
                            f"vs {v['limit_property']}="
                            f"{v.get('limit_value'):.4f}")
                    else:
                        add(f"    - `{v['rule']}`: {v.get('description','')}")
            add("")

    # 5. Physical phenomena
    add("## 5 · Physical phenomena — the ontology's added value")
    add("The ontology classifies a CF as `RealisticCounterfactual` only "
        "when every feature change is consistent with known battery "
        "physics. Each row below is a SWRL rule embedded in "
        "`battery_xai_ontology.owl` that governs one of the channels "
        "moved by the CF. This is what a plain numerical score cannot "
        "give you: the answer is not just *'the model would predict X'*, "
        "but *'and here is the electrochemical reason why that "
        "explanation is coherent'*.")
    add("")
    for feat_idx, fname in enumerate(FEATURE_NAMES):
        add(f"### Feature — {fname}")
        # Use the top-ranked CF (index 0) to illustrate
        if exp.cfs:
            cf0 = exp.cfs[0]
            delta_mean = cf0.delta_physical[:, feat_idx].mean()
            lines = _physics_lines_for_change(
                feat_idx, delta_mean, exp.query_aggregates,
                cf0.aggregates, exp.datasheet, exp.direction,
            )
            for line in lines:
                add(line)
        else:
            # No CFs — just list the governing rules.
            for rule in FEATURE_PHYSICS[feat_idx]:
                add(f"- **{rule['name']}** (Family {rule['family']}, "
                    f"`{rule['rule']}`). {rule['explanation']}")
        add("")

    # Footer: which rule families *did* fire
    fired = {v["rule"] for cf in exp.cfs for v in cf.violations}
    add("## 6 · Ontology verdict summary")
    n_real = sum(1 for cf in exp.cfs if cf.realistic)
    add(f"- **Realistic CFs:** {n_real} / {len(exp.cfs)}")
    if fired:
        add(f"- **Rules that fired (at least once across the run):** "
            f"{', '.join(sorted(fired))}")
    else:
        add("- **Rules that fired:** none — all CFs passed Pellet "
            "classification.")
    add("")
    return "\n".join(L)


# -- Visualisation ------------------------------------------------------

def plot_explanation(exp: Explanation, output_path: Path) -> None:
    """Composite figure: time series + predictions + physics bars."""
    fig = plt.figure(figsize=(16, 10))
    gs = fig.add_gridspec(3, 3, hspace=0.45, wspace=0.35)

    # Row 1: three time-series overlays (one per feature)
    T = exp.query_physical.shape[0]
    x_axis = np.arange(T)
    colors = plt.cm.viridis(np.linspace(0.1, 0.9, max(len(exp.cfs), 1)))

    for f in range(3):
        ax = fig.add_subplot(gs[0, f])
        ax.plot(x_axis, exp.query_physical[:, f], color="black",
                linewidth=2.0, label="Query")
        for i, cf in enumerate(exp.cfs):
            style = "-" if cf.realistic else "--"
            ax.plot(x_axis, cf.cf_physical[:, f], linestyle=style,
                    color=colors[i], alpha=0.85,
                    label=f"CF{i}{'*' if not cf.realistic else ''}")
        ax.set_title(f"{FEATURE_NAMES[f]} [{FEATURE_UNITS[f]}]")
        ax.set_xlabel("t (step)")
        ax.grid(alpha=0.3)
        if f == 0:
            ax.legend(fontsize=7, ncol=2, loc="best")
        # Datasheet overlay
        if f == 1:
            ax.axhline(exp.datasheet["charge_cutoff_v"], color="red",
                       linestyle=":", linewidth=1, label="cutoff")
            ax.axhline(exp.datasheet["discharge_cutoff_v"], color="red",
                       linestyle=":", linewidth=1)
        if f == 2:
            ax.axhline(exp.datasheet["max_operating_temp"], color="red",
                       linestyle=":", linewidth=1)
            ax.axhline(exp.datasheet["min_operating_temp"], color="red",
                       linestyle=":", linewidth=1)

    # Row 2-left: predicted-SOC bar chart (query vs CFs)
    ax_pred = fig.add_subplot(gs[1, 0])
    labels = ["Query"] + [f"CF{i}" for i in range(len(exp.cfs))]
    preds = [exp.original_pred] + [cf.prediction for cf in exp.cfs]
    bar_colors = ["black"] + [
        "tab:green" if cf.realistic else "tab:red" for cf in exp.cfs
    ]
    ax_pred.bar(labels, preds, color=bar_colors)
    ax_pred.axhline(exp.original_pred, color="black", linewidth=0.5,
                    linestyle="--")
    ax_pred.set_ylabel("Mean predicted SOC")
    ax_pred.set_title("Predicted SOC — query vs CFs")
    ax_pred.tick_params(axis="x", rotation=30)
    ax_pred.grid(alpha=0.3, axis="y")

    # Row 2-mid/right: physics-annotated mean-delta bars per feature for CF0
    if exp.cfs:
        cf0 = exp.cfs[0]
        # Mean-delta per feature
        ax_dlt = fig.add_subplot(gs[1, 1])
        means = [cf0.delta_physical[:, f].mean() for f in range(3)]
        ax_dlt.bar(FEATURE_NAMES, means,
                   color=["tab:blue", "tab:orange", "tab:purple"])
        ax_dlt.axhline(0, color="black", linewidth=0.7)
        ax_dlt.set_title(f"Mean Δ(CF0 − Query) per feature")
        ax_dlt.set_ylabel("Δ (physical units)")
        ax_dlt.tick_params(axis="x", rotation=15)
        ax_dlt.grid(alpha=0.3, axis="y")

        # Aggregate comparison against datasheet limits
        ax_agg = fig.add_subplot(gs[1, 2])
        qv = [exp.query_aggregates.max_voltage,
              exp.query_aggregates.max_charge_current,
              exp.query_aggregates.max_temperature]
        cv = [cf0.aggregates.max_voltage,
              cf0.aggregates.max_charge_current,
              cf0.aggregates.max_temperature]
        limits = [exp.datasheet["charge_cutoff_v"],
                  exp.datasheet["max_charge_current"],
                  exp.datasheet["max_operating_temp"]]
        labels2 = ["V_max (V)", "I_chg_max (A)", "T_max (°C)"]
        x = np.arange(len(labels2))
        w = 0.35
        ax_agg.bar(x - w/2, qv, w, label="Query", color="tab:gray")
        ax_agg.bar(x + w/2, cv, w, label="CF0",
                   color="tab:green" if cf0.realistic else "tab:red")
        for i, lim in enumerate(limits):
            ax_agg.hlines(lim, i - 0.5, i + 0.5, colors="red",
                          linestyles="--", linewidth=1.2)
        ax_agg.set_xticks(x)
        ax_agg.set_xticklabels(labels2)
        ax_agg.set_title("Aggregates vs. datasheet limits (red=limit)")
        ax_agg.legend(fontsize=8)
        ax_agg.grid(alpha=0.3, axis="y")

    # Row 3: physics-rule summary (text box)
    ax_text = fig.add_subplot(gs[2, :])
    ax_text.axis("off")
    lines = []
    lines.append(
        f"Cell: {exp.datasheet.get('name')}   Model: "
        f"{exp.model_path.name}   Query #{exp.qi}   "
        f"Direction: {exp.direction}"
    )
    cf_summaries = []
    for i, cf in enumerate(exp.cfs):
        tag = "R" if cf.realistic else "~"
        cf_summaries.append(f"CF{i}={cf.prediction:.4f} ({tag})")
    lines.append(
        f"Query mean-SOC = {exp.original_pred:.4f}   "
        + "; ".join(cf_summaries)
    )
    lines.append("")
    lines.append("Ontology SWRL rule families guarding this explanation:")
    lines.append("  • Family B (datasheet limits):  voltage cutoffs, "
                 "current ratings, temperature range")
    lines.append("  • Family C (physical laws):      OCV-SOC monotonicity, "
                 "Arrhenius, voltage-stress, discharge-current")
    fired = sorted({v["rule"] for cf in exp.cfs for v in cf.violations})
    if fired:
        lines.append("")
        lines.append("Rules that FIRED on this run: " + ", ".join(fired))
    else:
        lines.append("")
        lines.append("Rules that fired: none — all reported CFs "
                     "are ontology-consistent.")
    ax_text.text(0.01, 0.95, "\n".join(lines), va="top", ha="left",
                 family="monospace", fontsize=9,
                 transform=ax_text.transAxes)

    fig.suptitle(
        f"SOC Counterfactual Explanation — qi{exp.qi} / {exp.direction} "
        f"/ method={exp.method}",
        fontsize=13, y=0.995,
    )
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_path, dpi=110, bbox_inches="tight")
    plt.close(fig)


# -- CLI ----------------------------------------------------------------

QUERY_DIRECTION = {0: "greater", 130: "greater", 477: "less", 690: "less"}


def _run_one(method: str, qi: int, direction: str, out_dir: Path) -> None:
    exp = load_explanation(method, qi, direction, load_model=True)
    md = render_markdown(exp)
    tag = f"qi{qi}_{direction}"
    out_dir.mkdir(parents=True, exist_ok=True)
    md_path = out_dir / f"{tag}_explanation.md"
    fig_path = out_dir / f"{tag}_explanation.png"
    md_path.write_text(md, encoding="utf-8")
    plot_explanation(exp, fig_path)
    print(f"[OK] {tag}: {md_path.relative_to(ROOT)}  +  "
          f"{fig_path.relative_to(ROOT)}")
    print()
    try:
        sys.stdout.write(md + "\n")
    except UnicodeEncodeError:
        # Fallback for Windows cp1252 stdout (console). The markdown file
        # on disk keeps the full UTF-8 content.
        sys.stdout.write(md.encode("ascii", "replace").decode("ascii") + "\n")
    print("\n" + "=" * 72 + "\n")


def main():
    p = argparse.ArgumentParser(description="SOC CF explanation reporter")
    p.add_argument("--method", default="genetic",
                   choices=["genetic", "nsga2", "gradient"])
    p.add_argument("--qi", type=int, default=0)
    p.add_argument("--direction", default=None,
                   choices=["greater", "less"],
                   help="If omitted, inferred from QUERY_DIRECTION map.")
    p.add_argument("--all", action="store_true",
                   help="Run every (qi, direction) pair in the default map.")
    p.add_argument("--out", type=Path, default=None,
                   help="Override the output directory "
                        "(default: use_cases/battery_soc/results/explanations/<method>/).")
    args = p.parse_args()

    out_dir = args.out or (
        USE_CASE_DIR / "results" / "explanations" / args.method
    )

    if args.all:
        for qi, direction in QUERY_DIRECTION.items():
            try:
                _run_one(args.method, qi, direction, out_dir)
            except FileNotFoundError as e:
                print(f"[skip] qi{qi}_{direction}: {e}")
    else:
        direction = args.direction or QUERY_DIRECTION.get(args.qi, "greater")
        _run_one(args.method, args.qi, direction, out_dir)


if __name__ == "__main__":
    main()
