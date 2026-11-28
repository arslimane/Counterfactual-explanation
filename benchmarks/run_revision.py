"""
Revision experiment driver (journal major revision).

Wraps the published benchmark harness (adapters / methods / run_sweep
metrics) and adds:

  modes      plain      generator alone, published plain config
             plain_cal  generator alone with the ontology-mode generation
                        constraints (permitted channels, temperature band,
                        clips) but no reasoner -> isolates the constraints
             filter     ontology refiner, hints OFF (same round budget)
             feedback   ontology refiner, hints ON  (published method)
  variants   gradient-operator ablation (gradient method only)
  scenarios  permitted channels: all | current | current_temp
  seeds      repeated runs -> mean +- std
  audit      plain / plain_cal / competitor outputs are classified by the
             same Pellet validator after the fact (violation rate per rule)

Every run's counterfactuals (normalised), the query, predictions and the
rejected pool are written to an .npz for the PyBaMM and rule-replay scripts.
"""
from __future__ import annotations

import argparse
import csv
import json
import random
import sys
import time
import traceback
from collections import Counter
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from benchmarks.adapters import make_adapter  # noqa: E402
from benchmarks.methods import (  # noqa: E402
    RunResult, _build_genetic, _build_gradient, frozen_steps_for, run_method,
)
from benchmarks.run_sweep import (  # noqa: E402
    CSV_COLUMNS, _evaluate_metrics, _instability, _row_from_runs,
)
from core.counterfactual import CounterfactualSet  # noqa: E402

VARIANTS = {
    "full": {},
    "no_rmsprop": {"use_adaptive_step": False},
    "no_fft": {"use_frequency_domain": False},
    "no_gauss": {"use_gaussian_smoothing": False},
    "no_trend": {"trend_align_beta": 0.0},
    "no_anchor": {"shape_blend": 0.0},
    "no_sg": {"smooth": False},
    "white_noise": {"use_query_matched_noise": False},
    "plus_lasso": {"sparsity_lambda": 0.02},
    "bare": {"use_adaptive_step": False, "use_frequency_domain": False,
             "use_gaussian_smoothing": False, "trend_align_beta": 0.0,
             "shape_blend": 0.0, "smooth": False, "use_query_matched_noise": False},
}
SCENARIOS = {"all": [0, 1, 2], "current": [0], "current_temp": [0, 2]}
EXTRA_COLS = [
    "mode", "variant", "scenario", "tag", "n_requested",
    "hf_energy_q1", "hf_energy_q2", "roughness_q1", "roughness_q2",
    "rej_A", "rej_B", "rej_C", "rej_rules", "n_rejected",
    "audit_n", "audit_realistic", "audit_rules", "audit_seconds",
    "chain_counts", "cf_file", "replay_n", "replay_agree", "replay_rule_agree",
]


# ---------------------------------------------------------------------------
# shape metrics for the ablation

def _hf_energy(query, cf, cutoff=0.15, mask=None):
    """Share of the perturbation energy above ``cutoff`` x Nyquist."""
    d = np.asarray(cf, np.float64) - np.asarray(query, np.float64)
    if mask is not None:
        d = d[mask]
    D = np.abs(np.fft.rfft(d, axis=0)) ** 2
    k = max(1, int(D.shape[0] * cutoff))
    tot = D[1:].sum()
    return float(D[k:].sum() / tot) if tot > 0 else 0.0


def _roughness(query, cf, mask=None):
    """Mean |2nd difference| of the CF relative to the query's (1 = as rough)."""
    q = np.asarray(query, np.float64); c = np.asarray(cf, np.float64)
    if mask is not None:
        q, c = q[mask], c[mask]
    rq = np.abs(np.diff(q, 2, axis=0)).mean() + 1e-9
    return float(np.abs(np.diff(c, 2, axis=0)).mean() / rq)


def _shape_stats(query, cf_set, mask):
    if cf_set is None or len(cf_set) == 0:
        return float("nan"), float("nan")
    v = cf_set.filter_valid()
    if len(v) == 0:
        return float("nan"), float("nan")
    hf = [_hf_energy(query, c.data, mask=mask) for c in v]
    rg = [_roughness(query, c.data, mask=mask) for c in v]
    return float(np.mean(hf)), float(np.mean(rg))


# ---------------------------------------------------------------------------

def _run_plain_cal(name, adapter, total_cf, query_idx, seed):
    random.seed(seed); np.random.seed(seed)
    query = adapter.query_instance if query_idx == 1 else adapter.query_instance_2
    t0 = time.perf_counter()
    try:
        if name in ("geno-topsis", "nsga-ii"):
            sel = "GENO-TOPSIS" if name == "geno-topsis" else "NSGA-II"
            gen = _build_genetic(adapter, sel, total_cf, query=query, use_ontology=True)
            gen.frozen_steps = frozen_steps_for(adapter, query_idx)
            cf_set = gen.generate(query_instance=query,
                                  initial_population=adapter.reference_population)
        else:
            gen = _build_gradient(adapter, total_cf, query=query, use_ontology=True)
            gen.frozen_steps = frozen_steps_for(adapter, query_idx)
            cf_set = gen.generate(query_instance=query, initial_population=None)
    except Exception as exc:
        return RunResult(CounterfactualSet([], query, adapter.model),
                         time.perf_counter() - t0, 0, "error",
                         extra={"error": f"{type(exc).__name__}: {exc}"})
    n = len(cf_set)
    return RunResult(cf_set, time.perf_counter() - t0, n, "ok" if n else "empty")


def _run(name, adapter, total_cf, mode, query_idx, seed):
    if mode == "plain":
        return run_method(name, adapter, total_cf, False, query_idx=query_idx, seed=seed)
    if mode == "plain_cal":
        return _run_plain_cal(name, adapter, total_cf, query_idx, seed)
    return run_method(name, adapter, total_cf, True, query_idx=query_idx, seed=seed,
                      teach=(mode == "feedback"))


def _onto_breakdown(res):
    rm = res.run_metrics
    fam, rules, chains = Counter(), Counter(), Counter()
    if rm is None:
        return fam, rules, chains
    for it in getattr(rm, "iterations", []) or []:
        val = getattr(it, "validation", None)
        if val is None:
            continue
        for k, v in (getattr(val, "unrealistic_breakdown", {}) or {}).items():
            fam[k] += v
        for k, v in (getattr(val, "violations_by_rule", {}) or {}).items():
            rules[k] += v
        for pc in getattr(val, "per_cf", []) or []:
            for ch in getattr(pc, "causal_summary", []) or []:
                key = ch.get("relation") if isinstance(ch, dict) else str(ch)
                chains[str(key)] += 1
    return fam, rules, chains


def _audit(adapter, query, orig_pred, cf_set):
    """Post-hoc Pellet classification of a CF set produced without the ontology."""
    if adapter.validator_factory is None or cf_set is None or len(cf_set) == 0:
        return None
    valid = list(cf_set.filter_valid())
    if not valid:
        return None
    v = adapter.validator_factory()
    t0 = time.perf_counter()
    kept = v.filter_realistic(valid, query, orig_pred)
    secs = time.perf_counter() - t0
    m = v.last_metrics
    # Replay Families B/C in NumPy on the same CFs and compare with Pellet
    # (correctness check of the reasoning layer; Family A is not replayed).
    agree = n_cmp = rule_agree = 0
    try:
        import dataclasses
        from revision.rule_replay import judge
        ds = dataclasses.asdict(v.datasheet)
        q_phys = adapter.denorm_fn(query)
        for c in valid:
            viol = list(getattr(c, "violations", []) or [])
            if any(x.get("family") == "A" for x in viol):
                continue
            r = judge(adapter.denorm_fn(c.data), q_phys, ds, v.target_kind,
                      adapter.direction == "greater")
            n_cmp += 1
            agree += int(r["realistic_BC"] == bool(getattr(c, "realistic", False)))
            pel = sorted(x["rule"] for x in viol if x.get("family") in ("B", "C"))
            rule_agree += int(pel == sorted(r["B"] + r["C"]))
    except Exception as exc:  # never let the check break a run
        print("  [replay check failed]", repr(exc))
    return {"n": len(valid), "realistic": len(kept),
            "replay_n": n_cmp, "replay_agree": agree, "replay_rule_agree": rule_agree,
            "rules": dict(getattr(m, "violations_by_rule", {}) or {}),
            "seconds": secs,
            "flags": [bool(getattr(c, "realistic", False)) for c in valid],
            "violations": [list(getattr(c, "violations", []) or []) for c in valid]}


def _save(path, adapter, res_q1, res_q2, audit_q1, audit_q2):
    out = {}
    for tag, res, q, p, aud in (("q1", res_q1, adapter.query_instance, adapter.original_pred, audit_q1),
                                ("q2", res_q2, adapter.query_instance_2, adapter.original_pred_2, audit_q2)):
        out[f"{tag}_query"] = np.asarray(q, np.float32)
        out[f"{tag}_orig_pred"] = np.float32(p)
        valid = list(res.cf_set.filter_valid()) if res.cf_set is not None else []
        out[f"{tag}_cfs"] = (np.stack([c.data for c in valid]).astype(np.float32)
                             if valid else np.zeros((0,) + q.shape, np.float32))
        out[f"{tag}_cf_pred"] = np.asarray([float(np.squeeze(c.prediction)) for c in valid],
                                           np.float32)
        out[f"{tag}_causal"] = np.asarray(json.dumps(
            [getattr(c, "causal_summary", []) for c in valid], default=str))
        if aud is not None:
            out[f"{tag}_audit_flags"] = np.asarray(aud["flags"], bool)
            out[f"{tag}_audit_viol"] = np.asarray(json.dumps(aud["violations"], default=str))
        rej = res.extra.get("rejected", []) if res.extra else []
        out[f"{tag}_rej"] = (np.stack([r[0] for r in rej]).astype(np.float32)
                             if rej else np.zeros((0,) + q.shape, np.float32))
        out[f"{tag}_rej_viol"] = np.asarray(json.dumps([r[1] for r in rej], default=str))
        out[f"{tag}_rej_pred"] = np.asarray([r[2] for r in rej], np.float32)
    if adapter.pad_mask is not None:
        out["pad_mask"] = adapter.pad_mask
    path.parent.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(path, **out)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--use-case", required=True)
    ap.add_argument("--adapter-kwargs", default="{}")
    ap.add_argument("--methods", nargs="+",
                    default=["gradient", "geno-topsis", "nsga-ii", "ab-cf", "comte-ga"])
    ap.add_argument("--modes", nargs="+", default=["plain", "feedback"])
    ap.add_argument("--variants", nargs="+", default=["full"])
    ap.add_argument("--scenarios", nargs="+", default=["all"])
    ap.add_argument("--seeds", nargs="+", type=int, default=[42])
    ap.add_argument("--total-cf", nargs="+", type=int, default=[1, 5, 10, 20, 30])
    ap.add_argument("--out", required=True, help="results CSV path")
    ap.add_argument("--save-dir", default=None)
    ap.add_argument("--audit", action="store_true")
    ap.add_argument("--tag", default="")
    ap.add_argument("--fitness-weights", nargs=2, type=float, default=[1.0, 1.0],
                    metavar=("W1", "W2"), help="fitness weights (w1, w2); default (1, 1)")
    a = ap.parse_args(argv)
    import core.counterfactual as _cfmod
    _cfmod.FITNESS_WEIGHTS[:] = a.fitness_weights

    kw = json.loads(a.adapter_kwargs)
    # JSON object keys are strings; feature-bound dicts are keyed by channel.
    if "feature_bounds_override" in kw:
        kw["feature_bounds_override"] = {int(k): tuple(v) for k, v in
                                         kw["feature_bounds_override"].items()}
    if "cell_paths" in kw:
        kw["cell_paths"] = [Path(p) for p in kw["cell_paths"]]
    out = Path(a.out); out.parent.mkdir(parents=True, exist_ok=True)
    cols = CSV_COLUMNS + EXTRA_COLS
    new = not out.exists() or out.stat().st_size == 0
    f = open(out, "a", newline="", encoding="utf-8")
    w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
    if new:
        w.writeheader()

    for seed in a.seeds:
        adapter = make_adapter(a.use_case, seed=seed, **kw)
        base_grad = dict(adapter.gradient_kwargs)
        base_perm = (list(adapter.permitted_features),
                     adapter.ontology_permitted_genetic, adapter.ontology_permitted_gradient)
        print(f"[{a.use_case} {kw}] seed={seed} q1={adapter.original_pred:.4f} "
              f"q2={adapter.original_pred_2:.4f} dir={adapter.direction}", flush=True)
        for scen in a.scenarios:
            perm = SCENARIOS[scen]
            if scen == "all":
                (adapter.permitted_features, adapter.ontology_permitted_genetic,
                 adapter.ontology_permitted_gradient) = base_perm[0], base_perm[1], base_perm[2]
            else:
                adapter.permitted_features = list(perm)
                adapter.ontology_permitted_genetic = list(perm)
                adapter.ontology_permitted_gradient = list(perm)
            for method in a.methods:
                variants = a.variants if method == "gradient" else ["full"]
                for var in variants:
                    adapter.gradient_kwargs = {**base_grad, **VARIANTS[var]}
                    for mode in a.modes:
                        if method in ("ab-cf", "comte-ga") and mode != "plain":
                            continue
                        for k in a.total_cf:
                            t0 = time.perf_counter()
                            try:
                                r1 = _run(method, adapter, k, mode, 1, seed)
                                r2 = _run(method, adapter, k, mode, 2, seed)
                                pm, pm2 = adapter.pad_mask, adapter.pad_mask_2
                                m1 = _evaluate_metrics(adapter, adapter.query_instance, r1.cf_set, pm)
                                m2 = _evaluate_metrics(adapter, adapter.query_instance_2, r2.cf_set, pm2)
                                inst = _instability(adapter, r1.cf_set, r2.cf_set, pm)
                                row = _row_from_runs(a.use_case, method, mode in ("filter", "feedback"),
                                                     k, seed, r1, r2, m1, m2, inst)
                                hf1, rg1 = _shape_stats(adapter.query_instance, r1.cf_set, pm)
                                hf2, rg2 = _shape_stats(adapter.query_instance_2, r2.cf_set, pm2)
                                fam1, rul1, ch1 = _onto_breakdown(r1)
                                fam2, rul2, ch2 = _onto_breakdown(r2)
                                fam, rul, ch = fam1 + fam2, rul1 + rul2, ch1 + ch2
                                aud1 = aud2 = None
                                if a.audit and mode in ("plain", "plain_cal"):
                                    aud1 = _audit(adapter, adapter.query_instance, adapter.original_pred, r1.cf_set)
                                    aud2 = _audit(adapter, adapter.query_instance_2, adapter.original_pred_2, r2.cf_set)
                                cf_file = ""
                                if a.save_dir:
                                    name = (f"{a.use_case}_{a.tag}_{method}_{mode}_{var}_{scen}"
                                            f"_k{k}_s{seed}.npz").replace("__", "_")
                                    p = Path(a.save_dir) / name
                                    _save(p, adapter, r1, r2, aud1, aud2)
                                    cf_file = str(p)
                                auds = [x for x in (aud1, aud2) if x]
                                row.update({
                                    "mode": mode, "variant": var, "scenario": scen, "tag": a.tag,
                                    "n_requested": k,
                                    "hf_energy_q1": hf1, "hf_energy_q2": hf2,
                                    "roughness_q1": rg1, "roughness_q2": rg2,
                                    "rej_A": fam.get("NotRespectingCFProperties", 0),
                                    "rej_B": fam.get("NotConformToDatasheet", 0),
                                    "rej_C": fam.get("ViolatesPhysicalLaw", 0),
                                    "rej_rules": json.dumps(dict(rul)),
                                    "n_rejected": sum(len(r.extra.get("rejected", [])) for r in (r1, r2)),
                                    "audit_n": sum(x["n"] for x in auds) if auds else "",
                                    "audit_realistic": sum(x["realistic"] for x in auds) if auds else "",
                                    "audit_rules": json.dumps(sum((Counter(x["rules"]) for x in auds), Counter())) if auds else "",
                                    "audit_seconds": sum(x["seconds"] for x in auds) if auds else "",
                                    "chain_counts": json.dumps(dict(ch)),
                                    "replay_n": sum(x["replay_n"] for x in auds) if auds else "",
                                    "replay_agree": sum(x["replay_agree"] for x in auds) if auds else "",
                                    "replay_rule_agree": sum(x["replay_rule_agree"] for x in auds) if auds else "",
                                    "cf_file": cf_file,
                                })
                            except Exception as exc:
                                traceback.print_exc()
                                row = {"use_case": a.use_case, "method": method, "mode": mode,
                                       "variant": var, "scenario": scen, "seed": seed,
                                       "total_cf": k, "status": "error", "error": repr(exc),
                                       "tag": a.tag}
                            w.writerow(row); f.flush()
                            print(f"  {method:>11} {mode:>9} {var:>11} {scen:>12} k={k:>2} "
                                  f"{row.get('status')} v={row.get('n_valid_q1')}/{row.get('n_valid_q2')} "
                                  f"diss={row.get('dissimilarity')} t={time.perf_counter() - t0:.1f}s",
                                  flush=True)
    f.close()


if __name__ == "__main__":
    main()
