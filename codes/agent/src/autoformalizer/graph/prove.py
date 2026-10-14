"""Replacing the ``sorry``s of one accepted unit: attempt ─▶ check ─▶ (retry | done)."""

from __future__ import annotations

import re
from typing import Any

from langgraph.graph import END, START, StateGraph
from langgraph.graph.state import CompiledStateGraph

from autoformalizer.graph.state import Deps, ProveState
from autoformalizer.graph.unit import fit_tail
from autoformalizer.lean.checker import CheckResult, LeanMessage
from autoformalizer.llm.extract import extract_lean

Update = dict[str, Any]

_DECL = re.compile(
    r"^\s*(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable)\s+)*"
    r"(theorem|lemma|def|abbrev|instance|structure|class|inductive|example)\b",
    re.MULTILINE,
)


def build_prove_graph(deps: Deps) -> CompiledStateGraph[ProveState, None, ProveState, ProveState]:
    llm, lean = deps.llm, deps.lean
    budget = deps.settings.budgets.proof_attempts
    context_chars = deps.settings.budgets.context_chars

    def attempt(state: ProveState) -> Update:
        reply = llm.ask(
            "prover",
            "prove",
            dep_code=fit_tail("\n\n".join(state.context), context_chars),
            proof=state.unit.proof or "",
            statement=state.statement,
            draft=state.draft,
            errors=state.check.error_text() if state.check else "",
        )
        return {"draft": extract_lean(reply), "attempts": state.attempts + 1}

    def check(state: ProveState) -> Update:
        if statements(state.draft) != statements(state.statement):
            msg = "the statements were changed; keep every statement exactly as given"
            result = CheckResult(ok=False, messages=[LeanMessage(severity="error", data=msg)])
        else:
            result = lean.check(state.draft, state.context)
        proved = result.ok and result.sorries == 0 and "sorry" not in state.draft
        errors = (
            state.errors if proved else [*state.errors, result.error_text() or "still has sorry"]
        )
        return {"check": result, "proved": proved, "errors": errors}

    def after_check(state: ProveState) -> str:
        return END if state.proved or state.attempts >= budget else "attempt"

    g = StateGraph(ProveState)
    g.add_node("attempt", attempt)
    g.add_node("check", check)
    g.add_edge(START, "attempt")
    g.add_edge("attempt", "check")
    g.add_conditional_edges("check", after_check, ["attempt", END])
    return g.compile()


def statements(code: str) -> list[str]:
    """Each declaration's header up to its first ``:=``, whitespace-normalized."""
    out = []
    starts = [m.start() for m in _DECL.finditer(code)]
    for i, start in enumerate(starts):
        end = starts[i + 1] if i + 1 < len(starts) else len(code)
        decl = code[start:end]
        header = decl.split(":=", 1)[0]
        out.append(" ".join(header.split()))
    return out
