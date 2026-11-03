from pathlib import Path

import pytest
import requests
import responses

from repo_scraper.downloader import DownloadError, download_pdf, record_id, safe_filename
from repo_scraper.http import HttpClient
from repo_scraper.models import PdfLink

URL = "https://repo.example/bitstream/1/2/a.pdf"
LINK = PdfLink(url=URL, filename="a.pdf")


@pytest.fixture
def client() -> HttpClient:
    return HttpClient(delay=0, retries=0)


def test_safe_filename_strips_path_and_unsafe_chars() -> None:
    assert safe_filename("../../etc/pass wd.pdf") == "pass_wd.pdf"
    assert safe_filename("Tese%20Final.pdf") == "Tese_Final.pdf"
    assert safe_filename("///") == "file.pdf"


def test_record_id_from_handle_url() -> None:
    assert record_id("https://r.example/handle/10482/17783") == "10482-17783"


@responses.activate
def test_downloads_pdf_with_prefix(client: HttpClient, tmp_path: Path) -> None:
    responses.add(responses.GET, URL, body=b"%PDF-1.4 data")
    path = download_pdf(client, LINK, tmp_path, prefix="1-2")
    assert path == tmp_path / "1-2_a.pdf"
    assert path.read_bytes() == b"%PDF-1.4 data"
    assert not list(tmp_path.glob("*.part"))


@responses.activate
def test_existing_file_is_skipped(client: HttpClient, tmp_path: Path) -> None:
    (tmp_path / "a.pdf").write_bytes(b"%PDF old")
    download_pdf(client, LINK, tmp_path)
    assert len(responses.calls) == 0


@responses.activate
def test_non_pdf_is_rejected_and_leaves_nothing(client: HttpClient, tmp_path: Path) -> None:
    responses.add(responses.GET, URL, body=b"<html>login</html>")
    with pytest.raises(DownloadError):
        download_pdf(client, LINK, tmp_path)
    assert list(tmp_path.iterdir()) == []


@responses.activate
def test_http_error_leaves_nothing(client: HttpClient, tmp_path: Path) -> None:
    responses.add(responses.GET, URL, status=403)
    with pytest.raises(requests.HTTPError):
        download_pdf(client, LINK, tmp_path)
    assert list(tmp_path.iterdir()) == []
