"""
Unified visualisation for counterfactual explanations.

All plot methods return ``matplotlib.figure.Figure`` objects so they can be
rendered in any environment: notebooks, scripts, and Streamlit (via
``st.pyplot()``).

``CFVisualizer`` consolidates the scattered plot methods that previously
lived in ``GeneticMethods``, ``GradientMethod``, and ``GradientBasedMethod``.
"""

from __future__ import annotations

from typing import Callable, List, Optional

import numpy as np
import pandas as pd

try:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib import cm
    from mpl_toolkits.mplot3d import Axes3D  # noqa: F401 – registers the 3-D projection
    _MPL_AVAILABLE = True
except ImportError:
    _MPL_AVAILABLE = False

from core.counterfactual import Counterfactual, CounterfactualSet


def _require_mpl() -> None:
    if not _MPL_AVAILABLE:
        raise ImportError("matplotlib is required for CFVisualizer.")


# ---------------------------------------------------------------------------
# Typography for print.
#
# plot_time_series authors a 15 x 3 in figure that the manuscript includes at
# 6.36 in (scale 0.42); plot_feature_changes authors 6 x 4 in included at
# 3.28 in (scale 0.55). Authored sizes are therefore multiplied by FONT_SCALE
# so the rendered text lands near 10 pt on the page. Single knob to retune.
# ---------------------------------------------------------------------------
FONT_SCALE = 2.2

if _MPL_AVAILABLE:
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


class CFVisualizer:
    """
    Visualisation hub for a :class:`~core.counterfactual.CounterfactualSet`.

    Parameters
    ----------
    cf_set : CounterfactualSet
        The collection of counterfactuals to analyse.
    query_instance : np.ndarray
        The original instance being explained (shape ``(T, F)`` or ``(1, F)``).
    feature_names : list[str], optional
        Human-readable feature labels.  Defaults to ``["f0", "f1", …]``.
    denorm_fn : callable, optional
        Function ``(np.ndarray) -> np.ndarray`` that maps normalised values
        back to the original scale.  Applied before building comparison tables
        and feature-change plots.
    """

    def __init__(
        self,
        cf_set: CounterfactualSet,
        query_instance: np.ndarray,
        feature_names: Optional[List[str]] = None,
        denorm_fn: Optional[Callable] = None,
        decode_fn: Optional[Callable] = None,
        time_axis: Optional[np.ndarray] = None,
        pred_time_axis: Optional[np.ndarray] = None,
        time_label: str = "Time step",
        pad_mask_feature: Optional[int] = None,
        pad_mask_threshold: float = 1e-6,
        cycle_length: Optional[int] = None,
    ):
        """
        Parameters
        ----------
        decode_fn : callable, optional
            Maps the raw (T, F_encoded) array to a *different* shape
            (T, F_decoded) in physical units.  Use this when the CF data
            is in an encoded / latent space (e.g. EOL embeddings) and you
            want plots to show the original physical features.  When
            provided, ``feature_names`` should match the decoded feature
            count and ``denorm_fn`` is ignored.
        time_axis : np.ndarray, optional
            1-D array of length ``T`` with real time stamps for the input
            window. Used as the x-axis in input-space plots. When omitted
            the plots fall back to ``np.arange(T)``.
        pred_time_axis : np.ndarray, optional
            1-D array of length ``n_steps_out`` with real time stamps for
            the prediction horizon. When omitted the plots fall back to
            ``np.arange(n_steps_out)``.
        time_label : str, optional
            X-axis label used whenever ``time_axis`` / ``pred_time_axis`` is
            supplied (default ``"Time step"`` to match legacy behaviour;
            pass e.g. ``"Time [h]"`` for fractional-hour axes).
        """
        self.cf_set = cf_set
        self.query_instance = query_instance
        self.denorm_fn = denorm_fn
        self.decode_fn = decode_fn
        self.time_axis = (
            np.asarray(time_axis).ravel().astype(np.float64)
            if time_axis is not None else None
        )
        self.pred_time_axis = (
            np.asarray(pred_time_axis).ravel().astype(np.float64)
            if pred_time_axis is not None else None
        )
        self.time_label = time_label

        # Determine display feature count (decoded space if decode_fn is set)
        if decode_fn is not None:
            _sample = decode_fn(query_instance)
            self._n_features = _sample.shape[-1]
        else:
            self._n_features = query_instance.shape[-1]

        self.feature_names = feature_names or [f"f{i}" for i in range(self._n_features)]

        # Cache valid CFs for repeated use. When ontology mode has tagged
        # any CF with `realistic=False`, filter those out too — the
        # visualiser only shows realistic CFs in that case.
        self._valid: List[Counterfactual] = [
            cf for cf in cf_set
            if cf.is_valid() and getattr(cf, "realistic", True)
        ]

        # Zero-padding mask. Fixed-length windows are built by zero-padding the
        # raw cycles, so some timesteps are not real measurements. When
        # ``pad_mask_feature`` is set (e.g. the Voltage channel, which is never
        # physically 0), timesteps where that feature's |value| <= threshold are
        # treated as padding and hidden from the time-series plots / excluded
        # from the zoom change computation.
        self.pad_mask_feature = pad_mask_feature
        self.pad_mask_threshold = float(pad_mask_threshold)
        self.cycle_length = int(cycle_length) if cycle_length else None
        self._valid_steps: Optional[np.ndarray] = None
        if pad_mask_feature is not None:
            q_disp = self._display(query_instance)
            if 0 <= pad_mask_feature < q_disp.shape[-1]:
                self._valid_steps = (
                    np.abs(q_disp[:, pad_mask_feature]) > self.pad_mask_threshold
                )

    def _cycle_boundaries_compressed(self, T: int) -> List[int]:
        """Compressed-space x-positions of each input-cycle boundary.

        Input windows concatenate ``cycle_length``-step cycles. The boundaries
        sit at multiples of cycle_length in the original (padded) index; mapped
        into compressed space they mark where each real cycle starts — so the
        constant-CC current channel still reads as N distinct cycles after
        padding removal (the voltage shows them via its per-cycle reset)."""
        if not self.cycle_length or self.cycle_length >= T:
            return []
        pad_bounds = list(range(self.cycle_length, T, self.cycle_length))
        if self._valid_steps is None:
            return pad_bounds
        cum = np.cumsum(self._valid_steps.astype(int))
        return [int(cum[b - 1]) for b in pad_bounds if 0 < b <= len(cum)]

    # ------------------------------------------------------------------
    # Internal display helper
    # ------------------------------------------------------------------

    def _compress(self, disp: np.ndarray) -> np.ndarray:
        """Drop zero-padded timesteps, returning only the real measurements
        concatenated together (shape (n_real, F))."""
        if self._valid_steps is None:
            return disp
        return np.asarray(disp)[self._valid_steps]

    def _compressed_axis(self, T: int):
        """X-axis for compressed (padding-removed) series + its label."""
        if self._valid_steps is not None:
            n_real = int(self._valid_steps.sum())
            return np.arange(n_real), "Real step (padding removed)"
        if self.time_axis is not None and len(self.time_axis) == T:
            return self.time_axis, self.time_label
        return np.arange(T), "Time step"

    def _display(self, data: np.ndarray) -> np.ndarray:
        """Apply decode_fn (if set) or denorm_fn to *data* for display."""
        if self.decode_fn is not None:
            return self.decode_fn(data)
        if self.denorm_fn is not None:
            return self.denorm_fn(data)
        return data

    # ------------------------------------------------------------------
    # 3-D distribution scatter
    # ------------------------------------------------------------------

    def plot_distribution(self) -> "plt.Figure":
        """
        3-D scatter: Proximity vs Validity vs Diversity, point colour = Sparsity.

        Each point represents one CF candidate.  Useful for exploring the
        trade-off landscape of the generation run.
        """
        _require_mpl()
        cfs = self._valid
        if not cfs:
            return self._empty_fig("No valid counterfactuals to display.")

        prox = [cf.proximity for cf in cfs]
        val = [cf.validity for cf in cfs]
        div = [cf.diversity for cf in cfs]
        spar = [cf.sparsity for cf in cfs]

        fig = plt.figure(figsize=(9, 7))
        ax = fig.add_subplot(111, projection="3d")
        sc = ax.scatter(prox, val, div, c=spar, cmap="viridis", s=60, alpha=0.85)
        for i, (x, y, z) in enumerate(zip(prox, val, div)):
            ax.text(x, y, z, str(i), fontsize=7, alpha=0.7)

        ax.set_xlabel("Proximity (↓)", labelpad=8)
        ax.set_ylabel("Validity (↑)", labelpad=8)
        ax.set_zlabel("Diversity (↑)", labelpad=8)
        ax.set_title("Counterfactual Distribution")
        fig.colorbar(sc, ax=ax, label="Sparsity", shrink=0.5)
        fig.tight_layout()
        return fig

    # ------------------------------------------------------------------
    # Time-series overlay
    # ------------------------------------------------------------------

    def plot_time_series(
        self,
        cf_indices: Optional[List[int]] = None,
        top_n_features: Optional[List[int]] = None,
    ) -> "plt.Figure":
        """
        Line plots: original (solid blue) vs each CF (dashed), one subplot per
        feature.

        Parameters
        ----------
        cf_indices : list[int], optional
            Indices into ``cf_set`` to plot.  Defaults to all valid CFs.
        top_n_features : list[int], optional
            Feature flat-indices to include.  Defaults to all features.
        """
        _require_mpl()
        cfs = [self._valid[i] for i in cf_indices] if cf_indices else self._valid
        if not cfs:
            return self._empty_fig("No valid counterfactuals to display.")

        feature_idx = top_n_features if top_n_features else list(range(self._n_features))
        n = len(feature_idx)
        cols = min(3, n)
        rows = (n + cols - 1) // cols

        fig, axes = plt.subplots(rows, cols, figsize=(5 * cols, 3.2 * rows), squeeze=False)
        axes_flat = [ax for row in axes for ax in row]

        T = self.query_instance.shape[0]
        time_axis, x_label = self._compressed_axis(T)

        qi_disp = self._compress(self._display(self.query_instance))
        cyc_bounds = self._cycle_boundaries_compressed(T)
        cmap = plt.get_cmap("tab10")
        for plot_idx, f_idx in enumerate(feature_idx):
            ax = axes_flat[plot_idx]
            qi_vals = qi_disp[:, f_idx]

            ax.plot(time_axis, qi_vals, color="steelblue", lw=2, label="Query")
            for cf_i, cf in enumerate(cfs):
                cf_vals = self._compress(self._display(cf.data))[:, f_idx]
                ax.plot(
                    time_axis, cf_vals,
                    linestyle="--", color=cmap(cf_i % 10), lw=1.2,
                    label=(f"Counterfactuals (n={len(cfs)})"
                           if cf_i == 0 else "_nolegend_"),
                    alpha=0.8,
                )
            for j, xb in enumerate(cyc_bounds):
                if 0 <= xb < len(time_axis):
                    ax.axvline(time_axis[xb], color="grey", lw=0.6, ls=":",
                               alpha=0.5, label="cycle boundary" if j == 0 else None)
            ax.set_title(self.feature_names[f_idx] if f_idx < len(self.feature_names) else f"Feature {f_idx}")
            ax.set_xlabel(x_label)
            if plot_idx == 0:
                ax.legend(fontsize=round(7 * FONT_SCALE), loc="best",
                          framealpha=0.9)

        # Hide unused subplots
        for ax in axes_flat[n:]:
            ax.set_visible(False)

        # No suptitle: in the manuscript each of these panels already sits
        # under a LaTeX caption saying the same thing, and at the enlarged
        # font it cost enough vertical space to overflow the landscape page.
        fig.tight_layout()
        return fig

    def plot_time_series_zoom(
        self,
        cf_indices: Optional[List[int]] = None,
        top_n_features: Optional[List[int]] = None,
        window: Optional[int] = None,
        pad_frac: float = 0.6,
    ) -> "plt.Figure":
        """Zoomed time-series on the region of largest query→CF change.

        Locates the contiguous window of timesteps where the aggregate
        ``|CF − query|`` deviation peaks (summed over the shown CFs and
        features) and plots the per-feature lines restricted to that window
        (plus padding). Useful for long multi-cycle inputs (e.g. 25-cycle
        T=37500 windows) where the full-range plot hides the local change.

        ``window`` defaults to ~8% of T (≈2 cycles for a 25-cycle input); the
        chosen [lo, hi] span is shaded on a full-range inset for context.
        """
        _require_mpl()
        cfs = [self._valid[i] for i in cf_indices] if cf_indices else self._valid
        if not cfs:
            return self._empty_fig("No valid counterfactuals to display.")

        feature_idx = top_n_features if top_n_features else list(range(self._n_features))
        T = self.query_instance.shape[0]

        # Work in compressed (padding-removed) space so the zoom never lands on
        # or includes padded steps.
        qi_disp = self._compress(self._display(self.query_instance))
        cf_disps = [self._compress(self._display(cf.data)) for cf in cfs]
        L = qi_disp.shape[0]
        time_axis, x_label = self._compressed_axis(T)

        # Per-(real)timestep aggregate change across the shown CFs and features.
        change = np.zeros(L)
        for cf_disp in cf_disps:
            change += np.abs(cf_disp[:, feature_idx] - qi_disp[:, feature_idx]).sum(axis=1)

        if window is None:
            window = int(round(L * 0.08)) or 1
        window = max(1, min(window, L))
        # Sliding-window sum → start of the maximum-change segment.
        if window < L:
            csum = np.concatenate([[0.0], np.cumsum(change)])
            seg = csum[window:] - csum[:-window]
            start = int(np.argmax(seg))
        else:
            start = 0
        pad = int(window * pad_frac)
        lo = max(0, start - pad)
        hi = min(L, start + window + pad)

        cyc_bounds = [b for b in self._cycle_boundaries_compressed(T) if lo <= b < hi]
        n = len(feature_idx)
        cols = min(3, n)
        rows = (n + cols - 1) // cols
        fig, axes = plt.subplots(rows, cols, figsize=(5 * cols, 3.2 * rows), squeeze=False)
        axes_flat = [ax for row in axes for ax in row]
        cmap = plt.get_cmap("tab10")
        for plot_idx, f_idx in enumerate(feature_idx):
            ax = axes_flat[plot_idx]
            ax.plot(time_axis[lo:hi], qi_disp[lo:hi, f_idx],
                    color="steelblue", lw=2, label="Query")
            for cf_i, cf_disp in enumerate(cf_disps):
                ax.plot(time_axis[lo:hi], cf_disp[lo:hi, f_idx],
                        linestyle="--", color=cmap(cf_i % 10), lw=1.3,
                        label=(f"Counterfactuals (n={len(cfs)})"
                           if cf_i == 0 else "_nolegend_"), alpha=0.85)
            for j, xb in enumerate(cyc_bounds):
                ax.axvline(time_axis[xb], color="grey", lw=0.6, ls=":",
                           alpha=0.5, label="cycle boundary" if j == 0 else None)
            ax.set_title(
                self.feature_names[f_idx] if f_idx < len(self.feature_names)
                else f"Feature {f_idx}"
            )
            ax.set_xlabel(x_label)
            if plot_idx == 0:
                ax.legend(fontsize=round(7 * FONT_SCALE), loc="best",
                          framealpha=0.9)

        for ax in axes_flat[n:]:
            ax.set_visible(False)

        fig.suptitle(
            f"Zoom on max-change region (steps {lo}–{hi} of {T})",
            fontsize=13, y=1.01,
        )
        fig.tight_layout()
        return fig

    # ------------------------------------------------------------------
    # Feature-change bar chart
    # ------------------------------------------------------------------

    def plot_feature_changes(self) -> "plt.Figure":
        """
        Bar chart showing mean absolute error (MAE) per feature across all
        valid CFs compared to the query instance.
        """
        _require_mpl()
        if not self._valid:
            return self._empty_fig("No valid counterfactuals to display.")

        maes = []
        for f_idx in range(self._n_features):
            qi_vals = self.query_instance[:, f_idx]
            errors = [np.mean(np.abs(cf.data[:, f_idx] - qi_vals)) for cf in self._valid]
            maes.append(float(np.mean(errors)))

        fig, ax = plt.subplots(figsize=(max(7.5, self._n_features * 0.9), 6.8))
        bars = ax.bar(self.feature_names, maes, color="steelblue", alpha=0.8)
        ax.bar_label(bars, fmt="%.3f", fontsize=round(8 * FONT_SCALE),
                     padding=3)
        if len(maes) and np.isfinite(np.max(maes)) and np.max(maes) > 0:
            ax.set_ylim(top=float(np.max(maes)) * 1.20)
        ax.set_xlabel("Feature")
        ax.set_ylabel("Mean Absolute Change")
        ax.set_title("Feature Change Magnitude (Query → CF)")
        plt.xticks(rotation=45, ha="right", fontsize=round(9 * FONT_SCALE))
        fig.tight_layout()
        return fig

    # ------------------------------------------------------------------
    # Prediction comparison
    # ------------------------------------------------------------------

    def plot_prediction_curves(
        self,
        pred_arrays: Optional[dict] = None,
        ylabel: str = "Predicted value",
        title: str = "Prediction Curves — Query vs Counterfactuals",
    ) -> "plt.Figure":
        """
        Plot model predictions as overlaid time-series curves.

        Parameters
        ----------
        pred_arrays : dict {label: np.ndarray}, optional
            Pre-computed 1-D prediction arrays to plot.  Keys are used as
            legend labels (e.g. ``{"Query": arr, "CF 0": arr, ...}``).
            When omitted the method calls ``cf_set.model`` on the query and
            each valid CF — useful when the model returns a multi-step vector
            directly.
        ylabel : str
            Y-axis label (default: "Predicted value").
        title : str
            Figure title.
        """
        _require_mpl()
        if not self._valid and pred_arrays is None:
            return self._empty_fig("No valid counterfactuals to display.")

        if pred_arrays is None:
            orig = np.squeeze(
                self.cf_set.model(np.expand_dims(self.query_instance, 0))
            )
            pred_arrays = {"Query": orig}
            for i, cf in enumerate(self._valid):
                pred_arrays[f"CF {i}"] = np.squeeze(cf.prediction)

        cmap = plt.get_cmap("tab10")
        max_len = max(np.asarray(v).ravel().shape[0] for v in pred_arrays.values())
        fig_w = max(8, min(max_len * 0.03 + 4, 20))
        fig, ax = plt.subplots(figsize=(fig_w, 4))

        cf_idx = 0
        for label, arr in pred_arrays.items():
            arr = np.asarray(arr).ravel()
            if (
                self.pred_time_axis is not None
                and len(self.pred_time_axis) == len(arr)
            ):
                t = self.pred_time_axis
                x_label = self.time_label
            else:
                t = np.arange(len(arr))
                x_label = "Time step"
            if label == "Query":
                ax.plot(t, arr, color="steelblue", lw=2, label="Query", zorder=3)
            else:
                ax.plot(t, arr, linestyle="--", color=cmap(cf_idx % 10),
                        lw=1.2, alpha=0.85, label=label)
                cf_idx += 1

        ax.set_xlabel(x_label)
        ax.set_ylabel(ylabel)
        ax.set_title(title)
        ax.legend(fontsize=8, loc="best")
        fig.tight_layout()
        return fig

    def plot_predictions(self) -> "plt.Figure":
        """
        Compare model predictions: original query instance vs each valid CF.

        Handles scalar regression outputs and vector classification outputs.
        """
        _require_mpl()
        if not self._valid:
            return self._empty_fig("No valid counterfactuals to display.")

        orig_pred = np.squeeze(self.cf_set.model(np.expand_dims(self.query_instance, 0)))

        is_vector = orig_pred.ndim > 0 and orig_pred.shape[0] > 1

        if is_vector:
            # Vector prediction → time-series line plot (same style as input)
            n_steps = orig_pred.shape[0]
            cf_preds = [np.squeeze(cf.prediction) for cf in self._valid]
            if (
                self.pred_time_axis is not None
                and len(self.pred_time_axis) == n_steps
            ):
                time_axis = self.pred_time_axis
                x_label = self.time_label
            else:
                time_axis = np.arange(n_steps)
                x_label = "Time step"

            fig, ax = plt.subplots(figsize=(max(8, n_steps * 0.05 + 4), 4))
            ax.plot(time_axis, orig_pred, color="steelblue", lw=2,
                    label="Query", zorder=3)
            cmap = plt.get_cmap("tab10")
            for i, pred in enumerate(cf_preds):
                ax.plot(time_axis, pred, linestyle="--",
                        color=cmap(i % 10), lw=1.2, alpha=0.8,
                        label=f"CF {i}")
            ax.set_xlabel(x_label)
            ax.set_ylabel("Predicted value")
            ax.set_title("Prediction Comparison")
            ax.legend(fontsize=8, loc="best")
        else:
            # Line / scatter for regression or binary scalar
            labels = ["Query"] + [f"CF {i}" for i in range(len(self._valid))]
            values = [float(orig_pred)] + [float(np.squeeze(cf.prediction)) for cf in self._valid]
            colors = ["steelblue"] + [plt.get_cmap("tab10")(i % 10) for i in range(len(self._valid))]

            fig, ax = plt.subplots(figsize=(max(5, len(values)), 4))
            bars = ax.bar(labels, values, color=colors, alpha=0.85)
            ax.bar_label(bars, fmt="%.4f", fontsize=9)
            ax.set_ylabel("Model Output")
            ax.set_title("Prediction Comparison")
            plt.xticks(rotation=30, ha="right")

        fig.tight_layout()
        return fig

    # ------------------------------------------------------------------
    # Metrics summary
    # ------------------------------------------------------------------

    def plot_metrics_summary(self, metrics: dict) -> "plt.Figure":
        """
        Horizontal bar chart summarising aggregate evaluation metrics.

        Parameters
        ----------
        metrics : dict
            As returned by :meth:`~core.metrics.CFEvaluator.get_metrics`.
            Expected keys: ``distance``, ``implausibility``, ``actionability``.
        """
        _require_mpl()
        labels = list(metrics.keys())
        values = [float(v) for v in metrics.values()]

        fig, ax = plt.subplots(figsize=(6, max(3, len(labels) * 0.8)))
        bars = ax.barh(labels, values, color="teal", alpha=0.8)
        ax.bar_label(bars, fmt="%.4f", fontsize=9)
        ax.set_xlabel("Value")
        ax.set_title("Evaluation Metrics")
        fig.tight_layout()
        return fig

    # ------------------------------------------------------------------
    # Comparison table
    # ------------------------------------------------------------------

    _STAT_NAMES: tuple = ("min", "max", "mean", "std", "peak")
    _ABR_FEATURE_NAMES: dict[str, str] = {"Current":"I", "Voltage":"V", "Temperature":"T"}

    def _feature_stats_row(self, data: np.ndarray) -> dict:
        """
        Compute per-feature summary statistics (min / max / mean / std / peak)
        on the *display* representation of *data*.

        ``peak`` is the most extreme value by absolute magnitude (preserving
        sign), useful for spotting transient spikes that mean/std hide.
        
        """
        disp = self._display(data)
        if disp.ndim == 1:
            disp = disp.reshape(1, -1)

        n_feat = min(disp.shape[-1], len(self.feature_names))
        out: dict = {}
        for f_idx in range(n_feat):
            vals = np.asarray(disp[:, f_idx], dtype=np.float64).ravel()
            fname = self.feature_names[f_idx]
            fname = self._ABR_FEATURE_NAMES.get(fname, fname)
            
            if vals.size == 0:
                continue
            peak = float(vals[int(np.argmax(np.abs(vals)))])
            out[f"{fname}_min"]  = round(float(np.min(vals)), 4)
            out[f"{fname}_max"]  = round(float(np.max(vals)), 4)
            out[f"{fname}_mean"] = round(float(np.mean(vals)), 4)
            out[f"{fname}_std"]  = round(float(np.std(vals)), 4)
            out[f"{fname}_peak"] = round(peak, 4)
        return out

    def _compare_table_stats(self) -> pd.DataFrame:
        """Build a wide stats table (query + valid CFs) for time-series data."""
        rows: List[dict] = []

        qi_row = self._feature_stats_row(self.query_instance)
        qi_pred = float(np.squeeze(
            self.cf_set.model(np.expand_dims(self.query_instance, 0))
        ))
        qi_row["prediction"] = round(qi_pred, 4)
        rows.append(qi_row)

        seen: set = set()
        for cf in self.cf_set.counterfactuals:
            if not cf.is_valid() or not getattr(cf, "realistic", True):
                continue
            key = tuple(np.round(cf.data.flatten(), 4))
            if key in seen:
                continue
            seen.add(key)
            cf_row = self._feature_stats_row(cf.data)
            cf_row["prediction"] = round(float(np.squeeze(cf.prediction)), 4)
            rows.append(cf_row)

        return pd.DataFrame(rows)

    def compare_table(self, change_threshold: float = 1e-3, show_all: bool = False) -> pd.DataFrame:
        """
        Tabular comparison: query instance + all valid CFs side by side.

        * **T = 1 (tabular data)** — Row 0 is the query (all feature values +
          prediction); rows 1… are CFs with only changed features shown
          (``"-"`` elsewhere unless ``show_all=True``). Change detection uses
          ``change_threshold`` in normalised space so the threshold is
          scale-independent.

        * **T > 1 (time-series data)** — One row per instance, with five
          summary columns per feature: ``<feat>_min``, ``<feat>_max``,
          ``<feat>_mean``, ``<feat>_std``, ``<feat>_peak`` (peak = signed value
          with the largest absolute magnitude), plus the model prediction.
        """
        T = self.query_instance.shape[0]
        if T > 1:
            return self._compare_table_stats()
        # When decode_fn is set, apply it manually before building the table
        # because to_dataframe expects denorm_fn to preserve shape.
        if self.decode_fn is not None:
            return self._compare_table_decoded(change_threshold, show_all)
        return self.cf_set.to_dataframe(
            feature_names=self.feature_names,
            denorm_fn=self.denorm_fn,
            change_threshold=change_threshold,
            show_all=show_all,
        )

    def _compare_table_decoded(self, change_threshold: float, show_all: bool) -> pd.DataFrame:
        """Build comparison table in decoded (physical) feature space."""
        qi_enc  = self.query_instance
        qi_disp = self.decode_fn(qi_enc).flatten()
        qi_pred = float(np.squeeze(self.cf_set.model(np.expand_dims(qi_enc, 0))))

        n_feat = len(qi_disp)
        fnames = self.feature_names[:n_feat]

        rows = []
        qi_row = {n: round(float(v), 4) for n, v in zip(fnames, qi_disp)}
        qi_row["prediction"] = round(qi_pred, 4)
        rows.append(qi_row)

        seen: set = set()
        for cf in self.cf_set.counterfactuals:
            if not cf.is_valid():
                continue
            key = tuple(np.round(cf.data.flatten(), 4))
            if key in seen:
                continue
            seen.add(key)

            cf_disp = self.decode_fn(cf.data).flatten()
            qi_enc_flat = qi_enc.flatten()
            cf_enc_flat = cf.data.flatten()

            row: dict = {}
            for i, (name, cf_d) in enumerate(zip(fnames, cf_disp)):
                # Change detection in encoded space (per decoded feature: take mean)
                changed = not show_all and abs(float(cf_enc_flat.mean()) - float(qi_enc_flat.mean())) < change_threshold
                row[name] = round(float(cf_d), 4)
            row["prediction"] = round(float(np.squeeze(cf.prediction)), 4)
            rows.append(row)

        return pd.DataFrame(rows)

    # ------------------------------------------------------------------
    # Comparison table figure
    # ------------------------------------------------------------------

    def plot_comparison_table(self, change_threshold: float = 1e-3) -> "plt.Figure":
        """
        Render the full comparison table as a matplotlib figure.

        **Tabular data (T=1)**:
            Each row is a query or CF instance; columns are individual features
            plus the model prediction.  All feature values are shown (not just
            changed ones) so the user can compare exact numbers at a glance.

        **Time-series data (T>1)**:
            Shows two sub-panels:
            1. A bar chart of model predictions (query vs each CF).
            2. A table of **mean feature values** per instance (query row +
               one row per CF), which summarises the key differences without
               printing thousands of time steps.

        The prediction column is highlighted in a lighter colour so it stands
        out from the feature columns.
        """
        _require_mpl()
        if not self._valid:
            return self._empty_fig("No valid counterfactuals to display.")

        T = self.query_instance.shape[0]
        table = self.compare_table(change_threshold=change_threshold, show_all=True)

        if table.empty:
            return self._empty_fig("No valid counterfactuals to display.")

        if T == 1:
            # ── Tabular: render as matplotlib table ───────────────────────
            return self._table_figure(table)
        else:
            # ── Time-series: prediction bar + mean-value summary table ────
            return self._ts_comparison_figure(table)

    def _table_figure(self, table: pd.DataFrame) -> "plt.Figure":
        """Render a pandas DataFrame as a styled matplotlib table figure."""
        n_rows, n_cols = table.shape
        col_labels = list(table.columns)

        # Round all numeric values for display
        display_data = []
        for _, row in table.iterrows():
            display_data.append([
                f"{v:.4f}" if isinstance(v, (int, float)) else str(v)
                for v in row
            ])

        row_labels = ["Query"] + [f"CF {i}" for i in range(n_rows - 1)]

        fig_h = max(2.5, n_rows * 0.45 + 1.2)
        fig_w = max(8, n_cols * 1.3)
        fig, ax = plt.subplots(figsize=(fig_w, fig_h))
        ax.axis("off")

        tbl = ax.table(
            cellText=display_data,
            rowLabels=row_labels,
            colLabels=col_labels,
            cellLoc="center",
            loc="center",
        )
        tbl.auto_set_font_size(False)
        tbl.set_fontsize(9)
        tbl.scale(1, 1.4)

        # Style: header row
        for j in range(n_cols):
            tbl[(0, j)].set_facecolor("#2c7bb6")
            tbl[(0, j)].set_text_props(color="white", weight="bold")
        # Style: row labels
        for i in range(n_rows):
            tbl[(i + 1, -1)].set_facecolor("#d7ecff" if i == 0 else "#f0f0f0")
            tbl[(i + 1, -1)].set_text_props(weight="bold")
        # Highlight prediction column
        pred_col = col_labels.index("prediction") if "prediction" in col_labels else -1
        if pred_col >= 0:
            for i in range(n_rows):
                tbl[(i + 1, pred_col)].set_facecolor("#fff3cd")
        # Alternate row shading
        for i in range(1, n_rows + 1):
            for j in range(n_cols):
                if i > 1 and i % 2 == 0:
                    current = tbl[(i, j)].get_facecolor()
                    if current == (1, 1, 1, 1):  # only shade uncoloured cells
                        tbl[(i, j)].set_facecolor("#f9f9f9")

        # With many feature columns the horizontal headers overlap; rotate them
        # vertical so the names stay readable.
        if n_cols > 8:
            self._rotate_table_headers(tbl, n_cols, n_rows)

        ax.set_title("Query Instance vs Counterfactuals", fontsize=12, pad=14, weight="bold")
        fig.tight_layout()
        return fig

    def _ts_comparison_figure(self, table: pd.DataFrame) -> "plt.Figure":
        """For time-series: prediction line/bar chart + per-feature stats summary."""
        stat_cols = [c for c in table.columns if c != "prediction"]

        # Deduplicate self._valid with the same key the stats table uses so
        # the bar chart / row labels / right-hand feature table stay in
        # lockstep. Without this, the teaching loop's near-duplicate CFs
        # can make the table shorter than self._valid and break broadcasting.
        seen: set = set()
        dedup_valid: List[Counterfactual] = []
        for cf in self._valid:
            key = tuple(np.round(cf.data.flatten(), 4))
            if key in seen:
                continue
            seen.add(key)
            dedup_valid.append(cf)

        n_rows = len(table)
        row_labels = ["Query"] + [f"CF {i}" for i in range(n_rows - 1)]

        # Width scales with stat column count so headers stay legible.
        fig_w = max(14, 4 + 0.7 * (len(stat_cols) + 1))
        fig, (ax_pred, ax_tbl) = plt.subplots(
            1, 2, figsize=(fig_w, max(3.5, n_rows * 0.5 + 2)),
            gridspec_kw={"width_ratios": [1, 2.5]},
        )

        # ── Left: prediction — line plot if vector, bar if scalar ─────────
        orig_pred = np.squeeze(
            self.cf_set.model(np.expand_dims(self.query_instance, 0))
        )
        cf_preds = [np.squeeze(cf.prediction) for cf in dedup_valid]
        is_vector = orig_pred.ndim > 0 and orig_pred.shape[0] > 1

        cmap = plt.get_cmap("tab10")
        if is_vector:
            n_steps = orig_pred.shape[0]
            if (
                self.pred_time_axis is not None
                and len(self.pred_time_axis) == n_steps
            ):
                time_axis = self.pred_time_axis
                x_label = self.time_label
            else:
                time_axis = np.arange(n_steps)
                x_label = "Time step"
            ax_pred.plot(time_axis, orig_pred, color="steelblue", lw=2,
                         label="Query", zorder=3)
            for i, pred in enumerate(cf_preds):
                ax_pred.plot(time_axis, pred, linestyle="--",
                             color=cmap(i % 10), lw=1.2, alpha=0.8,
                             label=f"CF {i}")
            ax_pred.set_xlabel(x_label)
            ax_pred.set_ylabel("Predicted value")
            ax_pred.legend(fontsize=7, loc="best")
        else:
            preds = [float(orig_pred)] + [float(p) for p in cf_preds]
            colors = ["steelblue"] + [cmap(i % 10) for i in range(len(cf_preds))]
            bars = ax_pred.bar(row_labels, preds, color=colors, alpha=0.85)
            ax_pred.bar_label(bars, fmt="%.4f", fontsize=8)
            ax_pred.set_ylabel("Model Output")
            plt.setp(ax_pred.get_xticklabels(), rotation=30, ha="right", fontsize=8)

        ax_pred.set_title("Prediction Comparison", fontsize=10)

        # ── Right: per-feature stats summary (min/max/mean/std/peak) ──────
        ax_tbl.axis("off")
        # Use values from the table (already denorm/decoded when applicable)
        disp_data = []
        for _, row in table[stat_cols + ["prediction"]].iterrows():
            disp_data.append([
                f"{v:.4f}" if isinstance(v, (int, float)) else str(v)
                for v in row
            ])

        col_labels = stat_cols + ["prediction"]
        tbl = ax_tbl.table(
            cellText=disp_data,
            rowLabels=row_labels,
            colLabels=col_labels,
            cellLoc="center",
            loc="center",
        )
        tbl.auto_set_font_size(False)
        tbl.set_fontsize(8)
        tbl.scale(1, 1.4)

        for j in range(len(col_labels)):
            tbl[(0, j)].set_facecolor("#2c7bb6")
            tbl[(0, j)].set_text_props(color="white", weight="bold")
        for i in range(n_rows):
            tbl[(i + 1, -1)].set_facecolor("#d7ecff" if i == 0 else "#f0f0f0")
            tbl[(i + 1, -1)].set_text_props(weight="bold")
        pred_col = col_labels.index("prediction") if "prediction" in col_labels else -1
        if pred_col >= 0:
            for i in range(n_rows):
                tbl[(i + 1, pred_col)].set_facecolor("#fff3cd")

        # There are 5 stats per feature, so the header row is dense (e.g.
        # VIB_11_RMS_mean). Rotate the column headers vertically and reserve a
        # tall header row so the long <feature>_<stat> labels never overlap.
        self._rotate_table_headers(tbl, len(col_labels), n_rows)

        ax_tbl.set_title("Mean Feature Values", fontsize=10, pad=10)

        fig.suptitle("Query vs Counterfactuals — Comparison", fontsize=12, weight="bold")
        fig.tight_layout()
        return fig

    @staticmethod
    def _rotate_table_headers(tbl, n_cols: int, n_data_rows: int) -> None:
        """Rotate a matplotlib table's column headers to vertical and give the
        header row enough height to fit them, so long labels don't overlap.

        ``n_data_rows`` is the number of body rows (excluding the header).
        All cells in a column share an x-position, so we only need to grow the
        header cells' height; the body cells keep their original height.
        """
        # Pick a header height (in cell-height units) proportional to the
        # longest label so the rotated text clears the cell.
        max_len = max((len(str(tbl[(0, j)].get_text().get_text()))
                       for j in range(n_cols)), default=4)
        header_scale = max(2.5, min(6.0, max_len * 0.32))
        base_h = tbl[(0, 0)].get_height()
        for j in range(n_cols):
            cell = tbl[(0, j)]
            cell.set_height(base_h * header_scale)
            txt = cell.get_text()
            txt.set_rotation(90)
            txt.set_ha("center")
            txt.set_va("center")
            txt.set_fontsize(7)

    def print_comparison(self, change_threshold: float = 1e-3) -> None:
        """
        Pretty-print the comparison table to stdout.

        For **tabular data** (T=1) the layout matches the target format:
        a header section ``Query instance (original outcome: X)`` followed
        by a ``Diverse Counterfactual set (new outcome: Y)`` section.

        For **time-series data** (T>1) each feature is printed as a
        side-by-side table (query row vs CF rows) so changes are visible
        per time step.
        """
        import math

        T = self.query_instance.shape[0]
        table = self.compare_table(change_threshold=change_threshold)

        if table.empty:
            print("No valid counterfactuals to display.")
            return

        qi_row = table.iloc[0]
        cf_rows = table.iloc[1:]

        qi_pred = qi_row.get("prediction", "?")
        cf_preds = cf_rows["prediction"].tolist() if not cf_rows.empty else []

        # Determine the dominant "new outcome" from CFs
        try:
            new_outcome = round(float(cf_preds[0]), 4) if cf_preds else "?"
        except (ValueError, TypeError):
            new_outcome = cf_preds[0] if cf_preds else "?"

        if T == 1:
            # ── Tabular layout ───────────────────────────────────────────
            print(f"\nQuery instance  (original outcome : {qi_pred})")
            print(qi_row.drop("prediction").to_frame().T.to_string(index=False))

            print(f"\nDiverse Counterfactual set  (new outcome : {new_outcome})")
            if cf_rows.empty:
                print("  (none found)")
            else:
                print(cf_rows.reset_index(drop=True).to_string())
        else:
            # ── Time-series layout: stats summary then per-step blocks ────
            feat_names = list(self.feature_names[: self._n_features])
            time_steps = list(range(T))
            n_cfs = len(cf_rows)

            print(f"\nQuery instance  (original outcome : {qi_pred})")
            print(f"Diverse Counterfactual set  (new outcome : {new_outcome})")

            # Stats summary: one block per feature, rows = stats, cols = instances
            for f_idx, feat in enumerate(feat_names):
                qi_disp = self._display(self.query_instance)[:, f_idx]
                cf_disp_vals = [
                    self._display(cf.data)[:, f_idx] for cf in self._valid
                ]

                print(f"\n  Feature: {feat}  — summary statistics")
                header = f"  {'stat':>5s} | {'Query':>10s} | " + " | ".join(
                    f"{'CF '+str(i):>10s}" for i in range(n_cfs)
                )
                print(header)
                print("  " + "-" * (len(header) - 2))

                for stat in self._STAT_NAMES:
                    def _calc(arr: np.ndarray) -> float:
                        if stat == "min":
                            return float(np.min(arr))
                        if stat == "max":
                            return float(np.max(arr))
                        if stat == "mean":
                            return float(np.mean(arr))
                        if stat == "std":
                            return float(np.std(arr))
                        # peak: signed value with largest abs magnitude
                        return float(arr[int(np.argmax(np.abs(arr)))])

                    q_v = _calc(qi_disp)
                    cf_vs = [_calc(v) for v in cf_disp_vals]
                    row_str = f"  {stat:>5s} | {q_v:>10.4f} | " + " | ".join(
                        f"{v:>10.4f}" for v in cf_vs
                    )
                    print(row_str)

            # Per-step detail (changed values only) preserved below
            for f_idx, feat in enumerate(feat_names):
                print(f"\n  Feature: {feat}  — per-step values")
                header = f"{'t':>4s} | {'Query':>10s} | " + " | ".join(
                    f"CF {i:>2d}" for i in range(n_cfs)
                )
                print("  " + header)
                print("  " + "-" * len(header))

                qi_disp = self._display(self.query_instance)[:, f_idx]
                cf_data_list = [cf.data for cf in self._valid]
                for t in time_steps:
                    row_str = f"  {t:>4d} | {qi_disp[t]:>10.4f} | "
                    cells = []
                    for cf_data in cf_data_list:
                        cf_n = cf_data[t, f_idx]
                        qi_n = self.query_instance[t, f_idx]
                        if abs(float(cf_n) - float(qi_n)) < change_threshold:
                            cells.append(f"{'  -  ':>6s}")
                        else:
                            cf_d = self._display(cf_data)[t, f_idx]
                            cells.append(f"{cf_d:>6.4f}")
                    row_str += " | ".join(cells)
                    print(row_str)

    # ------------------------------------------------------------------
    # Fitness convergence (generation history)
    # ------------------------------------------------------------------

    def plot_convergence(self, loss_history: List[float]) -> "plt.Figure":
        """
        Plot the fitness (loss) history recorded during generation.

        Parameters
        ----------
        loss_history : list[float]
            Sequence of best-fitness values, one per iteration.
        """
        _require_mpl()
        if not loss_history:
            return self._empty_fig("No loss history provided.")

        fig, ax = plt.subplots(figsize=(8, 4))
        ax.plot(loss_history, color="steelblue", lw=1.5)
        ax.set_xlabel("Iteration")
        ax.set_ylabel("Best Fitness")
        ax.set_title("Generation Convergence")
        fig.tight_layout()
        return fig

    # ------------------------------------------------------------------
    # Utility
    # ------------------------------------------------------------------

    @staticmethod
    def _empty_fig(message: str) -> "plt.Figure":
        """Return a blank figure with a centred message."""
        _require_mpl()
        fig, ax = plt.subplots(figsize=(5, 3))
        ax.text(0.5, 0.5, message, ha="center", va="center", transform=ax.transAxes, fontsize=11)
        ax.axis("off")
        return fig
