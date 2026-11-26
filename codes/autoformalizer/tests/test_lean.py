"""Integration tests against the real Lean + Mathlib workspace (slow: ``pytest -m lean``)."""

import threading

import pytest

from autoformalizer.fake_server import make_server
from autoformalizer.graph import build_document_graph, build_unit_graph, run_document, run_unit
from autoformalizer.latex import parse_document
from autoformalizer.lean import LeanServer
from autoformalizer.llm import LLMSpec, make_llm
from autoformalizer.prompts import Task

pytestmark = pytest.mark.lean


def test_sorry_error_and_success(lean_server: LeanServer) -> None:
    ok = lean_server.check("theorem t (n : ℕ) : n + 0 = n := by simp")
    assert ok.compiles and not ok.uses_sorry

    sorry = lean_server.check("theorem t' : ∀ n : ℕ, Nat.Prime n → 2 ≤ n := by sorry")
    assert sorry.compiles and sorry.uses_sorry

    bad = lean_server.check("example : (2 : ℝ) + 2 = 5 := by\n  norm_num")
    assert not bad.compiles
    assert bad.errors[0].line == 1


def test_context_is_in_scope_and_line_numbers_are_relative(lean_server: LeanServer) -> None:
    context = "def double (n : ℕ) : ℕ := 2 * n"
    assert lean_server.check("theorem d : double 2 = 4 := rfl", context).compiles
    bad = lean_server.check(
        "theorem d : double 2 = 4 := rfl\n\ntheorem e : double = 3 := rfl", context
    )
    assert {e.line for e in bad.errors} == {3}


def test_openai_compatible_provider_end_to_end(lean_server: LeanServer) -> None:
    """Fake local model server -> LangChain openai client -> unit graph -> real Lean."""
    server = make_server(
        [
            "```lean\ntheorem inf_primes : {p : ℕ | p.Prime}.Infinte := by sorry\n```",
            "```lean\ntheorem inf_primes : {p : ℕ | p.Prime}.Infinite := by sorry\n```",
        ]
    )
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        llm = make_llm(
            LLMSpec(
                "openai",
                model="fake",
                api_key="x",
                base_url=f"http://127.0.0.1:{server.server_port}/v1",
            )
        )
        record = run_unit(
            build_unit_graph(llm, lean_server),
            Task(latex="There are infinitely many primes.", level="statement"),
            max_attempts=3,
        )
    finally:
        server.shutdown()
    assert record["status"] == "success"
    assert len(record["attempts"]) == 2
    assert "Infinte" in server.requests[1]["messages"][1]["content"]  # type: ignore[attr-defined]


def test_document_with_failed_unit_assembles_into_compiling_file(lean_server: LeanServer) -> None:
    doc = parse_document(r"\begin{definition}D\end{definition}\begin{theorem}T\end{theorem}")
    llm = make_llm(
        LLMSpec(
            "fake",
            fake_responses=[
                "```lean\ndef dbl (n : ℕ) : ℕ := 2 * n\n```",
                "```lean\ntheorem dbl_two : dbl 2 = 5 := by decide\n-/ oops\n```",
            ],
        )
    )
    out = run_document(build_document_graph(llm, lean_server), doc, max_attempts=1)
    assert [r["status"] for r in out["results"]] == ["success", "failed"]
    assert out["final_check"]["compiles"], out["final_check"]


def test_existing_filters_unknown_names(lean_server: LeanServer) -> None:
    names = ["Nat.Prime", "isCyclic_of_prime_card", "Nat.definitely_not_a_lemma"]
    assert lean_server.existing(names) == {"Nat.Prime", "isCyclic_of_prime_card"}
