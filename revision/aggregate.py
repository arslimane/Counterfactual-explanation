"""
Aggregate revision results into the tables of the revised article.

Per run row (one method / mode / variant / scenario / k / seed, both
queries) the metrics are first averaged over the counterfactual-count sweep
k, then over the settings of a group (e.g. the four SOC queries), giving one
value per seed; tables report mean +- std over seeds.

    python revision/aggregate.py D:/SOCEG_revision/results  out_dir
"""
from __future__ import annotations

import glob
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

GROUPS = {
    "LFP SOC (A123)": lambda t: t.startswith("soc_a123"),
    "LFP SOH (MIT 1/1)": lambda t: t == "soh_mit945_11",
    "LFP SOH (MIT 25/25)": lambda t: t == "soh_mit945_2525",
    "LFP SOH (MIT, 4 more cells)": lambda t: t.startswith("soh_mit") and "945" not in t,
    "NMC SOC (LG HG2, CNN)": lambda t: t.startswith("soc_lg_cnn"),
    "NMC SOC (LG HG2, FNN)": lambda t: t.startswith("soc_lg_fnn"),
    "NMC SOH (SNL 1/1)": lambda t: t.startswith("soh_snl") and t.endswith("_1_1"),
    "NMC SOH (SNL 25/25)": lambda t: t.startswith("soh_snl") and t.endswith("_25_25"),
}
NUM = ["dissimilarity", "implausibility", "actionability", "instability", "generation_time",
       "hf_energy_q1", "roughness_q1", "n_valid_q1", "n_valid_q2", "n_requested",
       "generator_seconds_sum_q1", "generator_seconds_sum_q2", "reasoner_seconds_sum_q1",
       "reasoner_seconds_sum_q2", "injection_seconds_sum_q1", "injection_seconds_sum_q2",
       "n_outer_iter_q1", "n_outer_iter_q2", "audit_n", "audit_realistic", "rej_A", "rej_B",
       "rej_C", "n_rejected", "replay_n", "replay_agree", "replay_rule_agree"]


SNL_PHASE = {"core": "snl_core", "ablation": "snl_ablation", "scenarios": "snl_scen"}


def load(root, phase):
    """Rows of a phase; SNL rows come only from the clean SNL re-run phases
    (the first SNL runs mixed two datasheet versions and are discarded)."""
    df = _load_raw(root, phase)
    if phase in SNL_PHASE:
        if len(df):
            df = df[~df["tag"].astype(str).str.startswith("soh_snl")]
        snl = _load_raw(root, SNL_PHASE[phase])
        if len(snl):
            df = pd.concat([df, snl], ignore_index=True) if len(df) else snl
    return df


def _load_raw(root, phase):
    fs = glob.glob(f"{root}/{phase}/csv/*.csv")
    if not fs:
        return pd.DataFrame()
    parts = []
    for f in fs:
        try:
            parts.append(pd.read_csv(f))
        except pd.errors.EmptyDataError:   # job just started, header not yet written
            pass
    if not parts:
        return pd.DataFrame()
    df = pd.concat(parts, ignore_index=True)
    for c in NUM:
        if c in df:
            df[c] = pd.to_numeric(df[c], errors="coerce")
    df["group"] = df["tag"].map(lambda t: next((g for g, f in GROUPS.items() if f(str(t))), "other"))
    # validity yield: share of requested CFs returned valid, both queries
    df["yield"] = (df["n_valid_q1"].fillna(0) + df["n_valid_q2"].fillna(0)) / (2 * df["n_requested"])
    df["audit_pass"] = df["audit_realistic"] / df["audit_n"]
    df["t_gen"] = df[["generator_seconds_sum_q1", "generator_seconds_sum_q2"]].sum(1, min_count=1) / 2
    df["t_reas"] = df[["reasoner_seconds_sum_q1", "reasoner_seconds_sum_q2"]].sum(1, min_count=1) / 2
    df["t_inj"] = df[["injection_seconds_sum_q1", "injection_seconds_sum_q2"]].sum(1, min_count=1) / 2
    df["rounds"] = df[["n_outer_iter_q1", "n_outer_iter_q2"]].mean(1)
    return df


def per_seed(df, keys, cols):
    """mean over k and over the settings of the group -> one value per seed."""
    a = df.groupby(keys + ["tag", "seed"])[cols].mean().reset_index()
    return a.groupby(keys + ["seed"])[cols].mean().reset_index()


def table(df, keys, cols):
    s = per_seed(df, keys, cols)
    m = s.groupby(keys)[cols].mean()
    sd = s.groupby(keys)[cols].std()
    n = s.groupby(keys)["seed"].nunique().rename("n_seeds")
    out = m.copy()
    for c in cols:
        out[c] = [f"{a:.4g} ± {b:.2g}" if pd.notna(a) else "" for a, b in zip(m[c], sd[c])]
    return out.join(n)


def main(root, out):
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    core = pd.concat([load(root, "core"), load(root, "mitcells")], ignore_index=True)
    # Feedback rows re-run after the Family-B clamp was implemented replace
    # the first-run feedback rows of the same (tag, method, seed, k).
    fb = load(root, "fbfix")
    if len(fb):
        key = ["tag", "method", "mode", "seed", "total_cf"]
        idx = core.set_index(key).index.isin(fb.set_index(key).index)
        print(f"replacing {int(idx.sum())} feedback rows with {len(fb)} re-run rows")
        core = pd.concat([core[~idx], fb], ignore_index=True)
    # Family-D chains attached to accepted CFs, per group / method / mode
    ch = {}
    for (g, mth, md), d in core[core["chain_counts"].notna()].groupby(["group", "method", "mode"]):
        c = {}
        for s in d["chain_counts"]:
            try:
                for k, v in json.loads(s).items():
                    c[k] = c.get(k, 0) + v
            except Exception:
                pass
        if c:
            ch[f"{g} | {mth} | {md}"] = c
    (out / "chains.json").write_text(json.dumps(ch, indent=1))
    cols = ["dissimilarity", "implausibility", "actionability", "instability",
            "generation_time", "yield", "audit_pass"]
    if len(core):
        t = table(core, ["group", "method", "mode"], cols)
        t.to_csv(out / "main_tables.csv"); print(t.to_string())
        tt = table(core[core["mode"].isin(["filter", "feedback"])], ["group", "method", "mode"],
                   ["t_gen", "t_inj", "t_reas", "rounds", "generation_time"])
        tt.to_csv(out / "timing.csv"); print(tt.to_string())
        rr = core.groupby(["group", "method", "mode"])[["rej_A", "rej_B", "rej_C", "n_rejected"]].sum()
        rr.to_csv(out / "rejections.csv")
        rep = core[["replay_n", "replay_agree", "replay_rule_agree"]].sum()
        (out / "replay_agreement.json").write_text(json.dumps({k: float(v) for k, v in rep.items()}))
        print("replay agreement:", rep.to_dict())
        # rules fired in the post-hoc audit of plain / plain_cal / competitor outputs
        aud = {}
        for (g, mth, md), d in core[core["audit_rules"].notna()].groupby(["group", "method", "mode"]):
            c = {}
            for s in d["audit_rules"]:
                try:
                    for k, v in json.loads(s).items():
                        c[k] = c.get(k, 0) + v
                except Exception:
                    pass
            aud[f"{g} | {mth} | {md}"] = c
        (out / "audit_rules.json").write_text(json.dumps(aud, indent=1))
    abl = load(root, "ablation")
    if len(abl):
        t = table(abl, ["group", "variant"], ["yield", "dissimilarity", "implausibility",
                                              "instability", "hf_energy_q1", "roughness_q1",
                                              "generation_time", "audit_pass"])
        t.to_csv(out / "ablation.csv"); print(t.to_string())
    sc = load(root, "scenarios")
    if len(sc):
        t = table(sc, ["group", "scenario", "method", "mode"],
                  ["yield", "dissimilarity", "implausibility", "generation_time"])
        t.to_csv(out / "scenarios.csv"); print(t.to_string())


if __name__ == "__main__":
    main(*sys.argv[1:3])
