"""
Physical summary of the accepted MIT SOH counterfactuals (cell 9-45).

For the 1/1 and 25/25 configurations and every coupling mode, the script
de-normalises query and counterfactuals and reports, over the recorded
(non-padded) charge steps, the median change of the minimum, mean and peak
temperature, of the mean voltage and of the voltage window, the median
predicted-SOH change, and the share of counterfactuals that a zero-band
Arrhenius rule (any rise of the mean temperature) would reject.

    python revision/mit_soh_stats.py <results_root>
"""
from __future__ import annotations

import re
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

CELL = Path("D:/Models/AI Models/Models/SOH estimation/"
            "SOH estimation for fixed output window/Data/cell9-45_charge.h5")
PAT = re.compile(r"^battery_soh_soh_mit945_(?P<cfg>11|2525)_(?P<method>gradient|geno-topsis|nsga-ii|ab-cf|comte-ga)"
                 r"_(?P<mode>plain_cal|plain|filter|feedback)_full_all_k\d+_s\d+\.npz$")


def main(root):
    from benchmarks.adapters import _SOH_CODE_DIR, _soh_pad_mask
    sys.path.insert(0, str(_SOH_CODE_DIR))
    from soh_loader import load_fixed_window_data
    denorm = {c: load_fixed_window_data(c, cell_paths=[CELL])["denorm_fn"] for c in ("1_1", "25_25")}
    acc = defaultdict(lambda: defaultdict(list))
    for p in sorted((Path(root) / "core" / "cfs").glob("battery_soh_soh_mit945_*.npz")):
        m = PAT.match(p.name)
        if not m:
            continue
        cfg = "1_1" if m["cfg"] == "11" else "25_25"
        z = np.load(p, allow_pickle=True)
        for q in ("q1", "q2"):
            C = np.asarray(z[f"{q}_cfs"])
            if C.size == 0:
                continue
            if m["mode"] in ("plain", "plain_cal") and f"{q}_audit_flags" in z.files:
                keep = np.asarray(z[f"{q}_audit_flags"], bool)
            else:
                keep = np.ones(len(C), bool)
            Q = denorm[cfg](np.asarray(z[f"{q}_query"]))
            real = _soh_pad_mask(np.asarray(z[f"{q}_query"]), denorm[cfg])
            real = np.ones(len(Q), bool) if real is None else real
            d_pred = np.asarray(z[f"{q}_cf_pred"], float).ravel() - float(z[f"{q}_orig_pred"])
            for i in np.where(keep)[0]:
                X = denorm[cfg](C[i])
                tq, tc = Q[real, 2], X[real, 2]
                vq, vc = Q[real, 1], X[real, 1]
                r = acc[(cfg, m["method"], m["mode"])]
                r["dTmin"].append(tc.min() - tq.min())
                r["dTmean"].append(tc.mean() - tq.mean())
                r["dTmax"].append(tc.max() - tq.max())
                r["dVmean"].append(vc.mean() - vq.mean())
                r["dVwin"].append((vc.max() - vc.min()) - (vq.max() - vq.min()))
                r["dSOH"].append(d_pred[i])
                r["Tq_mean"].append(tq.mean())
    print(f"{'cfg':6s} {'method':12s} {'mode':10s} {'n':>5s} {'dTmin':>6s} {'dTmean':>6s} {'dTmax':>6s} "
          f"{'dVmean':>7s} {'dVwin':>6s} {'dSOH':>7s} {'Tq':>5s} {'zeroband_rej':>12s}")
    for (cfg, meth, mode), r in sorted(acc.items()):
        a = {k: np.asarray(v) for k, v in r.items()}
        print(f"{cfg:6s} {meth:12s} {mode:10s} {len(a['dSOH']):5d} {np.median(a['dTmin']):6.2f} "
              f"{np.median(a['dTmean']):6.2f} {np.median(a['dTmax']):6.2f} {np.median(a['dVmean']):7.3f} "
              f"{np.median(a['dVwin']):6.3f} {np.median(a['dSOH']):7.4f} {np.median(a['Tq_mean']):5.1f} "
              f"{np.mean(a['dTmean'] > 0):12.2f}")


if __name__ == "__main__":
    main(sys.argv[1])
