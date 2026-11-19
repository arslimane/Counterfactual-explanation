"""
P2 - ground-truth audit of the SOC physical-law rules (Family C) with PyBaMM.

Every pair (query q, alternative c) is a pair of *physically consistent*
simulated windows of the same cell, so the true SOC change is known. The
deployed rules are then applied to (c, q) exactly as to a counterfactual:

  SOC-up request  : reject if  maxV(q) - maxV(c) > b_ocv      (OCV endpoint)
                    reject if meanI(q) - meanI(c) > b_coul     (Coulomb)
  SOC-down request: mirrored (bands 0.07 V / 2 A as deployed)

Ground truth: dSOC = mean SOC over c minus mean SOC over q.
  false rejection  = rule fires although the requested direction is true
                     (|dSOC| > tau in the requested direction)
  false acceptance = rule silent although the true change is opposite

Pairs are generated with random initial SOC, ambient temperature, current
profile family (constant charge, constant discharge, drive-cycle-like
segments) and a random modification of current level and initial state.
Rates are reported overall and stratified by |d meanI| (comparable current
vs not), SOC region, temperature, and band size.
"""
from __future__ import annotations

import argparse
import json
from multiprocessing import Pool
from pathlib import Path

import numpy as np

import pbtools as pb

CFG = {
    "LFP": {"dt": 5.65, "W": 100, "C": 1.1, "temps": [25, 30, 35], "dn": 10.0,
            "imax": 3.6, "imin": -3.6},
    "NMC": {"dt": 1.0, "W": 100, "C": 3.0, "temps": [0, 10, 25], "dn": 1.0,
            "imax": 2.0, "imin": -6.0},
}


def _profile(rng, cfg):
    W, C = cfg["W"], cfg["C"]
    kind = rng.choice(["cc_charge", "cc_discharge", "drive"])
    if kind == "cc_charge":
        I = np.full(W, rng.uniform(0.2, cfg["imax"] / C) * C)
    elif kind == "cc_discharge":
        I = np.full(W, -rng.uniform(0.2, -cfg["imin"] / C) * C)
    else:
        seg = np.repeat(rng.uniform(cfg["imin"], cfg["imax"], 10), W // 10)
        I = seg[:W]
    return kind, I


def _pair(args):
    seed, chem = args
    cfg = CFG[chem]
    rng = np.random.default_rng(seed)
    kind, Iq = _profile(rng, cfg)
    s0q = rng.uniform(0.1, 0.9)
    T = float(rng.choice(cfg["temps"]))
    # alternative: shifted initial state and modified current level
    s0c = float(np.clip(s0q + rng.uniform(-0.15, 0.15), 0.05, 0.95))
    a, b = rng.uniform(0.5, 1.5), rng.uniform(-0.5, 0.5) * cfg["C"]
    Ic = np.clip(Iq * a + b, cfg["imin"], cfg["imax"])
    try:
        rq = pb.simulate(Iq, cfg["dt"], s0q, T, chem, dn_factor=cfg["dn"])
        rc = pb.simulate(Ic, cfg["dt"], s0c, T, chem, dn_factor=cfg["dn"])
        if not (rq["complete"] and rc["complete"]):
            return None
    except Exception:
        return None
    return {
        "chem": chem, "kind": kind, "T": T, "s0q": s0q, "s0c": s0c,
        "dsoc": float(np.mean(rc["soc"]) - np.mean(rq["soc"])),
        "maxVq": float(rq["V"].max()), "maxVc": float(rc["V"].max()),
        "meanIq": float(Iq.mean()), "meanIc": float(Ic.mean()),
        "meanVq": float(rq["V"].mean()), "meanVc": float(rc["V"].mean()),
    }


def rates(pairs, b_ocv_up=0.05, b_ocv_down=0.07, b_coul=2.0, tau=0.02):
    out = {}
    for rule in ("ocv", "coulomb", "either"):
        fr = fr_n = fa = fa_n = 0
        for p in pairs:
            for up in (True, False):
                if up:
                    ocv = p["maxVq"] - p["maxVc"] > b_ocv_up
                    cou = p["meanIq"] - p["meanIc"] > b_coul
                else:
                    ocv = p["maxVc"] - p["maxVq"] > b_ocv_down
                    cou = p["meanIc"] - p["meanIq"] > b_coul
                fire = {"ocv": ocv, "coulomb": cou, "either": ocv or cou}[rule]
                true_dir = p["dsoc"] > tau if up else p["dsoc"] < -tau
                wrong_dir = p["dsoc"] < -tau if up else p["dsoc"] > tau
                if true_dir:
                    fr_n += 1; fr += int(fire)
                if wrong_dir:
                    fa_n += 1; fa += int(not fire)
        out[rule] = {"false_rejection": fr / fr_n if fr_n else None, "n_true": fr_n,
                     "false_acceptance": fa / fa_n if fa_n else None, "n_wrong": fa_n}
    return out


def strata(pairs, C):
    def sel(f):
        return [p for p in pairs if f(p)]
    return {
        "all": rates(pairs),
        "comparable_current(|dI|<0.1C)": rates(sel(lambda p: abs(p["meanIc"] - p["meanIq"]) < 0.1 * C)),
        "different_current(|dI|>=0.1C)": rates(sel(lambda p: abs(p["meanIc"] - p["meanIq"]) >= 0.1 * C)),
        "soc_mid(0.2-0.8)": rates(sel(lambda p: 0.2 <= p["s0q"] <= 0.8)),
        "soc_edges": rates(sel(lambda p: p["s0q"] < 0.2 or p["s0q"] > 0.8)),
        **{f"T={t}": rates(sel(lambda p, t=t: p["T"] == t)) for t in sorted({p["T"] for p in pairs})},
        **{f"profile={k}": rates(sel(lambda p, k=k: p["kind"] == k))
           for k in ("cc_charge", "cc_discharge", "drive")},
    }


def sweep(pairs):
    res = []
    for bo in (0.0, 0.01, 0.025, 0.05, 0.1, 0.2):
        for bc in (0.0, 0.5, 1.0, 2.0, 4.0):
            r = rates(pairs, b_ocv_up=bo, b_ocv_down=bo, b_coul=bc)
            res.append({"b_ocv": bo, "b_coul": bc, **{f"{k}_{m}": v[m] for k, v in r.items()
                                                       for m in ("false_rejection", "false_acceptance")}})
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=1500)
    ap.add_argument("--workers", type=int, default=10)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    report = {}
    for chem in ("LFP", "NMC"):
        with Pool(a.workers) as p:
            pairs = [x for x in p.map(_pair, [(s, chem) for s in range(a.n)]) if x]
        report[chem] = {"n_pairs": len(pairs), "strata": strata(pairs, CFG[chem]["C"]),
                        "band_sweep": sweep(pairs)}
        Path(a.out).with_suffix(f".{chem}.pairs.json").write_text(json.dumps(pairs))
        print(chem, len(pairs), json.dumps(report[chem]["strata"]["all"]), flush=True)
    Path(a.out).write_text(json.dumps(report, indent=1))


if __name__ == "__main__":
    main()
