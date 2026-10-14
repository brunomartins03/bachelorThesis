from autoformalizer.lean.decls import declared_names, drop_redeclared, sorry_proofs, statements


def test_declared_names() -> None:
    code = (
        "open Nat\n@[simp] theorem a : True := trivial\nnoncomputable def B (x : ℕ) : ℕ := x\n"
        "structure C where\n  x : ℕ\nexample : True := trivial"
    )
    assert declared_names(code) == {"a", "B", "C"}


def test_drop_redeclared_keeps_preamble_and_removes_docstrings() -> None:
    code = (
        "open Real\n\n/-- doc of A -/\ndef A : ℕ := 1\n\n/-- doc of b -/\ntheorem b : A = 1 := rfl"
    )
    assert drop_redeclared(code, {"A"}) == "open Real\n\n/-- doc of b -/\ntheorem b : A = 1 := rfl"
    assert drop_redeclared(code, set()) == code


def test_statements_ignore_proofs() -> None:
    a = "theorem t (n : ℕ) :\n  n = n := by sorry\ndef f : ℕ := 1"
    b = "theorem t (n : ℕ) : n = n := by\n  rfl\ndef f : ℕ := 1"
    assert statements(a) == statements(b) == ["theorem t (n : ℕ) : n = n", "def f : ℕ"]
    assert statements("theorem t (n : ℤ) : n = n := rfl") != statements(a)[:1]
    assert statements("/-- doc -/\n" + a) == statements(a)


def test_sorry_proofs() -> None:
    code = (
        "namespace X\n/-- d := e -/\ntheorem t (n : ℕ) : n = n := by\n  cases n with a b\n  rfl\n"
        "end X\ndef f : ℕ := 1\nlemma l : True := trivial\nexample : 1 = 1 := rfl"
    )
    assert sorry_proofs(code) == (
        "namespace X\n/-- d := e -/\ntheorem t (n : ℕ) : n = n := by sorry\nend X\n"
        "def f : ℕ := 1\nlemma l : True := by sorry\nexample : 1 = 1 := by sorry"
    )
    matching = "theorem m : ∀ n : ℕ, n = n\n  | 0 => rfl\n  | _ => rfl"
    assert sorry_proofs(matching) == matching
