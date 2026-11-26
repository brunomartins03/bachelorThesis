"""The S2b tool loop: the model calls loogle / leansearch before answering."""

from pathlib import Path
from typing import Any

import pytest
from conftest import StubChecker
from langchain_core.language_models import FakeMessagesListChatModel
from langchain_core.messages import AIMessage, BaseMessage, ToolMessage

from autoformalizer import graph as graph_mod
from autoformalizer import search
from autoformalizer.graph import build_unit_graph, run_unit
from autoformalizer.prompts import Task
from autoformalizer.search import MathlibSearch

LOOGLE = {"hits": [{"name": "IsCyclic", "type": " (G : Type) : Prop", "doc": "cyclic"}]}


class ToolFake(FakeMessagesListChatModel):
    """Replays messages and records every conversation it was sent."""

    seen: list[list[BaseMessage]] = []

    def bind_tools(self, tools: Any, **kwargs: Any) -> Any:
        return self

    def _generate(self, messages: list[BaseMessage], *args: Any, **kwargs: Any) -> Any:
        self.seen.append(list(messages))
        return super()._generate(messages, *args, **kwargs)


def call(name: str, query: str, i: int) -> dict[str, Any]:
    return {"name": name, "args": {"query": query}, "id": f"c{i}", "type": "tool_call"}


@pytest.fixture
def mathlib(
    tmp_path: Path, stub_checker: StubChecker, monkeypatch: pytest.MonkeyPatch
) -> MathlibSearch:
    monkeypatch.setattr(search, "_fetch", lambda url, payload=None, timeout=30.0: LOOGLE)
    return MathlibSearch(stub_checker, tmp_path)


def test_tool_calls_then_answer(stub_checker: StubChecker, mathlib: MathlibSearch) -> None:
    llm = ToolFake(
        responses=[
            AIMessage("", tool_calls=[call("loogle", "IsCyclic", 1)]),
            AIMessage("```lean\ntheorem t : True := by sorry\n```"),
        ]
    )
    llm.seen = []
    graph = build_unit_graph(llm, stub_checker, search=mathlib)
    record = run_unit(graph, Task(latex="x", level="statement"), max_attempts=2)
    assert record["status"] == "success"
    (attempt,) = record["attempts"]
    assert attempt["searches"] == [
        {"query": "IsCyclic", "source": "loogle", "names": ["IsCyclic"], "dropped": 0, "error": ""}
    ]
    tool_msg = llm.seen[1][-1]
    assert isinstance(tool_msg, ToolMessage) and tool_msg.text.startswith("IsCyclic (G")


def test_budget_and_earlier_searches(stub_checker: StubChecker, mathlib: MathlibSearch) -> None:
    llm = ToolFake(
        responses=[
            AIMessage("", tool_calls=[call("loogle", "IsCyclic", 1), call("loogle", "b", 2)]),
            AIMessage("```lean\ntheorem t : bad := by sorry\n```"),
            AIMessage("", tool_calls=[call("leansearch", "again", 3)]),
            AIMessage("```lean\ntheorem t : True := by sorry\n```"),
        ]
    )
    llm.seen = []
    graph = build_unit_graph(llm, stub_checker, search=mathlib, max_searches=1)
    record = run_unit(graph, Task(latex="x", level="statement"), max_attempts=3)
    assert record["status"] == "success" and len(record["attempts"]) == 2
    first, second = record["attempts"]
    assert len(first["searches"]) == 1 and second["searches"] == []
    assert llm.seen[1][-1].text == graph_mod._BUDGET_SPENT
    repair_prompt = llm.seen[2][-1].text
    assert "Results of your searches in earlier attempts:\nloogle('IsCyclic')" in repair_prompt
    assert llm.seen[3][-1].text.startswith("Search budget exhausted")
