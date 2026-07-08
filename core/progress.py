"""Lightweight, log-friendly progress bar.

Prints a discrete bar line each time progress crosses a new ``step`` bucket
(default every 5%), so it reads cleanly in both an interactive terminal and a
captured/tee'd log file (no carriage-return spam).

Gated on the ``CF_PROGRESS`` environment variable: callers that want bars
(e.g. the use-case ``test.py`` scripts) set ``CF_PROGRESS=1``; everything else
(benchmark subprocesses, library use) stays silent by default.
"""

from __future__ import annotations

import os


def progress_enabled() -> bool:
    return bool(os.environ.get("CF_PROGRESS"))


class Progress:
    def __init__(self, total: int, label: str = "", step: float = 0.05, width: int = 24):
        self.total = int(total)
        self.label = label
        self.step = step
        self.width = width
        self._last_bucket = -1
        self.on = progress_enabled() and self.total > 0

    def update(self, i: int) -> None:
        """Report that index ``i`` (0-based) just finished."""
        if not self.on:
            return
        frac = min(1.0, (i + 1) / self.total)
        bucket = int(frac / self.step + 1e-9)
        if bucket > self._last_bucket:
            self._last_bucket = bucket
            filled = int(frac * self.width)
            bar = "#" * filled + "-" * (self.width - filled)
            print(f"  [{self.label}] [{bar}] {frac * 100:3.0f}% ({i + 1}/{self.total})",
                  flush=True)


def track(iterable, total: int | None = None, label: str = ""):
    """Yield from ``iterable`` while emitting a discrete progress bar."""
    if total is None:
        try:
            total = len(iterable)  # type: ignore[arg-type]
        except TypeError:
            total = 0
    p = Progress(total or 0, label)
    for i, x in enumerate(iterable):
        yield x
        p.update(i)
