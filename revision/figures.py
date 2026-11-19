"""
Figures of the revised article (vector PDF, written into the paper folder).

Palette: reference categorical slots 1-3 (blue, orange, aqua) in fixed order;
every series also differs in line style, so identity never relies on colour.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(r"E:/Manuscript(Ehanced)/03_my_papers/project/SOCEG_journal_extension/figures")
RES = Path(r"D:/SOCEG_revision/results")
C1, C2, C3 = "#2a78d6", "#eb6834", "#1baf7a"
INK, MUTED, GRID = "#0b0b0b", "#52514e", "#e4e3df"

plt.rcParams.update({
    "font.size": 8, "axes.titlesize": 8, "axes.labelsize": 8, "legend.fontsize": 7,
    "xtick.labelsize": 7, "ytick.labelsize": 7, "axes.edgecolor": MUTED,
    "axes.labelcolor": INK, "xtick.color": MUTED, "ytick.color": MUTED,
    "axes.spines.top": False, "axes.spines.right": False, "lines.linewidth": 1.4,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6, "legend.frameon": False,
    "pdf.fonttype": 42,
})


def p3():
    r = [x for x in json.load(open(RES / "pybamm/p3_ageing.json")) if x.get("ok")]
    T = sorted([x for x in r if x["sweep"] == "T"], key=lambda x: x["T"])
    fig, ax = plt.subplots(1, 3, figsize=(7.2, 2.3), constrained_layout=True)
    t = [x["T"] for x in T]
    ax[0].plot(t, [x["fade_pct"] for x in T], color=C1, marker="o", ms=4)
    ax[0].set(xlabel="Ambient temperature (°C)", ylabel="Capacity fade after 200 cycles (%)",
              title="(a) Fade versus temperature")
    ax[1].plot(t, [1000 * x["LLI_SEI_Ah"] for x in T], color=C1, marker="o", ms=4, label="SEI growth")
    ax[1].plot(t, [1000 * x["LLI_plating_Ah"] for x in T], color=C2, ls="--", marker="s", ms=4,
               label="lithium plating")
    ax[1].set(xlabel="Ambient temperature (°C)", ylabel="Lithium inventory lost (mAh)",
              title="(b) Mechanism split")
    ax[1].legend(loc="upper center")
    for temp, col, ls, mk in ((5, C1, "-", "o"), (25, C2, "--", "s")):
        C = sorted([x for x in r if x["sweep"] == "C" and x["T"] == temp and x["fade_pct"] > 0],
                   key=lambda x: x["c_charge"])
        ax[2].plot([x["c_charge"] for x in C], [x["fade_pct"] for x in C], color=col, ls=ls,
                   marker=mk, ms=4, label=f"{temp} °C")
    ax[2].set(xlabel="Charge rate (C)", ylabel="Capacity fade after 200 cycles (%)",
              title="(c) Fade versus charge rate")
    ax[2].legend()
    fig.savefig(OUT / "rev_p3_ageing.pdf")


def p2():
    r = json.load(open(RES / "pybamm/p2_rule_audit.json"))
    fig, ax = plt.subplots(1, 2, figsize=(7.2, 2.4), sharey=True, constrained_layout=True)
    for a, chem, name in ((ax[0], "LFP", "(a) LFP"), (ax[1], "NMC", "(b) NMC")):
        rows = [x for x in r[chem]["band_sweep"] if x["b_coul"] == 2.0]
        b = [x["b_ocv"] for x in rows]
        a.plot(b, [100 * x["ocv_false_rejection"] for x in rows], color=C1, marker="o", ms=4,
               label="false rejection")
        a.plot(b, [100 * x["ocv_false_acceptance"] for x in rows], color=C2, ls="--", marker="s",
               ms=4, label="missed contradiction")
        a.axvline(0.05, color=MUTED, ls=":", lw=1)
        a.set(xlabel="Voltage-endpoint band (V)", title=f"{name}, {r[chem]['n_pairs']} pairs")
    ax[0].set_ylabel("Rate (%)")
    ax[0].legend(loc="center right")
    fig.savefig(OUT / "rev_p2_bands.pdf")


def _three_panels(query, plain, onto, t, xlabel, limit_I=None, title="", plain_label="plain"):
    fig, ax = plt.subplots(1, 3, figsize=(7.2, 2.3), constrained_layout=True)
    names = [("Current (A)", 0), ("Voltage (V)", 1), ("Temperature (°C)", 2)]
    for a, (lab, k) in zip(ax, names):
        a.plot(t, query[:, k], color=INK, lw=1.0, label="query")
        a.plot(t, plain[:, k], color=C1, label=plain_label)
        a.plot(t, onto[:, k], color=C2, ls="--", label="with ontology")
        if k == 0 and limit_I is not None:
            a.axhline(limit_I, color=MUTED, ls=":", lw=1)
        a.set(xlabel=xlabel, title=lab)
    ax[0].legend(loc="best")
    return fig


def soc_q1():
    mm = np.load(ROOT / "use_cases/battery_soc/data/min_max_soc.npy")
    lo, hi = mm[:3], mm[3:]
    dn = lambda x: np.asarray(x, float) * (hi - lo) + lo
    zp = np.load(RES / "core/cfs/battery_soc_soc_a123_q0_gradient_plain_full_all_k5_s42.npz")
    zf = np.load(RES / "fbfix/cfs/battery_soc_soc_a123_q0_gradient_feedback_full_all_k5_s42.npz")
    q = dn(zp["q1_query"]); f = dn(zf["q1_cfs"][0])
    # plain: best-ranked plain CF that the post-hoc audit rejects (if any)
    flags = zp["q1_audit_flags"] if "q1_audit_flags" in zp.files else np.ones(len(zp["q1_cfs"]), bool)
    bad = [i for i, ok in enumerate(flags) if not ok]
    ip = bad[0] if bad else 0
    p = dn(zp["q1_cfs"][ip])
    print("plain CF index", ip, "pred", float(zp["q1_cf_pred"][ip]))
    t = np.arange(len(q)) * 5.65 / 60.0
    fig = _three_panels(q, p, f, t, "Time (min)", limit_I=4.0,
                        plain_label="plain, rejected by audit" if bad else "plain")
    fig.savefig(OUT / "rev_soc_q1_cf.pdf")
    print("SOC Q1 preds: plain", float(zp["q1_cf_pred"][ip]), "onto", float(zf["q1_cf_pred"][0]),
          "orig", float(zp["q1_orig_pred"]), "maxI plain/onto", p[:, 0].max(), f[:, 0].max())


def soh_11():
    sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "use_cases/battery_soh/code"))
    from soh_loader import _NORM_RANGES
    R = np.array(_NORM_RANGES, float)
    dn = lambda x: np.asarray(x, float) * (R[:, 1] - R[:, 0]) + R[:, 0]
    zp = np.load(RES / "core/cfs/battery_soh_soh_mit945_11_gradient_plain_full_all_k5_s42.npz")
    zf = np.load(RES / "core/cfs/battery_soh_soh_mit945_11_gradient_feedback_full_all_k5_s42.npz")
    q = dn(zp["q1_query"]); p = dn(zp["q1_cfs"][0]); f = dn(zf["q1_cfs"][0])
    m = q[:, 1] > 0.5
    t = np.arange(m.sum())
    fig = _three_panels(q[m], p[m], f[m], t, "Charge sample")
    fig.axes[0].set_ylim(3.0, 5.0)  # constant-current charge: avoid a zoomed noise axis
    fig.savefig(OUT / "rev_soh_11_cf.pdf")
    print("SOH preds: plain", float(zp["q1_cf_pred"][0]), "onto", float(zf["q1_cf_pred"][0]),
          "orig", float(zp["q1_orig_pred"]),
          "dMeanT plain/onto", p[m, 2].mean() - q[m, 2].mean(), f[m, 2].mean() - q[m, 2].mean())


if __name__ == "__main__":
    for fn in sys.argv[1:] or ["p3", "p2", "soc_q1", "soh_11"]:
        globals()[fn]()
