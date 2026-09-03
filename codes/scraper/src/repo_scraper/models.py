"""Data models."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class Paper:
    """One record from a repository browse listing."""

    url: str
    title: str
    issue_date: str | None = None
    defense_date: str | None = None
    authors: list[str] = field(default_factory=list)
    advisors: list[str] = field(default_factory=list)
    co_advisors: list[str] = field(default_factory=list)


@dataclass(frozen=True)
class PdfLink:
    """A PDF bitstream attached to a record."""

    url: str
    filename: str
