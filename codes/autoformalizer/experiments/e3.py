"""E3 -- case study on recent UnB theses (plan §5, E3).

Usage: ``python experiments/e3.py stageA | report``

Stage A turns each document's Mathpix LaTeX (``data/corpus/<doc_id>/latex.tex``) into one entity
row per numbered definition / lemma / proposition / theorem / corollary (plan §8.2), written to
``data/e3/entities.jsonl`` with the frozen id list ``data/e3_ids.txt``.

* Boundaries: :func:`autoformalizer.latex.parse_mathpix` (header to next header / ``Proof.`` /
  heading; proof to its square).
* Dependency bundle, full-context mode (thesis §5.2.2.2): one DeepSeek call per entity sees the
  document text before it, with every entity tagged ``[[id]]``, and returns the ids the statement
  and the proof use, notation introduced in untagged prose, and the statement's last words (the
  parser's statement runs into the commentary that follows; it is cut there). Calls run in reading
  order, so each prompt extends the previous one and DeepSeek's prefix cache covers most input.
  Explicit "Theorem 1.2.4" references are also extracted by regex and merged in.
* Provenance: the PDF page whose text contains the entity's header.

Raw LLM answers are logged to ``runs/E3/stageA_llm.jsonl``; re-running skips logged entities.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

from e0_smoke import append, read_jsonl, spec
from langchain_core.messages import HumanMessage, SystemMessage

from autoformalizer.latex import MATHPIX_KINDS, Unit, mathpix_header, mathpix_lines, parse_mathpix
from autoformalizer.llm import make_llm

ROOT = Path(__file__).resolve().parents[1]
CORPUS = ROOT / "data/corpus"
OUT = ROOT / "runs/E3"
ENTITIES = ROOT / "data/e3/entities.jsonl"
IDS = ROOT / "data/e3_ids.txt"
DOCS = {  # chosen 2026-11-27 from data/corpus/unb_screening.csv
    "unb-BrunoZabanSilva": "algebra",
    "unb-AryelKathleenDeAraujoSilva": "real_analysis",
}
ABBREV = {
    "definition": "def",
    "lemma": "lem",
    "proposition": "prop",
    "theorem": "thm",
    "corollary": "cor",
}
PRICE = (0.30, 0.006, 1.20)  # $ per 1M uncached input, cached input, output (see e2.py)

SYSTEM = """You prepare formalization units from a mathematics thesis that was converted from \
PDF to LaTeX by OCR. In the DOCUMENT, every numbered definition and result is tagged [[id]]. \
For the TARGET, answer with JSON only:
{"statement_end": "...", "statement_deps": ["id", ...], "proof_deps": ["id", ...], \
"notation": ["...", ...]}
- statement_end: the last 6 to 12 words of the target's statement, copied character for \
character from the TARGET text. The statement is the definition or result itself; text after it \
(commentary, transitions such as "Below we present...", headings, the start of another block) is \
not part of it.
- statement_deps: ids of tagged entities of the DOCUMENT whose definitions or results the \
statement uses, explicitly or implicitly (a defined term or symbol counts).
- proof_deps: the same for the proof (empty if there is no proof).
- notation: symbols or conventions the statement uses that are introduced in untagged prose of \
the DOCUMENT, each as one short sentence giving the definition. Empty if none.
Use only ids that occur in the DOCUMENT. Do not list standard mathematics."""

_REF_RE = re.compile(
    r"\b(Definition|Lemma|Proposition|Theorem|Corollary)s?\s+"
    r"((?:[A-Z]\b|\d+(?:\.\d+)+)(?:\s*(?:,|and|&)\s*(?:[A-Z]\b|\d+(?:\.\d+)+))*)"
)
_CITATION_RE = re.compile(r"\[[^\]\[]*,[^\]\[]*\]")  # "[2, Theorem 1.16]": another document


def entity_id(doc: str, u: Unit) -> str:
    return f"{doc}_{ABBREV[u.kind]}_{u.label.replace('.', '_')}"


def explicit_refs(text: str, ids: dict[tuple[str, str], str]) -> list[str]:
    """Entity ids named in ``text`` ("by Theorem 1.2.4", "Lemmas 2.1.3 and 2.1.4")."""
    found: list[str] = []
    for m in _REF_RE.finditer(_CITATION_RE.sub("", text)):
        for num in re.findall(r"[A-Z]\b|\d+(?:\.\d+)+", m.group(2)):
            ref = ids.get((m.group(1).lower(), num))
            if ref and ref not in found:
                found.append(ref)
    return found


def tagged_lines(doc: str, text: str, units: list[Unit]) -> tuple[list[str], list[int]]:
    """Body lines from the first Notation/Introduction heading, each entity header prefixed with
    its ``[[id]]``, and the line index where each unit starts."""
    lines = mathpix_lines(text)
    starts = [
        i
        for i, line in enumerate(lines)
        if (h := mathpix_header(line.strip())) and h[0] in MATHPIX_KINDS
    ]
    assert len(starts) == len(units), (doc, len(starts), len(units))
    for i, u in zip(starts, units, strict=True):
        lines[i] = f"[[{entity_id(doc, u)}]] {lines[i]}"
    first = next(
        i for i, s in enumerate(lines) if re.match(r"\\section\*\{(Notation|Introduction)", s)
    )
    return lines[first:], [i - first for i in starts]


def pdf_pages(doc: str, units: list[Unit]) -> list[int | None]:
    text = subprocess.run(
        ["pdftotext", str(CORPUS / doc / "source.pdf"), "-"], capture_output=True, text=True
    ).stdout
    pages = text.split("\f")
    found: list[int | None] = []
    for u in units:
        sep = r"\." if u.label.isalpha() else r"\b"  # "Theorem A." in the body, "A:" in the intro
        pat = re.compile(rf"(?m)^\s*{u.kind.capitalize()}\s+{re.escape(u.label)}{sep}")
        found.append(next((n for n, p in enumerate(pages, 1) if pat.search(p)), None))
    return found


def cut_statement(statement: str, end: str) -> str | None:
    """``statement`` up to the last occurrence of ``end``, or None if it is not found.

    Matching ignores everything but alphanumeric tokens (the model may drop ``$$`` or change a
    full stop); the cut then extends to the end of its line and past any open display math or
    environment, so no ``$$`` / ``\\begin`` is left unclosed.
    """
    want = re.findall(r"[A-Za-z0-9]+", end)
    tokens = list(re.finditer(r"[A-Za-z0-9]+", statement))
    words = [t.group() for t in tokens]
    hits = [
        i for i in range(len(words) - len(want) + 1) if want and words[i : i + len(want)] == want
    ]
    if not hits:
        return None
    cut = statement.find("\n", tokens[hits[-1] + len(want) - 1].end())
    cut = len(statement) if cut < 0 else cut
    while cut < len(statement) and (
        statement[:cut].count("$$") % 2
        or statement[:cut].count("\\begin{") > statement[:cut].count("\\end{")
    ):
        nxt = statement.find("\n", cut + 1)
        cut = len(statement) if nxt < 0 else nxt
    return statement[:cut].rstrip()


def parse_json(text: str) -> dict[str, Any]:
    blob = text[text.find("{") : text.rfind("}") + 1]
    return json.loads(blob)


def run_llm(doc: str, lines: list[str], starts: list[int], units: list[Unit]) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    out, lock = OUT / "stageA_llm.jsonl", threading.Lock()
    done = {r["entity_id"] for r in read_jsonl(out)}
    llm = make_llm(spec("deepseek"))
    for start, u in zip(starts, units, strict=True):
        eid = entity_id(doc, u)
        if eid in done:
            continue
        target = u.latex + (f"\n\nPROOF:\n{u.proof}" if u.proof else "")
        prompt = (
            "DOCUMENT (text before the target):\n"
            + "\n".join(lines[:start])
            + f"\n\nTARGET [[{eid}]] ({u.kind}):\n{target}"
        )
        msg = llm.invoke([SystemMessage(SYSTEM), HumanMessage(prompt)])
        usage = dict(msg.usage_metadata or {})
        cached = usage.get("input_token_details", {}).get("cache_read", 0)
        cost = (
            (usage.get("input_tokens", 0) - cached) * PRICE[0]
            + cached * PRICE[1]
            + usage.get("output_tokens", 0) * PRICE[2]
        ) / 1e6
        append(out, {"entity_id": eid, "answer": msg.text, "usage": usage, "cost_usd": cost}, lock)
        print(eid, f"in={usage.get('input_tokens')} cached={cached} ${cost:.4f}", flush=True)


def stage_a() -> None:
    parsed = {d: parse_mathpix((CORPUS / d / "latex.tex").read_text()).units for d in DOCS}
    prepared = {}
    for d, units in parsed.items():
        lines, starts = tagged_lines(d, (CORPUS / d / "latex.tex").read_text(), units)
        prepared[d] = (lines, starts)
    with ThreadPoolExecutor(len(DOCS)) as pool:  # sequential within a document (prefix cache)
        list(pool.map(lambda d: run_llm(d, *prepared[d], parsed[d]), DOCS))

    answers = {r["entity_id"]: r["answer"] for r in read_jsonl(OUT / "stageA_llm.jsonl")}
    rows: list[dict[str, Any]] = []
    for d, units in parsed.items():
        ids = {(u.kind, u.label): entity_id(d, u) for u in units}
        order = [entity_id(d, u) for u in units]
        for u, page in zip(units, pdf_pages(d, units), strict=True):
            eid = entity_id(d, u)
            earlier = set(order[: order.index(eid)])
            try:
                ans = parse_json(answers[eid])
            except (json.JSONDecodeError, KeyError):
                ans = {}
            statement = cut_statement(u.latex, ans.get("statement_end", ""))
            refs_s = explicit_refs(u.latex, ids)
            refs_p = explicit_refs(u.proof or "", ids)

            def keep(xs: list[str], earlier: set[str] = earlier) -> list[str]:
                return [x for x in dict.fromkeys(xs) if x in earlier]

            statement_deps = keep(refs_s + ans.get("statement_deps", []))
            rows.append(
                {
                    "entity_id": eid,
                    "doc_id": d,
                    "source": "mathpix",
                    "area": DOCS[d],
                    "type": u.kind,
                    "statement_tex": statement or u.latex,
                    "proof_tex": u.proof,
                    "depends_on": keep(statement_deps + refs_p + ans.get("proof_deps", [])),
                    "statement_deps": statement_deps,
                    "explicit_refs": keep(refs_s + refs_p),
                    "notation": ans.get("notation", []),
                    "depth": 0,
                    "macros": {},
                    "provenance": {
                        "page": page,
                        "env_label": u.label,
                        "title": u.title,
                        "section": u.section,
                        "statement_cut": statement is not None,
                        "llm_answer_ok": bool(ans),
                    },
                }
            )
    by_id = {r["entity_id"]: r for r in rows}
    for r in rows:  # reading order, dependencies come earlier
        r["depth"] = max((by_id[x]["depth"] + 1 for x in r["depends_on"]), default=0)
    ENTITIES.parent.mkdir(parents=True, exist_ok=True)
    ENTITIES.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
    IDS.write_text("".join(r["entity_id"] + "\n" for r in rows))
    report()


def report() -> None:
    rows = read_jsonl(ENTITIES)
    llm_rows = read_jsonl(OUT / "stageA_llm.jsonl")
    for d in DOCS:
        rs = [r for r in rows if r["doc_id"] == d]
        kinds = {k: sum(r["type"] == k for r in rs) for k in MATHPIX_KINDS}
        print(
            d,
            len(rs),
            kinds,
            f"proofs={sum(bool(r['proof_tex']) for r in rs)}",
            f"cut={sum(r['provenance']['statement_cut'] for r in rs)}",
            f"page={sum(r['provenance']['page'] is not None for r in rs)}",
            f"deps/entity={sum(len(r['depends_on']) for r in rs) / max(len(rs), 1):.1f}",
            f"max depth={max((r['depth'] for r in rs), default=0)}",
        )
    print(f"LLM calls {len(llm_rows)}, ${sum(r['cost_usd'] for r in llm_rows):.3f}")


if __name__ == "__main__":
    {"stageA": stage_a, "report": report}[sys.argv[1]]()
