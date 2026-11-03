"""Parsing and normalisation of arXiv identifiers."""

from __future__ import annotations

import re
from dataclasses import dataclass, replace

# New style (since April 2007): 0704.0001, 2401.12345
_NEW_STYLE = r"\d{4}\.\d{4,5}"
# Old style: math/0501001, hep-th/9901001, math.AG/0601001
_OLD_STYLE = r"[a-z][a-z\-]*(?:\.[A-Z]{2})?/\d{7}"

_ID_RE = re.compile(rf"(?P<base>{_NEW_STYLE}|{_OLD_STYLE})(?:v(?P<version>[1-9]\d*))?")
_PREFIX_RE = re.compile(
    r"^(?:https?://(?:export\.|www\.)?arxiv\.org/(?:abs|pdf|src|e-print)/|arxiv:)",
    re.IGNORECASE,
)


class InvalidArxivId(ValueError):
    """The text is not an arXiv identifier."""


@dataclass(frozen=True)
class ArxivId:
    """An arXiv identifier, optionally pinned to a version.

    ``base`` is the id without version (``2401.12345`` or ``math/0501001``).
    """

    base: str
    version: int | None = None

    @classmethod
    def parse(cls, text: str) -> ArxivId:
        """Parse an id, an ``arXiv:`` reference or an arxiv.org URL.

        Raises:
            InvalidArxivId: ``text`` is none of those.
        """
        candidate = _PREFIX_RE.sub("", text.strip()).removesuffix(".pdf")
        match = _ID_RE.fullmatch(candidate)
        if match is None:
            raise InvalidArxivId(f"Not an arXiv id: {text!r}")
        version = match["version"]
        return cls(match["base"], int(version) if version else None)

    def with_version(self, version: int | None) -> ArxivId:
        return replace(self, version=version)

    @property
    def safe_name(self) -> str:
        """The id as a single path component (``math/0501001v2`` -> ``math_0501001v2``)."""
        return str(self).replace("/", "_")

    def __str__(self) -> str:
        return self.base if self.version is None else f"{self.base}v{self.version}"
