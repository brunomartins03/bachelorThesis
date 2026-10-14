"""Append-only JSONL trace of model calls and Lean checks."""

from __future__ import annotations

import json
import threading
from datetime import UTC, datetime
from pathlib import Path
from typing import Any


class Tracer:
    """Writes one JSON line per event; a ``None`` path disables tracing."""

    def __init__(self, path: Path | None) -> None:
        self.path = path
        self._lock = threading.Lock()

    def log(self, kind: str, **fields: Any) -> None:
        if self.path is None:
            return
        record = {"time": datetime.now(UTC).isoformat(), "kind": kind, **fields}
        line = json.dumps(record, ensure_ascii=False, default=str)
        with self._lock, self.path.open("a") as f:
            f.write(line + "\n")
