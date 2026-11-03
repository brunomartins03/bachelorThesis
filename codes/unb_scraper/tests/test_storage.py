import csv
from pathlib import Path

from repo_scraper.models import Paper
from repo_scraper.storage import Result, ResultStore

PAPER = Paper(url="https://r.example/handle/1/2", title="Título", authors=["A", "B"])


def test_round_trip(tmp_path: Path) -> None:
    store = ResultStore(tmp_path / "r.jsonl")
    store.append(Result(PAPER, "ok", files=["a.pdf"]))
    loaded = store.load()
    assert loaded[PAPER.url] == Result(PAPER, "ok", files=["a.pdf"])


def test_last_entry_wins(tmp_path: Path) -> None:
    store = ResultStore(tmp_path / "r.jsonl")
    store.append(Result(PAPER, "error", error="boom"))
    store.append(Result(PAPER, "ok", files=["a.pdf"]))
    assert store.load()[PAPER.url].status == "ok"


def test_load_missing_file_is_empty(tmp_path: Path) -> None:
    assert ResultStore(tmp_path / "none.jsonl").load() == {}


def test_only_ok_and_no_pdf_are_final() -> None:
    assert Result(PAPER, "ok").is_final
    assert Result(PAPER, "no_pdf").is_final
    assert not Result(PAPER, "error").is_final
    assert not Result(PAPER, "metadata_only").is_final


def test_export_csv_joins_lists(tmp_path: Path) -> None:
    store = ResultStore(tmp_path / "r.jsonl")
    store.append(Result(PAPER, "ok", files=["a.pdf", "b.pdf"]))
    store.export_csv(tmp_path / "out.csv")
    with (tmp_path / "out.csv").open(encoding="utf-8") as f:
        (row,) = list(csv.DictReader(f))
    assert row["authors"] == "A; B"
    assert row["files"] == "a.pdf; b.pdf"
    assert row["title"] == "Título"
