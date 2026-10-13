from pathlib import Path

from repo_scraper.parser import parse_listing, parse_pdf_links

FIXTURES = Path(__file__).parent / "fixtures"
BASE = "https://repositorio.unb.br/browse"


def test_parse_listing_fields() -> None:
    papers = parse_listing((FIXTURES / "listing.html").read_text(encoding="utf-8"), BASE)
    first = papers[0]
    assert len(papers) == 3
    assert first.url == "https://repositorio.unb.br/handle/10482/17783"
    assert first.title == "3-Variedades residualmente livres"
    assert first.issue_date == "11-Mar-2015"
    assert first.authors == ["Sandoval Gutierrez, Jhoel Estebany"]
    assert first.advisors == ["Chagas, Sheila Campos"]


def test_missing_co_advisor_is_empty_list() -> None:
    papers = parse_listing((FIXTURES / "listing.html").read_text(encoding="utf-8"), BASE)
    assert papers[0].co_advisors == []


def test_multiple_authors_are_all_kept() -> None:
    papers = parse_listing((FIXTURES / "listing.html").read_text(encoding="utf-8"), BASE)
    assert papers[2].authors == ["Sandoval Gutierrez, Jhoel Estebany", "Doe, Jane"]


def test_custom_column_mapping() -> None:
    html = (
        '<table><tr><td headers="a"><a href="/h/1">T</a></td><td headers="b">2020</td></tr></table>'
    )
    (paper,) = parse_listing(html, BASE, {"title": "a", "issue_date": "b"})
    assert (paper.title, paper.issue_date, paper.authors) == ("T", "2020", [])


def test_empty_page_has_no_rows() -> None:
    assert parse_listing("<html><body></body></html>", BASE) == []


def test_parse_pdf_links_deduplicates() -> None:
    links = parse_pdf_links((FIXTURES / "detail.html").read_text(encoding="utf-8"), BASE)
    assert [link.filename for link in links] == ["2014_JhoelEstebanySandovalGutierrez.pdf"]
    assert links[0].url.startswith("https://repositorio.unb.br/bitstream/10482/17783/")
