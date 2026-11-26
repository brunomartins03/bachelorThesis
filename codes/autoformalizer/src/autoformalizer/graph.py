"""LangGraph agents.

Unit graph (one expression / statement / proof / definition)::

    START -> generate -> check --(compiles & meets the level's sorry policy)--> END
                ^          |
                +--retry---+  (Lean's errors are fed back, up to ``max_attempts``)

Document graph (a fragment, a paper or a whole thesis)::

    START -> formalize_unit --(more units)--> formalize_unit ... -> assemble -> END

With a ``MathlibSearch`` (E1 S2b), ``generate`` is itself a tool loop: the model may call
``loogle`` / ``leansearch`` (``max_searches`` per unit, over all attempts) before answering, and
later attempts are shown the results of the earlier searches.

Units are formalized in reading order; each accepted unit's Lean code becomes context (in scope
when compiling, and shown to the LLM) for the following ones. ``assemble`` writes the whole
document as one Lean file and compiles it.
"""

from __future__ import annotations

import time
from dataclasses import dataclass, field
from typing import Any, TypedDict

from langchain_core.language_models import BaseChatModel
from langchain_core.messages import BaseMessage, HumanMessage, SystemMessage, ToolMessage
from langgraph.graph import END, START, StateGraph

from autoformalizer.latex import Document, Unit
from autoformalizer.lean import HEADER, CheckResult, LeanChecker
from autoformalizer.prompts import (
    SYSTEM,
    Task,
    extract_lean,
    goedel_prompt,
    repair_prompt,
    task_prompt,
)
from autoformalizer.search import MathlibSearch, SearchResult


@dataclass
class Attempt:
    response: str
    code: str
    check: CheckResult
    llm_seconds: float
    feedback: str = ""
    usage: dict[str, Any] = field(default_factory=dict)
    searches: list[SearchResult] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "code": self.code,
            "feedback": self.feedback,
            "llm_seconds": round(self.llm_seconds, 2),
            "usage": self.usage,
            "searches": [r.to_dict() for r in self.searches],
            **self.check.to_dict(),
        }


class UnitState(TypedDict, total=False):
    task: Task
    max_attempts: int
    attempts: list[Attempt]
    pending: tuple[str, str, float, dict[str, Any], list[SearchResult]]
    # ^ response, code, llm seconds, usage, searches
    status: str  # "retry" while looping; finally "success" | "partial" | "failed"
    stop_reason: str  # "success" | "repetition" (verbatim repeat of an attempt) | "budget"
    code: str  # best code: the success, else the last attempt that compiles, else the last one


def _accepted(task: Task, check: CheckResult) -> bool:
    return check.compiles and (task.sorry_allowed or not check.uses_sorry)


def loogle(query: str) -> str:
    """Search Mathlib with Loogle (exact, structured search over names and types).

    Query forms (combine with commas):
    - a constant: `Real.sqrt`
    - a name fragment, quoted: `"differ"`
    - a type pattern with `_` / `?a` holes: `_ * (_ ^ _)`, `(?a -> ?b) -> List ?a -> List ?b`
    - a conclusion: `|- tsum _ = _ * tsum _`
    Example: `Real.sqrt, "mul"`. Returns matching declarations with their types.

    Args:
        query: a Loogle query.
    """
    raise NotImplementedError  # schema only; calls are dispatched to MathlibSearch


def leansearch(query: str) -> str:
    """Search Mathlib in natural language (semantic search with LeanSearch).

    Describe the concept or result in words or LaTeX, e.g. `group of prime order is cyclic`.
    Returns the closest declarations with their types and descriptions.

    Args:
        query: a natural-language description of a definition or theorem.
    """
    raise NotImplementedError  # schema only; calls are dispatched to MathlibSearch


SEARCH_SYSTEM = """
You can search Mathlib with the `loogle` and `leansearch` tools before answering, to find the \
exact names and signatures of definitions and lemmas; results are from the Mathlib version used \
to check your code. You have a limited number of searches per item. When you are done searching, \
answer with the code block.
"""

_BUDGET_SPENT = "Search budget exhausted. Answer now with the Lean code block."


def _add_usage(total: dict[str, Any], usage: dict[str, Any]) -> None:
    for k, v in usage.items():
        if isinstance(v, int):
            total[k] = total.get(k, 0) + v


def _earlier_searches(attempts: list[Attempt]) -> str:
    seen: dict[tuple[str, str], SearchResult] = {}
    for a in attempts:
        for r in a.searches:
            seen.setdefault((r.source, r.query), r)
    return "\n\n".join(f"{r.source}({r.query!r}):\n{r.render()}" for r in seen.values())


def build_unit_graph(
    llm: BaseChatModel,
    checker: LeanChecker,
    style: str = "default",
    search: MathlibSearch | None = None,
    max_searches: int = 8,
) -> Any:
    """``style="goedel"`` uses Goedel-Formalizer-V2's own prompt and no system message.

    ``search`` turns on the ``loogle`` / ``leansearch`` tools (needs a tool-calling model).
    """
    base = goedel_prompt if style == "goedel" else task_prompt
    system_text = SYSTEM + (SEARCH_SYSTEM if search else "")
    system = [] if style == "goedel" else [SystemMessage(system_text)]
    tooled = llm.bind_tools([loogle, leansearch]) if search else llm

    def run_tools(
        messages: list[BaseMessage], budget: int, usage: dict[str, Any]
    ) -> tuple[BaseMessage, list[SearchResult]]:
        """Invoke the model, answering its tool calls, until it replies without any."""
        assert search is not None
        searches: list[SearchResult] = []
        spent_rounds = 0  # rounds answered with "budget exhausted"; 2 such rounds end the loop
        while True:
            message = tooled.invoke(messages)
            _add_usage(usage, dict(getattr(message, "usage_metadata", None) or {}))
            calls = getattr(message, "tool_calls", None) or []
            if not calls or spent_rounds >= 2:
                return message, searches
            messages.append(message)
            if len(searches) >= budget:
                spent_rounds += 1
            for call in calls:
                if len(searches) < budget and call["name"] in ("loogle", "leansearch"):
                    result = getattr(search, call["name"])(str(call["args"].get("query", "")))
                    searches.append(result)
                    content = result.render()
                else:
                    content = (
                        _BUDGET_SPENT
                        if call["name"] in ("loogle", "leansearch")
                        else (f"Unknown tool {call['name']!r}.")
                    )
                messages.append(ToolMessage(content, tool_call_id=call["id"]))

    def generate(state: UnitState) -> UnitState:
        task, attempts = state["task"], state.get("attempts", [])
        if attempts:
            prompt = repair_prompt(task, attempts[-1].code, attempts[-1].feedback, base)
        else:
            prompt = base(task)
        start = time.monotonic()
        usage: dict[str, Any] = {}
        searches: list[SearchResult] = []
        if search:
            earlier = _earlier_searches(attempts)
            if earlier:
                prompt += "\n\nResults of your searches in earlier attempts:\n" + earlier
            budget = max_searches - sum(len(a.searches) for a in attempts)
            message, searches = run_tools([*system, HumanMessage(prompt)], budget, usage)
        else:
            message = llm.invoke([*system, HumanMessage(prompt)])
            usage = dict(getattr(message, "usage_metadata", None) or {})
        return {
            "pending": (
                message.text,
                extract_lean(message.text),
                time.monotonic() - start,
                usage,
                searches,
            )
        }

    def check(state: UnitState) -> UnitState:
        task = state["task"]
        response, code, llm_seconds, usage, searches = state["pending"]
        result = checker.check(code, task.lean_context)
        feedback = result.feedback()
        if result.compiles and result.uses_sorry and not task.sorry_allowed:
            feedback = (
                "The code compiles but uses `sorry`; a complete, sorry-free version is required."
            )
        repeated = any(a.code == code for a in state.get("attempts", []))
        attempts = [
            *state.get("attempts", []),
            Attempt(response, code, result, llm_seconds, feedback, usage, searches),
        ]

        if _accepted(task, result):
            return {
                "attempts": attempts,
                "status": "success",
                "code": code,
                "stop_reason": "success",
            }
        if not repeated and len(attempts) < state["max_attempts"]:
            return {"attempts": attempts, "status": "retry"}
        stop_reason = "repetition" if repeated else "budget"
        compiling = [a for a in attempts if a.check.compiles]
        if compiling:
            return {
                "attempts": attempts,
                "status": "partial",
                "code": compiling[-1].code,
                "stop_reason": stop_reason,
            }
        return {"attempts": attempts, "status": "failed", "code": code, "stop_reason": stop_reason}

    graph = StateGraph(UnitState)
    graph.add_node("generate", generate)
    graph.add_node("check", check)
    graph.add_edge(START, "generate")
    graph.add_edge("generate", "check")
    graph.add_conditional_edges(
        "check", lambda s: "generate" if s["status"] == "retry" else END, ["generate", END]
    )
    return graph.compile()


def run_unit(unit_graph: Any, task: Task, max_attempts: int) -> dict[str, Any]:
    """Run the unit graph and summarise it as a JSON-serialisable record."""
    record: dict[str, Any] = {"level": task.level, "kind": task.kind}
    try:
        out = unit_graph.invoke(
            {"task": task, "max_attempts": max_attempts},
            {"recursion_limit": 2 * max_attempts + 5},
        )
    except Exception as exc:  # an LLM/transport failure must not abort a whole document
        return {
            **record,
            "status": "error",
            "stop_reason": None,
            "error": f"{type(exc).__name__}: {exc}",
            "code": "",
            "attempts": [],
        }
    attempts: list[Attempt] = out["attempts"]
    return {
        **record,
        "status": out["status"],
        "stop_reason": out["stop_reason"],
        "code": out["code"],
        "attempts": [a.to_dict() for a in attempts],
    }


class DocumentState(TypedDict, total=False):
    document: Document
    prove: bool
    max_attempts: int
    index: int
    context: str  # accepted Lean code so far (without the header)
    results: list[dict[str, Any]]
    lean_file: str
    final_check: dict[str, object]


def unit_level(unit: Unit, prove: bool) -> str:
    if unit.kind == "definition":
        return "definition"
    if prove and unit.proof and unit.kind != "conjecture":
        return "proof"
    return "statement"


def _unit_banner(unit: Unit) -> str:
    where = f" ({unit.section})" if unit.section else ""
    label = f" [{unit.label}]" if unit.label else ""
    return f"-- {unit.id}{label}{where}"


def build_document_graph(llm: BaseChatModel, checker: LeanChecker) -> Any:
    unit_graph = build_unit_graph(llm, checker)

    def formalize_unit(state: DocumentState) -> DocumentState:
        doc, i, context = state["document"], state.get("index", 0), state.get("context", "")
        unit = doc.units[i]
        task = Task(
            latex=unit.latex,
            level=unit_level(unit, state.get("prove", False)),
            kind=unit.kind,
            title=unit.title,
            proof=unit.proof,
            macros=doc.macros,
            section=unit.section,
            informal_context=unit.context,
            lean_context=context,
        )
        record = {
            "id": unit.id,
            "label": unit.label,
            "section": unit.section,
            "latex": unit.latex,
            **run_unit(unit_graph, task, state["max_attempts"]),
        }
        if record["status"] in ("success", "partial"):
            context = f"{context}\n\n{_unit_banner(unit)}\n{record['code']}".strip()
        return {"index": i + 1, "context": context, "results": [*state.get("results", []), record]}

    def assemble(state: DocumentState) -> DocumentState:
        doc = state["document"]
        parts = [f"/-! # {doc.name}\n\nAutoformalized from LaTeX. -/"]
        for unit, record in zip(doc.units, state.get("results", []), strict=True):
            banner = f"{_unit_banner(unit)} -- {record['status']}"
            if record["status"] in ("success", "partial"):
                parts.append(f"{banner}\n{record['code']}")
            else:
                failed = record.get("code") or record.get("error", "")
                parts.append(f"{banner}\n/- (did not compile)\n{failed.replace('-/', '- /')}\n-/")
        body = "\n\n".join(parts)
        final = checker.check(body)
        return {"lean_file": HEADER + body + "\n", "final_check": final.to_dict()}

    def route(state: DocumentState) -> str:
        return (
            "formalize_unit" if state.get("index", 0) < len(state["document"].units) else "assemble"
        )

    graph = StateGraph(DocumentState)
    graph.add_node("formalize_unit", formalize_unit)
    graph.add_node("assemble", assemble)
    graph.add_conditional_edges(START, route, ["formalize_unit", "assemble"])
    graph.add_conditional_edges("formalize_unit", route, ["formalize_unit", "assemble"])
    graph.add_edge("assemble", END)
    return graph.compile()


def run_document(
    doc_graph: Any, document: Document, max_attempts: int, prove: bool = False
) -> DocumentState:
    out: DocumentState = doc_graph.invoke(
        {"document": document, "prove": prove, "max_attempts": max_attempts},
        {"recursion_limit": len(document.units) + 10},
    )
    return out
