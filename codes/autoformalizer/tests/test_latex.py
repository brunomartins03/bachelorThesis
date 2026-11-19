from pathlib import Path

from autoformalizer.latex import extract_macros, load_document, parse_document

DOC = r"""
\documentclass{article}
\newtheorem{mainthm}{Main Theorem}
\newtheorem{lem}[mainthm]{Lemma}
\theoremstyle{definition}
\newtheorem{dfn}{Definition}
\newcommand{\N}{\mathbb{N}}
\DeclareMathOperator{\ord}{ord}
\begin{document}
\section{Primes}
Some prose about primes. % a comment that must vanish
\begin{dfn}[Prime]\label{def:prime}
A number $p \in \N$ is prime if it has exactly two divisors.
\end{dfn}
\subsection{Infinitude}
\begin{lem}
Every $n > 1$ has a prime divisor.
\end{lem}
\begin{proof}
Take the least divisor greater than one.
\end{proof}
\begin{remark}
Not a unit.
\end{remark}
\begin{mainthm}[Euclid]
There are infinitely many primes.
\end{mainthm}
Text in between.
\begin{proof}This proof is not attached.\end{proof}
\end{document}
"""


def test_units_kinds_titles_sections_and_proofs() -> None:
    doc = parse_document(DOC, name="primes")
    assert [u.kind for u in doc.units] == ["definition", "lemma", "theorem"]
    definition, lemma, theorem = doc.units
    assert definition.title == "Prime"
    assert definition.label == "def:prime"
    assert r"\label" not in definition.latex
    assert definition.section == "Primes"
    assert "comment" not in definition.context and "Some prose" in definition.context
    assert lemma.section == "Primes > Infinitude"
    assert lemma.proof == "Take the least divisor greater than one."
    assert theorem.title == "Euclid"
    assert theorem.proof is None  # prose between the theorem and the proof
    assert len({u.id for u in doc.units}) == 3


def test_macros() -> None:
    macros = extract_macros(DOC)
    assert r"\newcommand{\N}{\mathbb{N}}" in macros
    assert r"\DeclareMathOperator{\ord}{ord}" in macros
    assert extract_macros(r"\def\foo#1{(#1)} x") == r"\def\foo#1{(#1)}"


def test_fragment_without_document_environment() -> None:
    doc = parse_document(r"\begin{theorem} $1+1=2$ \end{theorem}")
    assert [(u.kind, u.latex) for u in doc.units] == [("theorem", "$1+1=2$")]


def test_nested_environment_is_found() -> None:
    doc = parse_document(r"\begin{frame}\begin{lemma}A\end{lemma}\end{frame}")
    assert [u.latex for u in doc.units] == ["A"]


def test_multi_file_thesis(tmp_path: Path) -> None:
    (tmp_path / "chapters").mkdir()
    (tmp_path / "main.tex").write_text(
        "\\begin{document}\n\\include{chapters/one}\n\\input{chapters/two.tex}\n\\end{document}\n"
    )
    (tmp_path / "chapters" / "one.tex").write_text(
        "\\chapter{One}\n\\begin{definition}D\\end{definition}\n"
    )
    (tmp_path / "chapters" / "two.tex").write_text(
        "\\chapter{Two}\n\\begin{theorem}T\\end{theorem}\n\\input{missing}\n"
    )
    doc = load_document(tmp_path / "main.tex")
    assert doc.name == "main"
    assert [(u.kind, u.section) for u in doc.units] == [("definition", "One"), ("theorem", "Two")]
