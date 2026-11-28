"""
Plot results from ``benchmarks/results/<uc>/results.csv``.

Visualisation principles
------------------------
* Colour-blind-friendly Okabe-Ito palette + distinct markers per method so
  curves and points are identifiable without the legend.
* Plain runs   → solid line, filled marker.
* +onto runs   → dashed line, hollow marker, same colour as the plain run.
* Competitors (``ab-cf``, ``comte-ga``) only have plain runs, so they get a
  **single** bar / curve per chart and never an "+onto" entry.
* Bar layout is 1×4 (wide-and-short) so the figure stays compact.

CLI
---
    python benchmarks/plot_results.py --use-case battery_soc
    python benchmarks/plot_results.py --csv benchmarks/results/battery_soc/qi0_greater/results.csv
"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import List, Sequence, Tuple

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parent.parent


# --------------------------------------------------------------------------
# Typography for print.
#
# These figures are authored wide (ontology_delta is 14.9 in across) and then
# included in an A4 document at a 17 cm text width, which scales them to about
# 0.45. At that scale an 8 pt legend lands at roughly 3.6 pt on the page.
# FONT_SCALE compensates, so the rendered result sits near 10 pt. It is the
# single knob to turn if the text comes out too small or too large.
# --------------------------------------------------------------------------
FONT_SCALE = 2.2

plt.rcParams.update({
    "font.size":        round(10 * FONT_SCALE),
    "axes.labelsize":   round(10 * FONT_SCALE),
    "axes.titlesize":   round(11 * FONT_SCALE),
    "xtick.labelsize":  round(9 * FONT_SCALE),
    "ytick.labelsize":  round(9 * FONT_SCALE),
    "legend.fontsize":  round(9 * FONT_SCALE),
    "figure.titlesize": round(12 * FONT_SCALE),
    "font.family":      "serif",
    "font.serif":       ["DejaVu Serif", "Times New Roman", "serif"],
    "mathtext.fontset": "dejavuserif",
    "font.weight":      "normal",
    "axes.titleweight": "normal",
    "axes.labelweight": "normal",
    "pdf.fonttype":     42,   # embed TrueType so the PDF carries real text
})


def _save(fig, out_dir: Path, stem: str) -> None:
    """Write *fig* as a vector PDF (used by the manuscript) and as a PNG.

    The PNG is kept so existing consumers of these outputs keep working.
    """
    fig.savefig(out_dir / f"{stem}.pdf", bbox_inches="tight")
    fig.savefig(out_dir / f"{stem}.png", dpi=130, bbox_inches="tight")


# Okabe-Ito colour-blind-safe palette + distinct markers per method.
METHOD_STYLE = {
    "geno-topsis":  {"color": "#0072B2", "marker": "o"},   # blue / circle
    "nsga-ii":      {"color": "#E69F00", "marker": "s"},   # orange / square
    "gradient":     {"color": "#009E73", "marker": "D"},   # green / diamond
    "ab-cf":        {"color": "#D55E00", "marker": "^"},   # vermillion / triangle up
    "comte-ga":     {"color": "#CC79A7", "marker": "v"},   # pink / triangle down
}
METHOD_ORDER = ["geno-topsis", "nsga-ii", "gradient", "ab-cf", "comte-ga"]
COMPETITORS = {"ab-cf", "comte-ga"}

METRICS: List[Tuple[str, str, str]] = [
    ("dissimilarity",   "Dissimilarity\n(L2 CF→query)",         "log"),
    ("implausibility",  "Implausibility\n(dist to real data)",  "log"),
    ("instability",     "Instability\n(ΔCF / 1+Δquery)",         "linear"),
    ("generation_time", "Generation time (s)",                   "log"),
]

# CF-property dimensions for the per-method distribution plot. Each entry maps a
# CSV column base (read from its _q1/_q2 variants) to a friendly axis label.
CF_PROPERTIES: List[Tuple[str, str, str]] = [
    ("dissimilarity",  "Proximity\n(L2 CF→query)",        "log"),
    ("implausibility", "Implausibility\n(dist to real data)", "log"),
    ("actionability",  "Actionability\n(# feats changed)", "linear"),
    ("n_valid",        "Validity\n(# valid CFs)",          "linear"),
]


# ---------------------------------------------------------------------------
# Shared helpers
# ---------------------------------------------------------------------------


def _ordered_groups(df: pd.DataFrame) -> List[Tuple[str, int]]:
    """All (method, ontology) pairs present in the CSV, in a stable order.

    Competitors never appear with ``ontology=1`` (their rows skip ontology
    mode). Ours appear with both modes when both have data.
    """
    out: List[Tuple[str, int]] = []
    for m in METHOD_ORDER:
        sub = df[df["method"] == m]
        if sub.empty:
            continue
        for onto in sorted(sub["with_ontology"].unique()):
            if m in COMPETITORS and int(onto) == 1:
                continue   # competitors don't have a meaningful +onto entry
            out.append((m, int(onto)))
    return out


def _short_label(method: str, ontology: int) -> str:
    if method in COMPETITORS:
        return method
    return f"{method} +onto" if ontology else method


def _style(method: str, ontology: int) -> dict:
    base = METHOD_STYLE.get(method, {"color": "#444", "marker": "o"})
    is_onto = ontology == 1 and method not in COMPETITORS
    return {
        "color": base["color"],
        "marker": base["marker"],
        "linestyle": "--" if is_onto else "-",
        "markerfacecolor": "white" if is_onto else base["color"],
        "markeredgecolor": base["color"],
        "markeredgewidth": 1.3,
        "linewidth": 1.6,
    }


def _shared_legend(ax, groups):
    """Build a clean legend with method + a small plain/+onto pair indicator."""
    handles = []
    for method, ontology in groups:
        s = _style(method, ontology)
        handles.append(Line2D(
            [0], [0],
            color=s["color"], linestyle=s["linestyle"],
            marker=s["marker"], markerfacecolor=s["markerfacecolor"],
            markeredgecolor=s["markeredgecolor"],
            markersize=7, linewidth=1.6,
            label=_short_label(method, ontology),
        ))
    ax.legend(handles=handles, loc="best", fontsize=8, ncol=2,
              frameon=True, framealpha=0.92)


# ---------------------------------------------------------------------------
# Bar chart — 1x4 wide-and-short summary
# ---------------------------------------------------------------------------


def plot_metric_bars(df: pd.DataFrame, out_dir: Path) -> None:
    groups = _ordered_groups(df)
    if not groups:
        return

    fig, axes = plt.subplots(1, 4, figsize=(20, 4.8))
    for ax, (col, label, scale) in zip(axes, METRICS):
        means, errs, x_labels, colors, hatches = [], [], [], [], []
        for method, onto in groups:
            sub = df[(df["method"] == method) & (df["with_ontology"] == onto)]
            vals = sub[col].dropna()
            means.append(float(np.nanmean(vals)) if len(vals) else np.nan)
            errs.append(float(np.nanstd(vals)) if len(vals) else 0.0)
            x_labels.append(_short_label(method, onto))
            colors.append(METHOD_STYLE.get(method, {"color": "#888"})["color"])
            hatches.append("//" if onto == 1 and method not in COMPETITORS else "")

        x = np.arange(len(groups))
        bars = ax.bar(
            x, means, yerr=errs, color=colors,
            edgecolor="black", linewidth=0.6, capsize=2.5, width=0.7,
        )
        for bar, hatch in zip(bars, hatches):
            bar.set_hatch(hatch)

        # Annotate each bar with its value.
        finite_means = [m for m in means if np.isfinite(m)]
        floor = min(finite_means) if finite_means else 0
        for bar, val in zip(bars, means):
            if not np.isfinite(val):
                continue
            txt = f"{val:.4f}" if abs(val) < 1 else f"{val:.2f}"
            y = val * 1.18 if scale == "log" else val + 0.03 * (max(finite_means) - floor)
            ax.text(bar.get_x() + bar.get_width() / 2, y, txt,
                    ha="center", va="bottom", fontsize=8, rotation=0)

        ax.set_xticks(x)
        ax.set_xticklabels(x_labels, fontsize=8.5, rotation=25, ha="right")
        ax.set_ylabel(label, fontsize=9.5)
        ax.set_title(col, fontsize=10)
        ax.grid(True, axis="y", alpha=0.3)
        if scale == "log":
            ax.set_yscale("log")
        ax.margins(y=0.25)

    use_case = df["use_case"].iloc[0]
    fig.suptitle(
        f"{use_case} — mean metrics over total_cf 1..30  (lower is better)",
        fontsize=12, y=1.02,
    )
    fig.tight_layout()
    _save(fig, out_dir, "bars_summary")
    plt.close(fig)


# ---------------------------------------------------------------------------
# Box plots — same shape, distribution view
# ---------------------------------------------------------------------------


def plot_metric_boxes(df: pd.DataFrame, out_dir: Path) -> None:
    groups = _ordered_groups(df)
    if not groups:
        return

    fig, axes = plt.subplots(1, 4, figsize=(20, 4.8))
    for ax, (col, label, scale) in zip(axes, METRICS):
        data, x_labels, colors, hatches = [], [], [], []
        for method, onto in groups:
            sub = df[(df["method"] == method) & (df["with_ontology"] == onto)]
            vals = sub[col].dropna().values
            data.append(vals if len(vals) else np.array([np.nan]))
            x_labels.append(_short_label(method, onto))
            colors.append(METHOD_STYLE.get(method, {"color": "#888"})["color"])
            hatches.append("//" if onto == 1 and method not in COMPETITORS else "")

        bp = ax.boxplot(
            data, patch_artist=True, widths=0.6,
            medianprops=dict(color="black", linewidth=1.4),
            flierprops=dict(marker="o", markersize=2.5, alpha=0.6),
        )
        for patch, color, hatch in zip(bp["boxes"], colors, hatches):
            patch.set_facecolor(color)
            patch.set_alpha(0.7)
            if hatch:
                patch.set_hatch(hatch)

        ax.set_xticks(np.arange(1, len(groups) + 1))
        ax.set_xticklabels(x_labels, fontsize=8.5, rotation=25, ha="right")
        ax.set_ylabel(label, fontsize=9.5)
        ax.set_title(col, fontsize=10)
        ax.grid(True, axis="y", alpha=0.3)
        if scale == "log":
            ax.set_yscale("log")

    use_case = df["use_case"].iloc[0]
    fig.suptitle(f"{use_case} — distribution across total_cf 1..30",
                 fontsize=12, y=1.02)
    fig.tight_layout()
    _save(fig, out_dir, "boxplots_distribution")
    plt.close(fig)


# ---------------------------------------------------------------------------
# Line plots vs total_cf (log y where useful)
# ---------------------------------------------------------------------------


def plot_metric_lines_logy(df: pd.DataFrame, out_dir: Path) -> None:
    use_case = df["use_case"].iloc[0]
    groups = _ordered_groups(df)
    for col, label, scale in METRICS:
        fig, ax = plt.subplots(figsize=(9, 5))
        for method, ontology in groups:
            sub = df[(df["method"] == method) & (df["with_ontology"] == ontology)]
            sub = sub.sort_values("total_cf")
            s = _style(method, ontology)
            ax.plot(
                sub["total_cf"], sub[col],
                marker=s["marker"], markersize=6,
                linewidth=s["linewidth"],
                color=s["color"], linestyle=s["linestyle"],
                markerfacecolor=s["markerfacecolor"],
                markeredgecolor=s["markeredgecolor"],
                markeredgewidth=s["markeredgewidth"],
                label=_short_label(method, ontology),
            )
        ax.set_xlabel("Total_cf")
        ax.set_ylabel(label)
        ax.set_title(f"{col} vs Total_cf — {use_case}")
        ax.grid(True, alpha=0.3, which="both")
        if scale == "log":
            ax.set_yscale("log")
        _shared_legend(ax, groups)
        fig.tight_layout()
        fig.savefig(out_dir / f"lines_log__{col}.png", dpi=130, bbox_inches="tight")
        plt.close(fig)


# ---------------------------------------------------------------------------
# Heatmap — annotated, column-normalised
# ---------------------------------------------------------------------------


def plot_heatmap(df: pd.DataFrame, out_dir: Path) -> None:
    groups = _ordered_groups(df)
    if not groups:
        return

    metric_cols = [m for m, _, _ in METRICS]
    matrix = np.zeros((len(groups), len(metric_cols)))

    for i, (method, onto) in enumerate(groups):
        sub = df[(df["method"] == method) & (df["with_ontology"] == onto)]
        for j, col in enumerate(metric_cols):
            matrix[i, j] = float(np.nanmean(sub[col]))

    norm_matrix = np.zeros_like(matrix)
    for j in range(matrix.shape[1]):
        col_vals = matrix[:, j]
        finite = col_vals[np.isfinite(col_vals)]
        if len(finite) == 0:
            continue
        cmin, cmax = float(np.min(finite)), float(np.max(finite))
        rng = cmax - cmin
        norm_matrix[:, j] = (col_vals - cmin) / rng if rng > 0 else 0.5

    row_labels = [_short_label(m, o) for m, o in groups]

    fig, ax = plt.subplots(figsize=(8, max(4, 0.55 * len(groups) + 2)))
    im = ax.imshow(norm_matrix, cmap="RdYlGn_r", aspect="auto", vmin=0, vmax=1)

    for i in range(matrix.shape[0]):
        for j in range(matrix.shape[1]):
            v = matrix[i, j]
            if not np.isfinite(v):
                txt = "—"
            elif abs(v) < 1:
                txt = f"{v:.4f}"
            else:
                txt = f"{v:.2f}"
            ax.text(j, i, txt, ha="center", va="center", fontsize=9,
                    color="black", weight="bold")

    ax.set_xticks(np.arange(len(metric_cols)))
    ax.set_xticklabels(metric_cols, rotation=15, ha="right", fontsize=9)
    ax.set_yticks(np.arange(len(row_labels)))
    ax.set_yticklabels(row_labels, fontsize=9)
    use_case = df["use_case"].iloc[0]
    ax.set_title(
        f"Mean metrics — {use_case}\n"
        f"(green = best in column, red = worst — lower is better for all)",
        fontsize=10,
    )
    fig.colorbar(im, ax=ax, fraction=0.025, pad=0.04,
                 label="rank in column (0=best)")
    fig.tight_layout()
    _save(fig, out_dir, "heatmap_summary")
    plt.close(fig)


# ---------------------------------------------------------------------------
# Radar
# ---------------------------------------------------------------------------


def plot_radar(df: pd.DataFrame, out_dir: Path) -> None:
    groups = _ordered_groups(df)
    if not groups:
        return

    metric_cols = [m for m, _, _ in METRICS]
    matrix = np.zeros((len(groups), len(metric_cols)))
    for i, (method, onto) in enumerate(groups):
        sub = df[(df["method"] == method) & (df["with_ontology"] == onto)]
        for j, col in enumerate(metric_cols):
            matrix[i, j] = float(np.nanmean(sub[col]))

    norm = np.zeros_like(matrix)
    for j in range(matrix.shape[1]):
        col_vals = matrix[:, j]
        finite = col_vals[np.isfinite(col_vals)]
        if len(finite) == 0:
            continue
        cmin, cmax = float(np.min(finite)), float(np.max(finite))
        rng = cmax - cmin
        norm[:, j] = 1.0 - (col_vals - cmin) / rng if rng > 0 else 1.0

    n_metrics = len(metric_cols)
    angles = np.linspace(0, 2 * np.pi, n_metrics, endpoint=False).tolist()
    angles += angles[:1]

    fig, ax = plt.subplots(figsize=(9.5, 9.5), subplot_kw=dict(polar=True))
    for i, (method, onto) in enumerate(groups):
        values = norm[i].tolist() + [norm[i, 0]]
        s = _style(method, onto)
        ax.plot(angles, values,
                color=s["color"], linewidth=1.8, linestyle=s["linestyle"],
                marker=s["marker"], markersize=6,
                markerfacecolor=s["markerfacecolor"],
                markeredgecolor=s["markeredgecolor"],
                label=_short_label(method, onto))
        ax.fill(angles, values, color=s["color"], alpha=0.08)

    ax.set_xticks(angles[:-1])
    ax.set_xticklabels([m for m, _, _ in METRICS], fontsize=round(9 * FONT_SCALE))
    ax.set_ylim(0, 1)
    ax.set_yticks([0.25, 0.5, 0.75, 1.0])
    ax.set_yticklabels(["0.25", "0.50", "0.75", "1.0 best"], fontsize=round(8 * FONT_SCALE))
    ax.set_rlabel_position(45)
    ax.grid(True, alpha=0.4)
    use_case = df["use_case"].iloc[0]
    ax.set_title(
        f"Method profiles — {use_case}\n(further from centre = better)",
        fontsize=round(11 * FONT_SCALE), pad=20,
    )
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.06), ncol=2,
              fontsize=round(8 * FONT_SCALE), frameon=False)
    fig.tight_layout()
    _save(fig, out_dir, "radar_profiles")
    plt.close(fig)


# ---------------------------------------------------------------------------
# Ontology breakdown / delta
# ---------------------------------------------------------------------------


def plot_ontology_overhead(df: pd.DataFrame, out_dir: Path) -> None:
    onto_df = df[df["with_ontology"] == 1]
    if onto_df.empty:
        return
    methods = [m for m in METHOD_ORDER if m in onto_df["method"].unique()]
    if not methods:
        return

    means = {}
    for m in methods:
        sub = onto_df[onto_df["method"] == m]
        means[m] = (
            float(np.nanmean(sub["generator_seconds_sum_q1"])),
            float(np.nanmean(sub["reasoner_seconds_sum_q1"])),
            float(np.nanmean(sub["injection_seconds_sum_q1"])),
        )

    fig, ax = plt.subplots(figsize=(9, 5))
    x = np.arange(len(methods))
    width = 0.55
    gen_vals = np.array([means[m][0] for m in methods])
    rea_vals = np.array([means[m][1] for m in methods])
    inj_vals = np.array([means[m][2] for m in methods])

    ax.bar(x, gen_vals, width, label="generator", color="#0072B2")
    ax.bar(x, rea_vals, width, bottom=gen_vals, label="reasoner (Pellet)", color="#E69F00")
    ax.bar(x, inj_vals, width, bottom=gen_vals + rea_vals, label="injection",
           color="#009E73")

    totals = gen_vals + rea_vals + inj_vals
    for xi, t in zip(x, totals):
        if np.isfinite(t):
            ax.text(xi, t * 1.02, f"{t:.2f}s", ha="center", fontsize=round(9 * FONT_SCALE))

    ax.set_xticks(x)
    ax.set_xticklabels(methods, rotation=0)
    ax.set_ylabel("Seconds (q1 run)")
    ax.set_title("Ontology mode — wall-clock breakdown (mean over total_cf)")
    ax.legend(loc="upper left", fontsize=round(9 * FONT_SCALE))
    finite_totals = [t for t in totals if np.isfinite(t)]
    if finite_totals:
        ax.set_ylim(top=max(finite_totals) * 1.22)
    ax.grid(True, axis="y", alpha=0.3)
    fig.tight_layout()
    _save(fig, out_dir, "ontology_overhead")
    plt.close(fig)


def plot_ontology_delta(df: pd.DataFrame, out_dir: Path) -> None:
    our = df[df["method"].isin(["geno-topsis", "nsga-ii", "gradient"])]
    if our.empty or our["with_ontology"].nunique() < 2:
        return
    metric_cols = ["dissimilarity", "implausibility", "instability"]
    fig, axes = plt.subplots(1, 3, figsize=(15, 6))
    for ax, metric in zip(axes, metric_cols):
        for method, sub in our.groupby("method"):
            # groupby (not set_index) so duplicate total_cf rows — e.g. a CSV
            # that was appended to without --overwrite — collapse to one point
            # per total_cf instead of producing a misaligned (2N,) series.
            with_o = sub[sub["with_ontology"] == 1].groupby("total_cf")[metric].mean()
            no_o = sub[sub["with_ontology"] == 0].groupby("total_cf")[metric].mean()
            common = with_o.index.intersection(no_o.index)
            delta = with_o.loc[common] - no_o.loc[common]
            s = _style(method, 0)
            ax.plot(common, delta, marker=s["marker"], label=method,
                    linewidth=1.6, color=s["color"], markersize=5,
                    markerfacecolor=s["markerfacecolor"],
                    markeredgecolor=s["markeredgecolor"])
        ax.axhline(0, color="grey", lw=0.8)
        ax.set_xlabel("Total_cf")
        ax.set_ylabel(f"Δ {metric}")
        ax.grid(True, alpha=0.3)
        ax.legend(fontsize=round(8 * FONT_SCALE))
    # No suptitle: in the manuscript this figure carries a LaTeX caption
    # saying the same thing (figures 6.14, 6.18 and 6.29).
    fig.tight_layout()
    _save(fig, out_dir, "ontology_delta")
    plt.close(fig)


# ---------------------------------------------------------------------------


def _pooled_q_values(sub: pd.DataFrame, base: str) -> np.ndarray:
    """Pool a metric's per-query (_q1/_q2) values into one 1-D array."""
    cols = [c for c in (f"{base}_q1", f"{base}_q2") if c in sub.columns]
    if not cols and base in sub.columns:
        cols = [base]
    if not cols:
        return np.array([], dtype=float)
    vals = pd.concat([sub[c] for c in cols], ignore_index=True)
    return vals.replace([np.inf, -np.inf], np.nan).dropna().to_numpy()


def plot_cf_property_distribution(df: pd.DataFrame, out_dir: Path) -> None:
    """Per-method distribution of CFs across the CF-property dimensions.

    For each CF property (proximity, implausibility, actionability, validity)
    we pool the per-run values across the total_cf sweep and both queries, then
    draw one box (+ jittered points) per (method, ontology) group — showing how
    each method's counterfactuals spread over each property. Hatched, translucent
    boxes are the +ontology variants; competitors appear plain-only.
    """
    groups = _ordered_groups(df)
    if not groups:
        return
    fig, axes = plt.subplots(1, len(CF_PROPERTIES), figsize=(5 * len(CF_PROPERTIES), 5))
    if len(CF_PROPERTIES) == 1:
        axes = [axes]
    rng = np.random.RandomState(0)
    for ax, (base, label, scale) in zip(axes, CF_PROPERTIES):
        data, labels, colors, onto_flags = [], [], [], []
        for method, onto in groups:
            sub = df[(df["method"] == method) & (df["with_ontology"] == onto)]
            vals = _pooled_q_values(sub, base)
            if scale == "log":
                vals = vals[vals > 0]
            data.append(vals if len(vals) else np.array([np.nan]))
            labels.append(_short_label(method, onto))
            colors.append(METHOD_STYLE.get(method, {"color": "#888"})["color"])
            onto_flags.append(onto == 1 and method not in COMPETITORS)
        positions = np.arange(len(groups))
        bp = ax.boxplot(
            data, positions=positions, widths=0.6, patch_artist=True,
            showfliers=False, medianprops=dict(color="black", linewidth=1.4),
        )
        for patch, color, is_onto in zip(bp["boxes"], colors, onto_flags):
            patch.set_facecolor(color)
            patch.set_alpha(0.45 if is_onto else 0.8)
            if is_onto:
                patch.set_hatch("//")
        for i, vals in enumerate(data):
            v = vals[np.isfinite(vals)]
            if len(v):
                jit = (rng.rand(len(v)) - 0.5) * 0.28
                ax.scatter(positions[i] + jit, v, s=10, color="black",
                           alpha=0.35, zorder=3, linewidths=0)
        ax.set_xticks(positions)
        ax.set_xticklabels(labels, rotation=25, ha="right", fontsize=8.5)
        ax.set_ylabel(label, fontsize=9.5)
        ax.set_title(base, fontsize=10)
        ax.grid(True, axis="y", alpha=0.3)
        if scale == "log":
            ax.set_yscale("log")

    use_case = df["use_case"].iloc[0]
    fig.suptitle(
        f"{use_case} — distribution of CFs across CF properties "
        f"(box = spread over total_cf × queries; hatched = +onto)",
        fontsize=12, y=1.03,
    )
    fig.tight_layout()
    _save(fig, out_dir, "cf_property_distribution")
    plt.close(fig)


def plot_all(csv_path: Path, out_dir: Path) -> None:
    if not csv_path.exists():
        print(f"  [plots] {csv_path} not found, skipping.")
        return
    df = pd.read_csv(csv_path)
    if df.empty:
        print(f"  [plots] {csv_path} is empty, skipping.")
        return
    out_dir.mkdir(parents=True, exist_ok=True)

    plot_metric_bars(df, out_dir)
    plot_metric_boxes(df, out_dir)
    plot_metric_lines_logy(df, out_dir)
    plot_heatmap(df, out_dir)
    plot_radar(df, out_dir)
    plot_cf_property_distribution(df, out_dir)
    plot_ontology_overhead(df, out_dir)
    plot_ontology_delta(df, out_dir)
    print(f"  [plots] written to {out_dir}")


def main(argv: Sequence[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Plot benchmark results")
    parser.add_argument("--use-case", default="battery_soc",
                        choices=["battery_soc", "battery_soh", "xquality"])
    parser.add_argument("--csv", type=Path, default=None)
    parser.add_argument("--out-dir", type=Path, default=None)
    args = parser.parse_args(argv)
    csv_path = args.csv or (ROOT / "benchmarks" / "results" / args.use_case / "results.csv")
    out_dir = args.out_dir or csv_path.parent / "plots"
    plot_all(csv_path, out_dir)


if __name__ == "__main__":
    main()
