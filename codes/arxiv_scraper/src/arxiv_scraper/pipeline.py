"""Orchestration: select papers, download their files, persist results."""

from __future__ import annotations

import logging
from collections import Counter
from collections.abc import Iterator
from itertools import islice
from pathlib import Path

import requests
from tqdm import tqdm

from arxiv_scraper.api import SearchQuery, iter_ids, iter_search
from arxiv_scraper.config import Settings
from arxiv_scraper.downloader import DownloadError, download_pdf, download_source
from arxiv_scraper.http import HttpClient
from arxiv_scraper.models import Paper
from arxiv_scraper.oai import OaiError, enrich
from arxiv_scraper.source import TEX_FORMATS, SourceError, SourceFormat, find_main_tex, unpack
from arxiv_scraper.storage import Result, ResultStore, Status

log = logging.getLogger(__name__)


def _fetch_source(
    client: HttpClient, paper: Paper, settings: Settings
) -> tuple[SourceFormat, Path | None]:
    """Download and unpack the source; the path is ``None`` when it has no TeX."""
    archive = download_source(client, paper.id, settings.source_dir)
    tree = settings.source_dir / paper.id.safe_name
    try:
        source_format = unpack(archive, tree)
    except SourceError:
        archive.unlink()  # so that a retry downloads it again
        raise
    if not settings.keep_archives:
        archive.unlink()
    return source_format, tree if source_format in TEX_FORMATS else None


def process_paper(client: HttpClient, paper: Paper, settings: Settings) -> Result:
    """Fetch everything ``settings`` asks for; failures become an ``error`` result."""

    def relative(path: Path) -> str:
        return path.relative_to(settings.out_dir).as_posix()

    status: Status = "ok"
    pdf_file = source_dir = source_format = main_tex = None
    try:
        if settings.enrich:
            paper = enrich(client, paper)
        if not (settings.pdf or settings.source):
            return Result(paper, "metadata_only")
        if settings.source:
            source_format, tree = _fetch_source(client, paper, settings)
            if tree is not None:
                source_dir = relative(tree)
                main_tex = find_main_tex(tree)
            else:
                status = "no_source"
                if settings.require_source:
                    return Result(paper, status, source_format=source_format)
        if settings.pdf:
            pdf_file = relative(download_pdf(client, paper.id, settings.pdf_dir))
    except (requests.RequestException, DownloadError, SourceError, OaiError, OSError) as exc:
        log.warning("Failed %s: %s", paper.id, exc)
        return Result(paper, "error", error=str(exc))
    return Result(
        paper,
        status,
        pdf_file=pdf_file,
        source_dir=source_dir,
        source_format=source_format,
        main_tex=main_tex,
    )


def is_done(previous: Result | None, paper: Paper, settings: Settings) -> bool:
    """Whether an earlier result already covers what this run wants for ``paper``."""
    if previous is None or previous.paper.version != paper.version:
        return False
    if settings.enrich and not previous.paper.versions:
        return False
    if not (settings.pdf or settings.source):
        return True
    if not previous.is_final:
        return False
    if previous.status == "no_source" and settings.require_source:
        return True
    if settings.pdf and previous.pdf_file is None:
        return False
    return not (settings.source and previous.source_format is None)


def _select(client: HttpClient, settings: Settings) -> Iterator[Paper]:
    if isinstance(settings.selection, SearchQuery):
        return iter_search(client, settings.selection)
    return iter_ids(client, settings.selection)


def run(settings: Settings, client: HttpClient | None = None) -> Counter[str]:
    """Run the scraper and return counts by status, plus ``skipped`` and ``not_found``.

    Raises:
        ApiError, requests.RequestException: the selection itself could not be
            fetched. Results obtained until then are kept.
    """
    owns_client = client is None
    client = client or HttpClient(
        delay=settings.delay, retries=settings.retries, contact=settings.contact
    )
    store = ResultStore(settings.results_path)
    done = store.load() if settings.resume else {}
    seen: set[str] = set()
    counts: Counter[str] = Counter()
    try:
        for paper in tqdm(islice(_select(client, settings), settings.limit), unit="paper"):
            if paper.arxiv_id in seen:
                continue
            seen.add(paper.arxiv_id)
            if is_done(done.get(paper.arxiv_id), paper, settings):
                counts["skipped"] += 1
                continue
            result = process_paper(client, paper, settings)
            store.append(result)
            counts[result.status] += 1
        if not isinstance(settings.selection, SearchQuery) and settings.limit is None:
            for arxiv_id in settings.selection:
                if arxiv_id.base not in seen:
                    log.warning("Not found on arXiv: %s", arxiv_id)
                    counts["not_found"] += 1
    finally:
        store.export_csv(settings.csv_path)
        if owns_client:
            client.close()
    return counts
