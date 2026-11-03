from pathlib import Path
from urllib.parse import parse_qs, urlparse

import pytest
import responses

from arxiv_scraper.http import HttpClient
from arxiv_scraper.models import Paper, Version
from arxiv_scraper.oai import OAI_URL, OaiError, enrich, parse_record

FIXTURE = Path(__file__).parent / "fixtures" / "oai_record.xml"

ERROR_XML = (
    '<OAI-PMH xmlns="http://www.openarchives.org/OAI/2.0/">'
    "<error code='idDoesNotExist'>The value of the identifier argument is unknown.</error>"
    "</OAI-PMH>"
)


@pytest.fixture
def client() -> HttpClient:
    return HttpClient(delay=0, retries=0)


def test_parse_record_reads_every_field() -> None:
    record = parse_record(FIXTURE.read_bytes())
    assert record.license == "http://arxiv.org/licenses/nonexclusive-distrib/1.0/"
    assert record.msc_class == "68T07"
    assert record.acm_class == "I.2.7"
    assert record.report_no == "EX-2017-01"
    assert record.submitter == "Llion Jones"
    assert record.versions == [
        Version("v1", "Mon, 12 Jun 2017 17:57:34 GMT", "1102kb", "D"),
        Version("v2", "Mon, 19 Jun 2017 16:49:45 GMT", "1124kb"),
    ]


def test_parse_record_raises_on_oai_error() -> None:
    with pytest.raises(OaiError, match="idDoesNotExist"):
        parse_record(ERROR_XML)


@pytest.mark.parametrize(
    "xml", ["<html>oops", '<OAI-PMH xmlns="http://www.openarchives.org/OAI/2.0/"/>']
)
def test_parse_record_raises_on_unusable_response(xml: str) -> None:
    with pytest.raises(OaiError):
        parse_record(xml)


@responses.activate
def test_enrich_fills_the_extra_fields_only(client: HttpClient) -> None:
    responses.add(responses.GET, OAI_URL, body=FIXTURE.read_bytes())
    paper = Paper(arxiv_id="1706.03762", version=2, title="Attention Is All You Need")

    enriched = enrich(client, paper)

    assert enriched.title == paper.title
    assert enriched.version == 2
    assert enriched.submitter == "Llion Jones"
    assert len(enriched.versions) == 2
    url = responses.calls[0].request.url
    assert url is not None
    assert parse_qs(urlparse(url).query) == {
        "verb": ["GetRecord"],
        "identifier": ["oai:arXiv.org:1706.03762"],
        "metadataPrefix": ["arXivRaw"],
    }
