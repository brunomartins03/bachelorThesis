from pathlib import Path

from autoformalizer.latex import split_items

FIXTURE = Path(__file__).parent / "fixtures" / "sample.tex"


def test_splits_environments_in_order() -> None:
    items = split_items(FIXTURE.read_text())
    assert [item.kind for item in items] == ["definition", "theorem", "lemma"]
    assert items[0].latex.startswith("\\begin{definition}")
    assert items[2].latex.endswith("\\end{lemma*}")


def test_keeps_the_proof_with_its_theorem() -> None:
    theorem = split_items(FIXTURE.read_text())[1]
    assert "a + b = 2(k + l)" in theorem.latex


def test_text_without_environments_is_one_snippet() -> None:
    items = split_items("  For all $n$, $n + 0 = n$.  ")
    assert [(item.kind, item.latex) for item in items] == [("snippet", "For all $n$, $n + 0 = n$.")]


def test_empty_text_has_no_items() -> None:
    assert split_items(" \n") == []
