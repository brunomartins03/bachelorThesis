"""Formalizing one unit: analyze, draft, check, repair, judge.

```
analyze ─▶ gather ─▶ draft ─▶ check ─┬─ ok ──▶ judge ─┬─ faithful ─▶ accept
   │                   ▲   ▲         │                └─ not ─▶ draft (≤ redrafts)
   │                   │   └ repair ◀┴─ errors (≤ repairs)
   └─▶ skip            │             └─ out of budget ─▶ fail
```
"""

from __future__ import annotations

import zlib
from typing import Any

from langgraph.graph import END, START, StateGraph
from langgraph.graph.state import CompiledStateGraph

from autoformalizer.graph.state import Analysis, Deps, Judgement, UnitState
from autoformalizer.lean.checker import CheckResult, LeanMessage
from autoformalizer.lean.decls import declared_names, drop_redeclared, sorry_proofs
from autoformalizer.llm.extract import extract_json, extract_lean

Update = dict[str, Any]


def build_unit_graph(deps: Deps) -> CompiledStateGraph[UnitState, None, UnitState, UnitState]:
    llm, lean, budgets = deps.llm, deps.lean, deps.settings.budgets

    def analyze(state: UnitState) -> Update:
        if state.unit.skipped:
            return {"status": "skipped", "reason": f"{state.unit.kind}s are not formalized"}
        reply = llm.ask(
            "planner",
            "analyze",
            unit=state.unit,
            macros=state.macros,
            earlier=[e for e in state.earlier if e.status != "skipped"],
        )
        data = extract_json(reply) or {}
        try:
            analysis = Analysis.model_validate(data)
        except ValueError:
            analysis = Analysis()
        if not analysis.formalize and state.unit.kind != "auto":
            # Only trust "do not formalize" for text that was not marked as math.
            analysis.formalize = True
        if not analysis.formalize:
            return {"analysis": analysis, "status": "skipped", "reason": "planner: not formal"}
        return {"analysis": analysis}

    def gather(state: UnitState) -> Update:
        assert state.analysis is not None
        hits: list[str] = []
        for term in state.analysis.search[:4]:
            for name in lean.search(term, budgets.search_hits):
                if name not in hits:
                    hits.append(name)
        wanted = [*state.ref_ids, *(u for u in state.analysis.uses if u not in state.ref_ids)]
        by_id = {e.id: e for e in state.earlier}
        code, failed = [], []
        for uid in wanted:
            e = by_id.get(uid)
            if e is None:
                continue
            if e.status == "accepted":
                code.append(f"-- {e.name}\n{e.lean}")
            elif e.status == "failed":
                failed.append(e.name)
        dep_code = fit_tail("\n\n".join(code), budgets.context_chars)
        return {"hits": hits, "dep_code": dep_code, "failed_deps": failed}

    def draft(state: UnitState) -> Update:
        critique = state.judge.critique if state.judge and state.judge.faithful is False else ""
        reply = llm.ask(
            "formalizer",
            "formalize",
            unit=state.unit,
            macros=state.macros,
            dep_code=state.dep_code,
            failed_deps=state.failed_deps,
            hits=state.hits,
            notes=state.analysis.notes if state.analysis else "",
            name=state.analysis.name if state.analysis else "",
            prose=state.unit.prose[-budgets.prose_chars :],
            critique=critique,
            previous=state.draft,
        )
        return {"draft": extract_lean(reply), "attempts": state.attempts + 1, "judge": None}

    def check(state: UnitState) -> Update:
        # Small models often repeat the earlier code they were shown.
        draft = drop_redeclared(state.draft, declared_names("\n".join(state.context)))
        problem = _sanity(draft)
        if problem:
            result = CheckResult(ok=False, messages=[LeanMessage(severity="error", data=problem)])
        else:
            result = lean.check(draft, state.context)
            # Proofs belong to the proving stage: a statement that compiles with
            # `sorry` proofs is a success here.
            sorried = sorry_proofs(draft)
            if not result.ok and sorried != draft:
                retry = lean.check(sorried, state.context)
                if retry.ok:
                    draft, result = sorried, retry
        errors = state.errors if result.ok else [*state.errors, result.error_text()]
        return {"draft": draft, "check": result, "errors": errors}

    def after_check(state: UnitState) -> str:
        assert state.check is not None
        if state.check.ok:
            return "judge" if deps.settings.judge else "accept"
        return "repair" if state.repairs < budgets.repairs else "fail"

    def repair(state: UnitState) -> Update:
        assert state.check is not None
        reply = llm.ask(
            "repairer",
            "repair",
            unit=state.unit,
            dep_code=state.dep_code,
            hits=state.hits,
            draft=state.draft,
            errors=state.check.error_text(),
        )
        return {
            "draft": extract_lean(reply),
            "repairs": state.repairs + 1,
            "attempts": state.attempts + 1,
        }

    def judge(state: UnitState) -> Update:
        reply = llm.ask(
            "judge", "judge", unit=state.unit, dep_code=state.dep_code, draft=state.draft
        )
        data = extract_json(reply)
        try:
            verdict = Judgement.model_validate(data) if data else Judgement(critique="no verdict")
        except ValueError:
            verdict = Judgement(critique="unparsable verdict")
        if verdict.faithful is False:
            return {
                "judge": verdict,
                "best": state.draft,
                "best_check": state.check,
                "best_judge": verdict,
            }
        return {"judge": verdict}

    def after_judge(state: UnitState) -> str:
        assert state.judge is not None
        if state.judge.faithful is not False or state.redrafts >= budgets.redrafts:
            return "accept"
        return "redraft"

    def redraft(state: UnitState) -> Update:
        return {"redrafts": state.redrafts + 1, "repairs": 0}

    def accept(state: UnitState) -> Update:
        return {"status": "accepted"}

    def fail(state: UnitState) -> Update:
        if state.best:
            return {
                "status": "accepted",
                "draft": state.best,
                "check": state.best_check,
                "judge": state.best_judge,
                "reason": "redraft did not compile; kept the earlier draft judged unfaithful",
            }
        reason = state.check.error_text(3) if state.check else "no draft"
        return {"status": "failed", "reason": reason}

    g = StateGraph(UnitState)
    for name, fn in [
        ("analyze", analyze),
        ("gather", gather),
        ("draft", draft),
        ("check", check),
        ("repair", repair),
        ("judge", judge),
        ("redraft", redraft),
        ("accept", accept),
        ("fail", fail),
    ]:
        g.add_node(name, fn)
    g.add_edge(START, "analyze")
    g.add_conditional_edges(
        "analyze", lambda state: END if state.status == "skipped" else "gather", ["gather", END]
    )
    g.add_edge("gather", "draft")
    g.add_edge("draft", "check")
    g.add_conditional_edges("check", after_check, ["judge", "accept", "repair", "fail"])
    g.add_edge("repair", "check")
    g.add_conditional_edges("judge", after_judge, {"accept": "accept", "redraft": "redraft"})
    g.add_edge("redraft", "draft")
    g.add_edge("accept", END)
    g.add_edge("fail", END)
    return g.compile()


def unit_recursion_limit(deps: Deps) -> int:
    b = deps.settings.budgets
    return 10 + (b.redrafts + 1) * (2 * b.repairs + 6)


def _sanity(code: str) -> str:
    """A reason to reject ``code`` without running Lean, or an empty string."""
    if not code.strip():
        return "the reply contained no Lean code"
    if len(code) > 2000 and len(zlib.compress(code.encode())) < len(code) / 12:
        return "the reply was degenerate (the same text repeated over and over); write it again"
    if any(line.lstrip().startswith("axiom ") for line in code.splitlines()):
        return "`axiom` is not allowed; state results as `theorem ... := by sorry`"
    return ""


def fit_tail(text: str, limit: int) -> str:
    """Keep the end of ``text`` (latest declarations) within ``limit`` characters."""
    if len(text) <= limit:
        return text
    return "-- (earlier code omitted)\n" + text[-limit:]
