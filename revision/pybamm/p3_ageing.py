"""
P3 - when do the SOH temperature and charge-rate rules hold?

PyBaMM ageing simulation of the OKane2022 NMC811/graphite-SiOx cell (LG M50)
with SEI growth (solvent-diffusion limited, Arrhenius temperature
dependence) and partially reversible lithium plating. Isothermal cycling at
a set ambient temperature, so "temperature" means exactly what the rules
compare (mean cell temperature).

  sweep T : ambient 0..45 degC at a fixed 0.5C charge / 1C discharge
  sweep C : charge rate 0.3..1.5C at 25 degC and at 5 degC

Outputs per condition: capacity after each cycle, loss of lithium inventory
split into SEI and plating. The rules under test:

  Arrhenius (C3)  : an SOH-up CF must not raise mean T by > 5 degC
  Low-temp (C7)   : an SOH-up CF must not lower min T by > 5 degC
  Charge C-rate (C4): an SOH-up CF must not raise peak charge current by > 1 A

A rule "holds" in a region when moving the variable in the forbidden
direction really increases simulated capacity fade there.
"""
from __future__ import annotations

import argparse
import json
from multiprocessing import Pool
from pathlib import Path

import numpy as np
import pybamm

OPTS = {"SEI": "solvent-diffusion limited", "SEI porosity change": "true",
        "lithium plating": "partially reversible", "lithium plating porosity change": "true"}


def run(cond):
    T, c_ch, n = cond["T"], cond["c_charge"], cond["cycles"]
    pv = pybamm.ParameterValues("OKane2022")
    pv.update({"Ambient temperature [K]": T + 273.15, "Initial temperature [K]": T + 273.15})
    model = pybamm.lithium_ion.SPMe(options=OPTS)
    exp = pybamm.Experiment([(
        "Discharge at 1C until 2.5 V",
        "Rest for 5 minutes",
        f"Charge at {c_ch}C until 4.2 V",
        "Hold at 4.2 V until C/20",
        "Rest for 5 minutes",
    )] * n)
    try:
        sim = pybamm.Simulation(model, parameter_values=pv, experiment=exp)
        sol = sim.solve(initial_soc=1.0, save_at_cycles=[1, n])
        sv = sol.summary_variables
        cap = [float(x) for x in sv["Capacity [A.h]"]]
        out = {**cond, "capacity": cap,
               "fade_pct": 100.0 * (cap[0] - cap[-1]) / cap[0],
               "LLI_SEI_Ah": float(sv["Loss of capacity to negative SEI [A.h]"][-1]),
               "LLI_plating_Ah": float(sv["Loss of capacity to negative lithium plating [A.h]"][-1]),
               "ok": True}
    except Exception as exc:  # keep the sweep going
        out = {**cond, "ok": False, "error": repr(exc)}
    print(json.dumps({k: v for k, v in out.items() if k != "capacity"}), flush=True)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cycles", type=int, default=60)
    ap.add_argument("--out", required=True)
    ap.add_argument("--workers", type=int, default=10)
    ap.add_argument("--quick", action="store_true")
    a = ap.parse_args()
    conds = []
    temps = [5, 25] if a.quick else [0, 5, 10, 15, 20, 25, 30, 35, 40, 45]
    for T in temps:
        conds.append({"sweep": "T", "T": T, "c_charge": 0.5, "cycles": a.cycles})
    if not a.quick:
        for T in (5, 25):
            for c in (0.3, 0.5, 1.0, 1.5):
                conds.append({"sweep": "C", "T": T, "c_charge": c, "cycles": a.cycles})
    with Pool(min(a.workers, len(conds))) as p:
        res = p.map(run, conds)
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
