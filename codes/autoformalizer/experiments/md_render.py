"""Markdown helpers shared by the experiments' ``to_markdown.py`` scripts.

Everything here only formats values it is given; nothing is computed. Model and compiler text is
always put in fenced blocks, so it is shown exactly as generated.
"""

from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path
from typing import Any


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    with path.open(encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def fence(text: str, lang: str = "") -> str:
    """A code block whose fence is longer than any backtick run inside ``text``."""
    longest = max((len(m) for m in re.findall(r"`+", text)), default=0)
    ticks = "`" * max(3, longest + 1)
    return f"{ticks}{lang}\n{text.rstrip()}\n{ticks}"


def details(summary: str, body: str) -> str:
    return f"<details>\n<summary>{summary}</summary>\n\n{body}\n\n</details>"


def cell(text: Any) -> str:
    s = "" if text is None else str(text)
    return s.replace("|", "\\|").replace("\n", "<br>")


def mark(v: bool | None, judged: bool = True) -> str:
    """✔ / ✘; for a judge: ? = output not parsable, · = not judged (did not compile)."""
    if not judged:
        return "·"
    return "?" if v is None else "✔" if v else "✘"


def attempts_section(attempts: list[dict[str, Any]], heading: str = "###") -> list[str]:
    """The ``run_unit`` attempt history: a summary table, then each attempt's code, the compiler
    feedback sent back to the model and its searches, in collapsed blocks."""
    if not attempts:
        return []
    out = [
        f"{heading} Attempts",
        "",
        "| # | compiles | uses sorry | timed out | errors (first line; full text below) "
        "| searches |",
        "|---|---|---|---|---|---|",
    ]
    for i, a in enumerate(attempts, 1):
        errs = Counter(m.strip().splitlines()[0] if m.strip() else m for m in a["errors"])
        err = "; ".join(f"{m} ×{k}" if k > 1 else m for m, k in errs.items())
        out.append(
            f"| {i} | {mark(a['compiles'])} | {mark(a['uses_sorry'])} | "
            f"{mark(a['timed_out'])} | {cell(err) or '—'} | {len(a['searches'])} |"
        )
    out.append("")
    for i, a in enumerate(attempts, 1):
        body = [fence(a["code"] or "(empty)", "lean")]
        if a["feedback"]:
            body += ["", "Compiler feedback sent back to the model:", "", fence(a["feedback"])]
        for s in a["searches"]:
            hits = ", ".join(f"`{n}`" for n in s["names"]) or "(no hits)"
            line = f"- {s['source']} `{s['query']}` → {hits}"
            if s["dropped"]:
                line += f" (dropped {s['dropped']})"
            if s["error"]:
                line += f" · error: {s['error']}"
            body.append(line if body[-1].startswith("- ") else "\n" + line)
        out += [details(f"attempt {i}", "\n".join(body)), ""]
    return out
