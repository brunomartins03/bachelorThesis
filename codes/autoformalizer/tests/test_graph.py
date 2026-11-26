from conftest import StubChecker

from autoformalizer.graph import build_document_graph, build_unit_graph, run_document, run_unit
from autoformalizer.latex import parse_document
from autoformalizer.llm import LLMSpec, make_llm
from autoformalizer.prompts import Task


def _llm(*responses: str):  # type: ignore[no-untyped-def]
    return make_llm(LLMSpec("fake", fake_responses=[f"```lean\n{r}\n```" for r in responses]))


def test_repairs_until_it_compiles(stub_checker: StubChecker) -> None:
    graph = build_unit_graph(
        _llm("theorem t : bad := sorry", "theorem t : True := sorry"), stub_checker
    )
    record = run_unit(graph, Task(latex="x", level="statement"), max_attempts=3)
    assert record["status"] == "success"
    assert [a["compiles"] for a in record["attempts"]] == [False, True]
    assert "line 1" in record["attempts"][0]["feedback"]  # relative to the candidate code
    assert record["code"] == "theorem t : True := sorry"
    assert record["stop_reason"] == "success"


def test_verbatim_repeat_stops_early(stub_checker: StubChecker) -> None:
    graph = build_unit_graph(_llm("theorem t : bad", "theorem t : bad", "x"), stub_checker)
    record = run_unit(graph, Task(latex="x", level="statement"), max_attempts=8)
    assert (record["status"], record["stop_reason"]) == ("failed", "repetition")
    assert len(record["attempts"]) == 2


def test_budget_exhausted(stub_checker: StubChecker) -> None:
    graph = build_unit_graph(_llm("theorem a : bad", "theorem b : bad"), stub_checker)
    record = run_unit(graph, Task(latex="x", level="statement"), max_attempts=2)
    assert (record["status"], record["stop_reason"]) == ("failed", "budget")


def test_proof_level_rejects_sorry_but_keeps_compiling_code(stub_checker: StubChecker) -> None:
    graph = build_unit_graph(_llm("theorem t : True := sorry", "theorem t : bad"), stub_checker)
    record = run_unit(graph, Task(latex="x", level="proof"), max_attempts=2)
    assert record["status"] == "partial"
    assert record["code"] == "theorem t : True := sorry"
    assert "sorry-free" in record["attempts"][0]["feedback"]


def test_axioms_and_empty_answers_fail_without_lean(stub_checker: StubChecker) -> None:
    graph = build_unit_graph(_llm("axiom cheat : False", "-- nothing"), stub_checker)
    record = run_unit(graph, Task(latex="x", level="statement"), max_attempts=2)
    assert record["status"] == "failed"
    assert stub_checker.texts == []


def test_llm_failure_is_recorded(stub_checker: StubChecker) -> None:
    class Broken:
        def invoke(self, *_: object) -> None:
            raise ConnectionError("down")

    record = run_unit(
        build_unit_graph(Broken(), stub_checker),  # type: ignore[arg-type]
        Task(latex="x", level="statement"),
        max_attempts=2,
    )
    assert record["status"] == "error" and "down" in record["error"]


def test_document_accumulates_context(stub_checker: StubChecker) -> None:
    doc = parse_document(
        r"""\section{S}
\begin{definition}D\end{definition}
\begin{lemma}L\end{lemma}\begin{proof}P\end{proof}
\begin{theorem}T\end{theorem}"""
    )
    llm = _llm(
        "def d : ℕ := 1", "theorem l : bad", "theorem l : d = 1 := rfl", "theorem t : bad", "bad t"
    )
    out = run_document(build_document_graph(llm, stub_checker), doc, max_attempts=2, prove=True)

    assert [(r["level"], r["status"]) for r in out["results"]] == [
        ("definition", "success"),
        ("proof", "success"),
        ("statement", "failed"),
    ]
    # the lemma was checked with the definition in scope, and the theorem with both
    assert "def d" in stub_checker.texts[1] and "theorem l : d = 1" in stub_checker.texts[3]
    lean_file = out["lean_file"]
    assert lean_file.startswith("import Mathlib")
    assert "-- definition-1 (S) -- success\ndef d" in lean_file
    assert "/- (did not compile)\nbad t\n-/" in lean_file
    assert "compiles" in out["final_check"]  # the stub flags `bad` even inside comments


def test_empty_document(stub_checker: StubChecker) -> None:
    out = run_document(
        build_document_graph(_llm(), stub_checker), parse_document("no units"), max_attempts=1
    )
    assert out.get("results", []) == []
    assert out["lean_file"].startswith("import Mathlib")


def test_sorry_in_context_does_not_count_against_the_unit(stub_checker: StubChecker) -> None:
    graph = build_unit_graph(_llm("def r : ℕ := 1"), stub_checker)
    task = Task(latex="x", level="definition", lean_context="theorem s : True := sorry")
    record = run_unit(graph, task, max_attempts=1)
    assert record["status"] == "success"


def test_goedel_style_sends_no_system_message(stub_checker: StubChecker) -> None:
    seen: list[list[object]] = []

    class Recorder:
        def invoke(self, messages: list[object]) -> object:
            seen.append(messages)
            return type("M", (), {"text": "```lean4\ntheorem n : True := sorry\n```"})()

    graph = build_unit_graph(Recorder(), stub_checker, style="goedel")  # type: ignore[arg-type]
    record = run_unit(graph, Task(latex="x", level="statement", name="n"), max_attempts=1)
    assert record["status"] == "success"
    assert len(seen[0]) == 1 and "theorem name: n" in seen[0][0].content  # type: ignore[attr-defined]
