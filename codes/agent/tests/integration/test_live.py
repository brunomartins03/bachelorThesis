"""Live tests against the Lean service and the configured models.

Run with ``uv run pytest -m integration`` (needs ``docker compose up`` and a model endpoint).
"""

from pathlib import Path

import pytest

from autoformalizer.api import formalize_file, make_deps
from autoformalizer.config import load_settings
from autoformalizer.graph.prove import build_prove_graph
from autoformalizer.graph.state import ProveState
from autoformalizer.ingest.segment import Unit

pytestmark = pytest.mark.integration
FIXTURES = Path(__file__).parents[1] / "fixtures"


def test_lean_service_checks_and_searches() -> None:
    lean = make_deps(load_settings()).lean
    assert lean.check("theorem live_ok : 1 + 1 = 2 := by norm_num").ok
    bad = lean.check("theorem live_bad : (2 : ℕ) = 3 := rfl")
    assert not bad.ok and bad.errors
    assert lean.check("theorem live_sorry : True := by sorry").sorries == 1
    assert lean.check(
        "theorem t : MyEven 4 := ⟨2, rfl⟩", ["def MyEven (n : ℕ) := ∃ k, n = 2 * k"]
    ).ok
    assert "Nat.even_add" in lean.search("Nat even add", 50)


def test_prover_closes_a_trivial_sorry() -> None:
    deps = make_deps(load_settings(budgets={"proof_attempts": 3}))
    unit = Unit(id="u1", kind="lemma", env="lemma", body="$a + b = b + a$", proof="Commutativity.")
    out = ProveState.model_validate(
        build_prove_graph(deps).invoke(
            ProveState(
                unit=unit, statement="theorem live_comm (a b : ℕ) : a + b = b + a := by sorry"
            )
        )
    )
    assert out.proved, out.errors


def test_small_paper_end_to_end(tmp_path: Path) -> None:
    result = formalize_file(FIXTURES / "small_paper.tex", load_settings(), tmp_path / "run")
    assert result.report["units"] == 4
    assert result.report["final_ok"] is True
    assert (tmp_path / "run" / "lean" / "Autoformalized.lean").is_file()
    assert (tmp_path / "run" / "trace.jsonl").is_file()
