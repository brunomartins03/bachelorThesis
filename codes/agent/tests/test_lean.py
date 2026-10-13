from pathlib import Path

import pytest

from autoformalizer.lean import LeanChecker, extract_code

WORKSPACE = Path(__file__).parents[1] / "lean"
needs_mathlib = pytest.mark.skipif(
    not (WORKSPACE / ".lake" / "packages" / "mathlib").is_dir(), reason="Mathlib is not installed"
)
# Importing all of Mathlib takes minutes on a small machine.
CHECKER = LeanChecker(WORKSPACE, imports=["Mathlib.Basic.Real.Basic"])


def test_extract_takes_the_last_fenced_block() -> None:
    reply = "First try:\n```lean\ndef a := 1\n```\nBetter:\n```lean4\ndef b := 2\n```\nDone."
    assert extract_code(reply) == "def b := 2"


def test_extract_drops_imports() -> None:
    assert extract_code("```lean\nimport Mathlib\n\ntheorem t : True := trivial\n```") == (
        "theorem t : True := trivial"
    )


def test_extract_falls_back_to_the_whole_reply() -> None:
    assert extract_code("theorem t : True := trivial\n") == "theorem t : True := trivial"


@needs_mathlib
def test_check_accepts_a_proof() -> None:
    result = CHECKER.check("theorem t (a b : ℝ) : a + b = b + a := add_comm a b")
    assert result.ok and not result.has_sorry


@needs_mathlib
def test_check_reports_sorry() -> None:
    result = CHECKER.check("theorem t (a b : ℝ) : a + b = b + a := by sorry")
    assert result.ok and result.has_sorry


@needs_mathlib
def test_check_reports_errors() -> None:
    result = CHECKER.check("theorem t : (1 : ℕ) = 2 := rfl")
    assert not result.ok
    assert "line 3:" in result.output and "error" in result.output


def test_check_reports_a_timeout(tmp_path: Path) -> None:
    result = LeanChecker(tmp_path, timeout=0.001).check("theorem t : True := trivial")
    assert not result.ok and "timed out" in result.output
