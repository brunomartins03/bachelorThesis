"""Render the E2 results CSV as human-readable Markdown, one page per AutoformBench task.

    uv run python experiments/E2/to_markdown.py experiments/E2/results/runs_deepseek.csv
    uv run python experiments/E2/to_markdown.py results/runs_deepseek.csv --out /tmp/x

Output (default ``results/<csv stem>/``):

  README.md               totals, one row per task next to the leaderboard's DeepSeek result, and
                          the discarded bug runs
  tasks/NN_<id>.md        the task files (if the AutoformBench checkout is present), the grader
                          verdict, the comparison with the leaderboard, the final Lean file, cost,
                          and every attempt with its compiler feedback and searches; then any
                          discarded bug run of that task

Nothing is computed from scratch: verdicts and costs come from the CSV, texts from
``runs/runs_deepseek.jsonl`` (and ``runs/bug_*.jsonl``, shown apart and never counted). The task
files (``Submission.lean``, ``ChallengeDeps.lean``) are read from
``data/benchmarks/autoformbench/workspaces/<id>/`` only when that checkout exists; the run logs do
not store them, so without it the pages say so. Before writing, every CSV row is checked against
the run log (every field, cost against the tokens, verdict against status and grader reason) and
the task list against ``data/e2_ids.txt``; any mismatch aborts.

The leaderboard columns are copied from AutoformBench's ``leaderboard_data/deepseek-v4.1-flash.csv``
(when present); every task must have one row there, solved for at most $0.12 (E2's selection rule).
"""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path
from typing import Any

# md_render lives one level up, in experiments/
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from md_render import attempts_section, cell, fence, read_jsonl  # noqa: E402

HERE = Path(__file__).resolve().parent
RUNS = HERE / "runs"
RESULTS = HERE / "results"
ROOT = HERE.parents[1]
BENCH = ROOT / "data/benchmarks/autoformbench"
IDS = ROOT / "data/e2_ids.txt"
LEADERBOARD = BENCH / "leaderboard_data/deepseek-v4.1-flash.csv"
SELECTION_MAX_USD = 0.12  # E2 tasks: solved by DeepSeek on the leaderboard for at most this
# wording follows the AutoformBench README ("Pass rates should be compared together with each
# run's model, agent scaffold, source access, tool access, token budget, and stopping policy")
LB_NOTE = (
    "Leaderboard = AutoformBench's published DeepSeek V4.1 Flash run "
    "(`leaderboard_data/deepseek-v4.1-flash.csv`). It is not directly comparable: it used its "
    "own agent scaffold, tools, token budget and stopping policy, and source excerpts that our "
    "run did not see (not redistributed with the benchmark); its turns are agent turns, ours are "
    "compile-repair attempts; its cost prices cached input reads at the cached rate, ours prices "
    "all input as uncached (an upper bound)."
)

# as e2.py (not imported: it needs the AutoformBench checkout at import time)
PRICE = (0.30, 1.20)  # $ per 1M input / output tokens, all input priced uncached
FIELDS = ("problem_id", "verdict", "reason", "cost_usd", "level", "kind", "status", "stop_reason")
# milestones.md, E2: both made the fast check too lenient on a missing `universe u v`; the task
# was rerun after the second fix
BUGS = {
    "bug_autoimplicit": "the fast check did not set `autoImplicit = false` (the benchmark "
    "lakefile does), so it was too lenient on a missing `universe u v`",
    "bug_universe": "ChallengeDeps' `universe` lines leaked into the attempt, so the fast check "
    "was too lenient on a missing `universe u v`",
}


def tokens(attempts: list[dict[str, Any]]) -> tuple[int, int]:
    return (
        sum(a["usage"].get("input_tokens", 0) for a in attempts),
        sum(a["usage"].get("output_tokens", 0) for a in attempts),
    )


def validate(rows: list[dict[str, str]], runs: dict[str, dict[str, Any]], ids: list[str]) -> None:
    errors: list[str] = []
    pids = [r["problem_id"] for r in rows]
    if len(set(pids)) != len(pids):
        errors.append("duplicate problem_id in the CSV")
    if set(pids) != set(runs):
        errors.append(f"CSV tasks {sorted(pids)} != run-log tasks {sorted(runs)}")
    if set(pids) != set(ids):
        errors.append(f"CSV tasks != {IDS.name}")
    for r in rows:
        g = runs.get(r["problem_id"])
        if g is None:
            continue
        pid = r["problem_id"]
        for f in FIELDS:
            if r[f] != str(g[f]):
                errors.append(f"{pid}: {f} CSV {r[f]!r} != run log {g[f]!r}")
        if r["code"] != g["code"]:
            errors.append(f"{pid}: code != run log code")
        t = tokens(g["attempts"])
        cost = round(sum(n * p for n, p in zip(t, PRICE, strict=True)) / 1e6, 4)
        if cost != g["cost_usd"]:
            errors.append(f"{pid}: cost {g['cost_usd']} != priced tokens {cost}")
        if g["status"] != "success" and (g["verdict"], g["reason"]) != ("unsolved", ""):
            errors.append(f"{pid}: not compiled but verdict {g['verdict']!r}")
        if g["verdict"] == "accepted" and not g["reason"].startswith("ACCEPTED"):
            errors.append(f"{pid}: accepted but grader reason {g['reason']!r}")
    if errors:
        print(f"{len(errors)} consistency errors; nothing written:", file=sys.stderr)
        for m in errors:
            print("  " + m, file=sys.stderr)
        sys.exit(1)


VERDICT = {
    "accepted": "✔ accepted",
    "rejected": "✘ rejected",
    "unsolved": "· unsolved",
    "error": "? error",
}


def run_body(g: dict[str, Any], heading: str) -> list[str]:
    t = tokens(g["attempts"])
    searches = [s for a in g["attempts"] for s in a["searches"]]
    out = [
        "| field | value |",
        "|---|---|",
        f"| grader verdict | **{VERDICT.get(g['verdict'], g['verdict'])}** |",
        f"| grader reason | {cell(g['reason']) or '—'} |",
        f"| status / stop reason | {g['status']} / {g['stop_reason'] or '—'} |",
        f"| attempts | {len(g['attempts'])} |",
        f"| searches (dropped) | {len(searches)} ({sum(s['dropped'] for s in searches)}) |",
        f"| tokens in / out | {t[0]} / {t[1]} |",
        f"| cost (token-priced, upper bound) | ${g['cost_usd']:.4f} |",
        f"| LLM seconds | {round(sum(a['llm_seconds'] for a in g['attempts']), 1)} |",
        "",
        f"{heading} Final Lean file",
        "",
        fence(g["code"] or "(empty: the run produced no code)", "lean"),
        "",
    ]
    return out + [
        line.replace("### ", heading + " ", 1) for line in attempts_section(g["attempts"])
    ]


def task_files(pid: str) -> list[str]:
    ws = BENCH / "workspaces" / pid
    if not ws.is_dir():
        return [
            "Not available: the AutoformBench checkout (`data/benchmarks/autoformbench/`, "
            "rev `af1aa38`) is not on this machine, and the run log does not store the task "
            "files. Re-run this script once it is there to include `Submission.lean` and "
            "`ChallengeDeps.lean`.",
            "",
        ]
    out = []
    for name in ("Submission.lean", "ChallengeDeps.lean"):
        f = ws / name
        if f.exists():
            out += [f"`{name}`:", "", fence(f.read_text(encoding="utf-8"), "lean"), ""]
        else:
            out += [f"`{name}`: not in the workspace.", ""]
    return out


def load_leaderboard(ids: list[str]) -> dict[str, dict[str, str]] | None:
    if not LEADERBOARD.exists():
        return None
    with LEADERBOARD.open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    errors = []
    for pid in ids:
        mine = [r for r in rows if r["problem_id"] == pid]
        if len(mine) != 1:
            errors.append(f"{pid}: {len(mine)} leaderboard rows")
        elif mine[0]["passed"] != "true" or float(mine[0]["cost_usd"]) > SELECTION_MAX_USD:
            errors.append(f"{pid}: leaderboard row breaks the selection rule: {mine[0]}")
    if errors:
        sys.exit("leaderboard check failed:\n  " + "\n  ".join(errors))
    return {r["problem_id"]: r for r in rows if r["problem_id"] in ids}


def lb_result(r: dict[str, str]) -> str:
    return "✔ passed" if r["passed"] == "true" else "✘ not passed"


def comparison(g: dict[str, Any], lb: dict[str, str]) -> list[str]:
    t = tokens(g["attempts"])
    return [
        "## Comparison with the leaderboard",
        "",
        LB_NOTE,
        "",
        "| | ours | leaderboard |",
        "|---|---|---|",
        f"| result | {VERDICT.get(g['verdict'], g['verdict'])} | {lb_result(lb)} |",
        f"| stop / end reason | {g['stop_reason'] or '—'} | {lb['end_reason']} |",
        f"| cost | ${g['cost_usd']:.4f} | ${lb['cost_usd']} |",
        f"| attempts (ours) / turns (leaderboard) | {len(g['attempts'])} | {lb['turns']} |",
        f"| input tokens | {t[0]} | {lb['input_tokens']} ({lb['cached_read_tokens']} cached "
        f"reads, {lb['cache_write_tokens']} cache writes) |",
        f"| output tokens | {t[1]} | {lb['output_tokens']} |",
        f"| context compactions | — | {lb['compactions']} |",
        f"| added code (lines) | — | {lb['added_code_loc']} |",
        "",
    ]


def task_page(
    n: int,
    g: dict[str, Any],
    bugs: list[tuple[str, dict[str, Any]]],
    lb: dict[str, str] | None,
) -> str:
    pid = g["problem_id"]
    out = [
        f"# {n:02d} · {pid}",
        "",
        "[← index](../README.md)",
        "",
        "## Task (AutoformBench)",
        "",
        *task_files(pid),
        *(comparison(g, lb) if lb else []),
        "## Run (DeepSeek V4.1 Flash, E1 S2b loop at `lean_proof` level)",
        "",
        *run_body(g, "###"),
    ]
    for name, b in bugs:
        out += [
            f"## Discarded run: {name} (not counted)",
            "",
            f"Kept in `runs/{name}_runs_deepseek.jsonl`. "
            f"Cause: {BUGS.get(name, 'see milestones')}. "
            "The task was rerun after both fixes; the run above is the counted one.",
            "",
            *run_body(b, "###"),
        ]
    return "\n".join(out).rstrip() + "\n"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    ap.add_argument("csv", type=Path, help="results/runs_deepseek.csv")
    ap.add_argument("--out", type=Path, help="output directory (default results/<csv stem>/)")
    args = ap.parse_args()
    out_dir = args.out or RESULTS / args.csv.stem

    with args.csv.open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    runs = {r["problem_id"]: r for r in read_jsonl(RUNS / "runs_deepseek.jsonl")}
    if len(runs) != len(read_jsonl(RUNS / "runs_deepseek.jsonl")):
        sys.exit("duplicate problem_id in runs_deepseek.jsonl")
    ids = IDS.read_text().split()
    validate(rows, runs, ids)
    print(f"validated {len(rows)} rows against runs/runs_deepseek.jsonl and {IDS.name}")
    lbs = load_leaderboard(ids)
    print("leaderboard: " + (f"{len(lbs)} rows checked" if lbs else "not found, columns left out"))

    bugs: dict[str, list[tuple[str, dict[str, Any]]]] = {}
    for p in sorted(RUNS.glob("bug_*_runs_deepseek.jsonl")):
        name = p.name.removesuffix("_runs_deepseek.jsonl")
        for b in read_jsonl(p):
            bugs.setdefault(b["problem_id"], []).append((name, b))

    order = ids  # data/e2_ids.txt order (the log is in run order; one task was rerun last)
    pages = {pid: f"{n:02d}_{pid}.md" for n, pid in enumerate(order, 1)}
    (out_dir / "tasks").mkdir(parents=True, exist_ok=True)
    for n, pid in enumerate(order, 1):
        page = task_page(n, runs[pid], bugs.get(pid, []), lbs[pid] if lbs else None)
        (out_dir / "tasks" / pages[pid]).write_text(page, encoding="utf-8")

    solved = sum(runs[p]["verdict"] == "accepted" for p in order)
    cost = sum(runs[p]["cost_usd"] for p in order)
    have_bench = (BENCH / "workspaces").is_dir()
    md = [
        "# E2 results · AutoformBench proofs",
        "",
        f"Generated by `experiments/E2/to_markdown.py` from `{args.csv.name}`, joined with "
        "`runs/runs_deepseek.jsonl` and `runs/bug_*.jsonl`. Do not edit by hand.",
        "",
        "DeepSeek V4.1 Flash with the E1 S2b loop at `lean_proof` level (40 attempts, 8 searches), "
        "graded by the benchmark's Comparator + independent-kernel replay. The 5 tasks are among "
        f"those DeepSeek solved on the leaderboard for ≤ ${SELECTION_MAX_USD:.2f}, so this is a "
        "solve rate on the cheapest-solved tasks, not on AutoformBench.",
        "",
        f"**Solved {solved}/{len(order)}, cost ${cost:.2f}** (token-priced, all input uncached: "
        "an upper bound).",
        "",
        "Task files: "
        + ("included." if have_bench else "**not included** (AutoformBench checkout missing)."),
        "",
        "## Tasks",
        "",
    ]
    if lbs:
        lb_solved = sum(lbs[p]["passed"] == "true" for p in order)
        lb_cost = sum(float(lbs[p]["cost_usd"]) for p in order)
        md += [
            f"Leaderboard on the same tasks: **solved {lb_solved}/{len(order)}, cost "
            f"${lb_cost:.2f}**. {LB_NOTE}",
            "",
            "| # | task | verdict | status / stop | attempts | searches | cost "
            "| leaderboard | lb cost | lb turns |",
            "|---|---|---|---|---|---|---|---|---|---|",
        ]
    else:
        md += [
            "| # | task | verdict | status / stop | attempts | searches | cost |",
            "|---|---|---|---|---|---|---|",
        ]
    for n, pid in enumerate(order, 1):
        g = runs[pid]
        s = sum(len(a["searches"]) for a in g["attempts"])
        md.append(
            f"| {n} | [{pid}](tasks/{pages[pid]}) | **{VERDICT.get(g['verdict'], g['verdict'])}** "
            f"| {g['status']} / {g['stop_reason'] or '—'} | {len(g['attempts'])} | {s} "
            f"| ${g['cost_usd']:.4f} |"
            + (
                f" {lb_result(lbs[pid])} | ${lbs[pid]['cost_usd']} | {lbs[pid]['turns']} |"
                if lbs
                else ""
            )
        )
    if bugs:
        md += [
            "",
            "## Discarded bug runs (not counted)",
            "",
            "| task | run | cause | verdict | grader reason |",
            "|---|---|---|---|---|",
        ]
        for pid, bs in sorted(bugs.items()):
            for name, b in bs:
                link = f"[{pid}](tasks/{pages[pid]})" if pid in pages else pid
                md.append(
                    f"| {link} | {name} | {cell(BUGS.get(name, ''))} | "
                    f"{VERDICT.get(b['verdict'], b['verdict'])} | {cell(b['reason'])} |"
                )
    (out_dir / "README.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"wrote {len(order)} task pages + README.md -> {out_dir}")


if __name__ == "__main__":
    main()
