"""Run configuration."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field
from pathlib import Path

from repo_scraper.parser import DEFAULT_COLUMNS
from repo_scraper.render import PageSelection


@dataclass(frozen=True)
class Settings:
    """Everything that varies between runs.

    ``browse_url`` is any DSpace browse listing URL; its ``offset`` parameter
    is managed by the scraper, so ``rpp`` and the collection filter stay yours.
    """

    browse_url: str
    out_dir: Path
    columns: Mapping[str, str] = field(default_factory=lambda: dict(DEFAULT_COLUMNS))
    delay: float = 0.5
    retries: int = 5
    resume: bool = True
    metadata_only: bool = False
    limit: int | None = None
    render: PageSelection | None = None
    dpi: int = 150

    @property
    def pdf_dir(self) -> Path:
        return self.out_dir / "pdfs"

    @property
    def image_dir(self) -> Path:
        return self.out_dir / "images"

    @property
    def results_path(self) -> Path:
        return self.out_dir / "papers.jsonl"

    @property
    def csv_path(self) -> Path:
        return self.out_dir / "papers.csv"
