from __future__ import annotations

import csv
import json
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Literal

from repo_scraper.models import Paper

Status = Literal["ok", "no_pdf", "metadata_only", "error"]

LIST_SEPARATOR = "; "


@dataclass(frozen=True)
class Result:
    paper: Paper
    status: Status
    files: list[str] = field(default_factory=list)
    error: str | None = None

    @property
    def is_final(self) -> bool:
        return self.status in ("ok", "no_pdf")

    def to_dict(self) -> dict[str, object]:
        return {
            **asdict(self.paper),
            "status": self.status,
            "files": self.files,
            "error": self.error,
        }

    @classmethod
    def from_dict(cls, data: dict[str, object]) -> Result:
        paper_fields = Paper.__dataclass_fields__.keys()
        paper = Paper(**{k: v for k, v in data.items() if k in paper_fields})  # type: ignore[arg-type]
        return cls(
            paper=paper,
            status=data["status"],  # type: ignore[arg-type]
            files=list(data.get("files") or []),  # type: ignore[call-overload]
            error=data.get("error"),  # type: ignore[arg-type]
        )


class ResultStore:
    def __init__(self, path: Path) -> None:
        self.path = path

    def load(self) -> dict[str, Result]:
        results: dict[str, Result] = {}
        if not self.path.exists():
            return results
        with self.path.open(encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    result = Result.from_dict(json.loads(line))
                    results[result.paper.url] = result
        return results

    def append(self, result: Result) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(result.to_dict(), ensure_ascii=False) + "\n")

    def export_csv(self, csv_path: Path) -> None:
        rows = [r.to_dict() for r in self.load().values()]
        if not rows:
            return
        csv_path.parent.mkdir(parents=True, exist_ok=True)
        with csv_path.open("w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0]))
            writer.writeheader()
            for row in rows:
                writer.writerow(
                    {
                        k: LIST_SEPARATOR.join(v) if isinstance(v, list) else v
                        for k, v in row.items()
                    }
                )
