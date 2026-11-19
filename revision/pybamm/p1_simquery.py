"""Simulated query windows (baseline for realised validity).

For every CF npz processed by p1_resimulate.py, simulate the query's own
current from its fitted initial SOC and save [I_q, V_sim, T_sim] (normalised)
as <npz stem>_<q>_simquery.npy, so the realised change is measured against
the simulator, not against the measured query.
"""
import csv
import os
import sys
from pathlib import Path

import numpy as np

import pbtools as pb
from p1_resimulate import CASES, _case, _denorm, _norm


def main(p1_csv, cf_dir):
    rows = list(csv.DictReader(open(p1_csv, encoding="utf-8")))
    done = set()
    for r in rows:
        key = (r["file"], r["q"])
        if key in done or not r.get("s0_q"):
            continue
        done.add(key)
        fn = os.path.join(cf_dir, r["file"])
        case = _case(fn)
        chem, dt, mmf = CASES[case]
        mm = np.load(mmf).tolist()
        z = np.load(fn, allow_pickle=False)
        q = _denorm(z[f"{r['q']}_query"], mm)
        sim = pb.simulate(q[:, 0], dt, float(r["s0_q"]), float(q[0, 2]), chem,
                          dn_factor=float(r["dn_factor"]))
        out = Path(fn).with_suffix("").as_posix() + f"_{r['q']}_simquery.npy"
        np.save(out, _norm(np.stack([q[:, 0], sim["V"], sim["T"]], 1), mm)[None])
    print("simulated", len(done), "query windows")


if __name__ == "__main__":
    main(*sys.argv[1:3])
