from datetime import date
from pathlib import Path
from urllib.parse import parse_qs, urlparse

import pytest
import responses

from arxiv_scraper import api
from arxiv_scraper.api import ApiError, SearchQuery, build_query, iter_ids, iter_search, parse_feed
from arxiv_scraper.http import HttpClient
from arxiv_scraper.identifiers import ArxivId
from arxiv_scraper.models import Author

FIXTURE = Path(__file__).parent / "fixtures" / "api_feed.xml"


def feed_xml(ids: list[str], total: int) -> str:
    entries = "".join(
        f"<entry><id>http://arxiv.org/abs/{i}v1</id><title>Paper {i}</title></entry>" for i in ids
    )
    return (
        '<feed xmlns="http://www.w3.org/2005/Atom" '
        'xmlns:opensearch="http://a9.com/-/spec/opensearch/1.1/">'
        f"<opensearch:totalResults>{total}</opensearch:totalResults>{entries}</feed>"
    )


def sent_params(index: int) -> dict[str, str]:
    url = responses.calls[index].request.url
    assert url is not None
    return {k: v[0] for k, v in parse_qs(urlparse(url).query).items()}


@pytest.fixture
def client() -> HttpClient:
    return HttpClient(delay=0, retries=0)


def test_parse_feed_reads_every_field() -> None:
    feed = parse_feed(FIXTURE.read_bytes())
    assert feed.total == 2
    old, new = feed.papers

    assert old.arxiv_id == "math/0211159"
    assert old.version == 1
    assert old.title == "The entropy formula for the Ricci flow and its geometric applications"
    assert old.abstract.startswith(
        "We present a monotonic expression for the Ricci flow, valid in all dimensions"
    )
    assert old.authors == [Author("Grisha Perelman")]
    assert old.published == "2002-11-11T16:11:49Z"
    assert old.primary_category == "math.DG"
    assert old.comment == "39 pages"
    assert old.doi is None
    assert old.abs_url == "https://arxiv.org/abs/math/0211159v1"
    assert old.pdf_url == "https://arxiv.org/pdf/math/0211159v1"

    assert new.arxiv_id == "1706.03762"
    assert new.version == 2
    assert new.categories == ["cs.CL", "cs.LG"]
    assert new.authors[0] == Author("Ashish Vaswani", ["Google Brain"])
    assert new.updated == "2017-06-19T16:49:45Z"
    assert new.journal_ref == "Advances in Neural Information Processing Systems 30 (2017)"
    assert new.doi == "10.0000/example"


def test_parse_feed_raises_on_api_error_entry() -> None:
    xml = (
        '<feed xmlns="http://www.w3.org/2005/Atom"><entry>'
        "<id>http://arxiv.org/api/errors#incorrect_id_format_for_x</id>"
        "<title>Error</title><summary>incorrect id format for x</summary>"
        "</entry></feed>"
    )
    with pytest.raises(ApiError, match="incorrect id format"):
        parse_feed(xml)


def test_parse_feed_raises_on_malformed_xml() -> None:
    with pytest.raises(ApiError):
        parse_feed("<html>rate limited")


@pytest.mark.parametrize(
    ("search", "window", "expected"),
    [
        (SearchQuery(categories=("math.AG",)), None, "cat:math.AG"),
        (SearchQuery(categories=("math",)), None, "cat:math.*"),
        (SearchQuery(categories=("hep-th",)), None, "cat:hep-th"),
        (SearchQuery(categories=("astro-ph",)), None, "cat:astro-ph OR cat:astro-ph.*"),
        (SearchQuery(query="ti:flow"), None, "ti:flow"),
        (
            SearchQuery(categories=("math.AG", "math.NT"), query="ti:a OR ti:b"),
            (date(2024, 1, 1), date(2024, 12, 31)),
            "(cat:math.AG OR cat:math.NT)"
            " AND (submittedDate:[202401010000 TO 202412312359])"
            " AND (ti:a OR ti:b)",
        ),
    ],
)
def test_build_query(search: SearchQuery, window: api.DateWindow | None, expected: str) -> None:
    assert build_query(search, window) == expected


def test_search_query_validation() -> None:
    with pytest.raises(ValueError, match="category or a query"):
        SearchQuery(date_from=date(2024, 1, 1))
    with pytest.raises(ValueError, match="after"):
        SearchQuery(categories=("math",), date_from=date(2024, 2, 1), date_to=date(2024, 1, 1))


@responses.activate
def test_iter_search_paginates(client: HttpClient, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(api, "PAGE_SIZE", 2)
    responses.add(responses.GET, api.API_URL, body=feed_xml(["2401.00001", "2401.00002"], 3))
    responses.add(responses.GET, api.API_URL, body=feed_xml(["2401.00003"], 3))

    papers = list(iter_search(client, SearchQuery(categories=("math.AG",))))

    assert [p.arxiv_id for p in papers] == ["2401.00001", "2401.00002", "2401.00003"]
    assert len(responses.calls) == 2
    assert sent_params(0) == {
        "search_query": "cat:math.AG",
        "sortBy": "submittedDate",
        "sortOrder": "ascending",
        "start": "0",
        "max_results": "2",
    }
    assert sent_params(1)["start"] == "2"


@responses.activate
def test_iter_search_retries_a_wrongly_empty_page(client: HttpClient) -> None:
    responses.add(responses.GET, api.API_URL, body=feed_xml([], 1))
    responses.add(responses.GET, api.API_URL, body=feed_xml(["2401.00001"], 1))
    papers = list(iter_search(client, SearchQuery(categories=("math.AG",))))
    assert [p.arxiv_id for p in papers] == ["2401.00001"]


@responses.activate
def test_iter_search_gives_up_on_a_page_that_stays_empty(client: HttpClient) -> None:
    responses.add(responses.GET, api.API_URL, body=feed_xml([], 1))
    with pytest.raises(ApiError, match="empty page"):
        list(iter_search(client, SearchQuery(categories=("math.AG",))))
    assert len(responses.calls) == api.EMPTY_PAGE_RETRIES + 1


@responses.activate
def test_iter_search_with_no_results(client: HttpClient) -> None:
    responses.add(responses.GET, api.API_URL, body=feed_xml([], 0))
    assert list(iter_search(client, SearchQuery(categories=("math.AG",)))) == []
    assert len(responses.calls) == 1


@responses.activate
def test_iter_search_splits_large_result_sets_by_date(
    client: HttpClient, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(api, "MAX_RESULTS_PER_QUERY", 2)
    responses.add(responses.GET, api.API_URL, body=feed_xml(["2401.00001"], 3))
    responses.add(responses.GET, api.API_URL, body=feed_xml(["2401.00001"], 1))
    responses.add(responses.GET, api.API_URL, body=feed_xml(["2401.00002", "2401.00003"], 2))
    search = SearchQuery(
        categories=("math.AG",), date_from=date(2024, 1, 1), date_to=date(2024, 1, 4)
    )

    papers = list(iter_search(client, search))

    assert [p.arxiv_id for p in papers] == ["2401.00001", "2401.00002", "2401.00003"]
    queries = [sent_params(i)["search_query"] for i in range(3)]
    assert "[202401010000 TO 202401042359]" in queries[0]
    assert "[202401010000 TO 202401022359]" in queries[1]
    assert "[202401030000 TO 202401042359]" in queries[2]


@responses.activate
def test_iter_ids_batches_requests(client: HttpClient, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(api, "ID_BATCH_SIZE", 2)
    responses.add(responses.GET, api.API_URL, body=feed_xml(["2401.00001", "math/0501001"], 2))
    responses.add(responses.GET, api.API_URL, body=feed_xml(["2401.00003"], 1))
    ids = [ArxivId("2401.00001"), ArxivId("math/0501001", 1), ArxivId("2401.00003")]

    papers = list(iter_ids(client, ids))

    assert [p.arxiv_id for p in papers] == ["2401.00001", "math/0501001", "2401.00003"]
    assert sent_params(0) == {
        "id_list": "2401.00001,math/0501001v1",
        "start": "0",
        "max_results": "2",
    }
    assert sent_params(1)["id_list"] == "2401.00003"


@responses.activate
def test_iter_ids_leaves_out_unknown_ids(client: HttpClient) -> None:
    responses.add(responses.GET, api.API_URL, body=feed_xml(["2401.00001"], 1))
    papers = list(iter_ids(client, [ArxivId("2401.00001"), ArxivId("9999.99999")]))
    assert [p.arxiv_id for p in papers] == ["2401.00001"]
