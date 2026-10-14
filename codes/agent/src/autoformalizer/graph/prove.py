"""Replacing the ``sorry``s of one accepted unit.

```
automate ─┬─ proved ─▶ END
          └─▶ attempt ─▶ check ─┬─ proved or out of budget ─▶ END
                 ▲              └─ retry
                 └──────────────┘
```
"""

from __future__ import annotations

import re
from typing import Any

from langgraph.graph import END, START, StateGraph
from langgraph.graph.state import CompiledStateGraph

from autoformalizer.graph.state import Deps, ProveState
from autoformalizer.graph.unit import fit_tail
from autoformalizer.lean.checker import CheckResult, LeanMessage
from autoformalizer.lean.decls import statements
from autoformalizer.llm.extract import extract_lean

Update = dict[str, Any]

AUTOMATION = ("omega", "simp", "norm_num", "ring", "linarith", "positivity", "decide", "aesop")
"""Tactics tried, each alone on every ``sorry``, before asking the model."""
_BY_SORRY = re.compile(r"\bby\s+sorry\b")
_SORRY = re.compile(r"\bsorry\b")


def with_tactic(code: str, tactic: str) -> str:
    """``code`` with every ``sorry`` replaced by ``tactic``."""
    return _SORRY.sub(f"(by {tactic})", _BY_SORRY.sub(f"by {tactic}", code))


def build_prove_graph(deps: Deps) -> CompiledStateGraph[ProveState, None, ProveState, ProveState]:
    llm, lean = deps.llm, deps.lean
    budget = deps.settings.budgets.proof_attempts
    context_chars = deps.settings.budgets.context_chars

    def automate(state: ProveState) -> Update:
        for tactic in AUTOMATION:
            code = with_tactic(state.statement, tactic)
            result = lean.check(code, state.context)
            if result.ok and result.sorries == 0:
                return {"draft": code, "check": result, "proved": True}
        return {}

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
    g.add_node("automate", automate)
    g.add_node("attempt", attempt)
    g.add_node("check", check)
    g.add_edge(START, "automate")
    g.add_conditional_edges(
        "automate", lambda state: END if state.proved else "attempt", ["attempt", END]
    )
    g.add_edge("attempt", "check")
    g.add_conditional_edges("check", after_check, ["attempt", END])
    return g.compile()
