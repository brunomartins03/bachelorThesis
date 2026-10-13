from pathlib import Path

import pytest
import requests
import responses

from arxiv_scraper.downloader import DownloadError, download_pdf, download_source
from arxiv_scraper.http import HttpClient
from arxiv_scraper.identifiers import ArxivId

OLD_ID = ArxivId("math/0211159", 1)
PDF_URL = "https://arxiv.org/pdf/math/0211159v1"
SOURCE_URL = "https://arxiv.org/src/math/0211159v1"


@pytest.fixture
def client() -> HttpClient:
    return HttpClient(delay=0, retries=0)


@responses.activate
def test_downloads_pdf_under_a_safe_name(client: HttpClient, tmp_path: Path) -> None:
    responses.add(responses.GET, PDF_URL, body=b"%PDF-1.4 data")
    path = download_pdf(client, OLD_ID, tmp_path / "pdfs")
    assert path == tmp_path / "pdfs" / "math_0211159v1.pdf"
    assert path.read_bytes() == b"%PDF-1.4 data"
    assert not list(path.parent.glob("*.part"))


@responses.activate
def test_downloads_source_whatever_its_format(client: HttpClient, tmp_path: Path) -> None:
    responses.add(responses.GET, SOURCE_URL, body=b"\x1f\x8b anything")
    path = download_source(client, OLD_ID, tmp_path)
    assert path == tmp_path / "math_0211159v1.src"
    assert path.read_bytes() == b"\x1f\x8b anything"


@responses.activate
def test_existing_file_is_skipped(client: HttpClient, tmp_path: Path) -> None:
    (tmp_path / "math_0211159v1.pdf").write_bytes(b"%PDF old")
    download_pdf(client, OLD_ID, tmp_path)
    assert len(responses.calls) == 0


@responses.activate
def test_non_pdf_is_rejected_and_leaves_nothing(client: HttpClient, tmp_path: Path) -> None:
    responses.add(responses.GET, PDF_URL, body=b"<html>not available</html>")
    with pytest.raises(DownloadError):
        download_pdf(client, OLD_ID, tmp_path)
    assert list(tmp_path.iterdir()) == []


@responses.activate
def test_empty_response_is_rejected(client: HttpClient, tmp_path: Path) -> None:
    responses.add(responses.GET, SOURCE_URL, body=b"")
    with pytest.raises(DownloadError, match="Empty"):
        download_source(client, OLD_ID, tmp_path)
    assert list(tmp_path.iterdir()) == []


@responses.activate
def test_http_error_leaves_nothing(client: HttpClient, tmp_path: Path) -> None:
    responses.add(responses.GET, PDF_URL, status=404)
    with pytest.raises(requests.HTTPError):
        download_pdf(client, OLD_ID, tmp_path)
    assert list(tmp_path.iterdir()) == []
