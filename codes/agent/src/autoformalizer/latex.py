"""Split a LaTeX document into the statements to formalize."""

from __future__ import annotations

import re
from dataclasses import dataclass

_KINDS = {
    "definition": "definition",
    "defn": "definition",
    "def": "definition",
    "lemma": "lemma",
    "lem": "lemma",
    "proposition": "proposition",
    "prop": "proposition",
    "theorem": "theorem",
    "thm": "theorem",
    "corollary": "corollary",
    "cor": "corollary",
}

# A theorem-like environment, together with the proof that directly follows it.
_ITEM = re.compile(
    r"\\begin\{(?P<env>" + "|".join(_KINDS) + r")\*?\}.*?\\end\{(?P=env)\*?\}"
    r"(?:\s*\\begin\{proof\}.*?\\end\{proof\})?",
    re.DOTALL,
)


@dataclass(frozen=True)
class Item:
    kind: str
    latex: str


def split_items(text: str) -> list[Item]:
    """Return the theorem-like environments of ``text`` in document order.

    Text without any such environment is treated as a single snippet.
    """
    items = [Item(_KINDS[m["env"]], m[0].strip()) for m in _ITEM.finditer(text)]
    if items or not text.strip():
        return items
    return [Item("snippet", text.strip())]
