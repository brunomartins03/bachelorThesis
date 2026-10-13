import gzip
import io
import tarfile
from pathlib import Path
from typing import Any

import pytest
import responses

from arxiv_scraper.api import API_URL, ApiError, SearchQuery
from arxiv_scraper.config import Settings
from arxiv_scraper.http import HttpClient
from arxiv_scraper.identifiers import ArxivId
from arxiv_scraper.oai import OAI_URL
from arxiv_scraper.pipeline import run
from arxiv_scraper.storage import ResultStore

A, B = "2401.00001", "math/0501001"
TEX = b"\\documentclass{amsart}\n\\begin{document}\nHi\n\\end{document}\n"
PDF = b"%PDF-1.5 data"
OAI_FIXTURE = Path(__file__).parent / "fixtures" / "oai_record.xml"


def feed_xml(ids: list[str], version: int = 1) -> str:
    entries = "".join(
        f"<entry><id>http://arxiv.org/abs/{i}v{version}</id><title>Paper {i}</title></entry>"
        for i in ids
    )
    return f'<feed xmlns="http://www.w3.org/2005/Atom">{entries}</feed>'


def tarball(files: dict[str, bytes]) -> bytes:
    buffer = io.BytesIO()
    with tarfile.open(fileobj=buffer, mode="w:gz") as tar:
        for name, data in files.items():
            info = tarfile.TarInfo(name)
            info.size = len(data)
            tar.addfile(info, io.BytesIO(data))
    return buffer.getvalue()


def add_paper(arxiv_id: str, source: bytes, version: int = 1, pdf: bytes = PDF) -> None:
    responses.add(responses.GET, f"https://arxiv.org/src/{arxiv_id}v{version}", body=source)
    responses.add(responses.GET, f"https://arxiv.org/pdf/{arxiv_id}v{version}", body=pdf)


def requested(fragment: str) -> int:
    return sum(fragment in (call.request.url or "") for call in responses.calls)


@pytest.fixture
def client() -> HttpClient:
    return HttpClient(delay=0, retries=0)


def settings(tmp_path: Path, *ids: str, **overrides: Any) -> Settings:
    selection = [ArxivId.parse(i) for i in ids or (A, B)]
    return Settings(selection=selection, out_dir=tmp_path, **overrides)


@responses.activate
def test_run_downloads_pdf_and_source(client: HttpClient, tmp_path: Path) -> None:
    responses.add(responses.GET, API_URL, body=feed_xml([A, B]))
    add_paper(A, tarball({"paper.tex": TEX, "fig.png": b"\x89PNG"}))
    add_paper(B, gzip.compress(TEX))

    counts = run(settings(tmp_path), client)

    assert counts == {"ok": 2}
    results = ResultStore(tmp_path / "papers.jsonl").load()
    a, b = results[A], results[B]
    assert (a.pdf_file, a.source_dir, a.source_format, a.main_tex) == (
        "pdfs/2401.00001v1.pdf",
        "sources/2401.00001v1",
        "tar",
        "paper.tex",
    )
    assert (b.pdf_file, b.source_dir, b.source_format, b.main_tex) == (
        "pdfs/math_0501001v1.pdf",
        "sources/math_0501001v1",
        "tex",
        "main.tex",
    )
    assert (tmp_path / "pdfs" / "2401.00001v1.pdf").read_bytes() == PDF
    assert (tmp_path / "sources" / "2401.00001v1" / "fig.png").exists()
    assert (tmp_path / "sources" / "math_0501001v1" / "main.tex").read_bytes() == TEX
    assert not list((tmp_path / "sources").glob("*.src"))
    assert (tmp_path / "papers.csv").exists()


@responses.activate
def test_keep_archives(client: HttpClient, tmp_path: Path) -> None:
    responses.add(responses.GET, API_URL, body=feed_xml([A]))
    add_paper(A, gzip.compress(TEX))
    run(settings(tmp_path, A, keep_archives=True), client)
    assert (tmp_path / "sources" / "2401.00001v1.src").read_bytes() == gzip.compress(TEX)


@responses.activate
def test_paper_without_tex_is_no_source_but_keeps_its_pdf(
    client: HttpClient, tmp_path: Path
) -> None:
    responses.add(responses.GET, API_URL, body=feed_xml([A]))
    add_paper(A, PDF)

    counts = run(settings(tmp_path, A), client)

    assert counts == {"no_source": 1}
    result = ResultStore(tmp_path / "papers.jsonl").load()[A]
    assert result.source_format == "pdf"
    assert result.source_dir is None
    assert result.pdf_file == "pdfs/2401.00001v1.pdf"


@responses.activate
def test_require_source_skips_the_pdf_of_papers_without_tex(
    client: HttpClient, tmp_path: Path
) -> None:
    responses.add(responses.GET, API_URL, body=feed_xml([A]))
    add_paper(A, PDF)

    counts = run(settings(tmp_path, A, require_source=True), client)

    assert counts == {"no_source": 1}
    assert requested("/pdf/") == 0
    assert not (tmp_path / "pdfs").exists()
    assert run(settings(tmp_path, A, require_source=True), client) == {"skipped": 1}


@responses.activate
def test_metadata_only(client: HttpClient, tmp_path: Path) -> None:
    responses.add(responses.GET, API_URL, body=feed_xml([A, B]))
    counts = run(settings(tmp_path, pdf=False, source=False), client)
    assert counts == {"metadata_only": 2}
    assert len(responses.calls) == 1


@responses.activate
def test_no_source_and_no_pdf_flags(client: HttpClient, tmp_path: Path) -> None:
    responses.add(responses.GET, API_URL, body=feed_xml([A]))
    add_paper(A, gzip.compress(TEX))

    assert run(settings(tmp_path / "x", A, source=False), client) == {"ok": 1}
    assert requested("/src/") == 0
    assert run(settings(tmp_path / "y", A, pdf=False), client) == {"ok": 1}
    assert requested("/pdf/") == 1


@responses.activate
def test_enrich_adds_oai_fields(client: HttpClient, tmp_path: Path) -> None:
    responses.add(responses.GET, API_URL, body=feed_xml([A]))
    responses.add(responses.GET, OAI_URL, body=OAI_FIXTURE.read_bytes())

    run(settings(tmp_path, A, pdf=False, source=False, enrich=True), client)

    paper = ResultStore(tmp_path / "papers.jsonl").load()[A].paper
    assert paper.msc_class == "68T07"
    assert len(paper.versions) == 2


@responses.activate
def test_failure_is_recorded_and_does_not_stop_the_run(client: HttpClient, tmp_path: Path) -> None:
    responses.add(responses.GET, API_URL, body=feed_xml([A, B]))
    responses.add(responses.GET, f"https://arxiv.org/src/{A}v1", status=404)
    add_paper(B, gzip.compress(TEX))

    counts = run(settings(tmp_path), client)

    assert counts == {"error": 1, "ok": 1}
    results = ResultStore(tmp_path / "papers.jsonl").load()
    assert results[A].status == "error"
    assert "404" in (results[A].error or "")


@responses.activate
def test_corrupt_source_is_an_error_and_is_downloaded_again(
    client: HttpClient, tmp_path: Path
) -> None:
    responses.add(responses.GET, API_URL, body=feed_xml([A]))
    responses.add(responses.GET, f"https://arxiv.org/src/{A}v1", body=gzip.compress(TEX * 9)[:30])
    add_paper(A, gzip.compress(TEX))

    assert run(settings(tmp_path, A, keep_archives=True), client) == {"error": 1}
    assert not list((tmp_path / "sources").iterdir())
    assert run(settings(tmp_path, A, keep_archives=True), client) == {"ok": 1}


@responses.activate
def test_resume_skips_finished_and_retries_errors(client: HttpClient, tmp_path: Path) -> None:
    responses.add(responses.GET, API_URL, body=feed_xml([A, B]))
    responses.add(responses.GET, f"https://arxiv.org/pdf/{A}v1", status=500)
    add_paper(A, gzip.compress(TEX))
    add_paper(B, gzip.compress(TEX))

    assert run(settings(tmp_path), client) == {"error": 1, "ok": 1}
    assert run(settings(tmp_path), client) == {"ok": 1, "skipped": 1}
    assert run(settings(tmp_path), client) == {"skipped": 2}
    assert requested(f"/pdf/{B}") == 1


@responses.activate
def test_no_resume_reprocesses(client: HttpClient, tmp_path: Path) -> None:
    responses.add(responses.GET, API_URL, body=feed_xml([A]))
    add_paper(A, gzip.compress(TEX))
    run(settings(tmp_path, A), client)
    assert run(settings(tmp_path, A, resume=False), client) == {"ok": 1}


@responses.activate
def test_resume_fetches_what_an_earlier_partial_run_left_out(
    client: HttpClient, tmp_path: Path
) -> None:
    responses.add(responses.GET, API_URL, body=feed_xml([A]))
    add_paper(A, gzip.compress(TEX))

    assert run(settings(tmp_path, A, source=False), client) == {"ok": 1}
    assert run(settings(tmp_path, A), client) == {"ok": 1}
    assert run(settings(tmp_path, A, source=False), client) == {"skipped": 1}
    assert ResultStore(tmp_path / "papers.jsonl").load()[A].source_format == "tex"


@responses.activate
def test_resume_fetches_a_newer_version(client: HttpClient, tmp_path: Path) -> None:
    responses.add(responses.GET, API_URL, body=feed_xml([A], version=1))
    responses.add(responses.GET, API_URL, body=feed_xml([A], version=2))
    add_paper(A, gzip.compress(TEX), version=1)
    add_paper(A, gzip.compress(TEX), version=2)

    run(settings(tmp_path, A), client)
    assert run(settings(tmp_path, A), client) == {"ok": 1}
    assert (tmp_path / "pdfs" / "2401.00001v2.pdf").exists()


@responses.activate
def test_unknown_ids_are_counted(client: HttpClient, tmp_path: Path) -> None:
    responses.add(responses.GET, API_URL, body=feed_xml([A]))
    counts = run(settings(tmp_path, A, "9999.99999", pdf=False, source=False), client)
    assert counts == {"metadata_only": 1, "not_found": 1}


@responses.activate
def test_limit(client: HttpClient, tmp_path: Path) -> None:
    responses.add(responses.GET, API_URL, body=feed_xml([A, B]))
    counts = run(settings(tmp_path, pdf=False, source=False, limit=1), client)
    assert counts == {"metadata_only": 1}


@responses.activate
def test_search_selection(client: HttpClient, tmp_path: Path) -> None:
    responses.add(responses.GET, API_URL, body=feed_xml([A]))
    search = SearchQuery(categories=("math.AG",))
    counts = run(Settings(selection=search, out_dir=tmp_path, pdf=False, source=False), client)
    assert counts == {"metadata_only": 1}
    assert "search_query=cat%3Amath.AG" in (responses.calls[0].request.url or "")


@responses.activate
def test_api_failure_propagates_but_keeps_earlier_results(
    client: HttpClient, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr("arxiv_scraper.api.ID_BATCH_SIZE", 1)
    responses.add(responses.GET, API_URL, body=feed_xml([A]))
    responses.add(responses.GET, API_URL, body="<html>oops")

    with pytest.raises(ApiError):
        run(settings(tmp_path, pdf=False, source=False), client)

    assert list(ResultStore(tmp_path / "papers.jsonl").load()) == [A]
    assert (tmp_path / "papers.csv").exists()


def test_settings_validation(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="3 seconds"):
        settings(tmp_path, delay=1)
    with pytest.raises(ValueError, match="source"):
        settings(tmp_path, source=False, require_source=True)
