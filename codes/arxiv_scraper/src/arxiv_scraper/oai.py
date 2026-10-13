"""OAI-PMH client, for the metadata the arXiv API leaves out.

The ``arXivRaw`` record of a paper carries its licence, MSC/ACM classes,
report number, submitter and full version history.
See https://info.arxiv.org/help/oa/index.html
"""

from __future__ import annotations

import xml.etree.ElementTree as ET
from dataclasses import dataclass, field, replace

from arxiv_scraper.http import HttpClient
from arxiv_scraper.models import Paper, Version

OAI_URL = "https://oaipmh.arxiv.org/oai"

_NS = {
    "oai": "http://www.openarchives.org/OAI/2.0/",
    "raw": "http://arxiv.org/OAI/arXivRaw/",
}


class OaiError(Exception):
    """The OAI-PMH endpoint returned an error or an unusable response."""


@dataclass(frozen=True)
class RawRecord:
    """The fields of an ``arXivRaw`` record that the API does not provide."""

    license: str | None = None
    msc_class: str | None = None
    acm_class: str | None = None
    report_no: str | None = None
    submitter: str | None = None
    versions: list[Version] = field(default_factory=list)


def _text(element: ET.Element, tag: str) -> str | None:
    text = element.findtext(f"raw:{tag}", namespaces=_NS)
    return " ".join(text.split()) if text and text.strip() else None


def parse_record(xml: bytes | str) -> RawRecord:
    """Parse a ``GetRecord`` response in ``arXivRaw`` format.

    Raises:
        OaiError: the response is malformed, reports an error or has no record.
    """
    try:
        root = ET.fromstring(xml)
    except ET.ParseError as exc:
        raise OaiError(f"Malformed OAI-PMH response: {exc}") from exc
    error = root.find("oai:error", _NS)
    if error is not None:
        raise OaiError(f"{error.get('code')}: {(error.text or '').strip()}")
    raw = root.find(".//raw:arXivRaw", _NS)
    if raw is None:
        raise OaiError("OAI-PMH response without an arXivRaw record")
    versions = [
        Version(
            version=v.get("version", ""),
            date=_text(v, "date") or "",
            size=_text(v, "size"),
            source_type=_text(v, "source_type"),
        )
        for v in raw.findall("raw:version", _NS)
    ]
    return RawRecord(
        license=_text(raw, "license"),
        msc_class=_text(raw, "msc-class"),
        acm_class=_text(raw, "acm-class"),
        report_no=_text(raw, "report-no"),
        submitter=_text(raw, "submitter"),
        versions=versions,
    )


def fetch_record(client: HttpClient, arxiv_id: str) -> RawRecord:
    """Fetch the ``arXivRaw`` record of ``arxiv_id`` (without version).

    Raises:
        OaiError: see :func:`parse_record`.
        requests.RequestException: the request failed.
    """
    params = {
        "verb": "GetRecord",
        "identifier": f"oai:arXiv.org:{arxiv_id}",
        "metadataPrefix": "arXivRaw",
    }
    return parse_record(client.get(OAI_URL, params=params).content)


def enrich(client: HttpClient, paper: Paper) -> Paper:
    """Return ``paper`` with the OAI-PMH-only fields filled in."""
    record = fetch_record(client, paper.arxiv_id)
    return replace(
        paper,
        license=record.license,
        msc_class=record.msc_class,
        acm_class=record.acm_class,
        report_no=record.report_no,
        submitter=record.submitter,
        versions=record.versions,
    )
