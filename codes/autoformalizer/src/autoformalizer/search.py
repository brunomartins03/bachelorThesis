"""Mathlib search (plan §5 E1, conditions S2a/S2b): Loogle and LeanSearch, cached and filtered.

* Loogle (https://loogle.lean-lang.org): structured queries -- a constant (``Real.sqrt``), a
  name fragment (``"differ"``), a type pattern (``_ * (_ ^ _)``), or ``|- conclusion``.
* LeanSearch (https://leansearch.net): natural-language semantic search.

Both public services index a *newer* Mathlib than the pinned one, so every hit is checked with
``#check`` on the local Lean environment and dropped if the name does not exist there; the count
of dropped hits is reported. Raw responses are cached on disk (one JSON file per query), which
makes reruns reproducible and free.
"""

from __future__ import annotations

import hashlib
import json
import os
import threading
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from autoformalizer.lean import LeanChecker

LOOGLE_URL = "https://loogle.lean-lang.org/json"
LEANSEARCH_URL = "https://leansearch.net/search"
USER_AGENT = "autoformalizer-research"
DOC_CHARS = 300


@dataclass(frozen=True)
class Hit:
    name: str
    statement: str  # "name binders : type", as shown to the model
    doc: str
    source: str  # "loogle" | "leansearch"

    def render(self) -> str:
        doc = " ".join(self.doc.split())
        doc = doc[:DOC_CHARS] + ("..." if len(doc) > DOC_CHARS else "")
        return self.statement + (f"\n  -- {doc}" if doc else "")


@dataclass
class SearchResult:
    query: str
    source: str
    hits: list[Hit] = field(default_factory=list)
    dropped: int = 0  # hits whose name does not exist in the pinned Mathlib
    error: str = ""

    def render(self) -> str:
        if self.error:
            return f"{self.source} error: {self.error}"
        if not self.hits:
            return f"{self.source}: no results."
        return "\n".join(h.render() for h in self.hits)

    def to_dict(self) -> dict[str, Any]:
        return {
            "query": self.query,
            "source": self.source,
            "names": [h.name for h in self.hits],
            "dropped": self.dropped,
            "error": self.error,
        }


def _fetch(url: str, payload: dict[str, Any] | None = None, timeout: float = 30.0) -> Any:
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(
        url,
        data=data,
        headers={"User-Agent": USER_AGENT, "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.load(resp)


def parse_loogle(raw: dict[str, Any]) -> tuple[list[Hit], str]:
    if "error" in raw:
        return [], str(raw["error"])
    return [
        Hit(h["name"], h["name"] + h.get("type", ""), h.get("doc") or "", "loogle")
        for h in raw.get("hits", [])
    ], ""


def parse_leansearch(raw: list[list[dict[str, Any]]]) -> tuple[list[Hit], str]:
    hits = []
    for item in raw[0] if raw else []:
        r = item["result"]
        name = ".".join(r["name"])
        doc = r.get("docstring") or r.get("informal_description") or ""
        hits.append(Hit(name, f"{name} : {r.get('type', '')}", doc, "leansearch"))
    return hits, ""


class MathlibSearch:
    """Loogle + LeanSearch with a disk cache and a ``#check`` filter against ``checker``."""

    def __init__(self, checker: LeanChecker, cache_dir: Path, limit: int = 8) -> None:
        self.checker = checker
        self.cache_dir = cache_dir
        self.limit = limit
        self._exists: dict[str, bool] = {}
        self._lock = threading.Lock()  # one Lean check at a time; guards ``_exists``

    def loogle(self, query: str) -> SearchResult:
        return self._search("loogle", query)

    def leansearch(self, query: str) -> SearchResult:
        return self._search("leansearch", query)

    def _search(self, source: str, query: str) -> SearchResult:
        query = query.strip()
        try:
            raw = self._cached(source, query)
        except Exception as exc:  # network / HTTP / JSON errors go back to the caller as text
            return SearchResult(query, source, error=f"request failed ({type(exc).__name__})")
        hits, error = parse_loogle(raw) if source == "loogle" else parse_leansearch(raw)
        if error:
            return SearchResult(query, source, error=error)
        hits = hits[: 2 * self.limit]
        try:
            valid = self._filter([h.name for h in hits])
        except TimeoutError:
            return SearchResult(query, source, error="Lean timed out checking the hits")
        kept = [h for h in hits if h.name in valid]
        return SearchResult(query, source, kept[: self.limit], len(hits) - len(kept))

    def _cached(self, source: str, query: str) -> Any:
        """The raw response. LeanSearch is asked for ``2 * limit`` hits to leave room for drops."""
        n = 2 * self.limit
        key = hashlib.sha256(json.dumps([source, query, n]).encode()).hexdigest()[:24]
        path = self.cache_dir / source / f"{key}.json"
        if path.exists():
            return json.loads(path.read_text())["response"]
        if source == "loogle":
            raw = _fetch(f"{LOOGLE_URL}?{urllib.parse.urlencode({'q': query})}")
        else:
            raw = _fetch(LEANSEARCH_URL, {"query": [query], "num_results": n})
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_suffix(f".{os.getpid()}.{threading.get_ident()}.tmp")
        tmp.write_text(json.dumps({"query": query, "n": n, "response": raw}, ensure_ascii=False))
        tmp.replace(path)
        return raw

    def _filter(self, names: list[str]) -> set[str]:
        with self._lock:
            new = sorted({n for n in names if n not in self._exists})
            if new:
                ok = self.checker.existing(new)
                self._exists.update({n: n in ok for n in new})
            return {n for n in names if self._exists[n]}
