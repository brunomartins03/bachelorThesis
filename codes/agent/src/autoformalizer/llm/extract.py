"""Pulling Lean code and JSON out of free-form model output."""

from __future__ import annotations

import json
import re
from typing import Any

_THINK = re.compile(r"<think>.*?(</think>|$)", re.DOTALL)
_FENCE = re.compile(r"```[ \t]*([A-Za-z0-9_+-]*)[^\n]*\n(.*?)(?:```|$)", re.DOTALL)
_IMPORT = re.compile(r"^\s*import\s+\S.*$", re.MULTILINE)


def strip_thinking(text: str) -> str:
    return _THINK.sub("", text)


def extract_lean(text: str) -> str:
    """The Lean code in a reply: the last ```lean block, else any block, else the text.

    ``import`` lines are dropped: the Lean service already provides the header.
    """
    text = strip_thinking(text)
    blocks = _FENCE.findall(text)
    lean = [body for lang, body in blocks if lang.lower() in ("lean", "lean4")]
    if lean:
        code = lean[-1]
    elif blocks:
        code = blocks[-1][1]
    else:
        code = text
    code = _IMPORT.sub("", code)
    return code.strip()


_LATEX_BACKSLASH = re.compile(r"\\(?=[A-Za-z]{2,})|\\(?![\"\\/bfnrtu])")


def extract_json(text: str) -> dict[str, Any] | None:
    """The first JSON object in a reply (fenced or bare), or ``None``.

    LaTeX inside strings (``"$n \\in \\mathbb{N}$"``) is invalid JSON; when strict
    parsing finds nothing, backslashes that start LaTeX commands are escaped and
    parsing is retried.
    """
    text = strip_thinking(text)
    return _first_object(text) or _first_object(_LATEX_BACKSLASH.sub(r"\\\\", text))


def _first_object(text: str) -> dict[str, Any] | None:
    candidates = [body for _, body in _FENCE.findall(text)] + [text]
    for candidate in candidates:
        start = candidate.find("{")
        while start != -1:
            try:
                obj, _ = json.JSONDecoder().raw_decode(candidate, start)
            except json.JSONDecodeError:
                start = candidate.find("{", start + 1)
                continue
            if isinstance(obj, dict):
                return obj
            start = candidate.find("{", start + 1)
    return None
