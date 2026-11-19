"""
Run a list of run_revision jobs in parallel worker processes.

    python -m benchmarks.launch_jobs jobs.json --workers 6 --threads 2

jobs.json: [{"name": "...", "args": ["--use-case", "...", ...]}, ...]
Each job writes <out_dir>/<name>.log; a job whose .done marker exists is
skipped, so an interrupted launch can be resumed.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _run(job, out_dir, threads):
    log = out_dir / f"{job['name']}.log"
    done = out_dir / f"{job['name']}.done"
    if done.exists():
        return job["name"], 0, 0.0, "skipped"
    env = dict(os.environ, TF_NUM_INTRAOP_THREADS=str(threads), TF_NUM_INTEROP_THREADS="1",
               OMP_NUM_THREADS=str(threads), TF_CPP_MIN_LOG_LEVEL="2")
    cmd = [sys.executable, "-u", "-m", "benchmarks.run_revision", *job["args"]]
    t0 = time.time()
    with open(log, "w", encoding="utf-8") as fh:
        rc = subprocess.run(cmd, cwd=str(ROOT), env=env, stdout=fh,
                            stderr=subprocess.STDOUT).returncode
    if rc == 0:
        done.write_text("ok")
    return job["name"], rc, time.time() - t0, "run"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("jobs")
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--threads", type=int, default=2)
    a = ap.parse_args()
    jobs = json.loads(Path(a.jobs).read_text())
    out_dir = Path(a.jobs).with_suffix("")
    out_dir.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(a.workers) as ex:
        futs = [ex.submit(_run, j, out_dir, a.threads) for j in jobs]
        for f in as_completed(futs):
            name, rc, dt, how = f.result()
            print(f"[{time.strftime('%H:%M:%S')}] {name}: rc={rc} {how} {dt / 60:.1f} min",
                  flush=True)


if __name__ == "__main__":
    main()
