"""
Tee-style run logger.

One `RunLogger` per invocation of a use-case `main()`. While the
context-manager is active, every `print(...)` call goes to *both* the
console (as before) and a timestamped log file under the use-case's
`results/` directory — so nothing the user sees at the terminal is lost.

On top of that, callers can push structured payloads (thresholds,
datasheet values, `RunMetrics` objects) straight into the log file via
`log_block`; those appear in the file only, not on the console, so the
terminal stays readable.
"""
from __future__ import annotations

import json
import sys
from datetime import datetime
from pathlib import Path
from typing import Any, Optional, TextIO


class _Tee:
    """File-like that mirrors writes to two underlying streams."""

    def __init__(self, primary: TextIO, mirror: TextIO):
        self._primary = primary
        self._mirror = mirror

    def write(self, data: str) -> int:
        self._primary.write(data)
        self._mirror.write(data)
        return len(data)

    def flush(self) -> None:
        self._primary.flush()
        self._mirror.flush()

    def __getattr__(self, name: str):
        return getattr(self._primary, name)


class RunLogger:
    """Context manager that tees stdout/stderr into a log file.

    Parameters
    ----------
    results_dir:
        Directory the log goes into. Created if missing.
    tag:
        Short slug woven into the filename (e.g. "soc_genetic_onto").
    """

    def __init__(self, results_dir: Path, tag: str = "run"):
        self.results_dir = Path(results_dir)
        self.results_dir.mkdir(parents=True, exist_ok=True)
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.path = self.results_dir / f"{tag}_{ts}.log"
        self._file: Optional[TextIO] = None
        self._orig_stdout: Optional[TextIO] = None
        self._orig_stderr: Optional[TextIO] = None
        self._start: Optional[datetime] = None

    # ------------------------------------------------------------------

    def __enter__(self) -> "RunLogger":
        self._file = open(self.path, "w", encoding="utf-8", buffering=1)
        self._orig_stdout = sys.stdout
        self._orig_stderr = sys.stderr
        sys.stdout = _Tee(self._orig_stdout, self._file)
        sys.stderr = _Tee(self._orig_stderr, self._file)
        self._start = datetime.now()
        header = (
            f"# Run log\n"
            f"# started: {self._start.isoformat(timespec='seconds')}\n"
            f"# file:    {self.path}\n"
            "#" + "-" * 70 + "\n\n"
        )
        self._file.write(header)
        print(f"[log] writing run log to {self.path}")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        end = datetime.now()
        if exc_type is not None:
            self._file.write(
                f"\n# EXCEPTION: {exc_type.__name__}: {exc_val}\n"
            )
        self._file.write(
            f"\n# ended:  {end.isoformat(timespec='seconds')}\n"
            f"# elapsed: {(end - self._start).total_seconds():.2f}s\n"
        )
        sys.stdout = self._orig_stdout
        sys.stderr = self._orig_stderr
        self._file.close()

    # ------------------------------------------------------------------

    def _write_file(self, text: str) -> None:
        """Write directly to the log file only, bypassing stdout."""
        if self._file is None:
            return
        self._file.write(text)
        if not text.endswith("\n"):
            self._file.write("\n")
        self._file.flush()

    def log_block(self, title: str, payload: Any) -> None:
        """Append a titled structured block to the log file (not stdout).

        `payload` is rendered as JSON when it's a dict/list or has a
        `.to_dict()` method; otherwise it's `str()`-ed.
        """
        if hasattr(payload, "to_dict"):
            payload = payload.to_dict()
        if isinstance(payload, (dict, list)):
            body = json.dumps(payload, indent=2, default=str)
        else:
            body = str(payload)
        self._write_file(
            f"\n---- {title} ----\n{body}\n---- end {title} ----\n"
        )

    def log_note(self, text: str) -> None:
        """Append a single line to the log file only (not stdout)."""
        self._write_file(f"# {text}")
