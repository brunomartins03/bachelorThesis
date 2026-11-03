"""Orchestration: list records, download their PDFs, persist results."""

from __future__ import annotations

import logging
from collections import Counter
from itertools import islice

import requests
from tqdm import tqdm

from repo_scraper.config import Settings
from repo_scraper.downloader import DownloadError, download_pdf, record_id
from repo_scraper.http import HttpClient
from repo_scraper.listing import iter_papers
from repo_scraper.models import Paper
from repo_scraper.parser import parse_pdf_links
from repo_scraper.render import render_all
from repo_scraper.storage import Result, ResultStore

log = logging.getLogger(__name__)


def process_paper(client: HttpClient, paper: Paper, settings: Settings) -> Result:
    """Download every PDF of ``paper``; failures become an ``error`` result."""
    if settings.metadata_only:
        return Result(paper, "metadata_only")
    try:
        page = client.get(paper.url)
        links = parse_pdf_links(page.text, paper.url)
        if not links:
            return Result(paper, "no_pdf")
        prefix = record_id(paper.url)
        files = [download_pdf(client, link, settings.pdf_dir, prefix).name for link in links]
    except (requests.RequestException, DownloadError, OSError) as exc:
        log.warning("Failed %s: %s", paper.url, exc)
        return Result(paper, "error", error=str(exc))
    return Result(paper, "ok", files=files)


def run(settings: Settings, client: HttpClient | None = None) -> Counter[str]:
    """Run the scraper and return counts by status, plus ``skipped`` and, when rendering,
    ``rendered`` / ``render_error``."""
    owns_client = client is None
    client = client or HttpClient(delay=settings.delay, retries=settings.retries)
    store = ResultStore(settings.results_path)
    done = store.load() if settings.resume else {}
    counts: Counter[str] = Counter()
    try:
        papers = islice(iter_papers(client, settings.browse_url, settings.columns), settings.limit)
        for paper in tqdm(papers, unit="paper"):
            previous = done.get(paper.url)
            if previous and previous.is_final:
                counts["skipped"] += 1
                continue
            result = process_paper(client, paper, settings)
            store.append(result)
            counts[result.status] += 1
        if settings.render:
            counts.update(
                render_all(settings.pdf_dir, settings.image_dir, settings.render, settings.dpi)
            )
    finally:
        store.export_csv(settings.csv_path)
        if owns_client:
            client.close()
    return counts
