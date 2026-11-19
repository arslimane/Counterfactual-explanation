"""
Build a short rating sheet (Markdown) for the battery expert from real runs.

Each item: operating state of the query, prediction change, per-channel
change in physical units, validator verdict / violated rules, attached chain.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "use_cases/battery_soh/code"))
RES = Path("D:/SOCEG_revision/results")
OUT = Path("D:/SOCEG_revision/expert/expert_rating_sheet.md")


def mm_denorm(path):
    mm = np.load(path); lo, hi = mm[:3], mm[3:]
    return lambda x: np.asarray(x, float) * (hi - lo) + lo


def soh_denorm():
    from soh_loader import _NORM_RANGES
    R = np.array(_NORM_RANGES, float)
    return lambda x: np.asarray(x, float) * (R[:, 1] - R[:, 0]) + R[:, 0]


A123 = mm_denorm(ROOT / "use_cases/battery_soc/data/min_max_soc.npy")
LG = mm_denorm(ROOT / "use_cases/battery_soc_lghg2/data/min_max_soc.npy")
MIT = soh_denorm()

ITEMS = [
    ("LFP SOC, query Q1 (early charge), raise SOC", A123, "SOC",
     RES / "fbfix/cfs/battery_soc_soc_a123_q0_gradient_feedback_full_all_k5_s42.npz",
     RES / "core/cfs/battery_soc_soc_a123_q0_gradient_plain_full_all_k5_s42.npz"),
    ("LFP SOC, query Q3 (constant-voltage end of charge), lower SOC", A123, "SOC",
     RES / "fbfix/cfs/battery_soc_soc_a123_q477_gradient_feedback_full_all_k5_s42.npz", None),
    ("LFP SOC, query Q4 (constant-current discharge), lower SOC", A123, "SOC",
     RES / "fbfix/cfs/battery_soc_soc_a123_q690_gradient_feedback_full_all_k5_s42.npz", None),
    ("NMC SOC, 25 degC drive cycle, raise SOC (CNN)", LG, "SOC",
     RES / "core/cfs/battery_soc_lghg2_soc_lg_cnn_25C_greater_gradient_feedback_full_all_k5_s42.npz",
     RES / "core/cfs/battery_soc_lghg2_soc_lg_cnn_25C_greater_gradient_plain_full_all_k5_s42.npz"),
    ("NMC SOC, 0 degC drive cycle, lower SOC (CNN)", LG, "SOC",
     RES / "core/cfs/battery_soc_lghg2_soc_lg_cnn_0C_less_gradient_feedback_full_all_k5_s42.npz", None),
    ("NMC SOC, 25 degC drive cycle, raise SOC (third-party FNN)", LG, "SOC",
     RES / "core/cfs/battery_soc_lghg2_soc_lg_fnn_25C_greater_gradient_feedback_full_all_k5_s42.npz",
     RES / "core/cfs/battery_soc_lghg2_soc_lg_fnn_25C_greater_gradient_plain_full_all_k5_s42.npz"),
    ("LFP SOH, single charge cycle (MIT cell 9-45), raise SOH (gradient)", MIT, "SOH",
     RES / "core/cfs/battery_soh_soh_mit945_11_gradient_feedback_full_all_k5_s42.npz",
     RES / "core/cfs/battery_soh_soh_mit945_11_gradient_plain_full_all_k5_s42.npz"),
    ("LFP SOH, single charge cycle (MIT cell 9-45), raise SOH (NSGA-II)", MIT, "SOH",
     RES / "core/cfs/battery_soh_soh_mit945_11_nsga-ii_feedback_full_all_k5_s42.npz", None),
]


def describe(dn, q, c, mask=None):
    q, c = dn(q), dn(c)
    if mask is not None:
        q, c = q[mask], c[mask]
    rows = []
    for k, (name, unit) in enumerate((("current", "A"), ("voltage", "V"), ("temperature", "degC"))):
        rows.append(f"{name}: mean {q[:, k].mean():.3f} -> {c[:, k].mean():.3f} {unit} "
                    f"(min {q[:, k].min():.3f} -> {c[:, k].min():.3f}, max {q[:, k].max():.3f} -> {c[:, k].max():.3f})")
    return rows


def item(n, title, dn, kind, f_acc, f_rej):
    z = np.load(f_acc)
    q = z["q1_query"]
    mask = (dn(q)[:, 1] > 0.5) if kind == "SOH" else None
    out = [f"## Item {n}. {title}", ""]
    out.append(f"Query: predicted {kind} = {float(z['q1_orig_pred']):.3f}.")
    if len(z["q1_cfs"]):
        chains = json.loads(str(z["q1_causal"]))
        ch = chains[0] if chains else []
        names = ", ".join(c.get("relation", "?") for c in ch) or "none"
        out += ["", f"**(a) Counterfactual accepted by the ontology**: predicted {kind} "
                f"{float(z['q1_cf_pred'][0]):.3f}. Attached chain: {names}."]
        out += ["- " + r for r in describe(dn, q, z["q1_cfs"][0], mask)]
    if f_rej is not None and Path(f_rej).exists():
        zr = np.load(f_rej)
        flags = zr["q1_audit_flags"] if "q1_audit_flags" in zr.files else None
        viol = json.loads(str(zr["q1_audit_viol"])) if "q1_audit_viol" in zr.files else []
        bad = [i for i, ok in enumerate(flags)] if flags is not None else []
        bad = [i for i in bad if not flags[i]]
        if bad:
            i = bad[0]
            rules = ", ".join(sorted({v["rule"] for v in viol[i]}))
            out += ["", f"**(b) Counterfactual rejected by the ontology** (plain generator): predicted {kind} "
                    f"{float(zr['q1_cf_pred'][i]):.3f}. Violated: {rules}."]
            out += ["- " + r for r in describe(dn, q, zr["q1_cfs"][i], mask)]
    out += ["", "| Question | (a) | (b) |", "|---|---|---|",
            "| Q1. Could this cell realistically follow the prescribed signals? (yes / partly / no) | | |",
            "| Q2. Is the verdict of the ontology correct for this cell and operating point? (yes / no / unsure) | | |",
            "| Q3. Is the attached mechanism the right explanation at this operating point? (yes / partly / no / no chain) | | |",
            "| Comment (optional) | | |", ""]
    return out


def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    lines = ["# Rating sheet: counterfactual explanations of SOC and SOH estimators", "",
             "Each item shows a query window and one or two counterfactuals produced by the framework, "
             "summarised channel by channel in physical units (mean, minimum and maximum over the window; "
             "for SOH, over the active part of the charge). (a) was accepted by the ontology; (b), when "
             "present, was produced without the ontology and rejected by it afterwards. Please answer "
             "from your knowledge of the cell, without trying to guess what the authors expect. "
             "About 2 minutes per item.", ""]
    for n, it in enumerate(ITEMS, 1):
        lines += item(n, *it)
    OUT.write_text("\n".join(lines), encoding="utf-8")
    print("written", OUT)


if __name__ == "__main__":
    main()
