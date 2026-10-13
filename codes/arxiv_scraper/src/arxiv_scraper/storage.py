"""Incremental result storage (JSONL) with CSV export."""

from __future__ import annotations

import csv
import json
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Literal

from arxiv_scraper.models import Paper
from arxiv_scraper.source import SourceFormat

Status = Literal["ok", "no_source", "metadata_only", "error"]

LIST_SEPARATOR = "; "


@dataclass(frozen=True)
class Result:
    """Outcome of processing one paper.

    ``pdf_file`` and ``source_dir`` are relative to the output directory,
    ``main_tex`` to ``source_dir``. ``no_source`` means arXiv has no TeX for
    the paper (``source_format`` tells what it has instead).
    """

    paper: Paper
    status: Status
    pdf_file: str | None = None
    source_dir: str | None = None
    source_format: SourceFormat | None = None
    main_tex: str | None = None
    error: str | None = None

    @property
    def is_final(self) -> bool:
        """Whether the paper was fully processed, as opposed to failed or deferred."""
        return self.status in ("ok", "no_source")

    def to_dict(self) -> dict[str, Any]:
        return {
            **asdict(self.paper),
            "status": self.status,
            "pdf_file": self.pdf_file,
            "source_dir": self.source_dir,
            "source_format": self.source_format,
            "main_tex": self.main_tex,
            "error": self.error,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Result:
        return cls(
            paper=Paper.from_dict(data),
            status=data["status"],
            pdf_file=data.get("pdf_file"),
            source_dir=data.get("source_dir"),
            source_format=data.get("source_format"),
            main_tex=data.get("main_tex"),
            error=data.get("error"),
        )


def _csv_row(record: dict[str, Any]) -> dict[str, Any]:
    """Flatten a record: authors and versions keep only their names and labels."""
    row = dict(record)
    row["authors"] = [author["name"] for author in record["authors"]]
    row["versions"] = [version["version"] for version in record["versions"]]
    return {k: LIST_SEPARATOR.join(v) if isinstance(v, list) else v for k, v in row.items()}


class ResultStore:
    """Append-only JSONL log; when a paper repeats, the last entry wins."""

    def __init__(self, path: Path) -> None:
        self.path = path

    def load(self) -> dict[str, Result]:
        """Latest result per paper, keyed by arXiv id without version."""
        results: dict[str, Result] = {}
        if not self.path.exists():
            return results
        with self.path.open(encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    result = Result.from_dict(json.loads(line))
                    results[result.paper.arxiv_id] = result
        return results

    def append(self, result: Result) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(result.to_dict(), ensure_ascii=False) + "\n")

    def export_csv(self, csv_path: Path) -> None:
        """Write the latest result per paper as CSV (lists joined by ``"; "``).

        The CSV is a convenience view: author affiliations and the details of
        each version are only in the JSONL.
        """
        rows = [_csv_row(r.to_dict()) for r in self.load().values()]
        if not rows:
            return
        csv_path.parent.mkdir(parents=True, exist_ok=True)
        with csv_path.open("w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
