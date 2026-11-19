"""
P1 - independent physical check of SOC counterfactuals with PyBaMM.

For every saved counterfactual window x' = [I', V', T'] (from
benchmarks/run_revision.py --save-dir):

  1. Query floor: fit the initial SOC s0_q that best explains the measured
     query voltage under the measured query current; its RMSE is the
     simulator's own error on real data (parameter-set mismatch).
  2. Joint consistency: fit s0' for the CF in the same way (CF current ->
     simulated voltage vs CF voltage). rmse_cf / rmse_q > 1 means the CF's
     voltage is harder to reconcile with its own current than real data is.
  3. Direction check: the physics-implied SOC change (mean simulated SOC of
     the CF window minus that of the query window) is compared with the
     model's predicted change (sign agreement, ratio).
  4. Realised response (for E3): the CF current is applied to the query's
     own initial state s0_q; the simulated [I', V_sim, T_sim] window is
     stored so that the model can be re-evaluated on it (p1_reeval.py).

Calibration: one graphite diffusivity factor per chemistry, chosen on the
query windows only (never on counterfactuals).
"""
from __future__ import annotations

import argparse
import csv
import glob
import json
import os
from multiprocessing import Pool
from pathlib import Path

import numpy as np

import pbtools as pb

# A query window is usable for P1 only if the calibrated simulator reproduces
# its measured voltage within this RMSE (otherwise the physics floor is too
# high to judge a counterfactual against).
FLOOR_OK = 0.03

CASES = {
    # use-case prefix -> chemistry, sample step [s], min-max file
    "battery_soc_lghg2": ("NMC", 1.0,
                          "E:/Counterfactual-explanation/use_cases/battery_soc_lghg2/data/min_max_soc.npy"),
    "battery_soc": ("LFP", 5.65,
                    "E:/Counterfactual-explanation/use_cases/battery_soc/data/min_max_soc.npy"),
}


def _case(fname):
    base = os.path.basename(fname)
    for k in sorted(CASES, key=len, reverse=True):
        if base.startswith(k):
            return k
    return None


def _denorm(x, mm):
    lo = np.array(mm[:3]); hi = np.array(mm[3:])
    return np.asarray(x, np.float64) * (hi - lo) + lo


def _norm(x, mm):
    lo = np.array(mm[:3]); hi = np.array(mm[3:])
    return ((np.asarray(x, np.float64) - lo) / (hi - lo)).astype(np.float32)


def _sim_window(I, s0, Tamb, chem, dt, f):
    r = pb.simulate(I, dt, s0, Tamb, chem, dn_factor=f)
    return r


def _task(args):
    fname, tag, idx, chem, dt, mm, f, max_cf = args
    z = np.load(fname, allow_pickle=False)
    q = _denorm(z[f"{tag}_query"], mm)
    Tamb = float(q[0, 2])
    out = []
    try:
        s0q, rq = pb.fit_s0(q[:, 0], q[:, 1], dt, Tamb, chem, dn_factor=f)
        rq_sim = pb.simulate(q[:, 0], dt, s0q, Tamb, chem, dn_factor=f)
        rTq = float(np.sqrt(np.mean((rq_sim["T"] - q[:, 2]) ** 2)))
        socq = float(np.mean(rq_sim["soc"]))
    except Exception as exc:
        return [{"file": fname, "q": tag, "error": f"query: {exc!r}"}]
    cfs = z[f"{tag}_cfs"]
    preds = z[f"{tag}_cf_pred"]
    orig = float(z[f"{tag}_orig_pred"])
    flags = z[f"{tag}_audit_flags"] if f"{tag}_audit_flags" in z.files else None
    realised = []
    for i in range(min(len(cfs), max_cf)):
        c = _denorm(cfs[i], mm)
        row = {"file": os.path.basename(fname), "q": tag, "cf": i, "chem": chem,
               "dn_factor": f, "s0_q": s0q, "rmse_v_q": rq, "rmse_T_q": rTq,
               "model_dsoc": float(preds[i]) - orig,
               "audit_realistic": (bool(flags[i]) if flags is not None and i < len(flags) else "")}
        try:
            s0c, rc = pb.fit_s0(c[:, 0], c[:, 1], dt, Tamb, chem, dn_factor=f)
            simc = pb.simulate(c[:, 0], dt, s0c, Tamb, chem, dn_factor=f)
            row.update({
                "s0_cf": s0c, "rmse_v_cf": rc, "rmse_ratio": rc / max(rq, 1e-4),
                "rmse_T_cf": float(np.sqrt(np.mean((simc["T"] - c[:, 2]) ** 2))),
                "phys_dsoc": float(np.mean(simc["soc"])) - socq,
            })
            row["sign_agree"] = bool(np.sign(row["phys_dsoc"]) == np.sign(row["model_dsoc"]))
            # realised response: CF current applied to the query's own state
            simr = pb.simulate(c[:, 0], dt, s0q, Tamb, chem, dn_factor=f)
            realised.append(_norm(np.stack([c[:, 0], simr["V"], simr["T"]], 1), mm))
            row["realised_complete"] = simr["complete"]
        except Exception as exc:
            row["error"] = repr(exc)
            realised.append(np.full_like(cfs[i], np.nan))
        out.append(row)
    if realised:
        rp = Path(fname).with_suffix("").as_posix() + f"_{tag}_realised.npy"
        np.save(rp, np.stack(realised))
    return out


def calibrate(files, chem, dt, mm, grid=(1.0, 3.0, 10.0, 30.0, 100.0)):
    """Pick the graphite diffusivity factor that best fits the query windows."""
    seen, queries = set(), []
    for fn in files:
        z = np.load(fn, allow_pickle=False)
        for tag in ("q1", "q2"):
            q = z[f"{tag}_query"]
            h = hash(q.tobytes())
            if h not in seen:
                seen.add(h); queries.append(_denorm(q, mm))
    res = {}
    for f in grid:
        errs = []
        for q in queries:
            try:
                errs.append(pb.fit_s0(q[:, 0], q[:, 1], dt, float(q[0, 2]), chem, dn_factor=f)[1])
            except Exception:
                errs.append(10.0)
        ok = [e for e in errs if e < FLOOR_OK]
        res[f] = {"n_ok": len(ok), "mean_ok": float(np.mean(ok)) if ok else None,
                  "errors": [float(e) for e in errs]}
        print(f"  calib {chem} factor={f:g}: {len(ok)}/{len(errs)} query windows below "
              f"{FLOOR_OK * 1000:.0f} mV, errors {np.round(errs, 4).tolist()}", flush=True)
    # Most reproducible query windows first, then the lowest error among them.
    best = min(res, key=lambda f: (-res[f]["n_ok"], res[f]["mean_ok"] or 9.9))
    return best, res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--glob", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--max-cf", type=int, default=5)
    ap.add_argument("--workers", type=int, default=12)
    a = ap.parse_args()
    files = sorted(glob.glob(a.glob))
    by_case = {}
    for fn in files:
        c = _case(fn)
        if c:
            by_case.setdefault(c, []).append(fn)
    rows, calib = [], {}
    for case, fl in by_case.items():
        chem, dt, mmf = CASES[case]
        mm = np.load(mmf).tolist()
        f, table = calibrate(fl, chem, dt, mm)
        calib[case] = {"chem": chem, "factor": f, "table": table}
        tasks = [(fn, tag, None, chem, dt, mm, f, a.max_cf) for fn in fl for tag in ("q1", "q2")]
        with Pool(a.workers) as pool:
            for r in pool.imap_unordered(_task, tasks):
                rows.extend(r)
        print(f"  {case}: {len(fl)} files done", flush=True)
    keys = sorted({k for r in rows for k in r})
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    with open(a.out, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=keys); w.writeheader(); w.writerows(rows)
    Path(a.out).with_suffix(".calib.json").write_text(json.dumps(calib, indent=2))
    print("written", a.out, len(rows), "rows")


if __name__ == "__main__":
    main()
