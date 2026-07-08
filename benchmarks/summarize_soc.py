"""
Build a single cross-query summary table for the SOC benchmark.

Reads ``benchmarks/results/battery_soc/qi*/results.csv`` and writes:

* ``benchmarks/results/battery_soc/summary.csv``  — long-format rows
  (one row per query × method × ontology), with mean metrics over the
  ``total_cf`` sweep and a final "MEAN" row per (method, ontology).

* ``benchmarks/results/battery_soc/summary.md``  — same data rendered
  as a markdown table for quick inclusion in reports.

Usage
-----
    python benchmarks/summarize_soc.py
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parent.parent
SOC_DIR = ROOT / "benchmarks" / "results" / "battery_soc"
QUERIES = ["qi0_greater", "qi130_greater", "qi477_less", "qi690_less"]
METHOD_ORDER = ["geno-topsis", "nsga-ii", "gradient", "ab-cf", "comte-ga"]
COMPETITORS = {"ab-cf", "comte-ga"}


def _load_combined() -> pd.DataFrame:
    frames = []
    for q in QUERIES:
        csv = SOC_DIR / q / "results.csv"
        if not csv.exists():
            print(f"  [warn] missing {csv}")
            continue
        df = pd.read_csv(csv)
        df["query"] = q
        frames.append(df)
    if not frames:
        raise SystemExit("No per-query CSVs found.")
    all_df = pd.concat(frames, ignore_index=True)
    return all_df[all_df["status"] != "n/a"].copy()


def _summary_rows(df: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for q in QUERIES:
        for method in METHOD_ORDER:
            ontology_modes = [0] if method in COMPETITORS else [0, 1]
            for onto in ontology_modes:
                sub = df[(df["query"] == q) &
                         (df["method"] == method) &
                         (df["with_ontology"] == onto)]
                if sub.empty:
                    continue
                rows.append({
                    "query":           q,
                    "method":          method,
                    "with_ontology":   bool(onto),
                    "n_cells":         len(sub),
                    "n_ok":            int((sub["status"] == "ok").sum()),
                    "n_empty":         int((sub["status"] == "empty").sum()),
                    "dissimilarity":   float(np.nanmean(sub["dissimilarity"])),
                    "implausibility":  float(np.nanmean(sub["implausibility"])),
                    "actionability":   float(np.nanmean(sub["actionability"])),
                    "instability":     float(np.nanmean(sub["instability"])),
                    "generation_time": float(np.nanmean(sub["generation_time"])),
                })

    # Per-(method, ontology) mean across all 4 queries for a final headline row.
    for method in METHOD_ORDER:
        ontology_modes = [0] if method in COMPETITORS else [0, 1]
        for onto in ontology_modes:
            sub = df[(df["method"] == method) & (df["with_ontology"] == onto)]
            if sub.empty:
                continue
            rows.append({
                "query":           "ALL (4 queries mean)",
                "method":          method,
                "with_ontology":   bool(onto),
                "n_cells":         len(sub),
                "n_ok":            int((sub["status"] == "ok").sum()),
                "n_empty":         int((sub["status"] == "empty").sum()),
                "dissimilarity":   float(np.nanmean(sub["dissimilarity"])),
                "implausibility":  float(np.nanmean(sub["implausibility"])),
                "actionability":   float(np.nanmean(sub["actionability"])),
                "instability":     float(np.nanmean(sub["instability"])),
                "generation_time": float(np.nanmean(sub["generation_time"])),
            })

    return pd.DataFrame(rows)


def _format_md_value(val, fmt: str) -> str:
    if pd.isna(val):
        return "—"
    return format(val, fmt)


def _to_markdown(df: pd.DataFrame) -> str:
    """Render the summary as markdown, with a section per query."""
    lines = ["# Battery SOC — cross-query benchmark summary", ""]
    lines.append("Each row = mean over `total_cf = 1..30` (one per method × ontology). "
                 "All metrics are *lower is better* except `actionability`/`n_ok`.")
    lines.append("")

    blocks = list(QUERIES) + ["ALL (4 queries mean)"]
    for block in blocks:
        sub = df[df["query"] == block].copy()
        if sub.empty:
            continue
        lines.append(f"## {block}")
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
    print(f"Reading per-query CSVs under {SOC_DIR}")
    df = _load_combined()
    print(f"Combined rows (after dropping n/a): {len(df)}")

    summary = _summary_rows(df)

    csv_path = SOC_DIR / "summary.csv"
    md_path = SOC_DIR / "summary.md"

    summary.to_csv(csv_path, index=False)
    md_path.write_text(_to_markdown(summary), encoding="utf-8")

    print(f"\nWrote:\n  {csv_path}\n  {md_path}")
    print(f"\nSummary preview:\n")
    pd.set_option("display.width", 200)
    pd.set_option("display.max_columns", 12)
    print(summary.to_string(index=False))


if __name__ == "__main__":
    main()
