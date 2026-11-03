from collections import Counter
from datetime import date
from pathlib import Path

import pytest

from arxiv_scraper import cli
from arxiv_scraper.api import ApiError, SearchQuery
from arxiv_scraper.config import Settings
from arxiv_scraper.identifiers import ArxivId


@pytest.fixture
def captured(monkeypatch: pytest.MonkeyPatch) -> list[Settings]:
    """Replace the pipeline with a stub that records the settings it is given."""
    seen: list[Settings] = []

    def fake_run(settings: Settings) -> Counter[str]:
        seen.append(settings)
        return Counter(ok=1)

    monkeypatch.setattr(cli, "run", fake_run)
    return seen


def test_search_builds_settings(captured: list[Settings], tmp_path: Path) -> None:
    code = cli.main(
        ["search", "-c", "math.AG", "-c", "math.NT", "--from", "2024-01-01", "--to", "2024-12-31"]
        + ["-q", "ti:flow", "-o", str(tmp_path), "--enrich", "--limit", "5"]
        + ["--contact", "me@x.example", "--no-resume", "--keep-archives"]
    )
    assert code == 0
    (settings,) = captured
    assert settings.selection == SearchQuery(
        categories=("math.AG", "math.NT"),
        date_from=date(2024, 1, 1),
        date_to=date(2024, 12, 31),
        query="ti:flow",
    )
    assert settings.out_dir == tmp_path
    assert (settings.pdf, settings.source, settings.enrich) == (True, True, True)
    assert (settings.limit, settings.contact) == (5, "me@x.example")
    assert (settings.resume, settings.keep_archives) == (False, True)


def test_ids_from_arguments_and_file(captured: list[Settings], tmp_path: Path) -> None:
    id_file = tmp_path / "ids.txt"
    id_file.write_text("# my list\n2401.00001\n\nmath/0501001v2  # pinned\n")
    cli.main(["ids", "arXiv:1706.03762", "--from-file", str(id_file)])
    assert captured[0].selection == [
        ArxivId("1706.03762"),
        ArxivId("2401.00001"),
        ArxivId("math/0501001", 2),
    ]


@pytest.mark.parametrize(
    ("flags", "pdf", "source"),
    [
        (["--no-pdf"], False, True),
        (["--no-source"], True, False),
        (["--metadata-only"], False, False),
    ],
)
def test_download_flags(
    captured: list[Settings], flags: list[str], pdf: bool, source: bool
) -> None:
    cli.main(["ids", "2401.00001", *flags])
    assert (captured[0].pdf, captured[0].source) == (pdf, source)


@pytest.mark.parametrize(
    "argv",
    [
        [],
        ["search"],
        ["search", "--from", "2024-01-01"],
        ["search", "-c", "math", "--from", "01/01/2024"],
        ["search", "-c", "math", "--delay", "1"],
        ["ids"],
        ["ids", "not-an-id"],
        ["ids", "2401.00001", "--no-source", "--require-source"],
    ],
)
def test_invalid_usage_exits_with_2(captured: list[Settings], argv: list[str]) -> None:
    with pytest.raises(SystemExit) as exc:
        cli.main(argv)
    assert exc.value.code == 2
    assert captured == []


def test_invalid_id_in_file_exits_with_2(captured: list[Settings], tmp_path: Path) -> None:
    id_file = tmp_path / "ids.txt"
    id_file.write_text("2401.00001\nnope\n")
    with pytest.raises(SystemExit) as exc:
        cli.main(["ids", "--from-file", str(id_file)])
    assert exc.value.code == 2


@pytest.mark.parametrize("counts", [Counter(ok=3, error=1), Counter(ok=1, not_found=1)])
def test_exit_code_1_when_something_failed(
    monkeypatch: pytest.MonkeyPatch, counts: Counter[str]
) -> None:
    monkeypatch.setattr(cli, "run", lambda settings: counts)
    assert cli.main(["ids", "2401.00001"]) == 1


def test_exit_code_1_when_the_selection_fails(monkeypatch: pytest.MonkeyPatch) -> None:
    def failing_run(settings: Settings) -> Counter[str]:
        raise ApiError("bad query")

    monkeypatch.setattr(cli, "run", failing_run)
    assert cli.main(["search", "-q", "ti:("]) == 1
