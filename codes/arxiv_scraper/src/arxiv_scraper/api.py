"""arXiv API client: query building, pagination and Atom parsing.

See https://info.arxiv.org/help/api/user-manual.html
"""

from __future__ import annotations

import logging
import xml.etree.ElementTree as ET
from collections.abc import Iterator, Sequence
from dataclasses import dataclass
from datetime import UTC, date, datetime, timedelta

from arxiv_scraper.http import HttpClient
from arxiv_scraper.identifiers import ArxivId
from arxiv_scraper.models import Author, Paper

log = logging.getLogger(__name__)

API_URL = "https://export.arxiv.org/api/query"
PAGE_SIZE = 200
ID_BATCH_SIZE = 100
# The API pages unreliably deep into a result set, so larger ones are split by date.
MAX_RESULTS_PER_QUERY = 10_000
# The API occasionally answers a valid page with no entries; asking again works.
EMPTY_PAGE_RETRIES = 3
EARLIEST_SUBMISSION = date(1991, 1, 1)

_NS = {
    "atom": "http://www.w3.org/2005/Atom",
    "arxiv": "http://arxiv.org/schemas/atom",
    "opensearch": "http://a9.com/-/spec/opensearch/1.1/",
}
_ERROR_ID_PREFIX = "http://arxiv.org/api/errors"

# Archives that are split into subject categories (math -> math.AG, math.NT, ...).
_ARCHIVES = frozenset(
    {
        "astro-ph",
        "cond-mat",
        "cs",
        "econ",
        "eess",
        "math",
        "nlin",
        "physics",
        "q-bio",
        "q-fin",
        "stat",
    }
)
# Archives whose older papers carry the bare archive name as their category.
_ARCHIVES_ALSO_CATEGORIES = frozenset({"astro-ph", "cond-mat"})

DateWindow = tuple[date, date]


class ApiError(Exception):
    """The arXiv API returned an error or an unusable response."""


@dataclass(frozen=True)
class SearchQuery:
    """A selection of papers.

    ``categories`` are OR-ed together; an archive name such as ``math`` matches
    all of its categories. ``date_from`` / ``date_to`` bound the submission
    date (inclusive). ``query`` is a raw API expression, e.g.
    ``ti:"Tate conjecture" AND au:Brantner``. All given parts are AND-ed.
    """

    categories: tuple[str, ...] = ()
    date_from: date | None = None
    date_to: date | None = None
    query: str | None = None

    def __post_init__(self) -> None:
        if not self.categories and not self.query:
            raise ValueError("a search needs at least one category or a query")
        if self.date_from and self.date_to and self.date_from > self.date_to:
            raise ValueError("the start date is after the end date")


@dataclass(frozen=True)
class Feed:
    """One parsed API response."""

    total: int
    papers: list[Paper]


def _category_term(category: str) -> str:
    if category in _ARCHIVES_ALSO_CATEGORIES:
        return f"cat:{category} OR cat:{category}.*"
    if category in _ARCHIVES:
        return f"cat:{category}.*"
    return f"cat:{category}"


def build_query(search: SearchQuery, window: DateWindow | None = None) -> str:
    """Build the ``search_query`` expression, restricted to ``window`` if given."""
    parts = []
    if search.categories:
        parts.append(" OR ".join(_category_term(c) for c in search.categories))
    if window:
        start, end = window
        parts.append(f"submittedDate:[{start:%Y%m%d}0000 TO {end:%Y%m%d}2359]")
    if search.query:
        parts.append(search.query)
    return " AND ".join(f"({part})" for part in parts) if len(parts) > 1 else parts[0]


def _text(element: ET.Element, path: str) -> str | None:
    """Text of the first match of ``path``, with whitespace collapsed."""
    text = element.findtext(path, namespaces=_NS)
    return " ".join(text.split()) if text and text.strip() else None


def _parse_entry(entry: ET.Element) -> Paper:
    entry_id = _text(entry, "atom:id") or ""
    if entry_id.startswith(_ERROR_ID_PREFIX):
        raise ApiError(_text(entry, "atom:summary") or "arXiv API error")
    arxiv_id = ArxivId.parse(entry_id)
    if arxiv_id.version is None:
        raise ApiError(f"Entry without a version: {entry_id}")

    primary = entry.find("arxiv:primary_category", _NS)
    pdf_url = next(
        (
            link.get("href")
            for link in entry.findall("atom:link", _NS)
            if link.get("title") == "pdf"
        ),
        None,
    )
    authors = [
        Author(
            name=_text(author, "atom:name") or "",
            affiliations=[
                " ".join(a.text.split()) for a in author.findall("arxiv:affiliation", _NS) if a.text
            ],
        )
        for author in entry.findall("atom:author", _NS)
    ]
    return Paper(
        arxiv_id=arxiv_id.base,
        version=arxiv_id.version,
        title=_text(entry, "atom:title") or "",
        abstract=_text(entry, "atom:summary") or "",
        authors=authors,
        published=_text(entry, "atom:published"),
        updated=_text(entry, "atom:updated"),
        primary_category=primary.get("term") if primary is not None else None,
        categories=[c.get("term", "") for c in entry.findall("atom:category", _NS)],
        comment=_text(entry, "arxiv:comment"),
        journal_ref=_text(entry, "arxiv:journal_ref"),
        doi=_text(entry, "arxiv:doi"),
        abs_url=f"https://arxiv.org/abs/{arxiv_id}",
        pdf_url=pdf_url,
    )


def parse_feed(xml: bytes | str) -> Feed:
    """Parse an API response.

    Raises:
        ApiError: the response is not valid Atom, or reports an error.
    """
    try:
        root = ET.fromstring(xml)
    except ET.ParseError as exc:
        raise ApiError(f"Malformed API response: {exc}") from exc
    papers = [_parse_entry(entry) for entry in root.findall("atom:entry", _NS)]
    total = root.findtext("opensearch:totalResults", namespaces=_NS)
    return Feed(total=int(total) if total else len(papers), papers=papers)


def _fetch(client: HttpClient, params: dict[str, str], start: int, size: int) -> Feed:
    """Fetch one page, asking again when the API wrongly returns it empty."""
    page = {**params, "start": str(start), "max_results": str(size)}
    for _ in range(EMPTY_PAGE_RETRIES + 1):
        feed = parse_feed(client.get(API_URL, params=page).content)
        if feed.papers or start >= feed.total:
            return feed
        log.debug("Empty page at start=%d of %d, asking again", start, feed.total)
    raise ApiError(f"The API kept returning an empty page at start={start}")


def _today() -> date:
    # One day ahead, so that no timezone makes "today" fall outside the window.
    return datetime.now(UTC).date() + timedelta(days=1)


def _iter_window(
    client: HttpClient, search: SearchQuery, window: DateWindow | None
) -> Iterator[Paper]:
    params = {
        "search_query": build_query(search, window),
        "sortBy": "submittedDate",
        "sortOrder": "ascending",
    }
    feed = _fetch(client, params, 0, PAGE_SIZE)
    if feed.total > MAX_RESULTS_PER_QUERY:
        start, end = window or (EARLIEST_SUBMISSION, _today())
        if start < end:
            middle = start + (end - start) // 2
            log.debug("%d results in %s..%s, splitting", feed.total, start, end)
            yield from _iter_window(client, search, (start, middle))
            yield from _iter_window(client, search, (middle + timedelta(days=1), end))
            return
        log.warning("%d results on %s alone; the last ones may be missed", feed.total, start)

    yield from feed.papers
    for offset in range(PAGE_SIZE, feed.total, PAGE_SIZE):
        yield from _fetch(client, params, offset, PAGE_SIZE).papers


def iter_search(client: HttpClient, search: SearchQuery) -> Iterator[Paper]:
    """Yield every paper matching ``search``, oldest submission first.

    Raises:
        ApiError: the API reported an error (for instance a malformed query).
        requests.RequestException: a request failed.
    """
    window = None
    if search.date_from or search.date_to:
        window = (search.date_from or EARLIEST_SUBMISSION, search.date_to or _today())
    yield from _iter_window(client, search, window)


def iter_ids(client: HttpClient, ids: Sequence[ArxivId]) -> Iterator[Paper]:
    """Yield the papers with the given ids; ids unknown to arXiv are left out.

    An id without a version resolves to the paper's latest version.
    """
    for i in range(0, len(ids), ID_BATCH_SIZE):
        batch = ids[i : i + ID_BATCH_SIZE]
        params = {"id_list": ",".join(str(arxiv_id) for arxiv_id in batch)}
        yield from _fetch(client, params, 0, len(batch)).papers
