from __future__ import annotations

import logging
import os
import re
from pathlib import Path
from urllib.parse import unquote, urlparse

from repo_scraper.http import HttpClient
from repo_scraper.models import PdfLink

log = logging.getLogger(__name__)

CHUNK_SIZE = 64 * 1024


class DownloadError(Exception):
    """The response was not a usable PDF."""


def safe_filename(name: str) -> str:
    name = unquote(name).replace("\\", "/").rsplit("/", 1)[-1]
    name = re.sub(r"[^\w.\-]+", "_", name, flags=re.UNICODE).strip("._")
    return name or "file.pdf"


def record_id(record_url: str) -> str:
    path = urlparse(record_url).path
    tail = path.split("/handle/", 1)[1] if "/handle/" in path else path
    return safe_filename(tail.strip("/").replace("/", "-"))


def download_pdf(client: HttpClient, link: PdfLink, dest_dir: Path, prefix: str = "") -> Path:
    dest_dir.mkdir(parents=True, exist_ok=True)
    name = safe_filename(link.filename)
    target = dest_dir / (f"{prefix}_{name}" if prefix else name)
    if target.exists() and target.stat().st_size > 0:
        log.debug("Already downloaded: %s", target.name)
        return target

    part = target.with_name(target.name + ".part")
    try:
        with client.get(link.url, stream=True) as response, part.open("wb") as out:
            first = True
            for chunk in response.iter_content(chunk_size=CHUNK_SIZE):
                if first:
                    if not chunk.startswith(b"%PDF"):
                        raise DownloadError(f"Not a PDF: {link.url}")
                    first = False
                out.write(chunk)
            if first:
                raise DownloadError(f"Empty response: {link.url}")
        os.replace(part, target)
    finally:
        part.unlink(missing_ok=True)
    return target
