from autoformalizer.flags import (
    axiom_flag,
    declared_names,
    dep_ref_rate,
    trivial_tactic,
    vacuous_tactic,
)
from autoformalizer.lean import CheckResult, Diagnostic
from autoformalizer.skeleton import Target

TARGET = Target("namespace N", "foo", "theorem foo (h : 1 = 2) : 3 = 4", "end N")


class Closes:
    """Compiles (with standard axioms) iff the proof uses one of ``ok``; records the code."""

    def __init__(self, *ok: str, axioms: str = "propext") -> None:
        self.ok, self.ax = ok, axioms
        self.codes: list[str] = []

    def check(self, code: str, context: str = "") -> CheckResult:
        self.codes.append(code)
        if not any(f"  {t}" in code for t in self.ok):
            return CheckResult([Diagnostic("error", 2, 0, "simp made no progress")])
        return CheckResult([Diagnostic("info", 4, 0, f"'N.foo' depends on axioms: [{self.ax}]")])


def test_trivial_tries_tactics_in_order() -> None:
    lean = Closes("norm_num")
    assert trivial_tactic(lean, TARGET) == "norm_num"
    assert len(lean.codes) == 4  # simp, aesop, decide, norm_num
    assert lean.codes[-1] == (
        "namespace N\n\ntheorem foo (h : 1 = 2) : 3 = 4 := by\n  norm_num\n\n"
        "#print axioms foo\n\nend N"
    )
    assert trivial_tactic(Closes(), TARGET) is None


def test_sorry_stub_does_not_count() -> None:
    assert trivial_tactic(Closes("exact?", axioms="propext, sorryAx"), TARGET) is None


def test_vacuous_uses_exfalso() -> None:
    lean = Closes("simp_all")
    assert vacuous_tactic(lean, TARGET) == "exfalso; simp_all"
    assert "  exfalso\n  simp_all" in lean.codes[0]


def test_axiom_flag() -> None:
    assert not axiom_flag(["propext", "Quot.sound"])
    assert axiom_flag(["propext", "sorryAx"])
    assert axiom_flag(None)


def test_dep_ref_rate() -> None:
    dep_a = "noncomputable def N.myF (n : ℕ) : ℕ := n"
    dep_b = "@[simp] theorem bar_le : True := by\n  sorry"
    assert declared_names(dep_a + "\n" + dep_b) == ["myF", "bar_le"]
    code = "theorem t : myF 1 = 1 := by\n  simp [myF]"
    assert dep_ref_rate(code, [dep_a, dep_b]) == 0.5
    assert dep_ref_rate("theorem t : myF' 1 = 1 := sorry", [dep_a]) == 0.0
    assert dep_ref_rate(code, []) is None
