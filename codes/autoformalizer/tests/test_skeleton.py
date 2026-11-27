from autoformalizer.lean import CheckResult, Diagnostic
from autoformalizer.skeleton import (
    FixedTargetChecker,
    Target,
    assemble,
    axioms,
    error_class,
    extracted_goals,
    isolate_goal,
    mark_goals,
    split_target,
    strip_namespaces,
)

CODE = """def myF (n : ℕ) : ℕ := n + 1

theorem foo (a b : ℕ) (h : a ≤ b) :
    myF a ≤ myF b := by
  sorry"""


def test_split_target() -> None:
    t = split_target(CODE)
    assert t == Target(
        "def myF (n : ℕ) : ℕ := n + 1",
        "foo",
        "theorem foo (a b : ℕ) (h : a ≤ b) :\n    myF a ≤ myF b",
    )
    assert split_target("theorem foo : True := trivial") is None
    ns = split_target("namespace N\n\ntheorem bar : True := by\n  sorry\n\nend N\n")
    assert ns == Target("namespace N", "bar", "theorem bar : True", "end N")
    doc = split_target("def x : ℕ := 1\n\n/-- The bar. -/\ntheorem bar : True := by\n  sorry")
    assert doc is not None and doc.prelude == "def x : ℕ := 1"


class Ok:
    calls = 0

    def check(self, code: str, context: str = "") -> CheckResult:
        Ok.calls += 1
        return CheckResult()


def test_fixed_target_checker() -> None:
    t = split_target(CODE)
    assert t is not None
    checker = FixedTargetChecker(Ok(), t.statement, need_have=True)
    changed = checker.check("theorem foo (a b : ℕ) : myF a ≤ myF b := by\n  have := 1\n  sorry")
    assert "statement was changed" in changed.errors[0].message
    no_have = checker.check(t.stub())
    assert "have" in no_have.errors[0].message
    ok = checker.check(
        "theorem foo (a b : ℕ) (h : a ≤ b) : myF a ≤ myF b := by\n  have x := h\n  sorry"
    )
    assert ok.compiles and Ok.calls == 1


def test_mark_and_extract_goals() -> None:
    marked, lines = mark_goals("have h1 : p := by sorry\nhave h2 : q := by sorry\n  exact sorry")
    assert lines == [1, 2, 3] and marked.count("(extract_goal; sorry)") == 3
    result = CheckResult(
        [
            Diagnostic("information", 3, 0, "theorem foo.extracted_1_3 (x : ℕ) : x = x := sorry"),
            Diagnostic("information", 1, 0, "theorem foo.extracted_1_1 (a : ℕ) : a ≤ a := sorry"),
            Diagnostic("warning", 1, 0, "declaration uses `sorry`"),
            Diagnostic("error", 2, 0, "(deterministic) timeout at `whnf`"),
        ]
    )
    assert extracted_goals(result, "foo", lines) == [
        "theorem foo_goal_1 (a : ℕ) : a ≤ a := by\n  sorry",
        None,
        "theorem foo_goal_3 (x : ℕ) : x = x := by\n  sorry",
    ]


def test_assemble_closes_solved_goals_only() -> None:
    t = split_target(CODE)
    assert t is not None
    skeleton = (
        "lemma aux : True := trivial\n\n" + t.statement + " := by\n"
        "  have h1 : a + 1 ≤ b + 1 := by sorry\n  have h2 : True := by sorry\n  simpa using h1"
    )
    out = assemble(skeleton, t, ["theorem foo_goal_1 (a b : ℕ) : a ≤ b := by omega", None], "foo")
    assert out.startswith("lemma aux : True := trivial\n\nnamespace Goal_1\n\ntheorem foo_goal_1")
    assert "solve_by_elim [Goal_1.foo_goal_1]" in out and out.count("sorry") == 1
    assert out.endswith("#print axioms foo")


def test_isolate_goal_drops_reopened_namespaces() -> None:
    code = "namespace T\n\nnamespace T\n\nlemma h : True := trivial\n\nend T\n\nend T\n"
    assert isolate_goal(code, 2) == "namespace Goal_2\n\nlemma h : True := trivial\n\nend Goal_2"
    closing = "section S\nlemma h : True := trivial\nend S\nend Ambient\n"
    assert strip_namespaces(closing) == "section S\nlemma h : True := trivial\nend S\n"


def test_axioms_and_error_class() -> None:
    info = Diagnostic("information", 9, 0, "'foo' depends on axioms: [propext, Quot.sound]")
    assert axioms(CheckResult([info])) == ["propext", "Quot.sound"]
    assert axioms(CheckResult()) is None
    assert (
        error_class(CheckResult([Diagnostic("error", 1, 0, "unexpected token ':='")]))
        == "syntactic"
    )
    assert (
        error_class(CheckResult([Diagnostic("error", 1, 0, "unsolved goals\n⊢ p")]))
        == "unsolved_goals"
    )
    assert (
        error_class(CheckResult([Diagnostic("error", 1, 0, "unknown identifier 'x'")]))
        == "semantic_type"
    )
    assert error_class(CheckResult(timed_out=True)) == "timeout"
    assert error_class(CheckResult()) is None
