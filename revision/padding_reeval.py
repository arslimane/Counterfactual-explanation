"""
Re-evaluate saved SOH counterfactuals with the zero-padded tail restored.

SOH windows shorter than the model input are padded (physical V = I = T = 0).
The generators clip every step to the normalisation range, so they can also
change the padded steps, which the distance metrics and the validator skip.
This script resets the padded steps of every saved counterfactual to the
query's values, re-runs the frozen estimator and reports how much of the
predicted SOH change survives. No counterfactual is regenerated.

    python revision/padding_reeval.py <results_root> <out_csv>
"""
from __future__ import annotations

import re
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

METHODS = ["gradient", "geno-topsis", "nsga-ii", "ab-cf", "comte-ga"]
PAT = re.compile(r"^battery_soh(?:_snl)?_(?P<setting>soh_.+?)_(?P<method>" + "|".join(METHODS)
                 + r")_(?P<mode>plain_cal|plain|filter|feedback)_(?P<variant>[a-z_]+?)_(?P<scen>[a-z_]+?)"
                 + r"_k(?P<k>\d+)_s(?P<seed>\d+)\.npz$")


def group_of(setting):
    if setting == "soh_mit945_11":
        return "MIT 9-45 1/1", ("mit", "1_1")
    if setting == "soh_mit945_2525":
        return "MIT 9-45 25/25", ("mit", "25_25")
    if setting.startswith("soh_mit"):
        return "MIT further cells 1/1", ("mit", "1_1")
    if setting.startswith("soh_snl") and setting.endswith("_1_1"):
        return "Sandia 1/1", ("snl", "1_1")
    if setting.startswith("soh_snl") and setting.endswith("_25_25"):
        return "Sandia 25/25", ("snl", "25_25")
    return None, None


_MODELS = {}


def get_model(kind, config):
    key = (kind, config)
    if key in _MODELS:
        return _MODELS[key]
    if kind == "mit":
        from benchmarks.adapters import _SOH_CODE_DIR
        sys.path.insert(0, str(_SOH_CODE_DIR))
        from soh_loader import load_fixed_window_model
        from soh_wrapper import FixedWindowSOHModel
        raw, out_key = load_fixed_window_model("encoderlstm", config)
        in_steps = int(config.split("_")[0])
        m = FixedWindowSOHModel(model=raw, output_key=out_key or "dense_2", is_pytorch=False,
                                is_snn=False, input_shape_3d=(in_steps * 1500, 3))
    else:
        import tensorflow as tf
        from benchmarks.adapters_revision import _MeanOutput, _SNL_DIR
        m = _MeanOutput(tf.keras.models.load_model(_SNL_DIR / "models" / f"elstm_{config}.keras",
                                                   compile=False))
    _MODELS[key] = m
    return m


def predict(model, X):
    out = np.asarray(model(np.asarray(X, np.float32)))
    return out.reshape(len(X), -1)[:, 0]


def pad_mask_for(query, pad_row):
    """True on real steps: rows that differ from the padding row."""
    return ~np.all(np.isclose(query, pad_row[None, :], atol=1e-6), axis=1)


def main(root, out_csv):
    root = Path(root)
    sources = [("core", "core", "soh_mit945"), ("core", "mitcells", "soh_mit"),
               ("core", "snl_core", "soh_snl"), ("restricted", "scenarios", "soh_mit945"),
               ("restricted", "snl_scen", "soh_snl")]
    rows = []
    worst_repro = 0.0
    for study, sub, prefix in sources:
        for p in sorted((root / sub / "cfs").glob("battery_soh*.npz")):
            m = PAT.match(p.name)
            if not m or not m["setting"].startswith(prefix):
                continue
            if study == "core" and (m["variant"] != "full" or m["scen"] != "all"):
                continue
            group, mk = group_of(m["setting"])
            if group is None:
                continue
            z = np.load(p, allow_pickle=True)
            if "pad_mask" not in z.files:
                continue
            mask1 = np.asarray(z["pad_mask"], bool)
            q1 = np.asarray(z["q1_query"])
            if mask1.all():
                pad_row = None
            else:
                pad_row = q1[~mask1][0]
            model = get_model(*mk)
            for q in ("q1", "q2"):
                if f"{q}_cfs" not in z.files:
                    continue
                cfs = np.asarray(z[f"{q}_cfs"], np.float32)
                if cfs.size == 0:
                    continue
                query = np.asarray(z[f"{q}_query"], np.float32)
                mask = mask1 if q == "q1" else (pad_mask_for(query, pad_row) if pad_row is not None
                                                else np.ones(len(query), bool))
                orig = float(z[f"{q}_orig_pred"])
                saved = np.asarray(z[f"{q}_cf_pred"], float).ravel()
                pred = predict(model, cfs)
                worst_repro = max(worst_repro, float(np.max(np.abs(pred - saved))))
                fixed = cfs.copy()
                fixed[:, ~mask, :] = query[None, ~mask, :]
                pred_fixed = predict(model, fixed)
                pad_edit = np.abs(cfs[:, ~mask, :] - query[None, ~mask, :]).max(axis=(1, 2)) \
                    if (~mask).any() else np.zeros(len(cfs))
                for i in range(len(cfs)):
                    rows.append(dict(study=study, scen=m["scen"], group=group, setting=m["setting"],
                                     method=m["method"], mode=m["mode"], seed=int(m["seed"]), q=q,
                                     n_pad=int((~mask).sum()), pad_edit=float(pad_edit[i]),
                                     d_saved=float(saved[i] - orig), d_repro=float(pred[i] - orig),
                                     d_fixed=float(pred_fixed[i] - orig)))
            print(p.name, flush=True)
    df = pd.DataFrame(rows)
    Path(out_csv).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out_csv, index=False)
    print(f"\nmax |re-predicted - saved| = {worst_repro:.2e}")
    summarise(df)


def summarise(df):
    g = df.groupby(["study", "scen", "group", "method", "mode"])
    s = g.apply(lambda d: pd.Series({
        "n": len(d), "n_pad": int(d.n_pad.median()), "pad_edit_med": d.pad_edit.median(),
        "d_med": d.d_repro.median(), "d_fixed_med": d.d_fixed.median(),
        "retained_med": float(np.median(d.d_fixed / d.d_repro.where(d.d_repro.abs() > 1e-12))),
        "still_up": float(np.mean(d.d_fixed > 0)),
    }))
    with pd.option_context("display.width", 250, "display.max_rows", 500):
        print(s.round(4).to_string())


if __name__ == "__main__":
    main(*sys.argv[1:3])
