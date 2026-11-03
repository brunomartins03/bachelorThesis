"""Benchmark runner.

Items are JSON lines::

    {"id": "e1", "level": "expression", "latex": "..."}
    {"id": "s1", "level": "statement",  "latex": "..."}
    {"id": "p1", "level": "proof",      "latex": "...", "proof": "..."}
    {"id": "d1", "level": "document",   "path": "documents/notes.tex"}   # relative to the JSONL

Records are appended to ``results.jsonl`` as they finish, so an interrupted run resumes where it
stopped; ``summary.json`` aggregates them per level.
"""

from __future__ import annotations

import json
import time
from collections import defaultdict
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from langchain_core.language_models import BaseChatModel

from autoformalizer.graph import build_document_graph, build_unit_graph, run_document, run_unit
from autoformalizer.latex import load_document
from autoformalizer.lean import LeanChecker
from autoformalizer.prompts import Task

STATUSES = ("success", "partial", "failed", "error")


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def run_benchmark(
    items_path: Path,
    out_dir: Path,
    llm: BaseChatModel,
    checker: LeanChecker,
    *,
    llm_label: str,
    max_attempts: int = 3,
    prove: bool = False,
    log: Any = print,
) -> dict[str, Any]:
    out_dir.mkdir(parents=True, exist_ok=True)
    results_path = out_dir / "results.jsonl"
    done = {r["id"] for r in read_jsonl(results_path)}
    unit_graph = build_unit_graph(llm, checker)
    doc_graph = None

    for item in read_jsonl(items_path):
        if item["id"] in done:
            continue
        start = time.monotonic()
        if item["level"] == "document":
            doc_graph = doc_graph or build_document_graph(llm, checker)
            document = load_document(items_path.parent / item["path"])
            out = run_document(doc_graph, document, max_attempts, item.get("prove", prove))
            (out_dir / f"{item['id']}.lean").write_text(out["lean_file"])
            record: dict[str, Any] = {
                "id": item["id"],
                "level": "document",
                "units": out["results"],
                "final_check": out["final_check"],
            }
            counts = _counts(out["results"])
            status = f"{counts['success']}/{len(out['results'])} units"
        else:
            task = Task(
                latex=item["latex"],
                level=item["level"],
                kind=item.get("kind", ""),
                proof=item.get("proof"),
            )
            record = {"id": item["id"], **run_unit(unit_graph, task, max_attempts)}
            status = f"{record['status']} after {len(record['attempts'])} attempt(s)"
        record["seconds"] = round(time.monotonic() - start, 1)
        with results_path.open("a") as f:
            f.write(json.dumps(record, ensure_ascii=False) + "\n")
        log(f"{item['id']:>12} [{item['level']}] {status} ({record['seconds']}s)")

    summary = {
        "llm": llm_label,
        "max_attempts": max_attempts,
        "prove": prove,
        "items": str(items_path),
        "finished": datetime.now(UTC).isoformat(timespec="seconds"),
        "levels": summarize(read_jsonl(results_path)),
    }
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    return summary


def _counts(records: list[dict[str, Any]]) -> dict[str, int]:
    counts: dict[str, int] = dict.fromkeys(STATUSES, 0)
    for r in records:
        counts[r["status"]] += 1
    return counts


def summarize(records: list[dict[str, Any]]) -> dict[str, dict[str, Any]]:
    """Metrics per level; units inside documents are grouped as ``document/<level>``."""
    groups: dict[str, list[dict[str, Any]]] = defaultdict(list)
    documents = []
    for r in records:
        if r["level"] == "document":
            documents.append(r)
            for unit in r["units"]:
                groups[f"document/{unit['level']}"].append(unit)
        else:
            groups[r["level"]].append(r)

    summary: dict[str, dict[str, Any]] = {}
    for level, rs in sorted(groups.items()):
        n = len(rs)
        attempts = [a for r in rs for a in r["attempts"]]
        summary[level] = {
            "n": n,
            **_counts(rs),
            "success_rate": round(sum(r["status"] == "success" for r in rs) / n, 3),
            "success_at_1": round(
                sum(r["status"] == "success" and len(r["attempts"]) == 1 for r in rs) / n, 3
            ),
            "compile_rate": round(sum(r["status"] in ("success", "partial") for r in rs) / n, 3),
            "mean_attempts": round(len(attempts) / n, 2),
            "llm_seconds": round(sum(a["llm_seconds"] for a in attempts), 1),
            "lean_seconds": round(sum(a["lean_seconds"] for a in attempts), 1),
        }
    if documents:
        summary["document"] = {
            "n": len(documents),
            "units": sum(len(d["units"]) for d in documents),
            "final_file_compiles": sum(bool(d["final_check"]["compiles"]) for d in documents),
        }
    return summary
