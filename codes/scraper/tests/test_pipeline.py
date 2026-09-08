from pathlib import Path

import pymupdf
import responses

from repo_scraper.config import Settings
from repo_scraper.http import HttpClient
from repo_scraper.pipeline import run
from repo_scraper.render import PageSelection
from repo_scraper.storage import ResultStore

BROWSE = "https://repo.example/browse?rpp=100"


def _listing(*handles: int) -> str:
    rows = "".join(
        f'<tr><td headers="t3"><a href="/handle/1/{h}">T{h}</a></td></tr>' for h in handles
    )
    return f"<table>{rows}</table>"


def _mock_site() -> None:
    responses.add_callback(
        responses.GET,
        "https://repo.example/browse",
        callback=lambda r: (200, {}, _listing(1, 2) if "offset=0" in (r.url or "") else _listing()),
    )
    responses.add(
        responses.GET,
        "https://repo.example/handle/1/1",
        body='<a href="/bitstream/1/1/1/a.pdf">a.pdf</a>',
    )
    responses.add(responses.GET, "https://repo.example/handle/1/2", body="<p>no files</p>")
    responses.add(responses.GET, "https://repo.example/bitstream/1/1/1/a.pdf", body=b"%PDF-1")


def _settings(tmp_path: Path, **kw: object) -> Settings:
    return Settings(browse_url=BROWSE, out_dir=tmp_path, delay=0, retries=0, **kw)  # type: ignore[arg-type]


@responses.activate
def test_full_run(tmp_path: Path) -> None:
    _mock_site()
    with HttpClient(delay=0, retries=0) as client:
        counts = run(_settings(tmp_path), client)
    assert counts == {"ok": 1, "no_pdf": 1}
    assert (tmp_path / "pdfs" / "1-1_a.pdf").read_bytes() == b"%PDF-1"
    assert (tmp_path / "papers.csv").exists()


@responses.activate
def test_resume_skips_finished_records(tmp_path: Path) -> None:
    _mock_site()
    with HttpClient(delay=0, retries=0) as client:
        run(_settings(tmp_path), client)
        counts = run(_settings(tmp_path), client)
    assert counts == {"skipped": 2}


@responses.activate
def test_errors_are_recorded_and_retried_on_resume(tmp_path: Path) -> None:
    responses.add_callback(
        responses.GET,
        "https://repo.example/browse",
        callback=lambda r: (200, {}, _listing(1) if "offset=0" in (r.url or "") else _listing()),
    )
    responses.add(responses.GET, "https://repo.example/handle/1/1", status=500)
    with HttpClient(delay=0, retries=0) as client:
        counts = run(_settings(tmp_path), client)
        assert counts == {"error": 1}
        assert ResultStore(tmp_path / "papers.jsonl").load()
        assert run(_settings(tmp_path), client) == {"error": 1}


@responses.activate
def test_metadata_only_makes_no_detail_requests(tmp_path: Path) -> None:
    _mock_site()
    with HttpClient(delay=0, retries=0) as client:
        counts = run(_settings(tmp_path, metadata_only=True), client)
    assert counts == {"metadata_only": 2}
    assert not (tmp_path / "pdfs").exists()


@responses.activate
def test_limit_caps_records(tmp_path: Path) -> None:
    _mock_site()
    with HttpClient(delay=0, retries=0) as client:
        counts = run(_settings(tmp_path, limit=1), client)
    assert sum(counts.values()) == 1


@responses.activate
def test_run_renders_downloaded_pdfs(tmp_path: Path) -> None:
    doc = pymupdf.open()
    doc.new_page()
    doc.new_page()
    pdf_bytes = doc.tobytes()
    _mock_site()
    responses.replace(responses.GET, "https://repo.example/bitstream/1/1/1/a.pdf", body=pdf_bytes)
    with HttpClient(delay=0, retries=0) as client:
        counts = run(_settings(tmp_path, render=PageSelection(count=1), dpi=50), client)
    assert counts["rendered"] == 1
    assert (tmp_path / "images" / "1-1_a" / "page_001.png").exists()
    assert not (tmp_path / "images" / "1-1_a" / "page_002.png").exists()
