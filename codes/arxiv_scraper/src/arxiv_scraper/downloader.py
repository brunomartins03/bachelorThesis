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
    target = dest_dir / f"{arxiv_id.safe_name}.pdf"
    return download(client, PDF_URL.format(id=arxiv_id), target, magic=b"%PDF")


def download_source(client: HttpClient, arxiv_id: ArxivId, dest_dir: Path) -> Path:
    target = dest_dir / f"{arxiv_id.safe_name}.src"
    return download(client, SOURCE_URL.format(id=arxiv_id), target)
