"""Data models."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from arxiv_scraper.identifiers import ArxivId


@dataclass(frozen=True)
class Author:
    name: str
    affiliations: list[str] = field(default_factory=list)


@dataclass(frozen=True)
class Version:
    """One entry of a paper's submission history."""

    version: str
    date: str
    size: str | None = None
    source_type: str | None = None


@dataclass(frozen=True)
class Paper:
    """Metadata of one arXiv paper, at one specific version.

    The fields from ``license`` on are only filled by OAI-PMH enrichment
    (see :mod:`arxiv_scraper.oai`).
    """

    arxiv_id: str
    version: int
    title: str
    abstract: str = ""
    authors: list[Author] = field(default_factory=list)
    published: str | None = None
    updated: str | None = None
    primary_category: str | None = None
    categories: list[str] = field(default_factory=list)
    comment: str | None = None
    journal_ref: str | None = None
    doi: str | None = None
    abs_url: str | None = None
    pdf_url: str | None = None
    license: str | None = None
    msc_class: str | None = None
    acm_class: str | None = None
    report_no: str | None = None
    submitter: str | None = None
    versions: list[Version] = field(default_factory=list)

    @property
    def id(self) -> ArxivId:
        """The versioned identifier, used for download URLs and file names."""
        return ArxivId(self.arxiv_id, self.version)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Paper:
        """Inverse of ``dataclasses.asdict``; unknown keys are ignored."""
        known = {k: v for k, v in data.items() if k in cls.__dataclass_fields__}
        known["authors"] = [Author(**a) for a in known.get("authors") or []]
        known["versions"] = [Version(**v) for v in known.get("versions") or []]
        return cls(**known)
