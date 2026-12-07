"""E4 (plan §5): ablations on the E3 corpus.

Subset (user, 2026-11-28): the 79 E3 entities of depth >= 1 with an informal proof
(``data/e4_ids.txt``, written by ``ids``). Each ablation switches off one component of the E3
pipeline and keeps the rest:

  statements no_context   E3 statements without the context file: no earlier Lean code in the
                          prompt or in scope when compiling (H4)
  statements no_bundle    E3 statements without the dependency bundle (dependency LaTeX and
                          notation); the context file is E3's, fixed (H2 on real data)
  wholeproof              the E3 statement proved in one unit (``lean_proof``, N = 8,
                          8 searches) instead of have-skeleton + goals; same context file. Run on
                          every E3 proof entity (94), so dependency chains resolve; reported on
                          the 79 and on all 94
  recheck                 re-runs the final ``#print axioms`` check of every accepted whole proof
                          (Lean only, no LLM) and rewrites ``outcome`` / ``final`` in
                          runs/proofs_wholeproof_deepseek.jsonl; the rows as first classified
                          are kept in runs/bug_wholeproof_axioms.jsonl (see :func:`final_check`)
  judge critic|backtrans NAME   judges the ablation statements (-> runs/<NAME>_statements.jsonl)
  report                  ablations vs E3 full on the same entities, and E3 statement success
                          at retry budget N = 1, 2, 4, 8 (from the E3 logs, no new runs)

Context-file ablation for proofs: not run (budget; user, 2026-11-28). Outputs in ``runs/``;
every phase resumes from what it already wrote.

Usage (from experiments/E4/): ``python e4.py ids | statements COND | wholeproof | recheck |
judge ... | report NAME``. Paths: ``runs/`` is experiments/E4/runs, E3's outputs are read from
experiments/E3/runs; ``data/`` is codes/autoformalizer/data.
"""

from __future__ import annotations

import json
import re
import sys
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

# E0/, E1/ and E3/ live one level up, in experiments/
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from E0.e0_smoke import append, read_jsonl, spec  # noqa: E402
from E1.e1 import CACHE, N_ATTEMPTS, TOP_K, LockedServer, haiku  # noqa: E402
from E3.e3 import (  # noqa: E402
    ENTITIES,
    ROOT,
    STANDARD_AXIOMS,
    _class_of,
    dependency_bundle,
    proof_contexts,
    statement_task,
    usage_cost,
)
from E3.e3 import OUT as E3  # noqa: E402

from autoformalizer.graph import build_unit_graph, run_unit
from autoformalizer.judge import back_translate, critic
from autoformalizer.lean import LeanServer
from autoformalizer.llm import make_llm
from autoformalizer.prompts import Task
from autoformalizer.search import MathlibSearch
from autoformalizer.skeleton import FixedTargetChecker, axioms, split_target

OUT = Path(__file__).resolve().parent / "runs"  # experiments/E4/runs
IDS = ROOT / "data/e4_ids.txt"
CONDITIONS = ("no_context", "no_bundle")
BUDGET_USD = 27.5  # logged (uncached) $; $8 -> $21 -> $27.5 (user: last 8 entities, balance $3.98)


def ids() -> None:
    rows = read_jsonl(ENTITIES)
    IDS.write_text(
        "".join(e["entity_id"] + "\n" for e in rows if e["depth"] > 0 and e["proof_tex"])
    )
    print(len(IDS.read_text().split()), "ids")


def subset() -> list[str]:
    return IDS.read_text().split()


def spent() -> float:
    return sum(r["cost_usd"] for f in OUT.glob("*_deepseek.jsonl") for r in read_jsonl(f))


def statements(cond: str) -> None:
    assert cond in CONDITIONS
    rows = read_jsonl(ENTITIES)
    by_id = {r["entity_id"]: r for r in rows}
    contexts = proof_contexts(
        rows, {r["entity_id"]: r for r in read_jsonl(E3 / "statements_deepseek.jsonl")}
    )
    OUT.mkdir(parents=True, exist_ok=True)
    out, lock = OUT / f"statements_{cond}_deepseek.jsonl", threading.Lock()
    done = {r["entity_id"] for r in read_jsonl(out)}
    total = [spent()]

    with LockedServer(timeout=120.0) as lean:
        search = MathlibSearch(lean, CACHE, limit=TOP_K)
        graph = build_unit_graph(
            make_llm(spec("deepseek")), lean, search=search, max_searches=TOP_K
        )

        def one(eid: str) -> None:
            with lock:
                if total[0] >= BUDGET_USD:
                    return
            e = by_id[eid]
            task = statement_task(e, by_id, "" if cond == "no_context" else contexts[eid])
            if cond == "no_bundle":
                task.dependencies = ""
            record = run_unit(graph, task, N_ATTEMPTS)
            tin, tout, cost = usage_cost(record["attempts"])
            row = {
                "entity_id": eid,
                "model": "deepseek-flash",
                "condition": cond,
                **record,
                "input_tokens": tin,
                "output_tokens": tout,
                "cost_usd": round(cost, 5),
            }
            append(out, row, lock)
            with lock:
                total[0] += cost
            print(
                eid,
                record["status"],
                len(record["attempts"]),
                f"${cost:.4f} (total ${total[0]:.2f})",
                flush=True,
            )

        with ThreadPoolExecutor(4) as pool:  # the context is E3's, so entities are independent
            list(pool.map(one, [x for x in subset() if x not in done]))


_TRAILING_ENDS_RE = re.compile(r"(?:\n[ \t]*end(?:[ \t]+\S+)?[ \t]*)+\s*$")


def final_check(lean: Any, code: str, target: Any, ctx: str) -> tuple[str, dict[str, Any]]:
    """Outcome of an accepted whole proof: ``proved`` if it compiles with ``#print axioms``
    listing only the standard axioms (and ``sorryAx`` from earlier ``sorry`` stubs), else
    ``semantic_type``; and the check record.

    ``#print axioms`` goes before the code's trailing ``end`` lines, so the theorem's name
    resolves inside its namespace. (Bug fixed 2026-12-07: appended after them, it raised
    ``Unknown constant`` for the 19 statements formalized inside a ``namespace``, which were
    then counted as Semantic-Type; ``recheck`` reclassified the logged proofs.)"""
    ends = _TRAILING_ENDS_RE.search(code)
    body, tail = (code[: ends.start()], ends.group()) if ends else (code, "")
    check = lean.check(f"{body}\n\n#print axioms {target.name}{tail}", ctx)
    ax = axioms(check)
    ok = check.compiles and ax is not None and set(ax) <= STANDARD_AXIOMS | {"sorryAx"}
    return ("proved" if ok else "semantic_type"), {"axioms": ax, **check.to_dict()}


def wholeproof() -> None:
    rows = read_jsonl(ENTITIES)
    by_id = {r["entity_id"]: r for r in rows}
    stmts = {r["entity_id"]: r for r in read_jsonl(E3 / "statements_deepseek.jsonl")}
    contexts = proof_contexts(rows, stmts)
    OUT.mkdir(parents=True, exist_ok=True)
    out, lock = OUT / "proofs_wholeproof_deepseek.jsonl", threading.Lock()
    done = {r["entity_id"] for r in read_jsonl(out)}
    todo = [
        r["entity_id"]
        for r in read_jsonl(E3 / "proofs_deepseek.jsonl")
        if r["entity_id"] not in done
    ]
    llm = make_llm(spec("deepseek"))
    total = [spent()]

    with LockedServer(timeout=120.0) as lean:
        search = MathlibSearch(lean, CACHE, limit=TOP_K)

        def one(eid: str) -> None:
            with lock:
                if total[0] >= BUDGET_USD:
                    return
            e = by_id[eid]
            row: dict[str, Any] = {
                "entity_id": eid,
                "model": "deepseek-flash",
                "condition": "wholeproof",
            }
            target = split_target(stmts[eid]["code"])
            if target is None:
                append(out, {**row, "outcome": "unparsed", "cost_usd": 0.0}, lock)
                return
            ctx = "\n\n".join(x for x in (contexts[eid], target.prelude) if x.strip())
            task = Task(
                latex=e["statement_tex"],
                level="lean_proof",
                kind=e["type"],
                title=e["provenance"]["title"],
                proof=e["proof_tex"],
                macros=e["macros"],
                section=e["provenance"]["section"],
                lean_context=ctx,
                lean_target=target.stub(),
                dependencies=dependency_bundle(e, by_id, "depends_on"),
            )
            graph = build_unit_graph(
                llm, FixedTargetChecker(lean, target.statement), search=search, max_searches=TOP_K
            )  # type: ignore[arg-type]
            record = run_unit(graph, task, N_ATTEMPTS)
            cost = usage_cost(record["attempts"])[2]
            final = None
            if record["status"] == "success":
                outcome, final = final_check(lean, record["code"], target, ctx)
            else:
                outcome = _class_of(record) or "sorry_left"  # compiles, sorry kept
            row.update(proof=record, final=final, outcome=outcome, cost_usd=round(cost, 5))
            append(out, row, lock)
            with lock:
                total[0] += cost
            print(
                eid,
                outcome,
                len(record["attempts"]),
                f"${cost:.4f} (total ${total[0]:.2f})",
                flush=True,
            )

        with ThreadPoolExecutor(4) as pool:
            list(pool.map(one, todo))


def recheck() -> None:
    """Re-run :func:`final_check` on every accepted whole proof from the log (no LLM) and rewrite
    ``outcome`` / ``final`` in runs/proofs_wholeproof_deepseek.jsonl. The rows as first
    classified go to runs/bug_wholeproof_axioms.jsonl (once; a re-run keeps that copy)."""
    rows = read_jsonl(ENTITIES)
    stmts = {r["entity_id"]: r for r in read_jsonl(E3 / "statements_deepseek.jsonl")}
    contexts = proof_contexts(rows, stmts)
    path = OUT / "proofs_wholeproof_deepseek.jsonl"
    res = read_jsonl(path)
    bug = OUT / "bug_wholeproof_axioms.jsonl"
    if not bug.exists():
        bug.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in res))
    with LeanServer(timeout=120.0) as lean:
        for r in res:
            if (r.get("proof") or {}).get("status") != "success":
                continue
            eid = r["entity_id"]
            target = split_target(stmts[eid]["code"])
            assert target is not None
            ctx = "\n\n".join(x for x in (contexts[eid], target.prelude) if x.strip())
            before = r["outcome"]
            r["outcome"], r["final"] = final_check(lean, r["proof"]["code"], target, ctx)
            print(eid, before, "->", r["outcome"], r["final"]["axioms"], flush=True)
    path.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in res))


def judge(kind: str, name: str) -> None:
    ents = {r["entity_id"]: r for r in read_jsonl(ENTITIES)}
    out, lock = OUT / f"{name}_statements.jsonl", threading.Lock()
    done = {(r["entity_id"], r["condition"]) for r in read_jsonl(out)}
    todo = [
        r
        for c in CONDITIONS
        for r in read_jsonl(OUT / f"statements_{c}_deepseek.jsonl")
        if r["status"] == "success" and (r["entity_id"], c) not in done
    ]
    llm = make_llm(spec("criticlean") if kind == "critic" else haiku())
    fn = critic if kind == "critic" else back_translate

    def one(r: dict[str, Any]) -> None:
        verdict = fn(llm, ents[r["entity_id"]]["statement_tex"], r["code"])
        append(out, {"entity_id": r["entity_id"], "condition": r["condition"], **verdict}, lock)
        print(
            r["entity_id"],
            r["condition"],
            {k: v for k, v in verdict.items() if k.endswith("_ok")},
            flush=True,
        )

    with ThreadPoolExecutor(8) as pool:
        list(pool.map(one, todo))


def resolve(raw: dict[str, str], inherits: set[str]) -> dict[str, str]:
    """As :func:`e3.proof_outcomes`: "proved" becomes Full Success iff the entity and every
    transitive dependency (definitions: compiled; results: proved by the same condition, without
    ``sorryAx``) is sound, else Dependency-Compromised."""
    rows = {r["entity_id"]: r for r in read_jsonl(ENTITIES)}
    stmts = {r["entity_id"]: r["status"] for r in read_jsonl(E3 / "statements_deepseek.jsonl")}

    def sound(eid: str, seen: frozenset[str] = frozenset()) -> bool:
        e = rows[eid]
        own = (
            stmts.get(eid) == "success"
            if e["type"] == "definition"
            else raw.get(eid) == "proved" and eid not in inherits
        )
        return own and all(sound(x, seen | {eid}) for x in e["depends_on"] if x not in seen)

    return {
        eid: ("full_success" if sound(eid) else "dependency_compromised") if o == "proved" else o
        for eid, o in raw.items()
    }


def _first_ok(r: dict[str, Any]) -> int | None:
    """Attempt (1-based) at which the unit was accepted, or None."""
    return len(r["attempts"]) if r.get("status") == "success" else None


Verdicts = dict[tuple[str, str], dict[str, Any]]


def statement_verdicts(critic_name: str) -> Verdicts:
    """(entity, condition) -> merged CriticLean ``critic_name`` + Haiku verdict rows, for E3's
    ``full`` statements and the E4 ablations."""
    verdicts: Verdicts = {}
    for d, name in [(E3, critic_name), (E3, "backtrans"), (OUT, critic_name), (OUT, "backtrans")]:
        for v in read_jsonl(d / f"{name}_statements.jsonl"):
            verdicts.setdefault((v["entity_id"], v["condition"]), {}).update(v)
    return verdicts


def verdict(verdicts: Verdicts, r: dict[str, Any], k: str) -> bool | None:
    """Judge field ``k`` of statement run ``r``; False if it did not compile, None if no verdict."""
    return (
        verdicts.get((r["entity_id"], r["condition"]), {}).get(k)
        if r["status"] == "success"
        else False
    )


def proof_outcomes() -> tuple[dict[str, str], dict[str, str]]:
    """Resolved outcomes (:func:`resolve`) of the E3 have-skeleton main run and of the whole-proof
    ablation; a whole-proof row logged without an outcome counts as ``sorry_left``."""

    def outcomes(res: list[dict[str, Any]]) -> dict[str, str]:
        ax = {r["entity_id"]: (r.get("final") or {}).get("axioms") or [] for r in res}
        return resolve(
            {r["entity_id"]: r["outcome"] or "sorry_left" for r in res},
            {k for k, v in ax.items() if "sorryAx" in v},
        )

    main = {r["entity_id"]: r for r in read_jsonl(E3 / "proofs_assembled_main.jsonl")}
    skel = [{**r, **main.get(r["entity_id"], {})} for r in read_jsonl(E3 / "proofs_deepseek.jsonl")]
    return outcomes(skel), outcomes(read_jsonl(OUT / "proofs_wholeproof_deepseek.jsonl"))


def report(critic_name: str) -> None:
    sub = set(subset())
    verdicts = statement_verdicts(critic_name)
    runs = {
        "full": [r for r in read_jsonl(E3 / "statements_deepseek.jsonl") if r["entity_id"] in sub]
    }
    for c in CONDITIONS:
        runs[c] = read_jsonl(OUT / f"statements_{c}_deepseek.jsonl")
    full_ok: dict[str, bool] = {}
    print(f"statements on the E4 subset ({len(sub)}), judge {critic_name} + backtrans (Haiku)")
    print("cond        n  comp  comp@1  critic  backtr  correct  judged  wins/losses vs full  cost")
    for c, rs in runs.items():

        def get(r: dict[str, Any], k: str) -> bool | None:
            return verdict(verdicts, r, k)

        comp = sum(r["status"] == "success" for r in rs)
        first = sum(_first_ok(r) == 1 for r in rs)
        crit = sum(bool(get(r, "critic_ok")) for r in rs)
        bt = sum(bool(get(r, "backtrans_ok")) for r in rs)
        correct = {
            r["entity_id"]: bool(get(r, "critic_ok")) and bool(get(r, "backtrans_ok")) for r in rs
        }
        judged = sum(
            get(r, "critic_ok") is not None and get(r, "backtrans_ok") is not None for r in rs
        )
        if c == "full":
            full_ok, wl = correct, "-"
        else:
            wins = sum(v and not full_ok.get(k, False) for k, v in correct.items())
            losses = sum(full_ok.get(k, False) and not v for k, v in correct.items())
            wl = f"{wins}/{losses}"
        cost = sum(r["cost_usd"] for r in rs)
        cells = f"{len(rs):>3} {comp:>5} {first:>7} {crit:>7} {bt:>7} {sum(correct.values()):>8}"
        print(f"{c:<10} {cells} {judged:>7}  {wl:>19}  ${cost:.2f}")

    print("\nE3 statements (full), retry budget N: compiles@N / correct@N (correct = both judges)")
    allst = read_jsonl(E3 / "statements_deepseek.jsonl")
    for label, rs in [("subset", runs["full"]), ("all", allst)]:
        cells = []
        for n in (1, 2, 4, 8):
            ok = [r for r in rs if (_first_ok(r) or 99) <= n]
            corr = sum(
                all(
                    verdicts.get((r["entity_id"], "full"), {}).get(k)
                    for k in ("critic_ok", "backtrans_ok")
                )
                for r in ok
            )
            cells.append(f"N={n}: {len(ok)}/{corr}")
        print(f"  {label} ({len(rs)}): " + "  ".join(cells))

    e3, wp = proof_outcomes()
    whole = read_jsonl(OUT / "proofs_wholeproof_deepseek.jsonl")
    skel_cost = {r["entity_id"]: r["cost_usd"] for r in read_jsonl(E3 / "proofs_deepseek.jsonl")}
    print("\nproofs: skeleton (E3 main run) vs whole-proof")
    for label, keep in [("subset", sub), ("all E3 proofs", set(e3))]:
        for name, res, cost in [
            ("skeleton", e3, skel_cost),
            ("wholeproof", wp, {r["entity_id"]: r["cost_usd"] for r in whole}),
        ]:
            mine = {k: v for k, v in res.items() if k in keep}
            counts: dict[str, int] = {}
            for v in mine.values():
                counts[v] = counts.get(v, 0) + 1
            usd = sum(cost.get(k, 0) for k in mine)
            print(f"  {label:<14} {name:<10} n={len(mine):>3} {counts} ${usd:.2f}")
    print(
        "  wholeproof proved@N:",
        "  ".join(
            f"N={n}: {sum(r['outcome'] == 'proved' and len(r['proof']['attempts']) <= n for r in whole)}"  # noqa: E501
            for n in (1, 2, 4, 8)
        ),
    )


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "statements":
        statements(sys.argv[2])
    elif cmd == "judge":
        judge(sys.argv[2], sys.argv[3])
    elif cmd == "report":
        report(sys.argv[2] if len(sys.argv) > 2 else "critic_32b")
    else:
        {"ids": ids, "wholeproof": wholeproof, "recheck": recheck}[cmd]()
