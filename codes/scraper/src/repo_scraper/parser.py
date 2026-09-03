"""Pure HTML parsing: no network or filesystem access."""

from __future__ import annotations

from collections.abc import Mapping
from urllib.parse import urljoin

from bs4 import BeautifulSoup, Tag

from repo_scraper.models import Paper, PdfLink

# Maps Paper fields to the ``headers`` id of the table column holding them.
# The defaults match the UnB DSpace (JSPUI) browse table.
DEFAULT_COLUMNS: Mapping[str, str] = {
    "issue_date": "t1",
    "defense_date": "t2",
    "title": "t3",
    "authors": "t4",
    "advisors": "t5",
    "co_advisors": "t6",
}

_PLACEHOLDERS = {"", "-"}


def _cell(row: Tag, header_id: str | None) -> Tag | None:
    if header_id is None:
        return None
    return row.find("td", attrs={"headers": header_id})  # type: ignore[return-value]


def _text(cell: Tag | None) -> str | None:
    if cell is None:
        return None
    text = cell.get_text(" ", strip=True)
    return None if text in _PLACEHOLDERS else text


def _names(cell: Tag | None) -> list[str]:
    if cell is None:
        return []
    return [a.get_text(strip=True) for a in cell.find_all("a") if a.get_text(strip=True)]


def parse_listing(
    html: str, base_url: str, columns: Mapping[str, str] = DEFAULT_COLUMNS
) -> list[Paper]:
    """Extract every record row from a browse page."""
    soup = BeautifulSoup(html, "lxml")
    title_id = columns["title"]
    papers: list[Paper] = []
    for row in soup.find_all("tr"):
        title_cell = _cell(row, title_id)
        if title_cell is None:
            continue
        link = title_cell.find("a")
        if not isinstance(link, Tag) or not link.get("href"):
            continue
        papers.append(
            Paper(
                url=urljoin(base_url, str(link["href"])),
                title=link.get_text(strip=True),
                issue_date=_text(_cell(row, columns.get("issue_date"))),
                defense_date=_text(_cell(row, columns.get("defense_date"))),
                authors=_names(_cell(row, columns.get("authors"))),
                advisors=_names(_cell(row, columns.get("advisors"))),
                co_advisors=_names(_cell(row, columns.get("co_advisors"))),
            )
        )
    return papers


def parse_pdf_links(html: str, base_url: str) -> list[PdfLink]:
    """Return the PDF bitstreams on a record page, without duplicates."""
    soup = BeautifulSoup(html, "lxml")
    links: dict[str, PdfLink] = {}
    for a in soup.find_all("a", href=True):
        href = str(a["href"])
        if "bitstream" not in href or not href.lower().split("?")[0].endswith(".pdf"):
            continue
        url = urljoin(base_url, href)
        filename = url.split("?")[0].rsplit("/", 1)[-1]
        links.setdefault(url, PdfLink(url=url, filename=filename))
    return list(links.values())
