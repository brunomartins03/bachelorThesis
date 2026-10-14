"""Reading a LaTeX project into one string: comments stripped, inputs inlined."""

from __future__ import annotations

import re
from pathlib import Path

_COMMENT = re.compile(r"(?<!\\)%.*$", re.MULTILINE)
_INPUT = re.compile(r"\\(input|include|subfile)\s*\{([^}]+)\}")
_VERBATIM = re.compile(r"\\begin\{(verbatim|lstlisting|comment)\*?\}.*?\\end\{\1\*?\}", re.DOTALL)
FILE_MARK = "\\afsourcefile"
"""Inserted before inlined content so units can report the file they came from."""


def strip_comments(text: str) -> str:
    text = _COMMENT.sub("", text)
    return _VERBATIM.sub("", text)


def resolve(path: Path, *, _seen: frozenset[Path] = frozenset()) -> str:
    """The text of ``path`` with ``\\input``/``\\include``/``\\subfile`` inlined.

    Missing or cyclic inputs are left out. Each inlined part is preceded by
    ``\\afsourcefile{<name>}`` and followed by one naming the including file again.
    """
    path = path.resolve()
    root = path.parent
    text = strip_comments(path.read_text(errors="replace"))
    seen = _seen | {path}

    def inline(match: re.Match[str]) -> str:
        name = match.group(2).strip()
        target = _find(root, name)
        if target is None or target in seen:
            return ""
        inner = resolve(target, _seen=seen)
        if match.group(1) == "subfile":
            inner = document_body(inner)
        rel = target.relative_to(root) if target.is_relative_to(root) else target
        return f"{FILE_MARK}{{{rel}}}\n{inner}\n{FILE_MARK}{{{path.name}}}\n"

    return _INPUT.sub(inline, text)


def _find(root: Path, name: str) -> Path | None:
    for candidate in (root / name, root / f"{name}.tex"):
        if candidate.is_file():
            return candidate.resolve()
    return None


def split_preamble(text: str) -> tuple[str, str]:
    """``(preamble, body)``; with no ``\\begin{document}`` the preamble is empty."""
    begin = text.find("\\begin{document}")
    if begin == -1:
        return "", text
    return text[:begin], document_body(text)


def document_body(text: str) -> str:
    begin = text.find("\\begin{document}")
    if begin == -1:
        return text
    start = begin + len("\\begin{document}")
    end = text.find("\\end{document}", start)
    return text[start : end if end != -1 else len(text)]
