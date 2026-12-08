"""Render the E3 results as human-readable Markdown, one page per entity.

    uv run python experiments/E3/to_markdown.py            # -> results/entities/
    uv run python experiments/E3/to_markdown.py --out /tmp/x --limit 5

Output:

  README.md              definitions, totals per document, one row per entity (by document)
  <entity_id>.md         the informal statement / proof / notation / dependencies, the Mathlib-gap
                         tag, every verdict, the statement formalization (Lean, Haiku
                         back-translation, attempts) and the proof (skeleton, goals, assembled
                         proof of the main run and, for the 9 entities it touched, of the finish
                         pass)

Nothing new is computed. Texts come from ``data/e3/entities.jsonl`` and ``runs/``; Correct /
chain-correct and the proof outcomes (Full Success vs Dependency-Compromised) come from
``e3.py``'s own :func:`statement_correctness` and :func:`proof_outcomes`, as in its reports.
Before writing, (1) every CSV in ``results/`` is checked to be the exact export of its run log,
(2) the two proof assemblies are checked to differ only in Lean timing outside the finish pass,
and after building the rows (3) the per-document totals are checked against ``judges_*.txt``,
``statements.txt``, ``proofs_main.txt`` and ``proofs_finish.txt``. Any mismatch aborts.
CriticLean's raw reasoning is not shown, only its verdict. The ``bug_proofs_*.jsonl`` runs are
listed in the index but not rendered.
"""

from __future__ import annotations

import argparse
import ast
import importlib.util
import sys
import tempfile
from pathlib import Path
from typing import Any

# md_render and E3/e3.py: experiments/ on sys.path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from E3.e3 import DOCS, ENTITIES, IDS, OUT, ROOT, proof_outcomes, statement_correctness  # noqa: E402
from md_render import attempts_section, cell, details, fence, mark, read_jsonl  # noqa: E402

HERE = Path(__file__).resolve().parent
RESULTS = HERE / "results"
JUDGES = ("critic_32b", "critic_8b_bf16")  # headline first
JUDGE_LABEL = {"critic_32b": "CriticLean 32B", "critic_8b_bf16": "CriticLean 8B bf16"}
# results CSV <- run log (as scripts/export_results.sh)
CSVS = {
    "statements.csv": "statements_deepseek.jsonl",
    "backtrans_statements.csv": "backtrans_statements.jsonl",
    "critic_32b_statements.csv": "critic_32b_statements.jsonl",
    "critic_8b_bf16_statements.csv": "critic_8b_bf16_statements.jsonl",
    "proofs_main.csv": "proofs_assembled_main.jsonl",
    "proofs_finish.csv": "proofs_assembled.jsonl",
    "flags.csv": "flags.jsonl",
    "mathlib_gap.csv": "mathlib_gap.jsonl",
}
OUTCOME = {
    "full_success": "Full Success",
    "dependency_compromised": "Dependency-Compromised",
    "partial_structural": "Partial Structural",
    "semantic_type": "Semantic-Type",
    "syntactic": "Syntactic",
    "unsolved_goals": "Unsolved goals",
    "timeout": "Timeout",
    "proved": "proved",
}
GAP = {"missing": "missing", "buildable": "buildable", "in_mathlib": "in Mathlib"}
AXIOM_FLAG = {True: "⚑ yes", False: "no", None: "— (no main-run proof)"}

Rows = dict[str, dict[str, Any]]


def by_id(name: str) -> Rows:
    rows = read_jsonl(OUT / name)
    out = {r["entity_id"]: r for r in rows}
    if len(out) != len(rows):
        sys.exit(f"duplicate entity_id in runs/{name}")
    return out


def opt(v: Any) -> str:
    return "—" if v is None else str(v)


def yn(v: bool | None) -> str:
    """✔ / ✘, or — when the field does not apply (None)."""
    return "—" if v is None else mark(v)


def outcome(o: str | None) -> str:
    return "—" if o is None else OUTCOME.get(o, o)


# --------------------------------------------------------------------------- checks


def check_csvs() -> None:
    spec = importlib.util.spec_from_file_location("export_csv", ROOT / "scripts/export_csv.py")
    export_csv = importlib.util.module_from_spec(spec)  # type: ignore[arg-type]
    spec.loader.exec_module(export_csv)  # type: ignore[union-attr]
    bad = []
    with tempfile.TemporaryDirectory() as tmp:
        for csv_name, log in CSVS.items():
            fresh = Path(tmp) / csv_name
            export_csv.main(OUT / log, fresh)
            if fresh.read_bytes() != (RESULTS / csv_name).read_bytes():
                bad.append(f"results/{csv_name} is not the export of runs/{log}")
    if bad:
        sys.exit("CSV check failed; nothing written:\n  " + "\n  ".join(bad))


def check_assemblies(main: Rows, fin: Rows, finish_ids: set[str]) -> None:
    if set(main) != set(fin):
        sys.exit("proofs_assembled_main.jsonl and proofs_assembled.jsonl list different entities")
    for e in set(main) - finish_ids:
        a, b = dict(main[e]), dict(fin[e])
        a["final"] = {k: v for k, v in a["final"].items() if k != "lean_seconds"}
        b["final"] = {k: v for k, v in b["final"].items() if k != "lean_seconds"}
        if a != b:
            sys.exit(f"{e}: assemblies differ outside the finish pass")


def check_reports(rows: list[dict[str, Any]]) -> None:
    """Per-document totals from the page rows against e3.py's own report outputs."""
    bad: list[str] = []
    for j in JUDGES:
        lines = (RESULTS / f"judges_{j}.txt").read_text().splitlines()
        for line in lines[1:]:
            d = line.split()[0]
            if d not in DOCS and d != "TOTAL":
                continue
            rs = [r for r in rows if d == "TOTAL" or r["doc"] == d]
            ver = [r for r in rs if r["critic"][j] is not None]
            fs = [r for r in rs if r["outcome_main"] == "full_success"]
            fs2 = [r for r in rs if r["outcome_finish"] == "full_success"]
            mine = [
                d,
                len(rs),
                sum(r["compiles"] for r in rs),
                sum(bool(r["critic"][j]) for r in rs),
                sum(r["critic"][j] is None for r in rs),
                sum(bool(r["haiku"]) for r in rs),
                sum(r["correct"][j] for r in rs),
                f"{sum(r['correct'][j] for r in ver)}/{len(ver)}",
                sum(r["chain"][j] for r in rs),
                len(fs),
                sum(r["correct"][j] for r in fs),
                len(fs2),
                sum(r["correct"][j] for r in fs2),
            ]
            if " ".join(map(str, mine)) != line:
                bad.append(f"judges_{j}.txt: {line!r} != pages {' '.join(map(str, mine))!r}")
    for line in (RESULTS / "statements.txt").read_text().splitlines():
        if ":" not in line or line.startswith("total"):
            continue
        d = line.split(":")[0]
        rs = [r for r in rows if r["doc"] == d]
        want = f"{sum(r['compiles'] for r in rs)}/{len(rs)} compile ({sum(r['at1'] for r in rs)} "
        if want not in line:
            bad.append(f"statements.txt: {line!r}")
    for name, key in (("proofs_main.txt", "outcome_main"), ("proofs_finish.txt", "outcome_finish")):
        for line in (RESULTS / name).read_text().splitlines():
            d = line.split()[0]
            if d not in DOCS:
                continue
            counts = ast.literal_eval(line[line.index("{") : line.index("}") + 1])
            rs = [r for r in rows if r["doc"] == d and r[key] is not None]
            mine: dict[str, int] = {}
            for r in rs:
                mine[r[key]] = mine.get(r[key], 0) + 1
            if mine != counts or int(line.split()[1]) != len(rs):
                bad.append(f"{name}: {line!r} != pages {len(rs)} {mine}")
    if bad:
        sys.exit("report check failed; nothing written:\n  " + "\n  ".join(bad))


# --------------------------------------------------------------------------- pages


def link(e: str, ents: Rows) -> str:
    return f"[{e}]({e}.md)" if e in ents else f"`{e}` (not an E3 entity)"


def links(es: list[str], ents: Rows) -> str:
    return ", ".join(link(e, ents) for e in es) or "—"


def run_table(r: dict[str, Any]) -> list[str]:
    return [
        "| field | value |",
        "|---|---|",
        f"| status / stop reason | {r['status']} / {r['stop_reason'] or '—'} |",
        f"| attempts | {len(r['attempts'])} |",
        f"| cost | ${r['cost_usd']:.5f} |",
        "",
    ]


def final_table(f: dict[str, Any]) -> list[str]:
    errs = "; ".join(sorted(set(f["errors"]))) if f["errors"] else "—"
    return [
        "| field | value |",
        "|---|---|",
        f"| compiles | {mark(f['compiles'])} |",
        f"| uses sorry | {mark(f['uses_sorry'])} |",
        f"| timed out | {mark(f['timed_out'])} |",
        f"| axioms | {cell(', '.join(f['axioms'] or [])) or '—'} |",
        f"| errors (distinct) | {cell(errs)} |",
        "",
    ]


def goal_block(label: str, g: dict[str, Any]) -> list[str]:
    return [
        f"#### {label} · {g['status']}",
        "",
        fence(g["goal"], "lean"),
        "",
        *run_table(g),
        details("final code", fence(g["code"] or "(empty)", "lean")),
        "",
        *attempts_section(g["attempts"], "#####"),
    ]


def proof_section(
    e: str,
    p: dict[str, Any],
    row: dict[str, Any],
    main: Rows,
    fin: Rows,
    finish: list[dict[str, Any]],
) -> list[str]:
    sk = p["skeleton"]
    out = [
        "## Proof (have-skeleton + goals)",
        "",
        "| field | value |",
        "|---|---|",
        f"| outcome, main run | **{outcome(row['outcome_main'])}** |",
        f"| outcome, with the finish pass | **{outcome(row['outcome_finish'])}** |",
        f"| outcome as logged by the run (before reassembly) | {outcome(p['outcome'])} |",
        f"| goals extracted / solved | {len(p['goals'])} / {p['goals_solved']} |",
        f"| goals not extracted | {p.get('goals_unextracted', '—')} |",
        f"| goals skipped (budget) | {p.get('goals_skipped_budget', '—')} |",
        f"| cost (skeleton + goals) | ${p['cost_usd']:.5f} |",
        "",
        "### Skeleton",
        "",
        *run_table(sk),
        fence(sk["code"] or "(empty)", "lean"),
        "",
        *attempts_section(sk["attempts"], "####"),
    ]
    if p["goals"]:
        out += ["### Goals (main run)", ""]
        for k, g in enumerate(p["goals"], 1):
            out += goal_block(f"Goal {k}", g)
    if e in main:
        out += [
            "### Assembled proof, main run",
            "",
            "From `runs/proofs_assembled_main.jsonl` (reassembled from the logged goals; this is "
            "what the main-run outcome is based on).",
            "",
            *final_table(main[e]["final"]),
            details("assembled Lean file", fence(main[e]["final"]["code"] or "(empty)", "lean")),
            "",
        ]
    if finish:
        out += ["### Finish pass (budget sensitivity)", ""]
        for g in finish:
            out += goal_block(f"Goal {g['k']} (finish)", g)
        out += [
            "### Assembled proof, with the finish pass",
            "",
            "From `runs/proofs_assembled.jsonl`.",
            "",
            *final_table(fin[e]["final"]),
            details("assembled Lean file", fence(fin[e]["final"]["code"] or "(empty)", "lean")),
            "",
        ]
    elif e in main:
        out += [
            "The finish pass did not touch this entity; its reassembly in "
            "`runs/proofs_assembled.jsonl` equals the one above except for Lean timing.",
            "",
        ]
    return out


def gap_lines(gap: dict[str, Any]) -> list[str]:
    tag = GAP.get(gap["mathlib_gap"], gap["mathlib_gap"])
    if gap["reason"] is not None:
        out = [f"**{tag}**: {gap['reason']}", ""]
    else:  # the answer was not valid JSON: e3.py kept only the tag (gap_verdict)
        out = [
            f"**{tag}** (the reason could not be parsed from the answer; raw answer below)",
            "",
            fence(gap["answer"], "text"),
            "",
        ]
    hits = ", ".join(f"`{n}`" for n in gap["leansearch_top"]) or "none"
    out += [f"LeanSearch top hits: {hits}", ""]
    if gap["leansearch_error"]:
        out += [f"LeanSearch error: {gap['leansearch_error']}", ""]
    return out


def entity_page(
    e: dict[str, Any],
    row: dict[str, Any],
    ents: Rows,
    src: dict[str, Rows],
    finish: list[dict[str, Any]],
) -> str:
    eid, pv = e["entity_id"], e["provenance"]
    st, bt, gap, fl = (src[k][eid] for k in ("stmt", "bt", "gap", "flags"))
    out = [
        f"# {eid}",
        "",
        "[← index](README.md)",
        "",
        "| field | value |",
        "|---|---|",
        f"| document | {e['doc_id']} ({e['area']}; source: {e['source']}) |",
        f"| type | {e['type']} |",
        f"| dependency depth | {e['depth']} |",
        f"| PDF page / label / title | {opt(pv['page'])} / {cell(opt(pv['env_label']))} / "
        f"{cell(opt(pv['title']))} |",
        f"| section | {cell(opt(pv['section']))} |",
        f"| statement cut by Stage A (Mathpix only) / Stage A answer ok | "
        f"{yn(pv['statement_cut'])} "
        f"/ {yn(pv['llm_answer_ok'])} |",
        "",
        "## Verdicts",
        "",
        "| | |",
        "|---|---|",
        f"| statement compiles (at attempt 1) | {mark(row['compiles'])} ({mark(row['at1'])}) |",
    ]
    for j in JUDGES:
        out.append(f"| {JUDGE_LABEL[j]} | {mark(row['critic'][j], row['compiles'])} |")
    out += [
        f"| Haiku back-translation (issue) | {mark(row['haiku'], row['compiles'])} "
        f"({cell(bt['backtrans_issue']) or '—'}) |",
    ]
    for j in JUDGES:
        out.append(
            f"| **Correct** / chain-correct ({JUDGE_LABEL[j]} ∧ Haiku) | "
            f"**{mark(row['correct'][j])}** / {mark(row['chain'][j])} |"
        )
    out += [
        f"| proof outcome: main run / with finish pass | {outcome(row['outcome_main'])} / "
        f"{outcome(row['outcome_finish'])} |",
        f"| Mathlib gap | {GAP.get(gap['mathlib_gap'], gap['mathlib_gap'])} |",
        f"| flags: trivial / vacuous tactic | {cell(fl['trivial_tactic']) or '—'} / "
        f"{cell(fl['vacuous_tactic']) or '—'} |",
        f"| flags: main-run proof uses non-standard axioms (e.g. `sorryAx`) | "
        f"{AXIOM_FLAG[fl['axiom_flag']]} |",
        f"| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | "
        f"{opt(fl['stmt_dep_ref_rate'])} |",
        f"| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | "
        f"{opt(fl['dep_ref_rate'])} |",
        "",
        "## Informal statement",
        "",
        fence(e["statement_tex"], "latex"),
        "",
        "## Informal proof",
        "",
        fence(e["proof_tex"], "latex") if e["proof_tex"] else "None in the document.",
        "",
        "## Notation (from Stage A)",
        "",
        fence("\n".join(e["notation"]), "latex") if e["notation"] else "None.",
        "",
    ]
    if e["macros"]:
        out += [details("LaTeX macros", fence(e["macros"], "latex")), ""]
    out += [
        "## Dependencies",
        "",
        "| | entities |",
        "|---|---|",
        f"| statement depends on | {links(e['statement_deps'], ents)} |",
        f"| statement or proof depends on | {links(e['depends_on'], ents)} |",
        f"| explicit references in the text | {links(e['explicit_refs'], ents)} |",
        "",
        "## Mathlib gap (DeepSeek + LeanSearch)",
        "",
        *gap_lines(gap),
        "## Statement formalization (DeepSeek, E1 S3b setup)",
        "",
        *run_table(st),
        "### Final Lean code",
        "",
        fence(st["code"] or "(empty)", "lean"),
        "",
        "### Judges",
        "",
        *(
            f"- {JUDGE_LABEL[j]}: **{mark(row['critic'][j], row['compiles'])}** "
            f"(raw reasoning in `runs/{j}_statements.jsonl`)"
            for j in JUDGES
        ),
        f"- Haiku: **{mark(row['haiku'], row['compiles'])}**, issue: "
        f"{cell(bt['backtrans_issue']) or '—'}",
        "",
        "Lean back-translated to English by Haiku:",
        "",
        fence(bt["backtrans_english"] or "(none)", "markdown"),
        "",
        "Haiku's comparison with the informal statement:",
        "",
        fence(bt["backtrans_raw"] or "(none)", "markdown"),
        "",
        *attempts_section(st["attempts"], "###"),
    ]
    if eid in src["proofs"]:
        p = src["proofs"][eid]
        out += proof_section(eid, p, row, src["main"], src["fin"], finish)
    elif e["proof_tex"]:
        out += ["## Proof", "", "Not attempted (not in `runs/proofs_deepseek.jsonl`).", ""]
    return "\n".join(out).rstrip() + "\n"


# --------------------------------------------------------------------------- index


DEFS = """\
Definitions (as in `e3.py`'s reports):

- **Correct** = the statement compiles and both its CriticLean judge and Haiku say it is faithful
  (a judge answer that could not be parsed counts as not faithful). **Chain-correct** = Correct and
  every transitive statement dependency Correct. CriticLean 32B is the headline judge.
- **Full Success** = proved, with no `sorry` of its own and every dependency sound;
  **Dependency-Compromised** = proved, but it relies on a `sorry` stub or an unproved dependency;
  **Partial Structural** = the skeleton compiles and some goal is open; otherwise the skeleton's
  last error class. **Faithful Full Success** = Full Success and Correct.
- Verdict marks: ✔ yes · ✘ no · ? judge answer not parsable · — not applicable.
"""


def index_page(rows: list[dict[str, Any]], bugs: dict[str, int]) -> str:
    out = [
        "# E3 results · per entity",
        "",
        "Generated by `experiments/E3/to_markdown.py` from `data/e3/entities.jsonl`, `runs/` and "
        "`e3.py`'s own outcome logic; checked against the CSVs and reports in `results/`. Do not "
        "edit by hand.",
        "",
        DEFS,
        "## Totals per document",
        "",
        "| document | n | compiles (@1) | 32B ✔ | Haiku ✔ | **Correct** 32B | chain 32B "
        "| Correct 8B | proofs | FS main | FS +finish | FFS main | FFS +finish "
        "| gap missing / buildable / in Mathlib |",
        "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for d in [*DOCS, None]:
        rs = [r for r in rows if d is None or r["doc"] == d]
        if not rs:
            continue
        fs = [r for r in rs if r["outcome_main"] == "full_success"]
        fs2 = [r for r in rs if r["outcome_finish"] == "full_success"]
        g = [sum(r["gap"] == k for r in rs) for k in GAP]
        out.append(
            f"| {d or '**total**'} | {len(rs)} | {sum(r['compiles'] for r in rs)} "
            f"({sum(r['at1'] for r in rs)}) | {sum(bool(r['critic']['critic_32b']) for r in rs)} "
            f"| {sum(bool(r['haiku']) for r in rs)} "
            f"| **{sum(r['correct']['critic_32b'] for r in rs)}** "
            f"| {sum(r['chain']['critic_32b'] for r in rs)} "
            f"| {sum(r['correct']['critic_8b_bf16'] for r in rs)} "
            f"| {sum(r['outcome_main'] is not None for r in rs)} | {len(fs)} | {len(fs2)} "
            f"| {sum(r['correct']['critic_32b'] for r in fs)} "
            f"| {sum(r['correct']['critic_32b'] for r in fs2)} | {' / '.join(map(str, g))} |"
        )
    out += [
        "",
        "Not rendered: "
        + ", ".join(f"`runs/{n}` ({k} rows)" for n, k in bugs.items())
        + " (proof runs from pipeline bugs, superseded).",
        "",
    ]
    for d in DOCS:
        rs = [r for r in rows if r["doc"] == d]
        if not rs:
            continue
        out += [
            f"## {d}",
            "",
            "| entity | type | depth | compiles 32B Haiku | chain 32B | 8B Correct | gap "
            "| proof: main | proof: +finish |",
            "|---|---|---|---|---|---|---|---|---|",
        ]
        for r in rs:
            marks = " ".join(
                (
                    mark(r["compiles"]),
                    mark(r["critic"]["critic_32b"], r["compiles"]),
                    mark(r["haiku"], r["compiles"]),
                )
            )
            if r["correct"]["critic_32b"]:
                marks = f"**{marks}**"
            out.append(
                f"| [{r['id']}]({r['id']}.md) | {r['type']} | {r['depth']} | {marks} "
                f"| {mark(r['chain']['critic_32b'])} | {mark(r['correct']['critic_8b_bf16'])} "
                f"| {GAP.get(r['gap'], r['gap'])} | {outcome(r['outcome_main'])} "
                f"| {outcome(r['outcome_finish'])} |"
            )
        out.append("")
    return "\n".join(out).rstrip() + "\n"


# --------------------------------------------------------------------------- main


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    ap.add_argument("--out", type=Path, default=RESULTS / "entities", help="output directory")
    ap.add_argument("--limit", type=int, help="only the first N entities (for testing)")
    args = ap.parse_args()

    check_csvs()
    ents = {r["entity_id"]: r for r in read_jsonl(ENTITIES)}
    ids = IDS.read_text().split()
    if ids != list(ents):
        sys.exit(f"{IDS.name} does not list the entities of {ENTITIES.name} in order")
    src: dict[str, Rows] = {
        "stmt": by_id("statements_deepseek.jsonl"),
        "bt": by_id("backtrans_statements.jsonl"),
        "gap": by_id("mathlib_gap.jsonl"),
        "flags": by_id("flags.jsonl"),
        "proofs": by_id("proofs_deepseek.jsonl"),
        "main": by_id("proofs_assembled_main.jsonl"),
        "fin": by_id("proofs_assembled.jsonl"),
        **{j: by_id(f"{j}_statements.jsonl") for j in JUDGES},
    }
    for k in ("stmt", "bt", "gap", "flags", *JUDGES):
        if set(src[k]) != set(ents):
            sys.exit(f"{k}: entity set differs from {ENTITIES.name}")
    finish_rows = read_jsonl(OUT / "proofs_finish.jsonl")
    finish: dict[str, list[dict[str, Any]]] = {}
    for g in finish_rows:
        finish.setdefault(g["entity_id"], []).append(g)
    check_assemblies(src["main"], src["fin"], set(finish))

    correctness = {j: statement_correctness(j) for j in JUDGES}
    o_main, o_fin = proof_outcomes("proofs_assembled_main.jsonl"), proof_outcomes()
    rows = []
    for eid in ids:
        st = src["stmt"][eid]
        rows.append(
            {
                "id": eid,
                "doc": ents[eid]["doc_id"],
                "type": ents[eid]["type"],
                "depth": ents[eid]["depth"],
                "compiles": st["status"] == "success",
                "at1": bool(st["attempts"]) and st["attempts"][0]["compiles"],
                "critic": {j: src[j][eid]["critic_ok"] for j in JUDGES},
                "haiku": src["bt"][eid]["backtrans_ok"],
                "correct": {j: correctness[j][0][eid] for j in JUDGES},
                "chain": {j: correctness[j][1][eid] for j in JUDGES},
                "outcome_main": o_main.get(eid),
                "outcome_finish": o_fin.get(eid),
                "gap": src["gap"][eid]["mathlib_gap"],
            }
        )
    check_reports(rows)
    print("checked: 8 CSVs = their run logs; assemblies; totals = judges/statements/proofs reports")

    bugs = {p.name: len(read_jsonl(p)) for p in sorted(OUT.glob("bug_proofs_*.jsonl"))}
    order = ids[: args.limit] if args.limit else ids
    args.out.mkdir(parents=True, exist_ok=True)
    row_of = {r["id"]: r for r in rows}
    for eid in order:
        page = entity_page(ents[eid], row_of[eid], ents, src, finish.get(eid, []))
        (args.out / f"{eid}.md").write_text(page, encoding="utf-8")
    (args.out / "README.md").write_text(index_page(rows, bugs), encoding="utf-8")
    print(f"wrote {len(order)} entity pages + README.md -> {args.out}")


if __name__ == "__main__":
    main()
