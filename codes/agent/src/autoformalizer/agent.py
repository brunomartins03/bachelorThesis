"""The formalization agent: generate Lean code, compile it, repair it from the errors."""

from __future__ import annotations

from dataclasses import asdict
from typing import Annotated, Any, Protocol, TypedDict

from langchain_core.language_models import BaseChatModel
from langchain_core.messages import AnyMessage, HumanMessage, SystemMessage
from langgraph.graph import END, START, StateGraph
from langgraph.graph.message import add_messages

from autoformalizer.lean import CheckResult, extract_code

SYSTEM_PROMPT = """\
You are an expert in Lean 4 and Mathlib. You translate mathematics written in LaTeX \
into Lean 4 code that compiles.

Rules:
- Formalize the statement faithfully, using Mathlib definitions where they exist.
- Also try to prove it. If you cannot finish a proof, close it with `sorry`.
- The imports are already present: do not write imports.
- Answer with a single ```lean code block containing only the new declarations."""

_REQUEST = """\
Lean code already in the file (do not repeat it, you may use it):
```lean
{context}
```

Formalize this {kind}:
{latex}"""

_REPAIR = """\
The code does not compile. Lean reported:
{output}

Answer with the corrected ```lean code block."""


class Checker(Protocol):
    def check(self, code: str) -> CheckResult: ...


class State(TypedDict):
    context: str
    messages: Annotated[list[AnyMessage], add_messages]
    code: str
    attempts: list[dict[str, Any]]


def build_graph(llm: BaseChatModel, checker: Checker, max_attempts: int) -> Any:
    def generate(state: State) -> dict[str, Any]:
        reply = llm.invoke(state["messages"])
        return {"messages": [reply], "code": extract_code(reply.text)}

    def check(state: State) -> dict[str, Any]:
        result = checker.check(f"{state['context']}\n\n{state['code']}")
        update: dict[str, Any] = {
            "attempts": [*state["attempts"], {"code": state["code"], **asdict(result)}]
        }
        if not result.ok:
            update["messages"] = [HumanMessage(_REPAIR.format(output=result.output))]
        return update

    def route(state: State) -> str:
        done = state["attempts"][-1]["ok"] or len(state["attempts"]) >= max_attempts
        return END if done else "generate"

    graph = StateGraph(State)
    graph.add_node("generate", generate)
    graph.add_node("check", check)
    graph.add_edge(START, "generate")
    graph.add_edge("generate", "check")
    graph.add_conditional_edges("check", route, ["generate", END])
    return graph.compile()


def formalize(graph: Any, kind: str, latex: str, context: str) -> list[dict[str, Any]]:
    """Run the agent on one item and return every attempt, the last one being final."""
    state = graph.invoke(
        {
            "context": context,
            "messages": [
                SystemMessage(SYSTEM_PROMPT),
                HumanMessage(_REQUEST.format(context=context, kind=kind, latex=latex)),
            ],
            "code": "",
            "attempts": [],
        }
    )
    attempts: list[dict[str, Any]] = state["attempts"]
    return attempts
