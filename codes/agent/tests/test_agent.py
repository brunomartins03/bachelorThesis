import json
from pathlib import Path

from langchain_core.language_models.fake_chat_models import FakeListChatModel

from autoformalizer.agent import build_graph, formalize
from autoformalizer.lean import CheckResult
from autoformalizer.pipeline import run

FIXTURE = Path(__file__).parent / "fixtures" / "sample.tex"


class FakeChecker:
    """Rejects any code containing ``bad``; sees ``sorry`` literally."""

    def __init__(self) -> None:
        self.seen: list[str] = []

    def check(self, code: str) -> CheckResult:
        self.seen.append(code)
        if "bad" in code:
            return CheckResult(False, False, "line 3:0: error: unknown identifier 'bad'")
        return CheckResult(True, "sorry" in code, "")


def _block(code: str) -> str:
    return f"```lean\n{code}\n```"


def test_repairs_after_a_compile_error() -> None:
    llm = FakeListChatModel(responses=[_block("def bad := 1"), _block("def good := 1")])
    attempts = formalize(build_graph(llm, FakeChecker(), 3), "definition", "x", "")
    assert [a["ok"] for a in attempts] == [False, True]
    assert attempts[-1]["code"] == "def good := 1"


def test_stops_at_the_attempt_budget() -> None:
    llm = FakeListChatModel(responses=[_block("def bad := 1")])
    attempts = formalize(build_graph(llm, FakeChecker(), 2), "definition", "x", "")
    assert [a["ok"] for a in attempts] == [False, False]


def test_checks_the_candidate_after_the_context() -> None:
    checker = FakeChecker()
    llm = FakeListChatModel(responses=[_block("def b := a")])
    formalize(build_graph(llm, checker, 1), "definition", "x", "def a := 1")
    assert checker.seen == ["def a := 1\n\ndef b := a"]


def test_pipeline_writes_lean_and_log(tmp_path: Path) -> None:
    checker = FakeChecker()
    llm = FakeListChatModel(
        responses=[
            _block("def IsEven (n : ℕ) := ∃ k, n = 2 * k"),
            _block("theorem bad : True := trivial"),
            _block("theorem n_add_zero (n : ℕ) : n + 0 = n := by sorry"),
        ]
    )
    counts = run(
        build_graph(llm, checker, 1), FIXTURE.read_text(), tmp_path, "sample", "import Mathlib\n"
    )

    assert counts == {"proved": 1, "stated": 1, "failed": 1}
    lean = (tmp_path / "sample.lean").read_text()
    assert lean.startswith("import Mathlib\n")
    assert "/-\nFAILED theorem 2\ntheorem bad : True := trivial\n-/" in lean
    # The failed theorem is not part of the context of later items.
    assert "bad" not in checker.seen[-1]
    assert "IsEven" in checker.seen[-1]

    records = [json.loads(line) for line in (tmp_path / "sample.jsonl").read_text().splitlines()]
    assert [r["status"] for r in records] == ["proved", "failed", "stated"]
    assert records[1]["attempts"][0]["output"].startswith("line 3:0: error")
