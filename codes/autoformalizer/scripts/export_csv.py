"""Write a run file (JSONL) as a CSV for reading: one row per item, long raw fields dropped.

Dropped: attempt / goal histories, raw judge answers and token usage (all kept in the JSONL inside
results/runs_final.tar.gz). A dict field is flattened one level (``final.code`` ->
``final_code``); lists become JSON strings.

Usage: python scripts/export_csv.py <in.jsonl> <out.csv>
"""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path
from typing import Any

DROP = {"attempts", "goals", "skeleton", "usage", "answer", "lean_seconds"}


def keep(key: str) -> bool:
    return key not in DROP and not key.endswith(("_raw", "_usage"))


def flat(row: dict[str, Any]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for k, v in row.items():
        if not keep(k):
            continue
        sub = v.items() if isinstance(v, dict) else []
        items = [(f"{k}_{sk}", sv) for sk, sv in sub if keep(sk)] if sub else [(k, v)]
        for name, value in items:
            if isinstance(value, list | dict):
                value = json.dumps(value, ensure_ascii=False)
            out[name] = value
    return out


def main(src: Path, dst: Path) -> None:
    rows = [flat(json.loads(line)) for line in src.read_text().split("\n") if line]
    fields = list(dict.fromkeys(k for r in rows for k in r))
    with dst.open("w", newline="") as f:
        writer = csv.DictWriter(f, fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))
