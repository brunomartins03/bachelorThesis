"""Render the E4 ablations as human-readable Markdown, one page per entity.

    uv run python experiments/E4/to_markdown.py            # -> results/entities/
    uv run python experiments/E4/to_markdown.py --out /tmp/x --limit 5

Output:

  README.md         conditions, totals (as ``e4.py report``), one row per entity
  <entity_id>.md    the informal statement; the statement ablations side by side (E3's full
                    statement vs no_context vs no_bundle: verdicts, Lean code, Haiku
                    back-translation, attempts) for the 79 subset entities; and the proof
                    ablation (E3's have-skeleton main run vs whole-proof: outcomes, the whole-proof
                    Lean file, its check and attempts) for all 94 E3 proof entities. Each page
                    links to the entity's E3 page for the rest (notation, informal proof, the
                    have-skeleton goals).

Nothing new is computed: verdicts merge as ``e4.py``'s :func:`statement_verdicts` /
:func:`verdict`, outcomes come from its :func:`proof_outcomes`. Before writing, every CSV in
``results/`` is checked to be the exact export of its run log, and the totals are checked against
``results/report.txt``; any mismatch aborts. CriticLean's raw reasoning is not shown.
"""

from __future__ import annotations

import argparse
import ast
import importlib.util
import re
import sys
import tempfile
from pathlib import Path
from typing import Any

# md_render, E3/ and E4/e4.py: experiments/ on sys.path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from E3.e3 import ENTITIES  # noqa: E402
from E4.e4 import (  # noqa: E402
    CONDITIONS,
    E3,
    OUT,
    ROOT,
    proof_outcomes,
    statement_verdicts,
    subset,
    verdict,
)
from md_render import attempts_section, cell, details, fence, mark, read_jsonl  # noqa: E402

HERE = Path(__file__).resolve().parent
RESULTS = HERE / "results"
CRITIC = "critic_32b"  # as export_results.sh: e4.py report critic_32b
CONDS = ("full", *CONDITIONS)
DESC = {  # e4.py's docstring
    "full": "E3's statement (context file + dependency bundle)",
    "no_context": "without the context file: no earlier Lean code in the prompt or in scope",
    "no_bundle": "without the dependency bundle (dependency LaTeX and notation)",
}
CSVS = {
    "statements_no_context.csv": "statements_no_context_deepseek.jsonl",
    "statements_no_bundle.csv": "statements_no_bundle_deepseek.jsonl",
    "backtrans_statements.csv": "backtrans_statements.jsonl",
    "critic_32b_statements.csv": "critic_32b_statements.jsonl",
    "proofs_wholeproof.csv": "proofs_wholeproof_deepseek.jsonl",
}
OUTCOME = {
    "full_success": "Full Success",
    "dependency_compromised": "Dependency-Compromised",
    "partial_structural": "Partial Structural",
    "semantic_type": "Semantic-Type",
    "sorry_left": "sorry left",
    "unsolved_goals": "Unsolved goals",
    "syntactic": "Syntactic",
    "timeout": "Timeout",
    "error": "error",
}

Row = dict[str, Any]


def outcome(o: str | None) -> str:
    return "—" if o is None else OUTCOME.get(o, o)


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


def statement_rows(sub: list[str], verdicts: Any) -> dict[str, dict[str, Row]]:
    """cond -> entity -> {run, critic, haiku, correct, bt}."""
    runs: dict[str, dict[str, Row]] = {
        "full": {
            r["entity_id"]: r
            for r in read_jsonl(E3 / "statements_deepseek.jsonl")
            if r["entity_id"] in sub
        }
    }
    for c in CONDITIONS:
        rows = read_jsonl(OUT / f"statements_{c}_deepseek.jsonl")
        runs[c] = {r["entity_id"]: r for r in rows}
        if len(runs[c]) != len(rows) or set(runs[c]) != set(sub):
            sys.exit(f"statements_{c}: not exactly one row per subset entity")
    out: dict[str, dict[str, Row]] = {}
    for c, rs in runs.items():
        out[c] = {}
        for eid, r in rs.items():
            crit, bt = verdict(verdicts, r, "critic_ok"), verdict(verdicts, r, "backtrans_ok")
            out[c][eid] = {
                "run": r,
                "critic": crit,
                "haiku": bt,
                "correct": bool(crit) and bool(bt),
                "v": verdicts.get((eid, r["condition"]), {}),
            }
    return out


def check_report(st: dict[str, dict[str, Row]], skel: dict, whole: dict, sub: list[str]) -> None:
    text = (RESULTS / "report.txt").read_text()
    bad = []
    full_ok = {e: x["correct"] for e, x in st["full"].items()}
    for c in CONDS:
        xs = list(st[c].values())
        comp = sum(x["run"]["status"] == "success" for x in xs)
        at1 = sum(x["run"]["status"] == "success" and len(x["run"]["attempts"]) == 1 for x in xs)
        judged = sum(x["critic"] is not None and x["haiku"] is not None for x in xs)
        mine = [
            len(xs),
            comp,
            at1,
            sum(bool(x["critic"]) for x in xs),
            sum(bool(x["haiku"]) for x in xs),
            sum(x["correct"] for x in xs),
            judged,
        ]
        if c == "full":
            wl = "-"
        else:
            wins = sum(x["correct"] and not full_ok[e] for e, x in st[c].items())
            losses = sum(full_ok[e] and not x["correct"] for e, x in st[c].items())
            wl = f"{wins}/{losses}"
        line = next((x for x in text.splitlines() if x.startswith(c + " ")), "")
        if line.split()[1:9] != [*map(str, mine), wl]:
            bad.append(f"report.txt {line!r} != pages {mine} {wl}")
    for label, keep in (("subset", set(sub)), ("all E3 proofs", set(skel))):
        for name, res in (("skeleton", skel), ("wholeproof", whole)):
            m = re.search(rf"^  {re.escape(label)}\s+{name}\s+n=\s*(\d+) (\{{.*\}})", text, re.M)
            counts: dict[str, int] = {}
            for e in keep:
                if e in res:
                    counts[res[e]] = counts.get(res[e], 0) + 1
            if not m or ast.literal_eval(m.group(2)) != counts or int(m.group(1)) != len(keep):
                bad.append(f"report.txt {label} {name} != pages {len(keep)} {counts}")
    if bad:
        sys.exit("report check failed; nothing written:\n  " + "\n  ".join(bad))


def marks(x: Row) -> str:
    comp = x["run"]["status"] == "success"
    s = " ".join((mark(comp), mark(x["critic"], comp), mark(x["haiku"], comp)))
    return f"**{s}**" if x["correct"] else s


def statement_section(eid: str, st: dict[str, dict[str, Row]]) -> list[str]:
    out = [
        "## Statement ablations",
        "",
        "| condition | compiles (@1) | attempts | CriticLean 32B | Haiku (issue) | **Correct** "
        "| cost |",
        "|---|---|---|---|---|---|---|",
    ]
    for c in CONDS:
        x = st[c][eid]
        r = x["run"]
        comp = r["status"] == "success"
        at1 = comp and len(r["attempts"]) == 1
        issue = cell(x["v"].get("backtrans_issue")) or "—"
        out.append(
            f"| [{c}](#{c}) | {mark(comp)} ({mark(at1)}) | {len(r['attempts'])} "
            f"| {mark(x['critic'], comp)} | {mark(x['haiku'], comp)} ({issue}) "
            f"| **{mark(x['correct'])}** | ${r['cost_usd']:.5f} |"
        )
    out += ["", "Lean statements side by side:", ""]
    for c in CONDS:
        x = st[c][eid]
        out += [details(f"{c} · {marks(x)}", fence(x["run"]["code"] or "(empty)", "lean")), ""]
    for c in CONDS:
        x, r = st[c][eid], st[c][eid]["run"]
        out += [
            f"### {c}",
            "",
            f"*{DESC[c]}*",
            "",
            f"Status / stop reason: {r['status']} / {r['stop_reason'] or '—'}",
            "",
            fence(r["code"] or "(empty)", "lean"),
            "",
            f"CriticLean 32B: **{mark(x['critic'], r['status'] == 'success')}** (raw reasoning in "
            f"`{'../E3/runs' if c == 'full' else 'runs'}/{CRITIC}_statements.jsonl`)",
            "",
        ]
        if x["v"].get("backtrans_english") is not None:
            out += [
                f"Haiku: **{mark(x['haiku'])}**, issue: "
                f"{cell(x['v'].get('backtrans_issue')) or '—'}",
                "",
                "Lean back-translated to English by Haiku:",
                "",
                fence(x["v"]["backtrans_english"] or "(none)", "markdown"),
                "",
                "Haiku's comparison with the informal statement:",
                "",
                fence(x["v"]["backtrans_raw"] or "(none)", "markdown"),
                "",
            ]
        if c == "full":
            out += ["Attempts: on the E3 page.", ""]
        else:
            out += attempts_section(r["attempts"], "####")
    return out


def proof_section(eid: str, sk: Row, w: Row, o_sk: str, o_w: str) -> list[str]:
    p, f = w["proof"], w["final"]
    logged = w["outcome"] if w["outcome"] is not None else "null"
    out = [
        "## Proof ablation: have-skeleton (E3 main run) vs whole-proof",
        "",
        "| | have-skeleton (E3) | whole-proof |",
        "|---|---|---|",
        f"| **outcome** | **{outcome(o_sk)}** | **{outcome(o_w)}** |",
        f"| outcome as logged | {outcome(sk['outcome'])} | {logged} |",
        f"| status / stop reason | {sk['skeleton']['status']} / "
        f"{sk['skeleton']['stop_reason'] or '—'} | {p['status']} / {p['stop_reason'] or '—'} |",
        f"| attempts | skeleton {len(sk['skeleton']['attempts'])}, goals {len(sk['goals'])} "
        f"({sk['goals_solved']} solved) | {len(p['attempts'])} |",
        f"| cost | ${sk['cost_usd']:.5f} | ${w['cost_usd']:.5f} |",
        "",
    ]
    if w["outcome"] is None:
        out += [
            "The whole-proof run was logged without an outcome; `e4.py report` counts it as "
            "*sorry left* (its last attempt compiles with `sorry`).",
            "",
        ]
    out += ["### Whole-proof run", ""]
    if f is not None:
        errs = "; ".join(sorted(set(f["errors"]))) if f["errors"] else "—"
        out += [
            "Final check (the accepted file with `#print axioms`):",
            "",
            "| field | value |",
            "|---|---|",
            f"| compiles | {mark(f['compiles'])} |",
            f"| uses sorry | {mark(f['uses_sorry'])} |",
            f"| axioms | {cell(', '.join(f['axioms'] or [])) or '—'} |",
            f"| errors (distinct) | {cell(errs)} |",
            "",
        ]
    out += [
        fence(p["code"] or "(empty: no attempt was accepted)", "lean"),
        "",
        *attempts_section(p["attempts"], "####"),
    ]
    return out


def entity_page(
    e: Row, in_sub: bool, st: dict[str, dict[str, Row]], sk: Row, w: Row, o_sk: str, o_w: str
) -> str:
    eid = e["entity_id"]
    out = [
        f"# {eid}",
        "",
        f"[← index](README.md) · [E3 page](../../../E3/results/entities/{eid}.md) (notation, "
        "informal proof, statement attempts, have-skeleton goals)",
        "",
        "| field | value |",
        "|---|---|",
        f"| document | {e['doc_id']} ({e['area']}) |",
        f"| type | {e['type']} |",
        f"| dependency depth | {e['depth']} |",
        f"| in the E4 statement subset (depth ≥ 1, informal proof) | {mark(in_sub)} |",
        "",
        "## Informal statement",
        "",
        fence(e["statement_tex"], "latex"),
        "",
    ]
    if in_sub:
        out += statement_section(eid, st)
    out += proof_section(eid, sk, w, o_sk, o_w)
    return "\n".join(out).rstrip() + "\n"


def index_page(
    ids: list[str], sub: list[str], ents: dict[str, Row], st: dict, o_sk: dict, o_w: dict
) -> str:
    out = [
        "# E4 results · ablations per entity",
        "",
        "Generated by `experiments/E4/to_markdown.py` from `runs/`, E3's runs and `e4.py`'s own "
        "verdict and outcome logic; checked against the CSVs and `report.txt` in `results/`. Do "
        "not edit by hand.",
        "",
        "Statement conditions (on the 79-entity subset; judge CriticLean 32B + Haiku):",
        "",
        *(f"- **{c}**: {DESC[c]}" for c in CONDS),
        "",
        "Proof conditions (on all 94 E3 proof entities): E3's have-skeleton main run vs "
        "whole-proof (the statement proved in one unit, N = 8, 8 searches). Outcomes are resolved "
        "as in E3: Full Success needs every dependency sound under the same condition.",
        "",
        "Verdict marks: `compiles CriticLean Haiku`, bold when Correct; ✔ yes · ✘ no · ? judge "
        "answer not parsable · · not judged.",
        "",
        "## Statements (79)",
        "",
        "| condition | compiles | compiles@1 | CriticLean ✔ | Haiku ✔ | **Correct** |",
        "|---|---|---|---|---|---|",
    ]
    for c in CONDS:
        xs = list(st[c].values())
        comp = [x for x in xs if x["run"]["status"] == "success"]
        out.append(
            f"| {c} | {len(comp)} | {sum(len(x['run']['attempts']) == 1 for x in comp)} "
            f"| {sum(bool(x['critic']) for x in xs)} | {sum(bool(x['haiku']) for x in xs)} "
            f"| **{sum(x['correct'] for x in xs)}** |"
        )
    out += [
        "",
        "## Proofs",
        "",
        "| entities | condition | "
        + " | ".join(OUTCOME[k] for k in ("full_success", "dependency_compromised"))
        + " | other |",
        "|---|---|---|---|---|",
    ]
    for label, keep in (("subset (79)", set(sub)), ("all (94)", set(ids))):
        for name, res in (("have-skeleton", o_sk), ("whole-proof", o_w)):
            vals = [res[e] for e in keep]
            other: dict[str, int] = {}
            for v in vals:
                if v not in ("full_success", "dependency_compromised"):
                    other[outcome(v)] = other.get(outcome(v), 0) + 1
            out.append(
                f"| {label} | {name} | {vals.count('full_success')} "
                f"| {vals.count('dependency_compromised')} "
                f"| {', '.join(f'{k} {n}' for k, n in sorted(other.items()))} |"
            )
    out += [
        "",
        "Not rendered: `runs/budget_stop_wholeproof.jsonl` (1 row: the whole-proof run of "
        "`unb-AryelKathleenDeAraujoSilva_lem_2_4_2` stopped by the API's insufficient-balance "
        "error; the entity's counted run is in `proofs_wholeproof_deepseek.jsonl`).",
        "",
        "## Entities",
        "",
        "| entity | type | depth | full | no_context | no_bundle | have-skeleton | whole-proof |",
        "|---|---|---|---|---|---|---|---|",
    ]
    subset_ids = set(sub)
    for e in ids:
        s = [marks(st[c][e]) if e in subset_ids else "—" for c in CONDS]
        out.append(
            f"| [{e}]({e}.md) | {ents[e]['type']} | {ents[e]['depth']} | {' | '.join(s)} "
            f"| {outcome(o_sk[e])} | {outcome(o_w[e])} |"
        )
    return "\n".join(out) + "\n"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    ap.add_argument("--out", type=Path, default=RESULTS / "entities", help="output directory")
    ap.add_argument("--limit", type=int, help="only the first N entities (for testing)")
    args = ap.parse_args()

    check_csvs()
    ents = {r["entity_id"]: r for r in read_jsonl(ENTITIES)}
    sub = subset()
    st = statement_rows(sub, statement_verdicts(CRITIC))
    skel = {r["entity_id"]: r for r in read_jsonl(E3 / "proofs_deepseek.jsonl")}
    whole_rows = read_jsonl(OUT / "proofs_wholeproof_deepseek.jsonl")
    whole = {r["entity_id"]: r for r in whole_rows}
    if len(whole) != len(whole_rows) or set(whole) != set(skel):
        sys.exit("whole-proof rows are not one per E3 proof entity")
    stopped = read_jsonl(OUT / "budget_stop_wholeproof.jsonl")
    if [r["entity_id"] for r in stopped] != ["unb-AryelKathleenDeAraujoSilva_lem_2_4_2"]:
        sys.exit("budget_stop_wholeproof.jsonl changed; update the index note")
    o_sk, o_w = proof_outcomes()
    check_report(st, o_sk, o_w, sub)
    print("checked: 5 CSVs = their run logs; totals = report.txt")

    ids = [e for e in ents if e in skel]  # E3 entity order
    order = ids[: args.limit] if args.limit else ids
    args.out.mkdir(parents=True, exist_ok=True)
    in_sub = set(sub)
    for e in order:
        page = entity_page(ents[e], e in in_sub, st, skel[e], whole[e], o_sk[e], o_w[e])
        (args.out / f"{e}.md").write_text(page, encoding="utf-8")
    (args.out / "README.md").write_text(index_page(ids, sub, ents, st, o_sk, o_w), encoding="utf-8")
    print(f"wrote {len(order)} entity pages + README.md -> {args.out}")


if __name__ == "__main__":
    main()
