"""
Metrics captured during an ontology-guided CF refinement run.

Three-level hierarchy:
  * `CFClassification` — per candidate: which CF it was, whether Pellet put
    it in `RealisticCounterfactual`, and which `UnrealisticCounterfactual`
    subclasses fired for it (the "why").
  * `ValidationMetrics` — per `OntologyValidator.filter_realistic` call:
    counts, reasoner/injection wall-times, breakdown by failure class,
    and the per-CF list above.
  * `IterationMetrics` — per outer refinement iteration: generator time,
    valid/realistic counts, convergence flag, nested `ValidationMetrics`.
  * `RunMetrics` — the whole `OntologyRefiner.refine` call: run-level
    context (query id, method, thresholds, datasheet) plus total wall-time
    and the list of `IterationMetrics`. Serialisable to JSON with
    `.to_dict()` / `.save_json()`.
"""
from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Dict, List, Optional


@dataclass
class CFClassification:
    """Per-candidate outcome after Pellet has classified it.

    `violations` is a list of one dict per SWRL rule that fired against
    this CF. Each dict carries the rule name, family, a human-readable
    description, the CF's actual aggregate value, and the limit /
    comparison value — enough detail to see *why* the CF was rejected
    without re-running the reasoner.
    """
    cf_id: str
    realistic: bool
    unrealistic_tags: List[str] = field(default_factory=list)
    violations: List[dict] = field(default_factory=list)
    # Family D output: causal mechanisms the CF demonstrates. One dict
    # per inferred relation, keys: relation, relation_label, phenomena,
    # models, laws (lists of human-readable strings).
    causal_summary: List[dict] = field(default_factory=list)


@dataclass
class ValidationMetrics:
    """Captured inside one `filter_realistic` call."""
    n_candidates: int = 0
    n_realistic: int = 0
    n_unrealistic: int = 0
    injection_seconds: float = 0.0
    reasoner_seconds: float = 0.0
    unrealistic_breakdown: Dict[str, int] = field(default_factory=dict)
    # Count of CFs failing each specific SWRL rule (by flag name).
    violations_by_rule: Dict[str, int] = field(default_factory=dict)
    per_cf: List[CFClassification] = field(default_factory=list)


@dataclass
class IterationMetrics:
    """One outer refinement iteration."""
    iteration: int
    generator_seconds: float
    n_generated: int
    n_valid: int
    n_realistic: int
    converged: bool
    validation: ValidationMetrics
    # Constraint hints applied *to this iteration* by the teaching loop.
    # None on the first iteration (nothing to learn from yet) or when the
    # hints would have been identity (no violations).
    applied_hints: Optional[Dict] = None


@dataclass
class RunMetrics:
    """Top-level record for one `OntologyRefiner.refine` invocation."""
    query_id: str = ""
    method: str = ""
    target_kind: str = ""
    datasheet_name: str = ""
    original_pred: Optional[float] = None
    thresholds: Dict[str, float] = field(default_factory=dict)
    total_seconds: float = 0.0
    n_iter_run: int = 0
    converged: bool = False
    final_realistic_count: int = 0
    topup_stopped_reason: str = ""  # "reached_target" | "max_iter" | "stalled" | "no_realistic"
    iterations: List[IterationMetrics] = field(default_factory=list)

    def to_dict(self) -> dict:
        return asdict(self)

    def to_json(self) -> str:
        return json.dumps(self.to_dict(), indent=2, default=str)

    def save_json(self, path: Path) -> None:
        Path(path).write_text(self.to_json(), encoding="utf-8")

    def summary_line(self) -> str:
        """One-line human-readable summary for console logs.

        When zero CFs are realistic, also append the top SWRL rules that
        rejected them so the user can see *why* without opening the JSON.
        """
        if not self.iterations:
            return f"[metrics] {self.query_id}: no iterations"
        reasoner_s = sum(it.validation.reasoner_seconds for it in self.iterations)
        gen_s = sum(it.generator_seconds for it in self.iterations)
        stop = f" [{self.topup_stopped_reason}]" if self.topup_stopped_reason else ""
        line = (
            f"[metrics] {self.query_id} {self.method}: "
            f"{self.n_iter_run} iters in {self.total_seconds:.2f}s "
            f"(gen {gen_s:.2f}s, pellet {reasoner_s:.2f}s) "
            f"-> {self.final_realistic_count} realistic"
            f"{stop}"
        )
        if self.final_realistic_count == 0:
            agg_breakdown: Dict[str, int] = {}
            agg_rules: Dict[str, int] = {}
            for it in self.iterations:
                for k, v in it.validation.unrealistic_breakdown.items():
                    agg_breakdown[k] = agg_breakdown.get(k, 0) + int(v)
                for k, v in it.validation.violations_by_rule.items():
                    agg_rules[k] = agg_rules.get(k, 0) + int(v)
            if agg_breakdown:
                fam = ", ".join(f"{k}={v}" for k, v in sorted(
                    agg_breakdown.items(), key=lambda kv: -kv[1]
                ) if v)
                if fam:
                    line += f"\n          rejected by class: {fam}"
            if agg_rules:
                top = sorted(agg_rules.items(), key=lambda kv: -kv[1])[:5]
                rules = ", ".join(f"{k}={v}" for k, v in top)
                line += f"\n          top rules: {rules}"
        return line
