"""
Generate the revision job lists (JSON) for benchmarks.launch_jobs.

    python -m benchmarks.revision_jobs <phase> <out.json>

phases: smoke | core | ablation | scenarios | mitcells
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

RES = "D:/SOCEG_revision/results"
MIT_DATA = "D:/Models/AI Models/Models/SOH estimation/SOH estimation for fixed output window/Data"
SEEDS5 = [42, 43, 44, 45, 46]
KS = ["1", "5", "10", "20", "30"]
ALL_METHODS = ["gradient", "geno-topsis", "nsga-ii", "ab-cf", "comte-ga"]

SOC_A123 = [(0, "greater"), (130, "greater"), (477, "less"), (690, "less")]
WEIGHTS = [(1, 1), (0.5, 1), (2, 1), (1, 0.5), (1, 2)]


def _mit_kwargs(cell, cfg):
    """Port of benchmarks/run_soh_cells.PER_CELL_OVERRIDES for one cell."""
    crate = cell.split("-")[1] if cell != "9-45" else "9-45"
    from benchmarks.run_soh_cells import PER_CELL_OVERRIDES
    ov = PER_CELL_OVERRIDES.get((crate, cfg), {})
    kw = {"config": cfg, "cell_paths": [f"{MIT_DATA}/cell{cell}_charge.h5"]}
    if "feature_bounds" in ov:
        kw["feature_bounds_override"] = {str(k): list(v) for k, v in ov["feature_bounds"].items()}
    if "ontology_thresholds" in ov:
        kw["ontology_thresholds_override"] = ov["ontology_thresholds"]
    if "datasheet" in ov:
        kw["datasheet_overrides"] = ov["datasheet"]
    if "gradient_kwargs" in ov:
        kw["gradient_kwargs_override"] = ov["gradient_kwargs"]
    if "permitted_features" in ov:
        kw["permitted_features_override"] = ov["permitted_features"]
    return kw


SETTINGS = {
    **{f"soc_a123_q{i}": ("battery_soc", {"query_idx": i, "direction": d}, "soc")
       for i, d in SOC_A123},
    "soh_mit945_11": ("battery_soh", "MIT:9-45:1_1", "soh"),
    "soh_mit945_2525": ("battery_soh", "MIT:9-45:25_25", "soh"),
    **{f"soc_lg_{m}_{t}C_{d}": ("battery_soc_lghg2",
                                {"model": m, "temperature": t,
                                 "query_rank": 0.3 if d == "greater" else 0.7,
                                 "direction": d}, "soc")
       for m, temps in (("cnn", (25, 10, 0)), ("fnn", (25, 0)))
       for t in temps for d in ("greater", "less")},
    **{f"soh_snl_{c[14:]}_{cfg}": ("battery_soh_snl", {"config": cfg, "cell": c}, "soh")
       for cfg, cells in (("1_1", ("SNL_18650_NMC_25C_0-100_0.5-1C_b",
                                   "SNL_18650_NMC_25C_0-100_0.5-3C_d",
                                   "SNL_18650_NMC_35C_0-100_0.5-1C_d")),
                          ("25_25", ("SNL_18650_NMC_25C_0-100_0.5-1C_b",
                                     "SNL_18650_NMC_35C_0-100_0.5-1C_d")))
       for c in cells},
    **{f"soh_mit{c}_11": ("battery_soh", f"MIT:{c}:1_1", "soh")
       for c in ("4-25", "5-35", "6-45", "10-25")},
}


def _kw(spec):
    if isinstance(spec, str) and spec.startswith("MIT:"):
        _, cell, cfg = spec.split(":")
        return _mit_kwargs(cell, cfg)
    return spec


def job(name, setting, phase, seeds, methods, modes, ks, variants=("full",),
        scenarios=("all",), audit=True, save=True, extra=()):
    uc, spec, kind = SETTINGS[setting]
    args = ["--use-case", uc, "--adapter-kwargs", json.dumps(_kw(spec)),
            "--methods", *methods, "--modes", *modes, "--total-cf", *ks,
            "--seeds", *map(str, seeds), "--variants", *variants,
            "--scenarios", *scenarios, "--tag", setting,
            "--out", f"{RES}/{phase}/csv/{name}.csv", *extra]
    if audit:
        args.append("--audit")
    if save:
        args += ["--save-dir", f"{RES}/{phase}/cfs"]
    return {"name": f"{phase}__{name}", "args": args}


def _modes(kind):
    return ["plain", "filter", "feedback"] if kind == "soc" else \
        ["plain", "plain_cal", "filter", "feedback"]


def build(phase):
    jobs = []
    if phase == "smoke":
        for s in ("soh_mit945_11", "soh_mit945_2525", "soh_snl_25C_0-100_0.5-1C_b_1_1",
                  "soh_snl_25C_0-100_0.5-1C_b_25_25", "soc_lg_cnn_0C_less"):
            jobs.append(job(s, s, "smoke3", [42], ALL_METHODS, _modes(SETTINGS[s][2]), ["5"]))
    elif phase == "core":
        order = ([s for s in SETTINGS if s.startswith("soc_a123")] + ["soh_mit945_11", "soh_mit945_2525"]
                 + [s for s in SETTINGS if s.startswith("soc_lg")]
                 + [s for s in SETTINGS if s.startswith("soh_snl")])
        for s in order:
            # A123 / MIT reproductions: 5 seeds; added NMC settings: 3 seeds.
            seeds = SEEDS5 if (s.startswith("soc_a123") or "945" in s) else SEEDS5[:3]
            for seed in seeds:
                jobs.append(job(f"{s}_s{seed}", s, "core", [seed], ALL_METHODS,
                                _modes(SETTINGS[s][2]), KS))
    elif phase == "all":
        core = build("core")
        first = [j for j in core if j["name"].startswith(("core__soc_a123", "core__soh_mit945"))]
        lg = [j for j in core if j["name"].startswith("core__soc_lg")]
        snl = [j for j in core if j["name"].startswith("core__soh_snl")]
        abl = build("ablation")
        jobs = (first + [j for j in abl if "snl" not in j["name"]] + lg + build("scenarios")
                + build("mitcells") + snl + [j for j in abl if "snl" in j["name"]])
    elif phase == "fbfix":
        # Feedback rows re-run after implementing the Family-B bound tightening
        # (only settings where datasheet rejections occurred in the first runs).
        for s in [x for x in SETTINGS if x.startswith("soc_a123")]:
            for seed in SEEDS5:
                jobs.append(job(f"{s}_s{seed}", s, "fbfix", [seed], ["gradient"],
                                ["feedback"], KS, audit=False, save=True))
        for s in [x for x in SETTINGS if x.startswith("soc_lg_fnn")]:
            for seed in SEEDS5[:3]:
                jobs.append(job(f"{s}_s{seed}", s, "fbfix", [seed], ["geno-topsis", "nsga-ii"],
                                ["feedback"], KS, audit=False, save=True))
    elif phase == "mitcells":
        for s in [s for s in SETTINGS if s.startswith("soh_mit") and "945" not in s]:
            for seed in SEEDS5[:3]:
                jobs.append(job(f"{s}_s{seed}", s, "mitcells", [seed], ALL_METHODS,
                                _modes("soh"), KS))
    elif phase == "ablation":
        variants = ["full", "no_rmsprop", "no_fft", "no_gauss", "no_trend", "no_anchor",
                    "no_sg", "white_noise", "plus_lasso", "bare"]
        for s in ([x for x in SETTINGS if x.startswith("soc_a123")]
                  + ["soc_lg_cnn_25C_greater", "soc_lg_cnn_25C_less", "soh_mit945_11",
                     "soh_snl_25C_0-100_0.5-1C_b_1_1"]):
            for seed in SEEDS5:
                jobs.append(job(f"{s}_s{seed}", s, "ablation", [seed], ["gradient"], ["plain"],
                                KS, variants=variants, audit=True, save=False))
    elif phase == "scenarios":
        for s in ([x for x in SETTINGS if x.startswith("soc_a123")]
                  + ["soc_lg_cnn_25C_greater", "soc_lg_cnn_25C_less", "soh_mit945_11",
                     "soh_snl_25C_0-100_0.5-1C_b_1_1"]):
            for seed in SEEDS5[:3]:
                jobs.append(job(f"{s}_s{seed}", s, "scenarios", [seed],
                                ["gradient", "geno-topsis", "nsga-ii"], ["plain", "feedback"],
                                ["5", "10", "20"], scenarios=("current", "current_temp")))
    elif phase == "weights":
        # Sensitivity of the results to the fitness weights (w1, w2).
        for s in ([x for x in SETTINGS if x.startswith("soc_a123")]
                  + ["soc_lg_cnn_25C_greater", "soh_mit945_11"]):
            for w1, w2 in WEIGHTS:
                for seed in SEEDS5[:3]:
                    jobs.append(job(f"{s}_w{w1}-{w2}_s{seed}", s, "weights", [seed],
                                    ["gradient", "geno-topsis", "nsga-ii"], ["plain"], ["5"],
                                    audit=True, save=False,
                                    extra=["--fitness-weights", str(w1), str(w2)]))
    else:
        raise SystemExit(f"unknown phase {phase}")
    return jobs


def build_snl():
    """Clean re-run of every SNL job after the datasheet fix (1.95 V cutoff)."""
    jobs = []
    for s in [x for x in SETTINGS if x.startswith("soh_snl")]:
        for seed in SEEDS5[:3]:
            jobs.append(job(f"{s}_s{seed}", s, "snl_core", [seed], ALL_METHODS, _modes("soh"), KS))
    s1 = "soh_snl_25C_0-100_0.5-1C_b_1_1"
    variants = ["full", "no_rmsprop", "no_fft", "no_gauss", "no_trend", "no_anchor",
                "no_sg", "white_noise", "plus_lasso", "bare"]
    for seed in SEEDS5[:3]:
        jobs.append(job(f"{s1}_s{seed}", s1, "snl_scen", [seed], ["gradient", "geno-topsis", "nsga-ii"],
                        ["plain", "feedback"], ["5", "10", "20"], scenarios=("current", "current_temp")))
        jobs.append(job(f"{s1}_s{seed}", s1, "snl_ablation", [seed], ["gradient"], ["plain"], KS,
                        variants=variants, audit=True, save=False))
    return jobs


if __name__ == "__main__":
    phase, out = sys.argv[1], sys.argv[2]
    js = build(phase)
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    Path(out).write_text(json.dumps(js, indent=1))
    print(len(js), "jobs ->", out)
