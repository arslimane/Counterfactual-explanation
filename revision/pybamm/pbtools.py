"""
PyBaMM helpers for the revision (independent physical check).

Sign convention: the datasets use positive current = charge; PyBaMM uses
positive current = discharge, so the current is negated. Each data cell is
mapped to the closest published PyBaMM parameter set and the current is
scaled by the capacity ratio so the simulated cell sees the same C-rate:

  LFP  A123 18650 (1.1 Ah)  -> Prada2013 (A123 ANR26650, LFP/graphite)
  NMC  LG HG2 18650 (3.0 Ah) -> Chen2020  (LG M50, NMC811/graphite-SiOx)

The parameter sets are not fitted to our cells; every comparison is made
relative to the simulator's error on the measured query itself.
"""
from __future__ import annotations

import warnings

import numpy as np
import pybamm

CHEM = {
    "LFP": {"param": "Prada2013", "q_sim": None, "q_cell": 1.1},
    "NMC": {"param": "Chen2020", "q_sim": None, "q_cell": 3.0},
}
_CACHE = {}


def _base(chem, dn_factor=1.0):
    key = (chem, float(dn_factor))
    if key not in _CACHE:
        pv = pybamm.ParameterValues(CHEM[chem]["param"])
        if chem == "LFP":
            # Prada2013 carries no current-collector / thermal data; the
            # lumped thermal model takes them from Chen2020 (electrochemistry
            # stays Prada's). Temperature is therefore a secondary check for LFP.
            donor = pybamm.ParameterValues("Chen2020")
            missing = {k: v for k, v in donor.items() if k not in pv.keys()}
            pv.update(missing, check_already_exists=False)
        q = float(pv["Nominal cell capacity [A.h]"])
        # Wide cut-offs so a non-physical CF does not abort the solve; the
        # comparison itself flags it.
        pv.update({"Lower voltage cut-off [V]": 1.0, "Upper voltage cut-off [V]": 5.0},
                  check_already_exists=False)
        if dn_factor != 1.0:
            # One-parameter calibration to the data cell: graphite solid
            # diffusivity factor (Prada2013 is diffusion-limited above ~2C,
            # while the A123 18650 sustains 3.6C in the recorded queries).
            D = pv["Negative particle diffusivity [m2.s-1]"]
            f = float(dn_factor)
            pv["Negative particle diffusivity [m2.s-1]"] = (
                (lambda *a, D=D, f=f: f * D(*a)) if callable(D) else D * f)
        model = pybamm.lithium_ion.SPMe(options={"thermal": "lumped"})
        _CACHE[key] = (model, pv, q)
    return _CACHE[key]


def simulate(I_data, dt, s0, T_amb_C, chem, T0_C=None, dn_factor=1.0):
    """Simulate a current profile. Returns V [V], T [C], SOC (sim cell) per sample."""
    model, pv0, q_sim = _base(chem, dn_factor)
    scale = q_sim / CHEM[chem]["q_cell"]
    n = len(I_data)
    t = np.arange(n, dtype=float) * float(dt)
    pv = pv0.copy()
    cur = -np.asarray(I_data, float) * scale
    pv["Current function [A]"] = pybamm.Interpolant(t, cur, pybamm.t, interpolator="linear")
    pv["Ambient temperature [K]"] = float(T_amb_C) + 273.15
    pv["Initial temperature [K]"] = float(T_amb_C if T0_C is None else T0_C) + 273.15
    sim = pybamm.Simulation(model.new_copy(), parameter_values=pv,
                            solver=pybamm.IDAKLUSolver(rtol=1e-5, atol=1e-7))
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        sol = sim.solve(t_eval=[0.0, t[-1]], t_interp=t,
                        initial_soc=float(np.clip(s0, 0.01, 0.99)))
    ts = sol["Time [s]"].entries
    V = np.interp(t, ts, sol["Voltage [V]"].entries)
    T = np.interp(t, ts, sol["X-averaged cell temperature [K]"].entries) - 273.15
    Qd = np.interp(t, ts, sol["Discharge capacity [A.h]"].entries)
    soc = float(np.clip(s0, 0.01, 0.99)) - Qd / q_sim
    ok = len(ts) >= 2 and ts[-1] >= t[-1] - 1e-6
    return {"V": V, "T": T, "soc": soc, "complete": bool(ok)}


def fit_s0(I_data, V_obs, dt, T_amb_C, chem, lo=0.02, hi=0.98, dn_factor=1.0):
    """Initial SOC that best explains an observed voltage trace (bounded 1-D search)."""
    from scipy.optimize import minimize_scalar

    def loss(s):
        try:
            r = simulate(I_data, dt, s, T_amb_C, chem, dn_factor=dn_factor)
            return float(np.sqrt(np.mean((r["V"] - V_obs) ** 2)))
        except Exception:
            return 10.0
    grid = np.linspace(lo, hi, 9)
    vals = [loss(s) for s in grid]
    k = int(np.argmin(vals))
    a, b = grid[max(0, k - 1)], grid[min(len(grid) - 1, k + 1)]
    res = minimize_scalar(loss, bounds=(a, b), method="bounded", options={"xatol": 2e-3})
    return float(res.x), float(res.fun)
