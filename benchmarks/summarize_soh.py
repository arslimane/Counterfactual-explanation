"""
Cross-(cell, config) summary for the SOH benchmark.

Reads ``benchmarks/results/battery_soh/cell{C}_{config}/results.csv`` and
writes:

* ``benchmarks/results/battery_soh/summary.csv`` — long format, one row per
  (cell, config, method, ontology) with mean metrics over the ``total_cf``
  sweep. Adds a final "ALL" block aggregating across cells/configs.

* ``benchmarks/results/battery_soh/summary.md`` — same data rendered as
  markdown.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parent.parent
SOH_DIR = ROOT / "benchmarks" / "results" / "battery_soh"
CONFIGS = ["1_1", "25_25"]
METHOD_ORDER = ["geno-topsis", "nsga-ii", "gradient", "ab-cf", "comte-ga"]
COMPETITORS = {"ab-cf", "comte-ga"}


def _discover_cells() -> list:
    """Cell C-rate labels present on disk, parsed from cell{C}_{config} folders.

    Discovered dynamically (rather than hardcoded) so the summary follows
    whatever the driver produced — e.g. the single use-case cell ``9-45`` or an
    older multi-cell set. A label may itself contain ``_`` (``9-45``), so split
    off the trailing config suffix rather than on the first underscore.
    """
    cells = set()
    for d in SOH_DIR.glob("cell*_*"):
        if not (d / "results.csv").exists():
            continue
        stem = d.name[len("cell"):]
        for cfg in CONFIGS:
            if stem.endswith("_" + cfg):
                cells.add(stem[: -(len(cfg) + 1)])
                break
    return sorted(cells)


CELLS = _discover_cells()


def _load_combined() -> pd.DataFrame:
    frames = []
    for c in CELLS:
        for cfg in CONFIGS:
            csv = SOH_DIR / f"cell{c}_{cfg}" / "results.csv"
            if not csv.exists():
                print(f"  [warn] missing {csv}")
                continue
            df = pd.read_csv(csv)
            df["cell"] = c
            df["config"] = cfg
            frames.append(df)
    if not frames:
        raise SystemExit("No per-(cell, config) CSVs found.")
    all_df = pd.concat(frames, ignore_index=True)
    return all_df[all_df["status"] != "n/a"].copy()


def _agg(sub: pd.DataFrame) -> dict:
    return {
        "n_cells":         len(sub),
        "n_ok":            int((sub["status"] == "ok").sum()),
        "n_empty":         int((sub["status"] == "empty").sum()),
        "dissimilarity":   float(np.nanmean(sub["dissimilarity"])),
        "implausibility":  float(np.nanmean(sub["implausibility"])),
        "actionability":   float(np.nanmean(sub["actionability"])),
        "instability":     float(np.nanmean(sub["instability"])),
        "generation_time": float(np.nanmean(sub["generation_time"])),
    }


def _summary_rows(df: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for cell in CELLS:
        for cfg in CONFIGS:
            for method in METHOD_ORDER:
                ontology_modes = [0] if method in COMPETITORS else [0, 1]
                for onto in ontology_modes:
                    sub = df[(df["cell"] == cell) & (df["config"] == cfg) &
                             (df["method"] == method) & (df["with_ontology"] == onto)]
                    if sub.empty:
                        continue
                    rows.append({
                        "cell":          cell,
                        "config":        cfg,
                        "method":        method,
                        "with_ontology": bool(onto),
                        **_agg(sub),
                    })

    # Per-(method, ontology) aggregate across all 6 (cell, config) combos
    for method in METHOD_ORDER:
        ontology_modes = [0] if method in COMPETITORS else [0, 1]
        for onto in ontology_modes:
            sub = df[(df["method"] == method) & (df["with_ontology"] == onto)]
            if sub.empty:
                continue
            rows.append({
                "cell":          "ALL",
                "config":        "ALL",
                "method":        method,
                "with_ontology": bool(onto),
                **_agg(sub),
            })

    return pd.DataFrame(rows)


def _format_md_value(val, fmt: str) -> str:
    if pd.isna(val):
        return "—"
    return format(val, fmt)


def _to_markdown(df: pd.DataFrame) -> str:
    lines = ["# Battery SOH — multi-cell benchmark summary", ""]
    lines.append(
        "Each row = mean over the `total_cf` sweep (1,5,10,20,30) for one "
        "(cell × config × method × ontology) combination. "
        "Lower is better for every column except `actionability` / `n_ok`."
    )
    lines.append("")

    blocks = [(c, cfg) for c in CELLS for cfg in CONFIGS] + [("ALL", "ALL")]
    for cell, cfg in blocks:
        sub = df[(df["cell"] == cell) & (df["config"] == cfg)].copy()
        if sub.empty:
            continue
        header = (f"## cell{cell} × config {cfg}" if cell != "ALL"
                  else "## ALL cells × configs (6 sweeps aggregated)")
        lines.append(header)
        lines.append("")
        lines.append("| method | ontology | n_ok / cells | dissim ↓ | implaus ↓ | actionab. | instab. ↓ | gen_time (s) |")
        lines.append("|---|---|---|---|---|---|---|---|")
        for _, r in sub.iterrows():
            onto = "+onto" if r["with_ontology"] else "plain"
            lines.append(
                f"| {r['method']} | {onto} "
                f"| {r['n_ok']}/{r['n_cells']} "
                f"| {_format_md_value(r['dissimilarity'], '.4f')} "
                f"| {_format_md_value(r['implausibility'], '.4f')} "
                f"| {_format_md_value(r['actionability'], '.1f')} "
                f"| {_format_md_value(r['instability'], '.4f')} "
                f"| {_format_md_value(r['generation_time'], '.2f')} |"
            )
        lines.append("")
    return "\n".join(lines)


def main() -> None:
    print(f"Reading per-(cell, config) CSVs under {SOH_DIR}")
    df = _load_combined()
    print(f"Combined rows (after dropping n/a): {len(df)}")

    summary = _summary_rows(df)

    csv_path = SOH_DIR / "summary.csv"
    md_path = SOH_DIR / "summary.md"
    summary.to_csv(csv_path, index=False)
    md_path.write_text(_to_markdown(summary), encoding="utf-8")

    print(f"\nWrote:\n  {csv_path}\n  {md_path}")
    print()
    pd.set_option("display.width", 220)
    pd.set_option("display.max_columns", 12)
    print(summary.to_string(index=False))


if __name__ == "__main__":
    main()
