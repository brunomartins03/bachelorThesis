import csv
from pathlib import Path

import pytest

from mapping_analysis.codebook import derive_granularity
from mapping_analysis.data import canonical_dataset, load
from mapping_analysis.extract import parse_dir

STUDY = {
    "study_id": "5",
    "title": "A Paper",
    "year_first_version": "2025",
    "venue": "ICLR 2025",
    "venue_type": "conference",
    "peer_review_status": "peer-reviewed",
    "decision": "Include",
    "exclusion_codes": "none",
    "ai_strategy": "prompting\nOther: something new",
    "formalized_object": "theorem/lemma statement\nproof",
    "scope": "set of independent problems",
    "granularity_level": "Statement",
    "q1": "partial",
    "q2": "Yes",
    "metrics": "BLEU\npass@1",
}
DATASETS = [
    ("miniF2F (test)", "existing"),
    ("MMA, Lean Workbook", "existing"),
    ("NewSet (100 items, from X(Y) data)", "introduced by this paper"),
    ("ProofNet", "existing (discussed only, not used)"),
]
COLUMNS = ["study_id", "title", "authors", "year_first_version", "venue", "venue_type",
           "peer_review_status", "arxiv_id", "doi", "decision", "exclusion_codes",
           "ai_strategy", "formalized_object", "scope", "granularity_level", "q1", "q2",
           "metrics"]


def _csv(path: Path, cols: list[str], rows: list[dict[str, str]]) -> None:
    with path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, restval="")
        w.writeheader()
        w.writerows(rows)


def _write(tmp: Path, models: list[dict[str, str]] | None = None) -> Path:
    data = tmp / "data"
    data.mkdir()
    _csv(data / "studies.csv", COLUMNS, [STUDY])
    _csv(data / "datasets.csv", ["study_id", "name", "status"],
         [{"study_id": "5", "name": n, "status": s} for n, s in DATASETS])
    _csv(data / "models.csv", ["study_id", "name", "weights", "size", "role", "note"],
         models or [{"study_id": "5", "name": "GPT-4", "weights": "not reported"}])
    cfg = tmp / "config.toml"
    cfg.write_text(
        'data_dir = "data"\nout_dir = "out"\nfigures_dir = "fig"\n'
        'tables_dir = "tab"\n[studies.5]\nshort = "Paper"\ncite = "key"\n',
        encoding="utf-8",
    )
    return cfg


def test_parse_dir(tmp_path: Path) -> None:
    _write(tmp_path)
    (st,) = parse_dir(tmp_path / "data")
    assert st.study_id == 5
    assert st.decision == "include"
    assert st.exclusion_codes == []
    assert st.values["ai_strategy"] == ["prompting", "Other"]
    assert st.others["ai_strategy"] == ["something new"]
    assert st.values["scope"] == ["set of independent problems"]
    assert st.quality == {"Q1": "partial", "Q2": "yes"}
    assert st.text["metrics"] == ["BLEU", "pass@1"]
    assert st.models[0]["Name"] == "GPT-4"
    assert st.datasets[0] == ("miniF2F (test)", "existing")


def test_unknown_study_id_in_models_is_an_error(tmp_path: Path) -> None:
    _write(tmp_path, models=[{"study_id": "99", "name": "GPT-4"}])
    with pytest.raises(ValueError, match="study_id 99"):
        parse_dir(tmp_path / "data")


def test_models_classified(tmp_path: Path) -> None:
    data = load(_write(tmp_path))
    (st,) = data.included
    assert st.models == [("OpenAI GPT / o-series", "closed")]
    assert st.get("model_access") == ["closed-only"]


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
