"""Formalizing the papers downloaded by ``arxiv_scraper``, resumably."""

from __future__ import annotations

import json
import traceback
from collections.abc import Iterator
from pathlib import Path
from typing import Any

from autoformalizer.api import Progress, formalize_file, resume
from autoformalizer.config import Settings


def papers(scraper_dir: Path) -> Iterator[tuple[str, Path]]:
    """``(paper key, main .tex path)`` for every paper with a usable LaTeX source.

    The scraper's log is append-only, so the last record of a paper wins.
    """
    latest: dict[str, dict[str, Any]] = {}
    with (scraper_dir / "papers.jsonl").open() as f:
        for line in f:
            if line.strip():
                record = json.loads(line)
                latest[record.get("source_dir") or record["arxiv_id"]] = record
    for record in latest.values():
        if record.get("status") != "ok" or not record.get("main_tex"):
            continue
        main = scraper_dir / record["source_dir"] / record["main_tex"]
        if main.is_file():
            yield Path(record["source_dir"]).name, main


def run_batch(
    scraper_dir: Path,
    settings: Settings,
    out_dir: Path | None = None,
    limit: int | None = None,
    progress: Progress | None = None,
) -> dict[str, int]:
    """Run every paper not yet finished; return counts by outcome for this call."""
    out_dir = out_dir or settings.output_dir / f"batch-{scraper_dir.resolve().name}"
    out_dir.mkdir(parents=True, exist_ok=True)
    log = out_dir / "batch.jsonl"
    finished = set()
    if log.exists():
        for line in log.read_text().splitlines():
            logged = json.loads(line)
            if logged["status"] == "done":
                finished.add(logged["paper"])

    counts = {"done": 0, "error": 0, "skipped": 0}
    started = 0
    for key, main in papers(scraper_dir):
        if key in finished:
            counts["skipped"] += 1
            continue
        if limit is not None and started >= limit:
            break
        started += 1
        run_dir = out_dir / key
        say = (lambda m, k=key: progress(f"[{k}] {m}")) if progress else None
        entry: dict[str, Any] = {"paper": key, "source": str(main), "run_dir": str(run_dir)}
        try:
            if (run_dir / "settings.json").exists():
                result = resume(run_dir, say)
            else:
                result = formalize_file(main, settings, run_dir, say)
            report = result.report
            entry |= {"status": "done"} | {
                k: report[k] for k in ("units", "accepted", "failed", "skipped", "final_ok")
            }
        except Exception as e:  # one bad paper must not stop the batch
            entry |= {"status": "error", "error": f"{type(e).__name__}: {e}"}
            (out_dir / f"{key}.error.txt").write_text(traceback.format_exc())
        counts[entry["status"]] += 1
        with log.open("a") as f:
            f.write(json.dumps(entry) + "\n")
    return counts
