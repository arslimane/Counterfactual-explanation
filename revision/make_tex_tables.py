"""
Write the LaTeX tables of the revised article from the run CSVs.

Layout (sn-jnl safe): table float, \\scriptsize, 3pt column gaps, the class's
\\toprule / \\midrule / \\botrule, no \\resizebox; groups are header rows.

    python revision/make_tex_tables.py D:/SOCEG_revision/results D:/SOCEG_revision/tex_tables
"""
from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from aggregate import load, per_seed  # noqa: E402

NAMES = {"gradient": r"\apname{}", "geno-topsis": "GENO-TOPSIS", "nsga-ii": "NSGA-II",
         "ab-cf": "AB-CF", "comte-ga": "CoMTE-GA"}
MODES = {"plain": "plain", "plain_cal": "constrained", "filter": "filter", "feedback": "feedback"}
ORDER = ["gradient", "geno-topsis", "nsga-ii", "ab-cf", "comte-ga"]
OURS = ["gradient", "geno-topsis", "nsga-ii"]
BS = "\\"


def _core(root):
    core = pd.concat([load(root, "core"), load(root, "mitcells")], ignore_index=True)
    fb = load(root, "fbfix")
    if len(fb):
        key = ["tag", "method", "mode", "seed", "total_cf"]
        idx = core.set_index(key).index.isin(fb.set_index(key).index)
        core = pd.concat([core[~idx], fb], ignore_index=True)
    return core


def ms(s, col, scale=1.0, nd=2, sd=True):
    if s is None:
        return "--"
    v = s[col].dropna() * scale
    if len(v) == 0:
        return "--"
    m = v.mean()
    if not sd:
        return f"${m:.{nd}f}$"
    d = v.std() if len(v) > 1 else 0.0
    return f"${m:.{nd}f}{{\\pm}}{d:.{nd}f}$"


def stats(df, keys, cols):
    s = per_seed(df, keys, cols)
    return {k: g for k, g in s.groupby(keys)}


NOTE = []


def begin(caption, label, spec, head):
    # a caption "title||note" puts the note under the table as an sn-jnl table footnote
    caption, _, note = caption.partition("||")
    NOTE[:] = [note] if note else []
    return [BS + "begin{table}[!ht]", BS + "caption{" + caption + "}" + BS + "label{" + label + "}",
            BS + "scriptsize", BS + "setlength{" + BS + "tabcolsep}{3pt}",
            BS + "begin{tabular*}{" + BS + "textwidth}{@{" + BS + "extracolsep" + BS + "fill}" + spec + "@{}}",
            BS + "toprule"] + head + [BS + "midrule"]


def end():
    notes = [BS + "footnotetext{" + n + "}" for n in NOTE]
    return [BS + "botrule", BS + "end{tabular*}"] + notes + [BS + "end{table}"]


def group(title, ncol):
    return BS + "multicolumn{" + str(ncol) + "}{@{}l}{" + BS + "emph{" + title + "}} " + BS + BS


def write(path, lines):
    Path(path).write_text("\n".join(lines) + "\n", encoding="utf-8")


def comparison_table(core, groups, path, caption, label):
    cols = ["dissimilarity", "implausibility", "instability", "yield", "audit_pass", "generation_time"]
    st = stats(core[core["mode"] == "plain"], ["group", "method"], cols)
    L = begin(caption, label, "lcccccc", [
        r"\textbf{Method} & \textbf{Dissim} & \textbf{Implaus} & \textbf{Instab} & \textbf{Yield} & \textbf{Audit pass} & \textbf{Time} \\",
        r" & ($\times10^{-2}$) & ($\times10^{-2}$) & ($\times10^{-2}$) & (\%) & (\%) & (s) \\"])
    for gi, (g, title) in enumerate(groups):
        L.append(group(title, 7))
        for m in ORDER:
            s = st.get((g, m))
            if s is None:
                continue
            L.append(" & ".join([NAMES[m], ms(s, "dissimilarity", 100), ms(s, "implausibility", 100),
                                 ms(s, "instability", 100, 2, False), ms(s, "yield", 100, 0, False),
                                 ms(s, "audit_pass", 100, 0, False), ms(s, "generation_time", 1, 1, False)]) + r" \\")
        if gi < len(groups) - 1:
            L.append(BS + "midrule")
    write(path, L + end())


def coupling_table(core, groups, path, caption, label):
    cols = ["dissimilarity", "yield", "audit_pass", "generation_time", "rounds"]
    st = stats(core[core["method"].isin(OURS)], ["group", "method", "mode"], cols)
    L = begin(caption, label, "llccccc", [
        r"\textbf{Method} & \textbf{Mode} & \textbf{Dissim} & \textbf{Yield} & \textbf{Audit pass} & \textbf{Rounds} & \textbf{Time} \\",
        r" & & ($\times10^{-2}$) & (\%) & (\%) & & (s) \\"])
    for gi, (g, title) in enumerate(groups):
        L.append(group(title, 7))
        for m in OURS:
            first = True
            for md in ["plain", "plain_cal", "filter", "feedback"]:
                s = st.get((g, m, md))
                if s is None:
                    continue
                rounds = ms(s, "rounds", 1, 1, False) if md in ("filter", "feedback") else "--"
                audit = ms(s, "audit_pass", 100, 0, False) if md in ("plain", "plain_cal") else "--"
                L.append(" & ".join([NAMES[m] if first else "", MODES[md], ms(s, "dissimilarity", 100),
                                     ms(s, "yield", 100, 0, False), audit, rounds,
                                     ms(s, "generation_time", 1, 1)]) + r" \\")
                first = False
        if gi < len(groups) - 1:
            L.append(BS + "midrule")
    write(path, L + end())


def timing_table(core, groups, path, caption, label):
    cols = ["t_gen", "t_inj", "t_reas", "rounds"]
    d = core[(core["mode"] == "feedback") & core["method"].isin(OURS)]
    st = stats(d, ["group", "method"], cols)
    L = begin(caption, label, "lccccc", [
        r"\textbf{Method} & \textbf{Generator} & \textbf{Injection} & \textbf{Reasoner} & \textbf{Reasoner share} & \textbf{Rounds} \\",
        r" & (s) & (s) & (s) & (\%) & \\"])
    for gi, (g, title) in enumerate(groups):
        L.append(group(title, 6))
        for m in OURS:
            s = st.get((g, m))
            if s is None:
                continue
            share = 100 * s["t_reas"] / (s["t_gen"] + s["t_inj"] + s["t_reas"])
            L.append(" & ".join([NAMES[m], ms(s, "t_gen", 1, 1, False), ms(s, "t_inj", 1, 2, False),
                                 ms(s, "t_reas", 1, 2), f"${share.mean():.0f}$",
                                 ms(s, "rounds", 1, 1, False)]) + r" \\")
        if gi < len(groups) - 1:
            L.append(BS + "midrule")
    write(path, L + end())


def ablation_table(abl, groups, path, caption, label):
    cols = ["yield", "dissimilarity", "instability", "hf_energy_q1", "roughness_q1", "audit_pass",
            "generation_time"]
    st = stats(abl, ["group", "variant"], cols)
    names = {"full": "full operator bank", "no_rmsprop": r"$-$ RMSProp",
             "no_fft": r"$-$ Fourier projection", "no_gauss": r"$-$ Gaussian smoothing",
             "no_trend": r"$-$ trend alignment", "no_anchor": r"$-$ shape anchor",
             "no_sg": r"$-$ Savitzky--Golay", "white_noise": "white noise",
             "plus_lasso": r"$+$ $\ell_1$ soft-threshold", "bare": "bare signed gradient"}
    L = begin(caption, label, "lccccccc", [
        r"\textbf{Variant} & \textbf{Yield} & \textbf{Dissim} & \textbf{Instab} & \textbf{HF} & \textbf{Rough-} & \textbf{Audit} & \textbf{Time} \\",
        r" & (\%) & ($\times10^{-2}$) & ($\times10^{-2}$) & \textbf{energy} (\%) & \textbf{ness} & \textbf{pass} (\%) & (s) \\"])
    for gi, (g, title) in enumerate(groups):
        L.append(group(title, 8))
        for v in names:
            s = st.get((g, v))
            if s is None:
                continue
            L.append(" & ".join([names[v], ms(s, "yield", 100, 0, False), ms(s, "dissimilarity", 100),
                                 ms(s, "instability", 100, 2, False),
                                 ms(s, "hf_energy_q1", 100, 1, False), ms(s, "roughness_q1", 1, 2, False),
                                 ms(s, "audit_pass", 100, 0, False),
                                 ms(s, "generation_time", 1, 1, False)]) + r" \\")
        if gi < len(groups) - 1:
            L.append(BS + "midrule")
    write(path, L + end())


def scenario_table(sc, core, groups, path, caption, label):
    cols = ["yield", "dissimilarity"]
    base = core[core["mode"].isin(["plain", "feedback"]) & core["total_cf"].isin([5, 10, 20])
                & core["method"].isin(OURS)].copy()
    base["scenario"] = "all"
    st = stats(pd.concat([base, sc], ignore_index=True), ["group", "scenario", "method", "mode"], cols)
    sname = {"all": "I, V, T", "current_temp": "I, T", "current": "I"}
    L = begin(caption, label, "llccc", [
        r"\textbf{Permitted} & \textbf{Method} & \textbf{Yield, plain} & \textbf{Yield, feedback} & \textbf{Dissim, feedback} \\",
        r" & & (\%) & (\%) & ($\times10^{-2}$) \\"])
    for gi, (g, title) in enumerate(groups):
        L.append(group(title, 5))
        for scn in ["all", "current_temp", "current"]:
            first = True
            for m in OURS:
                sp, sf = st.get((g, scn, m, "plain")), st.get((g, scn, m, "feedback"))
                if sp is None and sf is None:
                    continue
                L.append(" & ".join([sname[scn] if first else "", NAMES[m],
                                     ms(sp, "yield", 100, 0, False), ms(sf, "yield", 100, 0, False),
                                     ms(sf, "dissimilarity", 100, 2, False)]) + r" \\")
                first = False
        if gi < len(groups) - 1:
            L.append(BS + "midrule")
    write(path, L + end())


def main(root, out):
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    core = _core(root)
    soc = [("LFP SOC (A123)", "LFP cell, CNN"), ("NMC SOC (LG HG2, CNN)", "NMC cell, CNN"),
           ("NMC SOC (LG HG2, FNN)", "NMC cell, third-party FNN")]
    soh = [("LFP SOH (MIT 1/1)", "LFP, MIT cell 9-45, 1/1"), ("LFP SOH (MIT 25/25)", "LFP, MIT cell 9-45, 25/25"),
           ("LFP SOH (MIT, 4 more cells)", "LFP, four further MIT cells, 1/1"),
           ("NMC SOH (SNL 1/1)", "NMC, Sandia held-out cells, 1/1"),
           ("NMC SOH (SNL 25/25)", "NMC, Sandia held-out cells, 25/25")]
    comparison_table(core, soc, out / "tab_soc_compare.tex",
                     r"State-of-charge generator comparison (plain mode)||Mean $\pm$ standard deviation over seeds for the distances, means for the other columns; lower is better except for yield and audit pass. \emph{Audit pass}: share of the returned counterfactuals that the validator accepts when applied after generation.",
                     "tab:soc_compare")
    comparison_table(core, soh, out / "tab_soh_compare.tex",
                     r"State-of-health generator comparison (plain mode)||Mean $\pm$ standard deviation over seeds for the distances, means for the other columns; lower is better except for yield and audit pass.",
                     "tab:soh_compare")
    coupling_table(core, soc + soh[:2] + soh[3:5], out / "tab_coupling.tex",
                   r"Decomposition of the ontology coupling||Plain: generator alone; constrained: rule-derived SOH constraints without the reasoner; filter: validation and re-generation; feedback: filter with hints. Mean $\pm$ standard deviation over seeds.",
                   "tab:coupling")
    timing_table(core, soc + soh[:2] + soh[3:4], out / "tab_timing.tex",
                 r"Cost of the feedback coupling per query||Time spent in the generator, in the injection of the candidates into the ontology and in Pellet reasoning, and number of refinement rounds. Means over seeds, with the standard deviation for the reasoner.",
                 "tab:timing")
    abl = load(root, "ablation")
    if len(abl):
        ablation_table(abl, [("LFP SOC (A123)", "LFP SOC"), ("NMC SOC (LG HG2, CNN)", "NMC SOC"),
                             ("LFP SOH (MIT 1/1)", "LFP SOH, MIT 1/1")],
                       out / "tab_ablation.tex",
                       r"Ablation of the gradient operator bank (plain mode)||Mean $\pm$ standard deviation over five seeds for the dissimilarity, means for the other columns; $-$: operator removed. \emph{Instab}: instability between the counterfactual sets of two neighbouring queries; \emph{HF energy}: share of the perturbation energy above $15\%$ of the Nyquist frequency; \emph{roughness}: mean absolute second difference of the counterfactual relative to that of the query; \emph{time}: wall-clock generation time per query, with several runs in parallel.",
                       "tab:ablation")
    sc = load(root, "scenarios")
    if len(sc):
        scenario_table(sc, core, [("LFP SOC (A123)", "LFP SOC"), ("NMC SOC (LG HG2, CNN)", "NMC SOC"),
                                  ("LFP SOH (MIT 1/1)", "LFP SOH, MIT 1/1"), ("NMC SOH (SNL 1/1)", "NMC SOH, 1/1")],
                       out / "tab_scenarios.tex",
                       r"Restricted modification against all channels||Counterfactuals may change only the channels an operator controls (I: current; T: temperature, through the thermal set point). Three seeds, $k \in \{5, 10, 20\}$.",
                       "tab:scenarios")
    print("tables written to", out)


if __name__ == "__main__":
    main(*sys.argv[1:3])
