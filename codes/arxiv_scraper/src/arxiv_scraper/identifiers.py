from __future__ import annotations

import re
from dataclasses import dataclass, replace

_NEW_STYLE = r"\d{4}\.\d{4,5}"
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
    base: str
    version: int | None = None

    @classmethod
    def parse(cls, text: str) -> ArxivId:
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
        return str(self).replace("/", "_")

    def __str__(self) -> str:
        return self.base if self.version is None else f"{self.base}v{self.version}"
