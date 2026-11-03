"""Run configuration."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path

from arxiv_scraper.api import SearchQuery
from arxiv_scraper.http import MIN_DELAY
from arxiv_scraper.identifiers import ArxivId


@dataclass(frozen=True)
class Settings:
    """Everything that varies between runs.

    ``selection`` says which papers to fetch: a search, or explicit ids.
    """

    selection: SearchQuery | Sequence[ArxivId]
    out_dir: Path
    pdf: bool = True
    source: bool = True
    keep_archives: bool = False
    require_source: bool = False
    enrich: bool = False
    limit: int | None = None
    delay: float = MIN_DELAY
    retries: int = 5
    contact: str | None = None
    resume: bool = True

    def __post_init__(self) -> None:
        if self.delay < MIN_DELAY:
            raise ValueError(f"arXiv asks for at least {MIN_DELAY:g} seconds between requests")
        if self.require_source and not self.source:
            raise ValueError("requiring the source needs the source to be downloaded")

    @property
    def pdf_dir(self) -> Path:
        return self.out_dir / "pdfs"

    @property
    def source_dir(self) -> Path:
        return self.out_dir / "sources"

    @property
    def results_path(self) -> Path:
        return self.out_dir / "papers.jsonl"

    @property
    def csv_path(self) -> Path:
        return self.out_dir / "papers.csv"
