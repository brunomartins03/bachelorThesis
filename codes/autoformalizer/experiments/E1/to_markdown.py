"""Render an E1 results CSV as human-readable Markdown, one page per MathAtlas entity.

    uv run python experiments/E1/to_markdown.py experiments/E1/results/e1_32b.csv
    uv run python experiments/E1/to_markdown.py results/e1_32b.csv --limit 3 --out /tmp/x

Output (default ``results/<csv stem>/``):

  README.md                  legend, per-run totals, one row per entity with every run's verdicts
  entities/NNN_<uuid8>.md    MathAtlas text and dependencies, then each model/condition side by
                             side: verdicts, final Lean code, CriticLean's final verdict (not its
                             raw reasoning), Haiku's back-translation, flags, and every attempt
                             with its compiler feedback and searches

Nothing is computed from scratch: every verdict comes from the CSV, and every text from
``runs/`` (generations, critic_<judge>.jsonl, backtrans.jsonl, flags.jsonl) or the MathAtlas
parquet. The judge is read from the CSV name (e1_32b.csv -> critic_32b.jsonl). Before writing,
every CSV row is checked against those sources (status, code, turns, metadata, each verdict) and
the totals against summary_<judge>.json; any mismatch aborts.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any

import pyarrow.parquet as pq

HERE = Path(__file__).resolve().parent
RUNS = HERE / "runs"
RESULTS = HERE / "results"
BENCH = HERE.parents[1] / "data/benchmarks/mathatlas/data"
IDS = HERE.parents[1] / "data/e1_ids.txt"

MODEL_ORDER = {"deepseek": 0, "goedel": 1}
COND_ORDER = {c: i for i, c in enumerate(("S1", "S2a", "S2b", "S3a", "S3b"))}
CONDITION_DESC = {
    "S1": "compile-repair loop, N = 8",
    "S2a": "S1 + LeanSearch top-8 premises in the prompt",
    "S2b": "S1 + agentic loogle / leansearch tools (8 searches)",
    "S3a": "S2a + dependency bundle",
    "S3b": "S2b + dependency bundle",
}
CSV_BOOLS = (
    "hard",
    "compiles",
    "compiles_at_1",
    "critic_ok",
    "backtrans_ok",
    "correct",
)
CSV_INTS = ("depth", "turns", "searches", "search_dropped", "prompt_tokens", "completion_tokens")

Key = tuple[str, str, str]


# --------------------------------------------------------------------------- loading


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    with path.open(encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def key(r: dict[str, Any]) -> Key:
    return r["entity_id"], r["model"], r["condition"]


def index(rows: list[dict[str, Any]], what: str) -> dict[Key, dict[str, Any]]:
    out: dict[Key, dict[str, Any]] = {}
    for r in rows:
        if key(r) in out:
            sys.exit(f"duplicate key {key(r)} in {what}")
        out[key(r)] = r
    return out


def parse_bool(s: str, field: str) -> bool | None:
    if s == "":
        return None
    if s in ("True", "False"):
        return s == "True"
    sys.exit(f"unexpected value {s!r} in boolean column {field}")


def read_csv(path: Path) -> list[dict[str, Any]]:
    with path.open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        for c in CSV_BOOLS:
            r[c] = parse_bool(r[c], c)
        for c in CSV_INTS:
            r[c] = int(r[c])
        r["seconds"] = float(r["seconds"])
        # the CSV cannot tell "" (Haiku gave an empty issue) from None (not judged): keep the
        # string, compare it as such, and display the value from backtrans.jsonl
    return rows


def load_mathatlas() -> tuple[dict[str, dict[str, Any]], set[str]]:
    cols = ["uuid", "type", "file_id", "identifier", "text", "entity_links"]
    test = pq.read_table(BENCH / "test-00000-of-00001.parquet", columns=cols).to_pylist()
    hard = pq.read_table(BENCH / "hard-00000-of-00001.parquet", columns=["uuid"]).to_pylist()
    return {r["uuid"]: r for r in test}, {r["uuid"] for r in hard}


# --------------------------------------------------------------------------- validation


def validate(
    rows: list[dict[str, Any]],
    gens: dict[Key, dict[str, Any]],
    crit: dict[Key, dict[str, Any]],
    bt: dict[Key, dict[str, Any]],
    flags: dict[Key, dict[str, Any]],
    ents: dict[str, dict[str, Any]],
    hard: set[str],
    summary: dict[str, Any],
) -> None:
    errors: list[str] = []

    def check(cond: bool, k: Key, msg: str) -> None:
        if not cond:
            errors.append(f"{k}: {msg}")

    keys = [key(r) for r in rows]
    if len(set(keys)) != len(keys):
        errors.append("duplicate (entity, model, condition) rows in the CSV")
    if set(keys) != set(gens):
        errors.append(
            f"CSV rows and generations differ: {len(set(keys) - set(gens))} only in CSV, "
            f"{len(set(gens) - set(keys))} only in runs/gen_*.jsonl"
        )
    for name, judged in (("critic", crit), ("backtrans", bt), ("flags", flags)):
        extra = set(judged) - set(keys)
        if extra:
            errors.append(f"{len(extra)} {name} rows have no CSV row, e.g. {sorted(extra)[0]}")

    for r in rows:
        k = key(r)
        g = gens.get(k)
        if g is None:
            continue
        e = ents.get(r["entity_id"])
        check(e is not None, k, "entity not in the MathAtlas test split")
        if e is not None:
            check(e["type"] == r["type"], k, f"type {r['type']} != MathAtlas {e['type']}")
        check((r["entity_id"] in hard) == r["hard"], k, "hard flag != MathAtlas hard split")
        for f in ("type", "depth", "stratum", "hard", "status"):
            check(g[f] == r[f], k, f"{f}: CSV {r[f]!r} != generation {g[f]!r}")
        check((g["stop_reason"] or "") == r["stop_reason"], k, "stop_reason differs")
        check(g["code"] == r["lean_code"], k, "lean_code != generation code")
        check(len(g["attempts"]) == r["turns"], k, "turns != number of attempts")
        check(r["compiles"] == (g["status"] == "success"), k, "compiles != (status == success)")
        check(
            r["compiles_at_1"] == (g["status"] == "success" and len(g["attempts"]) == 1),
            k,
            "compiles_at_1 inconsistent",
        )
        searches = [s for a in g["attempts"] for s in a["searches"]]
        check(len(searches) == r["searches"], k, "searches count differs")
        check(sum(s["dropped"] for s in searches) == r["search_dropped"], k, "search_dropped")
        c, b = crit.get(k), bt.get(k)
        check(r["compiles"] or (c is None and b is None), k, "non-compiling row was judged")
        check(
            r["critic_ok"] == (c["critic_ok"] if c else None), k, "critic_ok != critic jsonl"
        )
        check(
            r["backtrans_ok"] == (b["backtrans_ok"] if b else None),
            k,
            "backtrans_ok != backtrans.jsonl",
        )
        check(
            r["backtrans_issue"] == ((b["backtrans_issue"] or "") if b else ""),
            k,
            "backtrans_issue != backtrans.jsonl",
        )
        check(r["correct"] == bool(r["critic_ok"] and r["backtrans_ok"]), k, "correct formula")

    # totals against the summary written by `e1.py report`
    for run, s in summary.items():
        if "/" not in run:
            continue
        model, cond = run.split("/")
        rs = [r for r in rows if (r["model"], r["condition"]) == (model, cond)]
        for f in ("compiles_at_1", "compiles", "critic_ok", "backtrans_ok", "correct"):
            mine = f"{sum(bool(r[f]) for r in rs)}/{len(rs)}"
            if mine != s[f]:
                errors.append(f"{run} {f}: CSV gives {mine}, summary says {s[f]}")

    if errors:
        print(f"{len(errors)} consistency errors; nothing written:", file=sys.stderr)
        for m in errors[:50]:
            print("  " + m, file=sys.stderr)
        sys.exit(1)


# --------------------------------------------------------------------------- markdown helpers


def fence(text: str, lang: str = "") -> str:
    """A code block whose fence is longer than any backtick run inside ``text``."""
    longest = max((len(m) for m in re.findall(r"`+", text)), default=0)
    ticks = "`" * max(3, longest + 1)
    return f"{ticks}{lang}\n{text.rstrip()}\n{ticks}"


def details(summary: str, body: str) -> str:
    return f"<details>\n<summary>{summary}</summary>\n\n{body}\n\n</details>"


def cell(text: Any) -> str:
    s = "" if text is None else str(text)
    return s.replace("|", "\\|").replace("\n", "<br>")


def mark(v: bool | None, judged: bool = True) -> str:
    """✔ / ✘; for a judge: ? = output not parsable, · = not judged (did not compile)."""
    if not judged:
        return "·"
    return "?" if v is None else "✔" if v else "✘"


def run_name(r: dict[str, Any]) -> str:
    return f"{r['model']}/{r['condition']}"


def run_sort(k: tuple[str, str]) -> tuple[int, int]:
    return MODEL_ORDER.get(k[0], 99), COND_ORDER.get(k[1], 99)


def verdict_marks(r: dict[str, Any]) -> str:
    """Compiles · CriticLean · Haiku, e.g. ``✔ ✘ ✔``; bold when Correct."""
    s = " ".join(
        (
            mark(r["compiles"]),
            mark(r["critic_ok"], r["compiles"]),
            mark(r["backtrans_ok"], r["compiles"]),
        )
    )
    return f"**{s}**" if r["correct"] else s


# --------------------------------------------------------------------------- pages


LEGEND = """\
Verdicts are written `compiles  CriticLean  Haiku` and are **bold** when the row is Correct
(compiles ∧ CriticLean ∧ Haiku back-translation):

| mark | meaning |
|---|---|
| ✔ | yes / judged correct |
| ✘ | no / judged incorrect |
| ? | the judge answered but its verdict could not be parsed (counts as not correct) |
| · | not judged, because the output did not compile |
"""


def entity_page(
    n: int,
    e: dict[str, Any],
    runs: list[dict[str, Any]],
    gens: dict[Key, dict[str, Any]],
    crit: dict[Key, dict[str, Any]],
    bt: dict[Key, dict[str, Any]],
    flags: dict[Key, dict[str, Any]],
    ents: dict[str, dict[str, Any]],
    judge: str,
) -> str:
    r0 = runs[0]
    out = [
        f"# {n:03d} · {e['identifier'] or '(no identifier)'} · {e['type']}",
        "",
        "[← index](../README.md)",
        "",
        "| field | value |",
        "|---|---|",
        f"| uuid | `{e['uuid']}` |",
        f"| MathAtlas source file | `{e['file_id']}` |",
        f"| type | {e['type']} |",
        f"| dependency depth (stratum) | {r0['depth']} ({r0['stratum']}) |",
        f"| MA-Hard | {'yes' if r0['hard'] else 'no'} |",
        f"| CriticLean judge | {judge} |",
        "",
        "## MathAtlas text",
        "",
        fence(e["text"], "latex"),
        "",
    ]

    links = [v for v in (e["entity_links"] or []) if v != e["uuid"]]
    out += ["## Dependencies (`entity_links`)", ""]
    if not links:
        out += ["None.", ""]
    else:
        out += [
            "S3a/S3b put these texts in the prompt, each cut to 1500 characters; "
            "they are shown here in full.",
            "",
        ]
        for v in links:
            d = ents.get(v)
            if d is None:
                out += [f"- `{v}`: not in the test split, so it was not in the bundle", ""]
                continue
            title = f"{d['identifier'] or '(no identifier)'} ({d['type']}) · <code>{v}</code>"
            out += [details(title, fence(d["text"], "latex")), ""]

    out += [
        "## Verdicts",
        "",
        "| run | status | compiles | at attempt 1 | CriticLean | Haiku | Haiku issue | **Correct** "
        "| turns | trivial tactic |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    for r in runs:
        f = flags.get(key(r), {})
        out.append(
            f"| [{run_name(r)}](#{r['model']}-{r['condition'].lower()}) | {r['status']} | "
            f"{mark(r['compiles'])} | {mark(r['compiles_at_1'])} | "
            f"{mark(r['critic_ok'], r['compiles'])} | {mark(r['backtrans_ok'], r['compiles'])} | "
            f"{cell(bt[key(r)]['backtrans_issue'] if key(r) in bt else None)} | "
            f"**{mark(r['correct'])}** | {r['turns']} | "
            f"{cell(f.get('trivial_tactic'))} |"
        )
    out += ["", "Lean outputs side by side (final `code` of each run):", ""]
    for r in runs:
        code = r["lean_code"] or "(empty: the run produced no code)"
        out += [details(f"{run_name(r)} · {verdict_marks(r)}", fence(code, "lean")), ""]

    for r in runs:
        out += run_section(r, gens[key(r)], crit.get(key(r)), bt.get(key(r)), flags.get(key(r)))
    return "\n".join(out).rstrip() + "\n"


def run_section(
    r: dict[str, Any],
    g: dict[str, Any],
    c: dict[str, Any] | None,
    b: dict[str, Any] | None,
    f: dict[str, Any] | None,
) -> list[str]:
    out = [
        f"## {r['model']} {r['condition']}",
        "",
        f"*{CONDITION_DESC.get(r['condition'], '')}*",
        "",
        "| field | value |",
        "|---|---|",
        f"| status / stop reason | {r['status']} / {r['stop_reason'] or '—'} |",
        f"| verdict (compiles CriticLean Haiku) | {verdict_marks(r)} |",
        f"| Correct | {mark(r['correct'])} |",
        f"| turns | {r['turns']} |",
        f"| searches (dropped) | {r['searches']} ({r['search_dropped']}) |",
        f"| tokens in / out | {r['prompt_tokens']} / {r['completion_tokens']} |",
        f"| LLM seconds | {r['seconds']} |",
    ]
    if f is not None:
        out.append(f"| trivial tactic | {cell(f['trivial_tactic']) or '—'} |")
        out.append(f"| vacuous tactic | {cell(f['vacuous_tactic']) or '—'} |")
    if g.get("error"):
        out.append(f"| error | {cell(g['error'])} |")
    out += ["", "### Final Lean code", ""]
    out += [fence(r["lean_code"] or "(empty: the run produced no code)", "lean"), ""]

    if c is not None:
        verdict = {True: "✔ Correct", False: "✘ Incorrect", None: "? (could not be parsed)"}
        out += [
            "### CriticLean",
            "",
            f"Verdict: **{verdict[c['critic_ok']]}** (the raw reasoning is not shown here; it is "
            "in `runs/critic_<judge>.jsonl`, field `critic_raw`)",
            "",
        ]
    if b is not None:
        out += [
            "### Haiku back-translation",
            "",
            f"Equivalent: **{mark(b['backtrans_ok'])}** · issue: {cell(b['backtrans_issue'])}",
            "",
            "Lean back-translated to English:",
            "",
            fence(b["backtrans_english"], "markdown"),
            "",
            "Comparison with the MathAtlas text:",
            "",
            fence(b["backtrans_raw"], "markdown"),
            "",
        ]

    premises = g.get("premises")
    if premises:
        names = premises.get("names") or []
        body = "\n".join(f"- `{n}`" for n in names) or "(no hits)"
        if premises.get("error"):
            body += f"\n\nerror: {premises['error']}"
        out += [details(f"passive LeanSearch premises ({len(names)})", body), ""]

    if g["attempts"]:
        out += ["### Attempts", ""]
        out += [
            "| # | compiles | uses sorry | timed out | errors (first line; full text below) "
            "| searches |",
            "|---|---|---|---|---|---|",
        ]
        for i, a in enumerate(g["attempts"], 1):
            errs = Counter(m.strip().splitlines()[0] if m.strip() else m for m in a["errors"])
            err = "; ".join(f"{m} ×{k}" if k > 1 else m for m, k in errs.items())
            out.append(
                f"| {i} | {mark(a['compiles'])} | {mark(a['uses_sorry'])} | "
                f"{mark(a['timed_out'])} | {cell(err) or '—'} | {len(a['searches'])} |"
            )
        out.append("")
        for i, a in enumerate(g["attempts"], 1):
            body = [fence(a["code"] or "(empty)", "lean")]
            if a["feedback"]:
                body += ["", "Compiler feedback sent back to the model:", "", fence(a["feedback"])]
            for s in a["searches"]:
                hits = ", ".join(f"`{n}`" for n in s["names"]) or "(no hits)"
                line = f"- {s['source']} `{s['query']}` → {hits}"
                if s["dropped"]:
                    line += f" (dropped {s['dropped']})"
                if s["error"]:
                    line += f" · error: {s['error']}"
                body.append(line if body[-1].startswith("- ") else "\n" + line)
            out += [details(f"attempt {i}", "\n".join(body)), ""]
    return out


def index_page(
    csv_path: Path,
    judge: str,
    order: list[str],
    by_entity: dict[str, list[dict[str, Any]]],
    run_keys: list[tuple[str, str]],
    ents: dict[str, dict[str, Any]],
    pages: dict[str, str],
) -> str:
    rows = [r for u in order for r in by_entity[u]]
    out = [
        f"# E1 results · CriticLean {judge}",
        "",
        f"Generated by `experiments/E1/to_markdown.py` from `{csv_path.name}`, joined with "
        f"`runs/gen_*.jsonl`, `runs/critic_{judge}.jsonl`, `runs/backtrans.jsonl`, "
        "`runs/flags.jsonl` and the MathAtlas test split. Do not edit by hand.",
        "",
        LEGEND,
        "## Totals per run",
        "",
        "| run | condition | compiles@1 | compiles | CriticLean ✔ | CriticLean ? | Haiku ✔ "
        "| Haiku ? | **Correct** |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for m, c in run_keys:
        rs = [r for r in rows if (r["model"], r["condition"]) == (m, c)]
        comp = [r for r in rs if r["compiles"]]

        def n(f: str, rs: list[dict[str, Any]] = rs) -> str:
            return f"{sum(bool(r[f]) for r in rs)}/{len(rs)}"

        out.append(
            f"| {m}/{c} | {CONDITION_DESC.get(c, '')} | {n('compiles_at_1')} | {n('compiles')} | "
            f"{n('critic_ok')} | {sum(r['critic_ok'] is None for r in comp)} | "
            f"{n('backtrans_ok')} | {sum(r['backtrans_ok'] is None for r in comp)} | "
            f"**{n('correct')}** |"
        )
    out += [
        "",
        "`?` columns count compiling outputs whose judge verdict could not be parsed.",
        "",
        "## Entities",
        "",
        "| # | entity | type | depth | hard | " + " | ".join(f"{m}/{c}" for m, c in run_keys) + " |",
        "|---|---|---|---|---|" + "---|" * len(run_keys),
    ]
    for n, u in enumerate(order, 1):
        e, rs = ents[u], {(r["model"], r["condition"]): r for r in by_entity[u]}
        label = cell(e["identifier"] or u[:8])
        marks = " | ".join(verdict_marks(rs[k]) if k in rs else "—" for k in run_keys)
        out.append(
            f"| {n} | [{label}](entities/{pages[u]}) | {e['type']} | {rs[run_keys[0]]['depth']} | "
            f"{'yes' if rs[run_keys[0]]['hard'] else ''} | {marks} |"
        )
    return "\n".join(out) + "\n"


# --------------------------------------------------------------------------- main


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    ap.add_argument("csv", type=Path, help="results/e1_<judge>.csv")
    ap.add_argument("--out", type=Path, help="output directory (default results/<csv stem>/)")
    ap.add_argument("--limit", type=int, help="only the first N entities (for testing)")
    args = ap.parse_args()

    m = re.fullmatch(r"e1_(.+)", args.csv.stem)
    if not m:
        sys.exit("expected a CSV named e1_<judge>.csv")
    judge = m.group(1)
    out_dir = args.out or RESULTS / args.csv.stem

    rows = read_csv(args.csv)
    gens = index([r for p in sorted(RUNS.glob("gen_*.jsonl")) for r in read_jsonl(p)], "gen")
    crit = index(read_jsonl(RUNS / f"critic_{judge}.jsonl"), f"critic_{judge}")
    bt = index(read_jsonl(RUNS / "backtrans.jsonl"), "backtrans")
    flags = index(read_jsonl(RUNS / "flags.jsonl"), "flags")
    summary = json.loads((RESULTS / f"summary_{judge}.json").read_text())
    ents, hard = load_mathatlas()

    validate(rows, gens, crit, bt, flags, ents, hard, summary)
    print(f"validated {len(rows)} rows against runs/, MathAtlas and summary_{judge}.json")

    ids = IDS.read_text().split()
    if set(ids) != {r["entity_id"] for r in rows}:
        sys.exit(f"{IDS} and the CSV list different entities")
    by_entity: dict[str, list[dict[str, Any]]] = {u: [] for u in ids}
    for r in rows:
        by_entity[r["entity_id"]].append(r)
    for rs in by_entity.values():
        rs.sort(key=lambda r: run_sort((r["model"], r["condition"])))
    run_keys = sorted({(r["model"], r["condition"]) for r in rows}, key=run_sort)

    order = ids[: args.limit] if args.limit else ids
    pages = {u: f"{n:03d}_{u[:8]}.md" for n, u in enumerate(ids, 1)}
    (out_dir / "entities").mkdir(parents=True, exist_ok=True)
    for n, u in enumerate(order, 1):
        page = entity_page(n, ents[u], by_entity[u], gens, crit, bt, flags, ents, judge)
        (out_dir / "entities" / pages[u]).write_text(page, encoding="utf-8")
    index_md = index_page(args.csv, judge, order, by_entity, run_keys, ents, pages)
    (out_dir / "README.md").write_text(index_md, encoding="utf-8")
    print(f"wrote {len(order)} entity pages + README.md -> {out_dir}")


if __name__ == "__main__":
    main()
