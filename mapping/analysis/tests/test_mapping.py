from pathlib import Path

from mapping_analysis.codebook import derive_granularity
from mapping_analysis.data import canonical_dataset, load
from mapping_analysis.extract import parse_file

STUDY = """# A Paper

## Bibliographic data

| Field | Value | Basis | Confidence | Location |
|---|---|---|---|---|
| Title | A Paper | stated | high | p.1 |
| Year first version | 2025 | stated | high | p.1 |
| Venue | ICLR 2025 | stated | high | p.1 |
| Venue type | conference | stated | high | p.1 |
| Peer review status | peer-reviewed | stated | high | p.1 |

## Eligibility

**Decision:** include
**Exclusion codes:** none

## AI strategy

- prompting
- Other: something new

**Basis:** stated · **Confidence:** high · **Location:** p.1

> quote

## Formalized object

- theorem/lemma statement
- proof

**Basis:** stated · **Confidence:** high · **Location:** p.1

## Scope

set of independent problems

**Basis:** stated · **Confidence:** high · **Location:** p.1

## Granularity level (derived)

- Statement

**Basis:** inferred · **Confidence:** high · **Location:** —

## Datasets / benchmarks

| Name | Status |
|---|---|
| miniF2F (test) | existing |
| MMA, Lean Workbook | existing |
| NewSet (100 items, from X(Y) data) | introduced by this paper |
| ProofNet | existing (discussed only, not used) |

**Basis:** stated · **Confidence:** high · **Location:** p.1

## Quality checklist

| Question | Answer | Basis | Confidence | Location | Justification |
|---|---|---|---|---|---|
| Q1 method clearly described | partial | stated | high | p.1 | — |
| Q2 empirical evidence | yes | stated | high | p.1 | — |
"""


def _write(tmp: Path) -> Path:
    results = tmp / "results"
    results.mkdir()
    (results / "5_paper.md").write_text(STUDY, encoding="utf-8")
    cfg = tmp / "config.toml"
    cfg.write_text(
        'results_dir = "results"\nout_dir = "out"\nfigures_dir = "fig"\n'
        'tables_dir = "tab"\n[studies.5]\nshort = "Paper"\ncite = "key"\n',
        encoding="utf-8",
    )
    return cfg


def test_parse_file(tmp_path: Path) -> None:
    _write(tmp_path)
    st = parse_file(tmp_path / "results" / "5_paper.md")
    assert st.study_id == 5
    assert st.decision == "include"
    assert st.values["ai_strategy"] == ["prompting", "Other"]
    assert st.others["ai_strategy"] == ["something new"]
    assert st.values["scope"] == ["set of independent problems"]
    assert st.quality == {"Q1": "partial", "Q2": "yes"}


def test_load_derives_granularity_and_datasets(tmp_path: Path) -> None:
    data = load(_write(tmp_path))
    (st,) = data.included
    assert st.get("granularity_level") == ["Statement", "Proof"]
    assert any("differs from the Section 7.2 rule" in w for w in data.warnings)
    assert ("NewSet", "I") in st.datasets
    assert {("miniF2F", "E"), ("MMA", "E"), ("Lean Workbook", "E")} <= set(st.datasets)
    assert not any(n == "ProofNet" for n, _ in st.datasets)
    assert data.counts("ai_strategy")["prompting"] == [5]
    assert data.hybrid() == [5]


def test_derive_granularity_scope_wins() -> None:
    assert derive_granularity(["definition"], "whole document") == ["Document"]
    assert derive_granularity(["proof"], "section/chapter") == ["Section"]


def test_dataset_names_with_suffixes_are_distinct() -> None:
    assert canonical_dataset("miniF2F-Test sample", "introduced by this paper")[0] == [
        "miniF2F-Test sample"
    ]
    assert canonical_dataset("ProofNet#", "existing")[0] == ["ProofNet#"]
    assert canonical_dataset("MATH-500", "existing")[0] == ["MATH-500"]


def test_first_author_surname_across_export_formats() -> None:
    from mapping_analysis.search import first_author_surname

    assert first_author_surname("Szegedy C.") == "Szegedy"
    assert first_author_surname("Sun J,Zheng C,Xie E") == "Sun"
    assert first_author_surname("L. Doan; T. Nguyen") == "Doan"
    assert first_author_surname("Sorg, S; Li, WD") == "Sorg"
    assert first_author_surname("Joshua Ong Jun Leang; Giwon Hong") == "Leang"
    assert first_author_surname("") == ""
