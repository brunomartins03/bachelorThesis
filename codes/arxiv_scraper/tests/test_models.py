from dataclasses import asdict

from arxiv_scraper.identifiers import ArxivId
from arxiv_scraper.models import Author, Paper, Version


def make_paper() -> Paper:
    return Paper(
        arxiv_id="math/0211159",
        version=1,
        title="The entropy formula for the Ricci flow",
        authors=[Author("Grisha Perelman", ["Steklov Institute"])],
        categories=["math.DG"],
        versions=[Version("v1", "Mon, 11 Nov 2002 16:11:49 GMT", "33kb")],
    )


def test_id_is_versioned() -> None:
    assert make_paper().id == ArxivId("math/0211159", 1)


def test_dict_round_trip() -> None:
    paper = make_paper()
    assert Paper.from_dict(asdict(paper)) == paper


def test_from_dict_ignores_unknown_keys() -> None:
    data = {**asdict(make_paper()), "status": "ok"}
    assert Paper.from_dict(data) == make_paper()
