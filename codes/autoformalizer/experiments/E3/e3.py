"""E3 -- case study on recent UnB theses and arXiv papers (plan §5, E3).

Usage (from experiments/E3/): ``python e3.py stageA | report | statements [DOC_ID ...]
| proofs [DOC_ID ...] | judge backtrans|critic [NAME] | judge_report [NAME] | finish | reassemble
| gap [N] | flags | statements_report | proofs_report``

Stage A turns each document into one entity row per definition / lemma / proposition / theorem /
corollary (plan §8.2), written to ``data/e3/entities.jsonl`` with the frozen id list
``data/e3_ids.txt``. Documents (:data:`DOCS`): UnB theses as Mathpix LaTeX
(``data/corpus/<doc_id>/latex.tex``) and arXiv papers as their own LaTeX source
(``data/corpus/arxiv/<area>/sources/``, from ``arxiv_scraper``).

* Boundaries: :func:`autoformalizer.latex.parse_mathpix` for Mathpix (header to next header /
  ``Proof.`` / heading; proof to its square), :func:`autoformalizer.latex.parse_document` for
  LaTeX sources (the environments themselves; claims and facts are dropped). arXiv entity ids
  number the kept environments in reading order (printed numbers are unknown without TeX).
* Dependency bundle, full-context mode (thesis §5.2.2.2): one DeepSeek call per entity sees the
  document text before it, with every entity tagged ``[[id]]``, and returns the ids the statement
  and the proof use, notation introduced in untagged prose, and the statement's last words (the
  parser's statement runs into the commentary that follows; it is cut there). Calls run in reading
  order, so each prompt extends the previous one and DeepSeek's prefix cache covers most input.
  Explicit references ("Theorem 1.2.4" in Mathpix text, ``\\ref{label}`` in LaTeX) are also
  extracted and merged in. For LaTeX sources the statement needs no cut and the preamble's
  macros precede the document text.
* Provenance: the PDF page whose text contains the entity's header (Mathpix) or the first words
  of its statement, up to 40 characters apart (LaTeX; None when math-only).

Raw LLM answers are logged to ``runs/stageA_llm.jsonl``; re-running skips logged entities.

Stage B, statements (``statements``): every entity is formalized by DeepSeek with E1's S3b setup
(compile-repair loop, N = 8; agentic ``loogle``/``leansearch``, 8 searches; dependency bundle =
the LaTeX of its ``statement_deps`` plus the prose notation). Definitions are formalized as
definitions, results as theorems with ``sorry``. Documents run in reading order (dependencies
always come earlier) with a context file: the Lean code of every earlier accepted unit, tagged
``-- [entity_id]``, is in scope and shown to the model (plan §2.3; H4). Results go to
``runs/statements_deepseek.jsonl``; a restart resumes and rebuilds the context from it.
Cost is priced from tokens with all input uncached (an upper bound, as in E2).

Mathlib-gap tag (``gap``; plan §5 E3, a stratification variable only): per entity, LeanSearch on
the statement (hits filtered by ``#check`` on the pinned Mathlib) and one DeepSeek call asking
whether the concept/result is already in Mathlib, buildable from Mathlib, or needs theory missing
from Mathlib. Output: ``runs/mathlib_gap.jsonl``.

Judging the statements (``judge``; plan §4): ``backtrans`` = Claude Haiku back-translation
(plan §4.2 prompt, as in E1), ``critic`` = CriticLeanGPT served by the local vLLM; pass the run
name: ``critic_32b`` (INT8 32B, headline) or ``critic_8b_bf16`` (``critic_8b`` is the superseded
FP8 8B run). Each statement's own code is judged; earlier declarations it
uses appear by name only. Output: ``runs/<judge>_statements.jsonl``.

Stage B, proofs (``proofs``; user decision 2026-11-27: have-skeleton, $8 cap): for every result
with an informal proof whose statement compiled, the statement is fixed and the model writes a
``have``-skeleton following the informal proof (N = 8, search as above); each ``sorry`` of it
becomes a standalone goal via ``extract_goal`` and is proved alone (N = 4, 4 searches; no new
goal once the entity has cost $0.12 -- budget decision, see ``GOAL_ATTEMPTS``); the proven goals
are assembled and checked with ``#print axioms`` (:mod:`autoformalizer.skeleton`). The context is
the statement phase's context file (earlier results as ``sorry`` stubs, usable as lemmas).
Outcomes (plan §5 E3): Full Success (sorry-free, standard axioms, every transitive dependency is
a definition or itself proved), Dependency-Compromised (no ``sorry`` of its own, but it uses an
earlier result that is a ``sorry`` stub -- ``sorryAx`` in its axioms -- or some dependency is not
proved),
Partial Structural (skeleton compiles, some goal open), else the skeleton's last error class
(syntactic / semantic_type / unsolved_goals / timeout). Results go to
``runs/proofs_deepseek.jsonl``; no unit starts once $16 is spent (documents interleaved).

Paths: ``runs/`` is experiments/E3/runs; ``data/`` is codes/autoformalizer/data.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
import threading
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor
from itertools import zip_longest
from pathlib import Path
from typing import Any, NamedTuple

from langchain_core.messages import HumanMessage, SystemMessage

# e0_smoke and E1/ live one level up, in experiments/
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from e0_smoke import append, read_jsonl, spec  # noqa: E402
from E1.e1 import CACHE, MAX_DEP_CHARS, N_ATTEMPTS, TOP_K, LockedServer, haiku  # noqa: E402

from autoformalizer.flags import (
    VACUOUS_TACTICS,
    axiom_flag,
    dep_ref_rate,
    trivial_tactic,
    vacuous_tactic,
)
from autoformalizer.graph import build_unit_graph, run_unit
from autoformalizer.judge import back_translate, critic
from autoformalizer.latex import (
    MATHPIX_KINDS,
    Unit,
    load_document,
    mathpix_header,
    mathpix_lines,
    parse_mathpix,
)
from autoformalizer.lean import CheckResult, Diagnostic, LeanServer
from autoformalizer.llm import make_llm
from autoformalizer.prompts import Task
from autoformalizer.search import MathlibSearch
from autoformalizer.skeleton import (
    STANDARD_AXIOMS,
    FixedTargetChecker,
    assemble,
    axioms,
    error_class,
    extracted_goals,
    mark_goals,
    split_skeleton,
    split_target,
)

HERE = Path(__file__).resolve().parent  # experiments/E3
ROOT = HERE.parents[1]  # codes/autoformalizer
CORPUS = ROOT / "data/corpus"
OUT = HERE / "runs"
ENTITIES = ROOT / "data/e3/entities.jsonl"
IDS = ROOT / "data/e3_ids.txt"


class Doc(NamedTuple):
    area: str
    tex: Path
    pdf: Path
    source: str  # "mathpix" | "arxiv_latex"


def _unb(name: str, area: str) -> Doc:
    return Doc(area, CORPUS / name / "latex.tex", CORPUS / name / "source.pdf", "mathpix")


def _arxiv(arxiv_id: str, area: str, main: str) -> Doc:
    base = CORPUS / "arxiv" / area
    return Doc(
        area, base / f"sources/{arxiv_id}v1/{main}", base / f"pdfs/{arxiv_id}v1.pdf", "arxiv_latex"
    )


# UnB theses chosen 2026-11-27 from data/corpus/unb_screening.csv; arXiv papers chosen the same
# day (one per area, Mathlib-friendly topics) from the 30 sources in data/corpus/arxiv.
DOCS = {
    "unb-BrunoZabanSilva": _unb("unb-BrunoZabanSilva", "algebra"),
    "unb-AryelKathleenDeAraujoSilva": _unb("unb-AryelKathleenDeAraujoSilva", "real_analysis"),
    "arx2611.14162": _arxiv("2611.14162", "number_theory", "PB-2q-2_arX1v.tex"),
    "arx2611.13357": _arxiv("2611.13357", "algebra", "main.tex"),
    "arx2611.12688": _arxiv("2611.12688", "real_analysis", "main.tex"),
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
SYSTEM_LATEX = SYSTEM.replace(
    "a mathematics thesis that was converted from PDF to LaTeX by OCR",
    "a mathematics paper given as its LaTeX source (MACROS are the preamble's definitions)",
)

_REF_RE = re.compile(
    r"\b(Definition|Lemma|Proposition|Theorem|Corollary)s?\s+"
    r"((?:[A-Z]\b|\d+(?:\.\d+)+)(?:\s*(?:,|and|&)\s*(?:[A-Z]\b|\d+(?:\.\d+)+))*)"
)
_CITATION_RE = re.compile(r"\[[^\]\[]*,[^\]\[]*\]")  # "[2, Theorem 1.16]": another document
_TEX_REF_RE = re.compile(r"\\(?:[cC]|auto|eq|name)?ref\*?\{([^}]*)\}")


def entity_id(doc: str, u: Unit) -> str:
    return f"{doc}_{ABBREV[u.kind]}_{(u.label or '').replace('.', '_')}"


def tex_refs(text: str, labels: dict[str, str]) -> list[str]:
    """Entity ids whose ``\\label`` is referenced in ``text`` (``\\ref``, ``\\cref{a,b}``, ...)."""
    found = [
        labels.get(x.strip()) for m in _TEX_REF_RE.finditer(text) for x in m.group(1).split(",")
    ]
    return [x for x in dict.fromkeys(found) if x]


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


def pdf_pages(doc: Doc, units: list[Unit]) -> list[int | None]:
    text = subprocess.run(["pdftotext", str(doc.pdf), "-"], capture_output=True, text=True).stdout
    pages = text.split("\f")
    found: list[int | None] = []
    for u in units:
        if doc.source == "mathpix":
            label = u.label or ""
            sep = r"\." if label.isalpha() else r"\b"  # "Theorem A." in the body, "A:" in the intro
            pat = re.compile(rf"(?m)^\s*{u.kind.capitalize()}\s+{re.escape(label)}{sep}")
        else:  # the statement's first plain words
            prose = re.sub(r"\$[^$]*\$|\\\[.*?\\\]|\\\(.*?\\\)", " ", u.latex, flags=re.S)
            prose = re.sub(r"\\(?:begin|end)\{[^}]*\}|\\[A-Za-z]+", " ", prose)
            words = re.findall(r"[A-Za-z]{2,}", prose)[:6]
            if len(words) < 4:
                found.append(None)
                continue
            pat = re.compile(r"[\s\S]{0,40}?".join(words))  # math sits between words
        last = next((n for n in reversed(found) if n is not None), 1)  # reading order
        hit = (n for n, page in enumerate(pages[last - 1 :], last) if pat.search(page))
        found.append(next(hit, None))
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


class Prepared(NamedTuple):
    units: list[Unit]
    eids: list[str]
    prefixes: list[str]  # tagged document text before each unit
    macros: str
    refs: Callable[[str], list[str]]  # explicit references in a text -> entity ids


def prepare(d: str, doc: Doc) -> Prepared:
    if doc.source == "mathpix":
        text = doc.tex.read_text()
        units = parse_mathpix(text).units
        lines, starts = tagged_lines(d, text, units)
        eids = [entity_id(d, u) for u in units]
        ids = {(u.kind, u.label or ""): e for u, e in zip(units, eids, strict=True)}
        prefixes = ["\n".join(lines[:start]) for start in starts]
        return Prepared(units, eids, prefixes, "", lambda t: explicit_refs(t, ids))
    parsed = load_document(doc.tex)
    units = [u for u in parsed.units if u.kind in MATHPIX_KINDS]
    eids = [f"{d}_{ABBREV[u.kind]}_{k}" for k, u in enumerate(units, 1)]
    pieces, offsets, pos = [], [], 0
    for u, e in zip(units, eids, strict=True):
        pieces.append(parsed.body[pos : u.start])
        offsets.append(sum(map(len, pieces)))
        pieces.append(f"[[{e}]] ")
        pos = u.start
    tagged = "".join(pieces) + parsed.body[pos:]
    labels = {u.label: e for u, e in zip(units, eids, strict=True) if u.label}
    prefixes = [tagged[:o] for o in offsets]
    return Prepared(units, eids, prefixes, parsed.macros, lambda t: tex_refs(t, labels))


def run_llm(doc: Doc, prep: Prepared) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    out, lock = OUT / "stageA_llm.jsonl", threading.Lock()
    done = {r["entity_id"] for r in read_jsonl(out)}
    llm = make_llm(spec("deepseek"))
    system = SYSTEM if doc.source == "mathpix" else SYSTEM_LATEX
    for prefix, u, eid in zip(prep.prefixes, prep.units, prep.eids, strict=True):
        if eid in done:
            continue
        target = u.latex + (f"\n\nPROOF:\n{u.proof}" if u.proof else "")
        prompt = (
            (f"MACROS:\n{prep.macros}\n\n" if prep.macros else "")
            + "DOCUMENT (text before the target):\n"
            + prefix
            + f"\n\nTARGET [[{eid}]] ({u.kind}):\n{target}"
        )
        msg = llm.invoke([SystemMessage(system), HumanMessage(prompt)])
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
    prepared = {d: prepare(d, doc) for d, doc in DOCS.items()}
    with ThreadPoolExecutor(len(DOCS)) as pool:  # sequential within a document (prefix cache)
        list(pool.map(lambda d: run_llm(DOCS[d], prepared[d]), DOCS))

    answers = {r["entity_id"]: r["answer"] for r in read_jsonl(OUT / "stageA_llm.jsonl")}
    rows: list[dict[str, Any]] = []
    for d, prep in prepared.items():
        doc = DOCS[d]
        pages = pdf_pages(doc, prep.units)
        for k, (u, eid, page) in enumerate(zip(prep.units, prep.eids, pages, strict=True)):
            earlier = set(prep.eids[:k])
            try:
                ans = parse_json(answers[eid])
            except (json.JSONDecodeError, KeyError):
                ans = {}
            statement = (
                cut_statement(u.latex, ans.get("statement_end", ""))
                if doc.source == "mathpix"
                else u.latex
            )
            refs_s, refs_p = prep.refs(u.latex), prep.refs(u.proof or "")

            def keep(xs: list[str], earlier: set[str] = earlier) -> list[str]:
                return [x for x in dict.fromkeys(xs) if x in earlier]

            statement_deps = keep(refs_s + ans.get("statement_deps", []))
            rows.append(
                {
                    "entity_id": eid,
                    "doc_id": d,
                    "source": doc.source,
                    "area": doc.area,
                    "type": u.kind,
                    "statement_tex": statement or u.latex,
                    "proof_tex": u.proof,
                    "depends_on": keep(statement_deps + refs_p + ans.get("proof_deps", [])),
                    "statement_deps": statement_deps,
                    "explicit_refs": keep(refs_s + refs_p),
                    "notation": ans.get("notation", []),
                    "depth": 0,
                    "macros": prep.macros,
                    "provenance": {
                        "page": page,
                        "env_label": u.label,
                        "title": u.title,
                        "section": u.section,
                        "statement_cut": statement is not None if doc.source == "mathpix" else None,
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


def dependency_bundle(
    e: dict[str, Any], by_id: dict[str, dict[str, Any]], field: str = "statement_deps"
) -> str:
    parts = []
    for dep in e[field]:
        d = by_id[dep]
        text = d["statement_tex"].strip()
        text = text[:MAX_DEP_CHARS] + (" ..." if len(text) > MAX_DEP_CHARS else "")
        title = f" ({d['provenance']['title']})" if d["provenance"]["title"] else ""
        parts.append(f"[{dep}] {d['type'].capitalize()}{title}:\n{text}")
    if e["notation"]:
        parts.append(
            "Notation from the surrounding text:\n" + "\n".join(f"- {n}" for n in e["notation"])
        )
    return "\n\n".join(parts)


def statement_task(e: dict[str, Any], by_id: dict[str, dict[str, Any]], context: str) -> Task:
    return Task(
        latex=e["statement_tex"],
        level="definition" if e["type"] == "definition" else "statement",
        kind=e["type"],
        title=e["provenance"]["title"],
        macros=e["macros"],
        section=e["provenance"]["section"],
        lean_context=context,
        dependencies=dependency_bundle(e, by_id),
    )


def usage_cost(attempts: list[dict[str, Any]]) -> tuple[int, int, float]:
    tokens = [
        sum(a["usage"].get(k, 0) for a in attempts) for k in ("input_tokens", "output_tokens")
    ]
    return tokens[0], tokens[1], (tokens[0] * PRICE[0] + tokens[1] * PRICE[2]) / 1e6


def statements(docs: list[str]) -> None:
    rows = read_jsonl(ENTITIES)
    by_id = {r["entity_id"]: r for r in rows}
    OUT.mkdir(parents=True, exist_ok=True)
    out, lock = OUT / "statements_deepseek.jsonl", threading.Lock()
    done = {r["entity_id"]: r for r in read_jsonl(out)}

    with LockedServer(timeout=120.0) as lean:
        search = MathlibSearch(lean, CACHE, limit=TOP_K)
        graph = build_unit_graph(
            make_llm(spec("deepseek")), lean, search=search, max_searches=TOP_K
        )

        def one_document(d: str) -> None:
            context: list[str] = []
            for e in (r for r in rows if r["doc_id"] == d):
                eid = e["entity_id"]
                if eid not in done:
                    task = statement_task(e, by_id, "\n\n".join(context))
                    record = run_unit(graph, task, N_ATTEMPTS)
                    tin, tout, cost = usage_cost(record["attempts"])
                    done[eid] = {
                        "entity_id": eid,
                        "model": "deepseek-flash",
                        "condition": "full",
                        **record,
                        "input_tokens": tin,
                        "output_tokens": tout,
                        "cost_usd": round(cost, 5),
                    }
                    append(out, done[eid], lock)
                    print(
                        eid,
                        done[eid]["status"],
                        len(record["attempts"]),
                        f"${cost:.4f}",
                        flush=True,
                    )
                if done[eid]["status"] == "success":
                    context.append(f"-- [{eid}]\n{done[eid]['code'].strip()}")

        with ThreadPoolExecutor(len(docs)) as pool:  # documents in parallel, units in order
            list(pool.map(one_document, docs))
    statements_report()


# User decision 2026-11-27 (budget): the skeleton keeps N = 8 / 8 searches; each goal gets
# N = 4 / 4 searches; an entity starts no new goal once it has cost $0.12; documents are
# interleaved so the global cap cannot starve the later ones.
PROOF_BUDGET_USD = 17.5  # $11 -> $16 -> $17.5 (user, 2026-11-27: balance $10.22, finish the last 4)
GOAL_ATTEMPTS = 4
GOAL_SEARCHES = 4
ENTITY_BUDGET_USD = 0.12


def _class_of(record: dict[str, Any]) -> str | None:
    last = record["attempts"][-1] if record["attempts"] else None
    if last is None:
        return "error"
    errs = [Diagnostic("error", 1, 0, m) for m in last["errors"]]
    return error_class(CheckResult(errs, timed_out=last["timed_out"]))


def proof_contexts(rows: list[dict[str, Any]], stmts: dict[str, dict[str, Any]]) -> dict[str, str]:
    """Per entity: the statement phase's context file (earlier accepted statements)."""
    contexts: dict[str, str] = {}
    for d in DOCS:
        context: list[str] = []
        for e in (r for r in rows if r["doc_id"] == d):
            contexts[e["entity_id"]] = "\n\n".join(context)
            st = stmts.get(e["entity_id"])
            if st and st["status"] == "success":
                context.append(f"-- [{e['entity_id']}]\n{st['code'].strip()}")
    return contexts


def assemble_and_check(
    lean: Any, skeleton: str, target: Any, solved: list[str | None], ctx: str
) -> tuple[str, dict[str, Any]]:
    final_code = assemble(skeleton, target, solved, target.name)
    check = lean.check(final_code, ctx)
    ax = axioms(check)
    # sorryAx may come only from earlier results used as (sorry) lemmas
    proved = (
        check.compiles
        and not check.uses_sorry
        and ax is not None
        and set(ax) <= STANDARD_AXIOMS | {"sorryAx"}
    )
    return "proved" if proved else "partial_structural", {
        "code": final_code,
        "axioms": ax,
        **check.to_dict(),
    }


def reassemble() -> None:
    """Re-run assembly from the logged skeletons and goals (no LLM) into
    ``runs/proofs_assembled.jsonl``, which :func:`proof_outcomes` prefers."""
    rows = read_jsonl(ENTITIES)
    stmts = {r["entity_id"]: r for r in read_jsonl(OUT / "statements_deepseek.jsonl")}
    contexts = proof_contexts(rows, stmts)
    finish_rows = read_jsonl(OUT / "proofs_finish.jsonl")
    out = []
    with LeanServer(timeout=120.0) as lean:
        for r in read_jsonl(OUT / "proofs_deepseek.jsonl"):
            if not r.get("skeleton") or r["skeleton"]["status"] != "success":
                continue
            target = split_target(stmts[r["entity_id"]]["code"])
            assert target is not None
            code = r["skeleton"]["code"]
            solved: list[str | None] = [None] * len(mark_goals(code)[1])
            extra = [g for g in finish_rows if g["entity_id"] == r["entity_id"]]
            for g in r["goals"] + extra:
                k = int(re.search(r"_goal_(\d+)\b", g["goal"]).group(1))  # type: ignore[union-attr]
                solved[k - 1] = g["code"] if g["status"] == "success" else None
            ctx = "\n\n".join(x for x in (contexts[r["entity_id"]], target.prelude) if x.strip())
            outcome, final = assemble_and_check(lean, code, target, solved, ctx)
            out.append({"entity_id": r["entity_id"], "outcome": outcome, "final": final})
            print(
                r["entity_id"],
                r["outcome"],
                "->",
                outcome,
                (final["errors"] or [""])[0][:100],
                flush=True,
            )
    (OUT / "proofs_assembled.jsonl").write_text(
        "".join(json.dumps(x, ensure_ascii=False) + "\n" for x in out)
    )


FINISH_BUDGET_USD = 2.5


def finish() -> None:
    """Second pass (user, 2026-11-27, balance $10.22): for entities whose only open goals were
    skipped by the $0.12 per-entity cap (none failed, none unextractable), prove those goals with
    the same goal settings. Logged separately to ``runs/proofs_finish.jsonl`` (one row per goal,
    merged by :func:`reassemble`) so the main run's numbers stay as they were."""
    rows = read_jsonl(ENTITIES)
    by_id = {r["entity_id"]: r for r in rows}
    stmts = {r["entity_id"]: r for r in read_jsonl(OUT / "statements_deepseek.jsonl")}
    contexts = proof_contexts(rows, stmts)
    out, lock = OUT / "proofs_finish.jsonl", threading.Lock()
    done = {(g["entity_id"], g["k"]) for g in read_jsonl(out)}
    spent = sum(g["cost_usd"] for g in read_jsonl(out))
    llm = make_llm(spec("deepseek"))
    todo = [
        r
        for r in read_jsonl(OUT / "proofs_deepseek.jsonl")
        if r.get("skeleton", {}).get("status") == "success"
        and r.get("goals_skipped_budget")
        and not r.get("goals_unextracted")
        and r["goals_solved"] == len(r["goals"])
    ]
    with LockedServer(timeout=120.0) as lean:
        search = MathlibSearch(lean, CACHE, limit=TOP_K)
        for r in todo:
            eid, e = r["entity_id"], by_id[r["entity_id"]]
            target = split_target(stmts[eid]["code"])
            assert target is not None
            ctx = "\n\n".join(x for x in (contexts[eid], target.prelude) if x.strip())
            code = r["skeleton"]["code"]
            head, _ = split_skeleton(code, target)
            marked, lines = mark_goals(code)
            goals = extracted_goals(lean.check(marked, ctx), target.name, lines)
            tried = {int(re.search(r"_goal_(\d+)\b", g["goal"]).group(1)) for g in r["goals"]}  # type: ignore[union-attr]
            for k, goal in enumerate(goals, 1):
                if goal is None or k in tried or (eid, k) in done:
                    continue
                if spent >= FINISH_BUDGET_USD:
                    print("finish budget spent")
                    return
                gt = split_target(goal)
                assert gt is not None
                checker = FixedTargetChecker(lean, gt.statement)
                graph = build_unit_graph(llm, checker, search=search, max_searches=GOAL_SEARCHES)  # type: ignore[arg-type]
                task = Task(
                    latex=goal,
                    level="lean_proof",
                    kind="Lean file",
                    title=e["provenance"]["title"],
                    proof=e["proof_tex"],
                    lean_context="\n\n".join(x for x in (ctx, head) if x.strip()),
                )
                rec = run_unit(graph, task, GOAL_ATTEMPTS)
                rec["cost_usd"] = round(usage_cost(rec["attempts"])[2], 5)
                spent += rec["cost_usd"]
                append(out, {"entity_id": eid, "k": k, "goal": goal, **rec}, lock)
                print(
                    eid,
                    k,
                    rec["status"],
                    f"${rec['cost_usd']:.3f} (total ${spent:.2f})",
                    flush=True,
                )


def proofs(docs: list[str]) -> None:
    rows = read_jsonl(ENTITIES)
    by_id = {r["entity_id"]: r for r in rows}
    stmts = {r["entity_id"]: r for r in read_jsonl(OUT / "statements_deepseek.jsonl")}
    out, lock = OUT / "proofs_deepseek.jsonl", threading.Lock()
    done = {r["entity_id"] for r in read_jsonl(out)}
    spent = [sum(r["cost_usd"] for r in read_jsonl(out))]
    contexts = proof_contexts(rows, stmts)
    todo = [
        e
        for e in rows
        if e["doc_id"] in docs
        and e["type"] != "definition"
        and e["proof_tex"]
        and stmts.get(e["entity_id"], {}).get("status") == "success"
        and e["entity_id"] not in done
    ]
    per_doc = [[e for e in todo if e["doc_id"] == d] for d in docs]
    todo = [e for group in zip_longest(*per_doc) for e in group if e is not None]
    llm = make_llm(spec("deepseek"))

    with LockedServer(timeout=120.0) as lean:
        search = MathlibSearch(lean, CACHE, limit=TOP_K)

        def unit(
            task: Task, statement: str, need_have: bool, attempts: int, searches: int
        ) -> dict[str, Any] | None:
            with lock:
                if spent[0] >= PROOF_BUDGET_USD:
                    return None
            checker = FixedTargetChecker(lean, statement, need_have=need_have)
            graph = build_unit_graph(llm, checker, search=search, max_searches=searches)  # type: ignore[arg-type]
            record = run_unit(graph, task, attempts)
            record["cost_usd"] = round(usage_cost(record["attempts"])[2], 5)
            with lock:
                spent[0] += record["cost_usd"]
            return record

        def one(e: dict[str, Any]) -> None:
            eid = e["entity_id"]
            row: dict[str, Any] = {
                "entity_id": eid,
                "model": "deepseek-flash",
                "condition": "skeleton",
            }
            target = split_target(stmts[eid]["code"])
            if target is None:
                append(out, {**row, "outcome": "unparsed", "cost_usd": 0.0}, lock)
                return
            ctx = "\n\n".join(x for x in (contexts[eid], target.prelude) if x.strip())
            base = dict(kind=e["type"], title=e["provenance"]["title"], proof=e["proof_tex"])
            skeleton = unit(
                Task(
                    latex=e["statement_tex"],
                    level="proof_skeleton",
                    macros=e["macros"],
                    section=e["provenance"]["section"],
                    lean_context=ctx,
                    lean_target=target.stub(),
                    dependencies=dependency_bundle(e, by_id, "depends_on"),
                    **base,
                ),
                target.statement,
                need_have=True,
                attempts=N_ATTEMPTS,
                searches=TOP_K,
            )
            if skeleton is None:
                return  # budget spent: not logged, so a later run can resume
            row["skeleton"] = skeleton
            goals_rec: list[dict[str, Any]] = []
            outcome, final = None, None
            if skeleton["status"] != "success":
                outcome = _class_of(skeleton)
            else:
                code = skeleton["code"]
                head, _ = split_skeleton(code, target)
                marked, lines = mark_goals(code)
                goals = (
                    extracted_goals(lean.check(marked, ctx), target.name, lines) if lines else []
                )
                row["goals_unextracted"] = sum(g is None for g in goals)
                solved: list[str | None] = []
                row["goals_skipped_budget"] = 0
                for goal in goals:
                    if goal is None:  # extract_goal printed nothing: the sorry stays open
                        solved.append(None)
                        continue
                    so_far = skeleton["cost_usd"] + sum(g["cost_usd"] for g in goals_rec)
                    if so_far >= ENTITY_BUDGET_USD:
                        row["goals_skipped_budget"] += 1
                        solved.append(None)
                        continue
                    gt = split_target(goal)
                    assert gt is not None
                    rec = unit(
                        Task(
                            latex=goal,
                            level="lean_proof",
                            lean_context="\n\n".join(x for x in (ctx, head) if x.strip()),
                            **{**base, "kind": "Lean file"},
                        ),
                        gt.statement,
                        need_have=False,
                        attempts=GOAL_ATTEMPTS,
                        searches=GOAL_SEARCHES,
                    )
                    if rec is None:
                        return
                    goals_rec.append({"goal": goal, **rec})
                    solved.append(rec["code"] if rec["status"] == "success" else None)
                outcome, final = assemble_and_check(lean, code, target, solved, ctx)
            cost = skeleton["cost_usd"] + sum(g["cost_usd"] for g in goals_rec)
            row.update(
                goals=goals_rec,
                goals_solved=sum(g["status"] == "success" for g in goals_rec),
                final=final,
                outcome=outcome,
                cost_usd=round(cost, 5),
            )
            append(out, row, lock)
            print(
                eid,
                outcome,
                f"goals {row['goals_solved']}/{len(goals_rec)}",
                f"${cost:.3f} (total ${spent[0]:.2f})",
                flush=True,
            )

        with ThreadPoolExecutor(4) as pool:
            list(pool.map(one, todo))
    proofs_report()


def proof_outcomes(assembled: str = "proofs_assembled.jsonl") -> dict[str, str]:
    """Final §E3 outcome per entity, with Full Success vs Dependency-Compromised resolved.
    ``assembled``: ``proofs_assembled_main.jsonl`` for the main run, the default includes the
    finish pass."""
    rows = {r["entity_id"]: r for r in read_jsonl(ENTITIES)}
    res = read_jsonl(OUT / "proofs_deepseek.jsonl")
    redone = {r["entity_id"]: r for r in read_jsonl(OUT / assembled)}
    res = [{**r, **redone.get(r["entity_id"], {})} for r in res]
    raw = {r["entity_id"]: r["outcome"] for r in res}
    inherits = {
        r["entity_id"] for r in res if "sorryAx" in ((r.get("final") or {}).get("axioms") or [])
    }
    stmts = {r["entity_id"]: r["status"] for r in read_jsonl(OUT / "statements_deepseek.jsonl")}

    def sound(eid: str, seen: frozenset[str] = frozenset()) -> bool:
        e = rows[eid]
        if e["type"] == "definition":
            own = stmts.get(eid) == "success"
        else:
            own = raw.get(eid) == "proved" and eid not in inherits
        return own and all(sound(x, seen | {eid}) for x in e["depends_on"] if x not in seen)

    return {
        eid: ("full_success" if sound(eid) else "dependency_compromised") if o == "proved" else o
        for eid, o in raw.items()
    }


def proofs_report() -> None:
    res = read_jsonl(OUT / "proofs_deepseek.jsonl")
    final = proof_outcomes()
    for d in DOCS:
        mine = [r for r in res if r["entity_id"].startswith(d + "_")]
        counts: dict[str, int] = {}
        for r in mine:
            counts[final[r["entity_id"]]] = counts.get(final[r["entity_id"]], 0) + 1
        print(d, len(mine), counts, f"${sum(r['cost_usd'] for r in mine):.2f}")
    print(f"total ${sum(r['cost_usd'] for r in res):.2f}")


def judge(kind: str, name: str) -> None:
    ents = {r["entity_id"]: r for r in read_jsonl(ENTITIES)}
    out, lock = OUT / f"{name}_statements.jsonl", threading.Lock()
    done = {r["entity_id"] for r in read_jsonl(out)}
    todo = [
        r
        for r in read_jsonl(OUT / "statements_deepseek.jsonl")
        if r["status"] == "success" and r["entity_id"] not in done
    ]
    llm = make_llm(spec("criticlean") if kind == "critic" else haiku())
    fn = critic if kind == "critic" else back_translate

    def one(r: dict[str, Any]) -> None:
        verdict = fn(llm, ents[r["entity_id"]]["statement_tex"], r["code"])
        append(out, {"entity_id": r["entity_id"], "condition": r["condition"], **verdict}, lock)
        print(r["entity_id"], {k: v for k, v in verdict.items() if k.endswith("_ok")}, flush=True)

    with ThreadPoolExecutor(8) as pool:
        list(pool.map(one, todo))


GAP_PROMPT = """Statement from a mathematics {kind} ({area}), in LaTeX:
{statement}

Closest Mathlib declarations found by LeanSearch (all exist in the Mathlib version used):
{hits}

Is this concept/result already in Mathlib, buildable from Mathlib, or does it need theory missing \
from Mathlib? Answer with JSON only:
{{"mathlib_gap": "in_mathlib" | "buildable" | "missing", "reason": "<one sentence>"}}"""


def kappa(a: list[bool], b: list[bool]) -> float:
    """Cohen's kappa of two boolean ratings."""
    n = len(a)
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    return (po - pe) / (1 - pe) if pe < 1 else 1.0


def statement_correctness(name: str) -> tuple[dict[str, bool], dict[str, bool]]:
    """(Correct, chain-correct) per entity with CriticLean ``name`` (plan §4.1; user decisions
    2026-11-28): Correct = compiles and both judges ok (no verdict = not ok); chain-correct =
    Correct and every transitive statement dependency Correct."""
    ents = {r["entity_id"]: r for r in read_jsonl(ENTITIES)}
    stmts = {r["entity_id"]: r for r in read_jsonl(OUT / "statements_deepseek.jsonl")}
    crit = {r["entity_id"]: r["critic_ok"] for r in read_jsonl(OUT / f"{name}_statements.jsonl")}
    bt = {r["entity_id"]: r["backtrans_ok"] for r in read_jsonl(OUT / "backtrans_statements.jsonl")}
    correct = {
        e: stmts.get(e, {}).get("status") == "success" and bool(crit.get(e)) and bool(bt.get(e))
        for e in ents
    }

    def chain_ok(e: str, seen: frozenset[str] = frozenset()) -> bool:
        deps = [d for d in ents[e]["statement_deps"] if d in ents and d not in seen]
        return correct[e] and all(chain_ok(d, seen | {e}) for d in deps)

    return correct, {e: chain_ok(e) for e in ents}


def judge_report(name: str) -> None:
    """Statement faithfulness per document with CriticLean ``name``: Correct and chain-correct
    (:func:`statement_correctness`); Faithful Full Success = Full Success and Correct (main run
    and with the finish pass); kappa vs Haiku and vs the 8B judge."""
    ents = {r["entity_id"]: r for r in read_jsonl(ENTITIES)}
    stmts = {r["entity_id"]: r for r in read_jsonl(OUT / "statements_deepseek.jsonl")}
    crit = {r["entity_id"]: r["critic_ok"] for r in read_jsonl(OUT / f"{name}_statements.jsonl")}
    c8 = {r["entity_id"]: r["critic_ok"] for r in read_jsonl(OUT / "critic_8b_statements.jsonl")}
    bt = {r["entity_id"]: r["backtrans_ok"] for r in read_jsonl(OUT / "backtrans_statements.jsonl")}
    correct, chain = statement_correctness(name)

    main, fin = proof_outcomes("proofs_assembled_main.jsonl"), proof_outcomes()
    print(
        "doc n compiles critic_ok no_verdict haiku_ok correct correct|verdict chain_correct "
        "FS FFS FS+finish FFS+finish"
    )
    for d in [*DOCS, None]:
        ids = [e for e in ents if d is None or ents[e]["doc_id"] == d]
        verdict = [e for e in ids if crit.get(e) is not None]
        fs = [e for e in ids if main.get(e) == "full_success"]
        fs2 = [e for e in ids if fin.get(e) == "full_success"]
        print(
            d or "TOTAL",
            len(ids),
            sum(stmts.get(e, {}).get("status") == "success" for e in ids),
            sum(bool(crit.get(e)) for e in ids),
            sum(crit.get(e) is None for e in ids),
            sum(bool(bt.get(e)) for e in ids),
            sum(correct[e] for e in ids),
            f"{sum(correct[e] for e in verdict)}/{len(verdict)}",
            sum(chain[e] for e in ids),
            len(fs),
            sum(correct[e] for e in fs),
            len(fs2),
            sum(correct[e] for e in fs2),
        )
    ids = [e for e in ents if e in crit]
    a, h = [bool(crit[e]) for e in ids], [bool(bt.get(e)) for e in ids]
    print(
        f"{name} vs Haiku: agree {sum(x == y for x, y in zip(a, h, strict=True))}/{len(ids)}, "
        f"kappa {kappa(a, h):.2f}"
    )
    both = [e for e in ids if e in c8]
    a, b = [bool(crit[e]) for e in both], [bool(c8[e]) for e in both]
    print(
        f"{name} vs critic_8b: agree {sum(x == y for x, y in zip(a, b, strict=True))}/{len(both)}, "
        f"kappa {kappa(a, b):.2f}"
    )


FLAG_WORKERS = 4  # one Lean server each


def flags() -> None:
    """Plan §4.3 mechanical flags per compiled statement -> ``runs/flags.jsonl`` (resumable):
    trivial / vacuous tactic (results only, in the statement's context file), axiom flag of the
    main-run proof, ``stmt_dep_ref_rate`` (``statement_deps`` in the statement code) and
    ``dep_ref_rate`` (``depends_on`` in the statement + main-run proof code; entities with a
    proof only) (:mod:`autoformalizer.flags`). Prints the counts per document."""
    rows = read_jsonl(ENTITIES)
    stmts = {r["entity_id"]: r for r in read_jsonl(OUT / "statements_deepseek.jsonl")}
    contexts = proof_contexts(rows, stmts)
    proofs = {r["entity_id"]: r for r in read_jsonl(OUT / "proofs_deepseek.jsonl")}
    proofs.update({r["entity_id"]: r for r in read_jsonl(OUT / "proofs_assembled_main.jsonl")})
    out, lock = OUT / "flags.jsonl", threading.Lock()
    done = {r["entity_id"] for r in read_jsonl(out)}
    todo = [
        e
        for e in rows
        if stmts.get(e["entity_id"], {}).get("status") == "success" and e["entity_id"] not in done
    ]
    local, servers = threading.local(), []

    def one(e: dict[str, Any]) -> None:
        eid, code = e["entity_id"], stmts[e["entity_id"]]["code"]
        target = split_target(code) if e["type"] != "definition" else None
        trivial = vacuous = None
        if target is not None:
            if not hasattr(local, "lean"):
                local.lean = LeanServer(timeout=300.0)
                servers.append(local.lean)
            trivial = trivial_tactic(local.lean, target, contexts[eid])
            vacuous = vacuous_tactic(local.lean, target, contexts[eid])
        final = (proofs.get(eid) or {}).get("final")
        stmt_deps = [stmts[d]["code"] for d in e["statement_deps"] if d in stmts]
        deps = [stmts[d]["code"] for d in e["depends_on"] if d in stmts]
        row = {
            "entity_id": eid,
            "trivial_tactic": trivial,
            "vacuous_tactic": vacuous,
            "axiom_flag": axiom_flag(final["axioms"]) if final else None,
            "stmt_dep_ref_rate": dep_ref_rate(code, stmt_deps),
            "dep_ref_rate": dep_ref_rate(code + "\n\n" + final["code"], deps) if final else None,
        }
        append(out, row, lock)
        print(eid, *list(row.values())[1:], flush=True)

    try:
        with ThreadPoolExecutor(FLAG_WORKERS) as pool:
            list(pool.map(one, todo))
    finally:
        for lean in servers:
            lean.close()
    res = {r["entity_id"]: r for r in read_jsonl(out)}
    print("doc n trivial vacuous(plan) vacuous(any) proofs axiom_flag stmt_dep_ref dep_ref")

    def mean(rs: list[dict[str, Any]], k: str) -> str:
        xs = [r[k] for r in rs if r[k] is not None]
        return f"{sum(xs) / len(xs):.2f} (n={len(xs)})" if xs else "-"

    for d in [*DOCS, None]:
        rs = [r for e, r in res.items() if d is None or e.startswith(d + "_")]
        print(
            d or "TOTAL",
            len(rs),
            sum(r["trivial_tactic"] is not None for r in rs),
            sum((r["vacuous_tactic"] or "").split("; ")[-1] in VACUOUS_TACTICS[:2] for r in rs),
            sum(r["vacuous_tactic"] is not None for r in rs),
            sum(r["axiom_flag"] is not None for r in rs),
            sum(bool(r["axiom_flag"]) for r in rs),
            mean(rs, "stmt_dep_ref_rate"),
            mean(rs, "dep_ref_rate"),
        )


def gap_verdict(text: str) -> dict[str, Any]:
    """The JSON answer; on invalid JSON (LaTeX escapes such as ``\\(`` in the reason), the
    ``mathlib_gap`` field by regex."""
    try:
        return parse_json(text)
    except json.JSONDecodeError:
        m = re.search(r'"mathlib_gap"\s*:\s*"(\w+)"', text)
        return {"mathlib_gap": m.group(1)} if m else {}


def gap(n: int | None) -> None:
    rows = read_jsonl(ENTITIES)
    rows = rows if n is None else rows[:: max(len(rows) // n, 1)][:n]
    out, lock = OUT / "mathlib_gap.jsonl", threading.Lock()
    done = {r["entity_id"] for r in read_jsonl(out)}
    llm = make_llm(spec("deepseek"))
    with LockedServer(timeout=120.0) as lean:
        search = MathlibSearch(lean, CACHE, limit=TOP_K)

        def one(e: dict[str, Any]) -> None:
            found = search.leansearch(e["statement_tex"][:600])
            hits = "\n".join(h.statement for h in found.hits[:5]) or "(none)"
            prompt = GAP_PROMPT.format(
                kind=e["type"],
                area=e["area"].replace("_", " "),
                statement=e["statement_tex"],
                hits=hits,
            )
            msg = llm.invoke([HumanMessage(prompt)])
            usage = dict(msg.usage_metadata or {})
            cost = (
                usage.get("input_tokens", 0) * PRICE[0] + usage.get("output_tokens", 0) * PRICE[2]
            ) / 1e6
            verdict = gap_verdict(msg.text)
            row = {
                "entity_id": e["entity_id"],
                "mathlib_gap": verdict.get("mathlib_gap"),
                "reason": verdict.get("reason"),
                "leansearch_top": [h.name for h in found.hits[:5]],
                "leansearch_error": found.error,
                "answer": msg.text,
                "usage": usage,
                "cost_usd": round(cost, 5),
            }
            append(out, row, lock)
            print(e["entity_id"], row["mathlib_gap"], f"${cost:.4f}", flush=True)

        with ThreadPoolExecutor(4) as pool:
            list(pool.map(one, [e for e in rows if e["entity_id"] not in done]))
    res = read_jsonl(out)
    counts: dict[str, int] = {}
    for r in res:
        counts[str(r["mathlib_gap"])] = counts.get(str(r["mathlib_gap"]), 0) + 1
    print(len(res), counts, f"${sum(r['cost_usd'] for r in res):.3f}")


def statements_report() -> None:
    res = read_jsonl(OUT / "statements_deepseek.jsonl")
    for d in DOCS:
        rs = [r for r in res if r["entity_id"].startswith(d + "_")]
        ok = sum(r["status"] == "success" for r in rs)
        first = sum(bool(r["attempts"]) and r["attempts"][0]["compiles"] for r in rs)
        cost = sum(r["cost_usd"] for r in rs)
        print(f"{d}: {ok}/{len(rs)} compile ({first} at attempt 1), ${cost:.3f}")
    print(f"total ${sum(r['cost_usd'] for r in res):.2f}")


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
            f"cut={sum(r['provenance']['statement_cut'] is True for r in rs)}",
            f"page={sum(r['provenance']['page'] is not None for r in rs)}",
            f"deps/entity={sum(len(r['depends_on']) for r in rs) / max(len(rs), 1):.1f}",
            f"max depth={max((r['depth'] for r in rs), default=0)}",
        )
    print(f"LLM calls {len(llm_rows)}, ${sum(r['cost_usd'] for r in llm_rows):.3f}")


if __name__ == "__main__":
    if sys.argv[1] == "statements":
        statements(sys.argv[2:] or list(DOCS))
    elif sys.argv[1] == "proofs":
        proofs(sys.argv[2:] or list(DOCS))
    elif sys.argv[1] == "gap":
        gap(int(sys.argv[2]) if len(sys.argv) > 2 else None)
    elif sys.argv[1] == "judge":
        kind = sys.argv[2]
        judge(kind, sys.argv[3] if len(sys.argv) > 3 else {"critic": "critic_8b"}.get(kind, kind))
    elif sys.argv[1] == "judge_report":
        judge_report(sys.argv[2] if len(sys.argv) > 2 else "critic_32b")
    else:
        commands = {
            "stageA": stage_a,
            "report": report,
            "reassemble": reassemble,
            "finish": finish,
            "flags": flags,
            "statements_report": statements_report,
            "proofs_report": proofs_report,
        }
        commands[sys.argv[1]]()
