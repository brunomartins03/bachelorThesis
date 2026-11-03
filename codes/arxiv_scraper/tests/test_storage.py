import csv
from pathlib import Path

from arxiv_scraper.models import Author, Paper, Version
from arxiv_scraper.storage import Result, ResultStore


def make_paper(arxiv_id: str = "2401.00001", version: int = 1) -> Paper:
    return Paper(
        arxiv_id=arxiv_id,
        version=version,
        title="Título com acentos",
        authors=[Author("Ada Lovelace", ["Analytical Engines"]), Author("Alan Turing")],
        categories=["math.AG", "math.NT"],
        versions=[Version("v1", "Mon, 1 Jan 2024 00:00:00 GMT", "10kb")],
    )


def test_round_trip_keeps_every_field(tmp_path: Path) -> None:
    store = ResultStore(tmp_path / "out" / "papers.jsonl")
    result = Result(
        make_paper(),
        "ok",
        pdf_file="pdfs/2401.00001v1.pdf",
        source_dir="sources/2401.00001v1",
        source_format="tar",
        main_tex="main.tex",
    )
    store.append(result)
    assert store.load() == {"2401.00001": result}
    assert "Título" in store.path.read_text(encoding="utf-8")


def test_last_entry_wins(tmp_path: Path) -> None:
    store = ResultStore(tmp_path / "papers.jsonl")
    store.append(Result(make_paper(), "error", error="boom"))
    store.append(Result(make_paper(version=2), "ok"))
    loaded = store.load()
    assert list(loaded) == ["2401.00001"]
    assert loaded["2401.00001"].status == "ok"
    assert loaded["2401.00001"].paper.version == 2


def test_is_final() -> None:
    assert Result(make_paper(), "ok").is_final
    assert Result(make_paper(), "no_source").is_final
    assert not Result(make_paper(), "error").is_final
    assert not Result(make_paper(), "metadata_only").is_final


def test_load_missing_file_is_empty(tmp_path: Path) -> None:
    assert ResultStore(tmp_path / "nope.jsonl").load() == {}


def test_export_csv_flattens_lists(tmp_path: Path) -> None:
    store = ResultStore(tmp_path / "papers.jsonl")
    store.append(Result(make_paper(), "ok", pdf_file="pdfs/2401.00001v1.pdf"))
    store.append(Result(make_paper("math/0501001"), "no_source", source_format="pdf"))
    csv_path = tmp_path / "papers.csv"

    store.export_csv(csv_path)

    with csv_path.open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    assert [r["arxiv_id"] for r in rows] == ["2401.00001", "math/0501001"]
    assert rows[0]["authors"] == "Ada Lovelace; Alan Turing"
    assert rows[0]["categories"] == "math.AG; math.NT"
    assert rows[0]["versions"] == "v1"
    assert rows[0]["pdf_file"] == "pdfs/2401.00001v1.pdf"
    assert rows[1]["status"] == "no_source"
    assert rows[1]["pdf_file"] == ""


def test_export_csv_without_results_writes_nothing(tmp_path: Path) -> None:
    ResultStore(tmp_path / "papers.jsonl").export_csv(tmp_path / "papers.csv")
    assert not (tmp_path / "papers.csv").exists()
