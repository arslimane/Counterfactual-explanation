"""
SOH validity-threshold sensitivity, computed from the saved counterfactuals.

For every returned SOH counterfactual, the predicted change dSOH = f(x') - f(x)
(target direction: increase) is compared with stricter validity thresholds
than the Family-A floor used during generation. The share of returned
counterfactuals that would still be valid is a lower bound on the yield the
generators would reach if run with the stricter threshold.

    python revision/soh_threshold_sensitivity.py <results_root> <out_csv>
"""
from __future__ import annotations

import re
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
import pandas as pd

THRESHOLDS = [1e-4, 1e-3, 5e-3, 1e-2, 2e-2]
METHODS = ["gradient", "geno-topsis", "nsga-ii", "ab-cf", "comte-ga"]
PAT = re.compile(r"^battery_soh(?:_snl)?_(?P<setting>soh_.+?)_(?P<method>" + "|".join(METHODS)
                 + r")_(?P<mode>plain_cal|plain|filter|feedback)_(?P<variant>[a-z_]+?)_(?P<scen>all)"
                 + r"_k(?P<k>\d+)_s(?P<seed>\d+)\.npz$")


def group_of(setting):
    if setting == "soh_mit945_11":
        return "LFP SOH, MIT 9-45, 1/1"
    if setting == "soh_mit945_2525":
        return "LFP SOH, MIT 9-45, 25/25"
    if setting.startswith("soh_mit"):
        return "LFP SOH, four further MIT cells, 1/1"
    if setting.startswith("soh_snl") and setting.endswith("_1_1"):
        return "NMC SOH, Sandia, 1/1"
    if setting.startswith("soh_snl") and setting.endswith("_25_25"):
        return "NMC SOH, Sandia, 25/25"
    return None


def main(root, out_csv):
    root = Path(root)
    # MIT 9-45 from core, the four further MIT cells from mitcells, SNL from the clean re-run.
    sources = [(root / "core" / "cfs", "soh_mit945"), (root / "mitcells" / "cfs", "soh_mit"),
               (root / "snl_core" / "cfs", "soh_snl")]
    deltas = defaultdict(list)
    for d, prefix in sources:
        for p in sorted(d.glob("battery_soh*.npz")):
            m = PAT.match(p.name)
            if not m or not m["setting"].startswith(prefix) or m["variant"] != "full":
                continue
            g = group_of(m["setting"])
            if g is None:
                continue
            z = np.load(p, allow_pickle=False)
            for q in ("q1", "q2"):
                if f"{q}_cf_pred" not in z.files:
                    continue
                cf = np.asarray(z[f"{q}_cf_pred"], dtype=float).ravel()
                if cf.size == 0:
                    continue
                dlt = cf - float(z[f"{q}_orig_pred"])
                deltas[(g, m["method"], m["mode"])].extend(dlt.tolist())
    rows = []
    for (g, meth, mode), v in sorted(deltas.items()):
        v = np.asarray(v)
        r = {"group": g, "method": meth, "mode": mode, "n_cf": v.size,
             "median_dsoh": float(np.median(v)), "min_dsoh": float(v.min())}
        for t in THRESHOLDS:
            r[f"share_ge_{t:g}"] = float(np.mean(v >= t))
        rows.append(r)
    df = pd.DataFrame(rows)
    Path(out_csv).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out_csv, index=False)
    with pd.option_context("display.width", 250, "display.max_rows", 200):
        print(df.round(4).to_string(index=False))


if __name__ == "__main__":
    main(*sys.argv[1:3])
