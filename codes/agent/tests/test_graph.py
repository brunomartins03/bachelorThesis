from collections.abc import Callable
from pathlib import Path
from typing import Any

from langchain_core.language_models import BaseChatModel
from langchain_core.language_models.fake_chat_models import FakeListChatModel
from langchain_core.runnables import RunnableConfig
from langgraph.checkpoint.memory import InMemorySaver

from autoformalizer.config import ROLES, Role, Settings
from autoformalizer.graph.document import build_document_graph
from autoformalizer.graph.prove import AUTOMATION, build_prove_graph, with_tactic
from autoformalizer.graph.state import Deps, DocState, ProveState, UnitState
from autoformalizer.graph.unit import build_unit_graph, unit_recursion_limit
from autoformalizer.ingest.segment import Unit
from autoformalizer.lean.checker import CheckResult, FakeLeanChecker, LeanMessage
from autoformalizer.llm.models import LLM

FIXTURES = Path(__file__).parent / "fixtures"
PLAN = '{"formalize": true, "name": "IsEven", "uses": [], "search": ["Even"], "notes": ""}'
FAITHFUL = '{"faithful": true, "score": 0.9, "critique": ""}'
UNFAITHFUL = '{"faithful": false, "score": 0.2, "critique": "wrong quantifier"}'
ERROR = CheckResult(ok=False, messages=[LeanMessage(severity="error", data="boom", line=1)])


def lean(code: str) -> str:
    return f"Here you go:\n```lean\n{code}\n```"


def make_deps(
    replies: dict[str, list[str]],
    rule: Callable[[str], CheckResult] | None = None,
    **settings: Any,
) -> tuple[Deps, FakeLeanChecker]:
    models: dict[Role, BaseChatModel] = {
        role: FakeListChatModel(responses=replies.get(role, ["{}"])) for role in ROLES
    }
    checker = FakeLeanChecker(rule, names=["Even", "Nat.even_add"])
    return Deps(LLM(models), checker, Settings(**settings)), checker


def unit(kind: str = "definition", body: str = "n is even if n = 2k") -> Unit:
    return Unit(id="u001", kind=kind, env=kind, body=body)


def run_unit(deps: Deps, u: Unit | None = None) -> UnitState:
    graph = build_unit_graph(deps)
    out = graph.invoke(UnitState(unit=u or unit()), {"recursion_limit": unit_recursion_limit(deps)})
    return UnitState.model_validate(out)


def test_unit_accepted_first_try() -> None:
    deps, checker = make_deps(
        {
            "planner": [PLAN],
            "formalizer": [lean("def IsEven (n : ℕ) : Prop := ∃ k, n = 2 * k")],
            "judge": [FAITHFUL],
        }
    )
    out = run_unit(deps)
    assert out.status == "accepted"
    assert out.draft == "def IsEven (n : ℕ) : Prop := ∃ k, n = 2 * k"
    assert out.hits == ["Even", "Nat.even_add"]
    assert out.judge is not None and out.judge.faithful
    assert len(checker.calls) == 1


def test_unit_repairs_then_accepts() -> None:
    deps, checker = make_deps(
        {
            "planner": [PLAN],
            "formalizer": [lean("bad")],
            "repairer": [lean("def IsEven (n : ℕ) : Prop := True")],
            "judge": [FAITHFUL],
        },
        rule=lambda code: ERROR if code == "bad" else CheckResult(ok=True),
    )
    out = run_unit(deps)
    assert out.status == "accepted"
    assert out.repairs == 1 and out.attempts == 2
    assert out.errors == ["error: line 1, col None: boom"]


def test_unit_fails_after_budget() -> None:
    deps, checker = make_deps(
        {"planner": [PLAN], "formalizer": [lean("bad")], "repairer": [lean("bad")]},
        rule=lambda code: ERROR,
    )
    out = run_unit(deps)
    assert out.status == "failed"
    assert out.repairs == deps.settings.budgets.repairs
    assert len(checker.calls) == deps.settings.budgets.repairs + 1
    assert "boom" in out.reason


def test_unit_rejects_axioms_and_empty_replies_without_lean() -> None:
    deps, checker = make_deps(
        {
            "planner": [PLAN],
            "formalizer": [lean("axiom cheat : False")],
            "repairer": ["<think>no code</think>", lean("def X : ℕ := 1")],
            "judge": [FAITHFUL],
        }
    )
    out = run_unit(deps)
    assert out.status == "accepted"
    assert [c for c, _ in checker.calls] == ["def X : ℕ := 1"]
    assert out.repairs == 2


def test_unit_redrafts_after_unfaithful_verdict() -> None:
    deps, _ = make_deps(
        {
            "planner": [PLAN],
            "formalizer": [lean("def A : ℕ := 1"), lean("def B : ℕ := 2")],
            "judge": [UNFAITHFUL, FAITHFUL],
        }
    )
    out = run_unit(deps)
    assert out.status == "accepted"
    assert out.redrafts == 1 and out.draft == "def B : ℕ := 2"


def test_unit_accepts_unfaithful_when_out_of_redrafts() -> None:
    deps, _ = make_deps(
        {"planner": [PLAN], "formalizer": [lean("def A : ℕ := 1")], "judge": [UNFAITHFUL]},
        budgets={"redrafts": 0},
    )
    out = run_unit(deps)
    assert out.status == "accepted"
    assert out.judge is not None and not out.judge.faithful


def test_unit_skips_remarks_and_survives_garbage_plans() -> None:
    deps, checker = make_deps({})
    assert run_unit(deps, unit(kind="remark")).status == "skipped"
    assert checker.calls == []

    deps, _ = make_deps(
        {"planner": ["not json"], "formalizer": [lean("def A : ℕ := 1")]}, judge=False
    )
    assert run_unit(deps).status == "accepted"


def test_document_graph_end_to_end_with_fakes() -> None:
    def rule(code: str) -> CheckResult:  # automation never works here
        return CheckResult(
            ok=not any(f"by {t}" in code for t in AUTOMATION), sorries=code.count("sorry")
        )

    deps, checker = make_deps(
        {
            "planner": [PLAN],
            "formalizer": [
                lean("def IsEven (n : ℕ) : Prop := ∃ k, n = 2 * k"),
                lean("theorem sum_even (m n : ℕ) : IsEven (m + n) := by sorry"),
                lean("theorem sq_even (n : ℕ) : IsEven (n ^ 2) := by sorry"),
            ],
            "judge": [FAITHFUL],
            "prover": [
                lean("theorem sum_even (m n : ℕ) : IsEven (m + n) := by exact foo"),
                lean("theorem other : True := trivial"),  # changes the statement: rejected
            ],
        },
        rule=rule,
        budgets={"proof_attempts": 1},
    )
    graph = build_document_graph(deps, InMemorySaver())
    config: RunnableConfig = {"configurable": {"thread_id": "t"}, "recursion_limit": 200}
    out = DocState.model_validate(
        graph.invoke(DocState(source=str(FIXTURES / "small_paper.tex")), config)
    )
    statuses = {r.name: r.status for r in out.results.values()}
    assert statuses == {
        "Definition def:even": "accepted",
        "Lemma lem:sum": "accepted",
        "Remark u003": "skipped",
        "Theorem thm:square": "accepted",
    }
    assert out.results["u002"].proved and out.results["u002"].sorries == 0
    assert not out.results["u004"].proved
    assert out.lean_file.startswith("import Mathlib\nset_option autoImplicit false")
    assert "by exact foo" in out.lean_file and "## Remark" not in out.lean_file
    assert out.final is not None and out.final.ok
    # The theorem is checked after the definition and the (unproved) lemma.
    sq_call = next(ctx for code, ctx in checker.calls if code.startswith("theorem sq_even"))
    assert len(sq_call) == 2


def test_document_records_failed_units_as_comments() -> None:
    deps, _ = make_deps(
        {"planner": [PLAN], "formalizer": [lean("def Broken := oops")], "repairer": [lean("x")]},
        rule=lambda code: ERROR if "oops" in code or code == "x" else CheckResult(ok=True),
        prove=False,
    )
    graph = build_document_graph(deps)
    out = DocState.model_validate(
        graph.invoke(DocState(source="<snippet>", text=(FIXTURES / "snippet_def.tex").read_text()))
    )
    assert out.results["u001"].status == "failed"
    assert "/- FAILED: error: line 1, col None: boom" in out.lean_file


def test_unit_keeps_compiling_draft_when_redraft_fails() -> None:
    deps, _ = make_deps(
        {
            "planner": [PLAN],
            "formalizer": [lean("def A : ℕ := 1"), lean("bad")],
            "repairer": [lean("bad")],
            "judge": [UNFAITHFUL],
        },
        rule=lambda code: ERROR if code == "bad" else CheckResult(ok=True),
    )
    out = run_unit(deps)
    assert out.status == "accepted"
    assert out.draft == "def A : ℕ := 1"
    assert out.judge is not None and out.judge.faithful is False
    assert "kept the earlier draft" in out.reason


def test_unit_drops_repeated_earlier_declarations() -> None:
    deps, checker = make_deps(
        {
            "planner": [PLAN],
            "formalizer": [
                lean(
                    "/-- even -/\ndef IsEven (n : ℕ) : Prop := True\ntheorem t : IsEven 2 := sorry"
                )
            ],
        },
        judge=False,
    )
    graph = build_unit_graph(deps)
    state = UnitState(unit=unit("theorem"), context=["def IsEven (n : ℕ) : Prop := True"])
    out = UnitState.model_validate(graph.invoke(state))
    assert out.status == "accepted"
    assert checker.calls[0][0] == "theorem t : IsEven 2 := sorry"


def test_unit_falls_back_to_sorry_proofs_and_rejects_repetition() -> None:
    proof = "theorem t (n : ℕ) : n = n := by\n  cases n with a b"
    deps, checker = make_deps(
        {"planner": [PLAN], "formalizer": [lean(proof)]},
        rule=lambda code: CheckResult(ok="cases" not in code, sorries=code.count("sorry")),
        judge=False,
    )
    out = run_unit(deps, unit("theorem"))
    assert out.status == "accepted" and out.draft == "theorem t (n : ℕ) : n = n := by sorry"
    assert len(checker.calls) == 2

    junk = "theorem t : True := by\n  rw [" + "mul_eq, " * 500
    deps, checker = make_deps(
        {"planner": [PLAN], "formalizer": [lean(junk)], "repairer": [lean("def A : ℕ := 1")]},
        judge=False,
    )
    out = run_unit(deps, unit("theorem"))
    assert out.status == "accepted" and "degenerate" in out.errors[0]
    assert [c for c, _ in checker.calls] == ["def A : ℕ := 1"]


def test_prove_tries_automation_before_the_model() -> None:
    deps, checker = make_deps(
        {"prover": [lean("theorem t (a b : ℕ) : a + b = b + a := by exact Nat.add_comm a b")]},
        rule=lambda code: CheckResult(ok="by simp" in code),
    )
    state = ProveState(
        unit=unit("lemma"), statement="theorem t (a b : ℕ) : a + b = b + a := by sorry"
    )
    out = ProveState.model_validate(build_prove_graph(deps).invoke(state))
    assert out.proved and out.draft == "theorem t (a b : ℕ) : a + b = b + a := by simp"
    assert [c.split(":= ")[1] for c, _ in checker.calls] == ["by omega", "by simp"]


def test_with_tactic() -> None:
    assert with_tactic("theorem a : P := by sorry\ntheorem b : Q := sorry", "simp") == (
        "theorem a : P := by simp\ntheorem b : Q := (by simp)"
    )
