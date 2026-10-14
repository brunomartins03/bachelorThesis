from pathlib import Path

from autoformalizer.ingest.order import dependencies, topological_order
from autoformalizer.ingest.resolve import resolve
from autoformalizer.ingest.segment import Unit, classify, segment_file, segment_text

FIXTURES = Path(__file__).parent / "fixtures"


def test_snippet_without_preamble() -> None:
    doc = segment_text((FIXTURES / "snippet_def.tex").read_text())
    [unit] = doc.units
    assert unit.kind == "definition"
    assert unit.label == "def:even"
    assert "\\label" not in unit.body
    assert unit.body.startswith("A natural number")


def test_plain_text_becomes_auto_unit() -> None:
    doc = segment_text("Every even number squared is even.")
    [unit] = doc.units
    assert unit.kind == "auto"
    assert unit.body == "Every even number squared is even."


def test_small_paper() -> None:
    doc = segment_file(FIXTURES / "small_paper.tex")
    assert doc.title == "Squares of even numbers"
    assert "\\newcommand{\\N}{\\mathbb{N}}" in doc.macros
    assert "\\DeclareMathOperator{\\sq}{sq}" in doc.macros
    kinds = [(u.kind, u.label) for u in doc.units]
    assert kinds == [
        ("definition", "def:even"),
        ("lemma", "lem:sum"),
        ("remark", None),
        ("theorem", "thm:square"),
    ]
    lem = doc.units[1]
    assert lem.title == "Sum"
    assert lem.proof == "Write $m = 2a$ and $n = 2b$. Then $m + n = 2(a+b)$."
    assert lem.refs == ["def:even"]
    assert lem.section == ["Even numbers"]
    assert doc.units[3].section == ["Squares"]
    assert doc.units[2].skipped
    assert "We work with natural numbers throughout." in doc.units[0].prose
    assert "comment" not in doc.units[0].prose


def test_mini_thesis_inputs_and_portuguese_envs() -> None:
    text = resolve(FIXTURES / "mini_thesis" / "main.tex")
    assert "abeliano" in text and "subgrupo" in text
    doc = segment_file(FIXTURES / "mini_thesis" / "main.tex")
    assert [u.kind for u in doc.units] == ["definition", "remark", "theorem", "lemma"]
    assert doc.units[0].source.startswith("chap1.tex:")
    assert doc.units[2].source.startswith("chap2.tex:")
    assert doc.units[0].section == ["Grupos", "Definições"]
    assert doc.units[2].section == ["Subgrupos"]


def test_order_respects_refs_and_breaks_cycles() -> None:
    doc = segment_file(FIXTURES / "mini_thesis" / "main.tex")
    deps = dependencies(doc.units)
    assert deps["u003"] == ["u001"]
    assert deps["u004"] == ["u003"]  # self-reference dropped
    assert topological_order(doc.units) == ["u001", "u002", "u003", "u004"]

    def unit(uid: str, label: str, refs: list[str]) -> Unit:
        return Unit(id=uid, kind="lemma", env="lemma", label=label, body="", refs=refs)

    units = [unit("a", "A", ["C"]), unit("b", "B", []), unit("c", "C", ["A"])]
    assert topological_order(units) == ["b", "a", "c"]
    units = [unit("a", "A", ["B"]), unit("b", "B", [])]
    assert topological_order(units) == ["b", "a"]


def test_classify() -> None:
    assert classify("defi", "Definição") == "definition"
    assert classify("x", "Corolário") == "corollary"
    assert classify("exercise") == "exercise"
    assert classify("example") == "example"
    assert classify("mystery") == "other"
