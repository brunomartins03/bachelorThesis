"""Formalize a whole LaTeX document item by item and write the results."""

from __future__ import annotations

import json
import logging
from pathlib import Path
from typing import Any

from autoformalizer.agent import formalize
from autoformalizer.latex import split_items

log = logging.getLogger(__name__)


def _status(attempt: dict[str, Any]) -> str:
    if not attempt["ok"]:
        return "failed"
    return "stated" if attempt["has_sorry"] else "proved"


def _comment(text: str) -> str:
    return "/-\n" + text.replace("-/", "- /") + "\n-/"


def run(graph: Any, text: str, out_dir: Path, name: str, header: str) -> dict[str, int]:
    """Formalize ``text`` into ``<name>.lean`` and ``<name>.jsonl``; return status counts.

    Items that never compiled are kept in the Lean file as comments, so the file
    as a whole still compiles. ``header`` holds the imports the items were checked with.
    """
    out_dir.mkdir(parents=True, exist_ok=True)
    items = split_items(text)
    context = ""
    parts = [header.strip()]
    counts = {"proved": 0, "stated": 0, "failed": 0}
    with (out_dir / f"{name}.jsonl").open("w") as records:
        for index, item in enumerate(items, start=1):
            attempts = formalize(graph, item.kind, item.latex, context)
            final = attempts[-1]
            status = _status(final)
            counts[status] += 1
            log.info(
                "[%d/%d] %s: %s (%d attempts)", index, len(items), item.kind, status, len(attempts)
            )
            if status == "failed":
                parts.append(_comment(f"FAILED {item.kind} {index}\n{final['code']}"))
            else:
                context = f"{context}\n\n{final['code']}".strip()
                parts.append(f"-- {item.kind} {index} ({status})\n{final['code']}")
            record = {
                "index": index,
                "kind": item.kind,
                "latex": item.latex,
                "status": status,
                "attempts": attempts,
            }
            records.write(json.dumps(record) + "\n")
            records.flush()
    (out_dir / f"{name}.lean").write_text("\n\n".join(parts) + "\n")
    return counts
