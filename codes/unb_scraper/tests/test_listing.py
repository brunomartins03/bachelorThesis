import responses
from requests import PreparedRequest

from repo_scraper.http import HttpClient
from repo_scraper.listing import iter_papers, with_offset

URL = "https://repo.example/browse?type=ppg&value=Programa+de+Matem%C3%A1tica&rpp=100"


def _page(*handles: int) -> str:
    rows = "".join(
        f'<tr><td headers="t3"><a href="/handle/1/{h}">Title {h}</a></td></tr>' for h in handles
    )
    return f"<table>{rows}</table>"


def test_with_offset_replaces_existing_and_keeps_other_params() -> None:
    result = with_offset(URL + "&offset=5", 200)
    assert result.count("offset=") == 1
    assert result.endswith("offset=200")
    assert "value=Programa+de+Matem%C3%A1tica" in result
    assert "rpp=100" in result


@responses.activate
def test_iter_papers_follows_offsets_until_empty_page() -> None:
    calls: list[str] = []

    def callback(request: PreparedRequest) -> tuple[int, dict[str, str], str]:
        url = request.url or ""
        calls.append(url)
        offset = int(url.rsplit("offset=", 1)[1])
        body = {0: _page(1, 2), 2: _page(3)}.get(offset, _page())
        return 200, {}, body

    responses.add_callback(responses.GET, "https://repo.example/browse", callback=callback)
    with HttpClient(delay=0, retries=0) as client:
        papers = list(iter_papers(client, URL))
    assert [p.title for p in papers] == ["Title 1", "Title 2", "Title 3"]
    assert len(calls) == 3


@responses.activate
def test_iter_papers_stops_when_server_ignores_offset() -> None:
    responses.add(responses.GET, "https://repo.example/browse", body=_page(1, 2))
    with HttpClient(delay=0, retries=0) as client:
        papers = list(iter_papers(client, URL))
    assert len(papers) == 2


@responses.activate
def test_iter_papers_respects_max_pages() -> None:
    responses.add_callback(
        responses.GET,
        "https://repo.example/browse",
        callback=lambda r: (200, {}, _page(int((r.url or "").rsplit("=", 1)[1]) + 1)),
    )
    with HttpClient(delay=0, retries=0) as client:
        assert len(list(iter_papers(client, URL, max_pages=2))) == 2
