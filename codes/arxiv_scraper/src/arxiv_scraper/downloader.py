"""Idempotent, atomic downloads of PDFs and source files."""

from __future__ import annotations

import logging
import os
from pathlib import Path

from arxiv_scraper.http import HttpClient
from arxiv_scraper.identifiers import ArxivId

log = logging.getLogger(__name__)

PDF_URL = "https://arxiv.org/pdf/{id}"
SOURCE_URL = "https://arxiv.org/src/{id}"
CHUNK_SIZE = 64 * 1024


class DownloadError(Exception):
    """The response was not a usable file."""


def download(client: HttpClient, url: str, target: Path, *, magic: bytes = b"") -> Path:
    """Download ``url`` to ``target`` and return ``target``.

    Skips the download if the file already exists. Data is streamed to a
    ``.part`` file and renamed only once complete, so an interrupted run never
    leaves a truncated file under its final name.

    Raises:
        DownloadError: the body is empty or does not start with ``magic``.
        requests.RequestException: the request failed.
    """
    if target.exists() and target.stat().st_size > 0:
        log.debug("Already downloaded: %s", target.name)
        return target

    target.parent.mkdir(parents=True, exist_ok=True)
    part = target.with_name(target.name + ".part")
    try:
        with client.get(url, stream=True) as response, part.open("wb") as out:
            first = True
            for chunk in response.iter_content(chunk_size=CHUNK_SIZE):
                if first:
                    if not chunk.startswith(magic):
                        raise DownloadError(f"Unexpected content at {url}")
                    first = False
                out.write(chunk)
            if first:
                raise DownloadError(f"Empty response: {url}")
        os.replace(part, target)
    finally:
        part.unlink(missing_ok=True)
    return target


def download_pdf(client: HttpClient, arxiv_id: ArxivId, dest_dir: Path) -> Path:
    """Download the PDF of ``arxiv_id`` to ``dest_dir/<id>.pdf``."""
    target = dest_dir / f"{arxiv_id.safe_name}.pdf"
    return download(client, PDF_URL.format(id=arxiv_id), target, magic=b"%PDF")


def download_source(client: HttpClient, arxiv_id: ArxivId, dest_dir: Path) -> Path:
    """Download the source of ``arxiv_id``, as served, to ``dest_dir/<id>.src``.

    The format varies from paper to paper; :mod:`arxiv_scraper.source` sorts it out.
    """
    target = dest_dir / f"{arxiv_id.safe_name}.src"
    return download(client, SOURCE_URL.format(id=arxiv_id), target)
