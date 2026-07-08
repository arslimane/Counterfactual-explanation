"""
Parallel driver for the SOC multi-query benchmark.

Each query (qi0_greater, qi130_greater, qi477_less, qi690_less) is independent
— different adapter, different model state, different Pellet calls — so they
can run as separate Python subprocesses concurrently.

Each subprocess invokes ``run_soc_all_queries.py --queries <idx>``, which
already encapsulates one query's full sweep (5 methods × {plain, onto} × 30
total_cf × two query runs). Output goes to a per-query log file so the four
streams don't interleave.

Memory notes
------------
Each subprocess loads its own TF graph (~1 GB) and triggers Pellet (a Java
subprocess, ~2 GB transient per call). With ``--max-workers 4`` you can see
peak RSS ~10-14 GB. Drop to ``--max-workers 2`` on tight memory.

CLI
---
    python benchmarks/run_soc_parallel.py --max-workers 4 --total-cf-range 1-30 --overwrite
"""

from __future__ import annotations

import argparse
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import List, Tuple


ROOT = Path(__file__).resolve().parent.parent
SOC_QUERIES: List[Tuple[int, str]] = [
    (0,   "greater"),
    (130, "greater"),
    (477, "less"),
    (690, "less"),
]


def _run_one_query(
    qi_idx: int,
    direction: str,
    total_cf_range: str,
    ontology: str,
    overwrite: bool,
) -> Tuple[int, str, int, float]:
    """Spawn one subprocess running the per-query sweep. Returns (idx, dir, rc, seconds)."""
    tag = f"qi{qi_idx}_{direction}"
    out_dir = ROOT / "benchmarks" / "results" / "battery_soc" / tag
    out_dir.mkdir(parents=True, exist_ok=True)
    log_path = out_dir / "parallel.log"

    cmd = [
        sys.executable,
        "-u",                                         # unbuffered stdout
        str(ROOT / "benchmarks" / "run_soc_all_queries.py"),
        "--queries",         str(qi_idx),
        "--total-cf-range",  total_cf_range,
        "--ontology",        ontology,
    ]
    if overwrite:
        cmd.append("--overwrite")

    t_start = time.perf_counter()
    print(f"  [start] {tag}  log={log_path}")
    with open(log_path, "w", encoding="utf-8") as logf:
        completed = subprocess.run(
            cmd, stdout=logf, stderr=subprocess.STDOUT, text=True,
            cwd=str(ROOT),
        )
    elapsed = time.perf_counter() - t_start
    status = "ok" if completed.returncode == 0 else f"rc={completed.returncode}"
    print(f"  [done ] {tag}  {status}  ({elapsed/60:.1f} min)")
    return qi_idx, direction, completed.returncode, elapsed


def main(argv: List[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        description="Run SOC queries in parallel subprocesses.",
    )
    parser.add_argument("--total-cf-range", default="1-30",
                        help="Forwarded to each subprocess.")
    parser.add_argument("--ontology", choices=["both", "on", "off"], default="both")
    parser.add_argument("--max-workers", type=int, default=4,
                        help="Max concurrent subprocesses (default: 4).")
    parser.add_argument("--overwrite", action="store_true",
                        help="Wipe each per-query CSV before writing.")
    parser.add_argument(
        "--queries", nargs="+", type=int,
        default=[idx for idx, _ in SOC_QUERIES],
        help="Subset of query indices to run (default: all 4).",
    )
    args = parser.parse_args(argv)

    selected = [(idx, direction) for idx, direction in SOC_QUERIES
                if idx in args.queries]
    if not selected:
        raise SystemExit(f"No matching queries; choices: "
                         f"{[idx for idx, _ in SOC_QUERIES]}")

    print(f"\nLaunching {len(selected)} parallel SOC sweeps "
          f"(max_workers={args.max_workers}, total_cf={args.total_cf_range})")
    print(f"Per-query logs: benchmarks/results/battery_soc/qi*/parallel.log\n")

    overall_start = time.perf_counter()
    results = []
    with ThreadPoolExecutor(max_workers=args.max_workers) as pool:
        futures = {
            pool.submit(_run_one_query, qi, direction,
                        args.total_cf_range, args.ontology, args.overwrite)
            : (qi, direction)
            for qi, direction in selected
        }
        for fut in as_completed(futures):
            results.append(fut.result())

    total = time.perf_counter() - overall_start
    print(f"\nAll {len(selected)} queries finished in {total/60:.1f} min "
          f"({total/3600:.2f} h)")
    print("Status:")
    for qi_idx, direction, rc, elapsed in sorted(results):
        flag = "OK" if rc == 0 else f"FAIL ({rc})"
        print(f"  qi{qi_idx}_{direction}: {flag}  ({elapsed/60:.1f} min)")


if __name__ == "__main__":
    main()
