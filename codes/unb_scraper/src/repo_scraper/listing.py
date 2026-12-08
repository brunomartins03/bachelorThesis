from __future__ import annotations

import logging
from collections.abc import Iterator, Mapping
from urllib.parse import parse_qsl, urlencode, urlparse, urlunparse

from repo_scraper.http import HttpClient
from repo_scraper.models import Paper
from repo_scraper.parser import DEFAULT_COLUMNS, parse_listing

log = logging.getLogger(__name__)


def with_offset(url: str, offset: int) -> str:
    parts = urlparse(url)
    query = [(k, v) for k, v in parse_qsl(parts.query, keep_blank_values=True) if k != "offset"]
    query.append(("offset", str(offset)))
    return urlunparse(parts._replace(query=urlencode(query)))


def iter_papers(
    client: HttpClient,
    browse_url: str,
    columns: Mapping[str, str] = DEFAULT_COLUMNS,
    *,
    max_pages: int | None = None,
) -> Iterator[Paper]:
    seen: set[str] = set()
    offset = 0
    page = 0
    while max_pages is None or page < max_pages:
        page_url = with_offset(browse_url, offset)
        log.info("Fetching listing page %d (offset %d)", page + 1, offset)
        rows = parse_listing(client.get(page_url).text, page_url, columns)
        new = [p for p in rows if p.url not in seen]
        if not new:
            return
        seen.update(p.url for p in new)
        yield from new
        offset += len(rows)
        page += 1
