"""
Sensitivity of the plain-mode results to the fitness weights (w1, w2).

Reads <results_root>/weights/csv/<setting>_w<w1>-<w2>_s<seed>.csv (phase
`weights` of benchmarks/revision_jobs.py), averages over the settings of a
group and the seeds, and reports per group, method and weight pair the
dissimilarity, implausibility, yield and audit pass, plus whether the order
of the methods changes with the weights.

    python revision/weights_sensitivity.py <results_root> <out_dir>
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from aggregate import GROUPS, NUM  # noqa: E402

PAT = re.compile(r"^(?P<setting>.+)_w(?P<w1>[\d.]+)-(?P<w2>[\d.]+)_s(?P<seed>\d+)\.csv$")
COLS = ["dissimilarity", "implausibility", "yield", "audit_pass", "generation_time"]


def load(root):
    parts = []
    for f in sorted(Path(root, "weights", "csv").glob("*.csv")):
        m = PAT.match(f.name)
        if not m:
            continue
        try:
            d = pd.read_csv(f)
        except pd.errors.EmptyDataError:
            continue
        d["w"] = f"({float(m['w1']):g}, {float(m['w2']):g})"
        parts.append(d)
    df = pd.concat(parts, ignore_index=True)
    for c in NUM:
        if c in df:
            df[c] = pd.to_numeric(df[c], errors="coerce")
    df["group"] = df["tag"].map(lambda t: next((g for g, fn in GROUPS.items() if fn(str(t))), "other"))
    df["yield"] = (df["n_valid_q1"].fillna(0) + df["n_valid_q2"].fillna(0)) / (2 * df["n_requested"])
    df["audit_pass"] = df["audit_realistic"] / df["audit_n"]
    return df


def main(root, out):
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    df = load(root)
    # mean over settings of the group per seed, then mean over seeds
    per_seed = df.groupby(["group", "method", "w", "seed"])[COLS].mean().reset_index()
    t = per_seed.groupby(["group", "method", "w"])[COLS].mean().reset_index()
    n = per_seed.groupby(["group", "method", "w"]).size().rename("n_seeds").reset_index()
    t = t.merge(n, on=["group", "method", "w"])
    t.to_csv(out / "weights_sensitivity.csv", index=False)
    with pd.option_context("display.width", 250, "display.max_rows", 500):
        print(t.round(4).to_string(index=False))
    # relative spread across weights, and stability of the method order
    print("\nrange over weights (max - min) / value at (1, 1):")
    for (g, m), s in t.groupby(["group", "method"]):
        base = s[s["w"] == "(1, 1)"]
        if base.empty:
            continue
        b = base.iloc[0]
        rel = {c: (s[c].max() - s[c].min()) / abs(b[c]) if b[c] else float("nan")
               for c in ["dissimilarity", "implausibility"]}
        rng = {c: s[c].max() - s[c].min() for c in ["yield", "audit_pass"]}
        print(f"  {g:28s} {m:12s} dissim {rel['dissimilarity']:.3f}  implaus {rel['implausibility']:.3f}"
              f"  yield range {rng['yield']:.3f}  audit range {rng['audit_pass']:.3f}")
    print("\nmethod order by dissimilarity per weight pair:")
    for g, s in t.groupby("group"):
        orders = {w: tuple(x.sort_values("dissimilarity")["method"]) for w, x in s.groupby("w")}
        print(f"  {g}: {'same' if len(set(orders.values())) == 1 else orders}")


if __name__ == "__main__":
    main(*sys.argv[1:3])
