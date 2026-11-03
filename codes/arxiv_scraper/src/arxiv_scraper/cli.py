"""Command-line interface."""

from __future__ import annotations

import argparse
import logging
import sys
from collections.abc import Sequence
from datetime import date
from pathlib import Path

import requests

from arxiv_scraper.api import ApiError, SearchQuery
from arxiv_scraper.config import Settings
from arxiv_scraper.http import MIN_DELAY
from arxiv_scraper.identifiers import ArxivId, InvalidArxivId
from arxiv_scraper.pipeline import run

log = logging.getLogger(__name__)


def _arxiv_id(value: str) -> ArxivId:
    try:
        return ArxivId.parse(value)
    except InvalidArxivId as exc:
        raise argparse.ArgumentTypeError(str(exc)) from exc


def _date(value: str) -> date:
    try:
        return date.fromisoformat(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(f"expected YYYY-MM-DD, got {value!r}") from exc


def _read_ids(path: Path) -> list[ArxivId]:
    """Read one id per line; blank lines and ``#`` comments are ignored."""
    lines = (line.partition("#")[0].strip() for line in path.read_text().splitlines())
    return [ArxivId.parse(line) for line in lines if line]


def _common_options() -> argparse.ArgumentParser:
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("-o", "--out-dir", type=Path, default=Path("data"), help="default: data")
    common.add_argument("--no-pdf", action="store_true", help="skip PDF downloads")
    common.add_argument("--no-source", action="store_true", help="skip LaTeX source downloads")
    common.add_argument("--metadata-only", action="store_true", help="skip both downloads")
    common.add_argument(
        "--keep-archives",
        action="store_true",
        help="keep each source file as downloaded, next to its extracted tree",
    )
    common.add_argument(
        "--require-source",
        action="store_true",
        help="do not download the PDF of papers that have no LaTeX source",
    )
    common.add_argument(
        "--enrich",
        action="store_true",
        help="add licence, MSC/ACM class, submitter and version history (one more request each)",
    )
    common.add_argument("--limit", type=int, help="stop after this many papers")
    common.add_argument(
        "--delay",
        type=float,
        default=MIN_DELAY,
        help=f"seconds between requests (default and minimum: {MIN_DELAY:g})",
    )
    common.add_argument("--retries", type=int, default=5, help="retries on 429/5xx")
    common.add_argument("--contact", metavar="EMAIL", help="sent to arXiv in the User-Agent")
    common.add_argument("--no-resume", action="store_true", help="reprocess finished papers")
    common.add_argument("-v", "--verbose", action="store_true")
    return common


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="arxiv-scraper",
        description="Download metadata, PDFs and LaTeX sources of arXiv papers.",
    )
    commands = parser.add_subparsers(dest="command", required=True)
    common = _common_options()

    search = commands.add_parser(
        "search", parents=[common], help="select papers by category, date and/or query"
    )
    search.add_argument(
        "-c",
        "--category",
        action="append",
        default=[],
        help="category (math.AG) or whole archive (math); repeatable, any of them matches",
    )
    search.add_argument(
        "--from", dest="date_from", type=_date, metavar="YYYY-MM-DD", help="submitted on or after"
    )
    search.add_argument(
        "--to", dest="date_to", type=_date, metavar="YYYY-MM-DD", help="submitted on or before"
    )
    search.add_argument(
        "-q", "--query", help="arXiv API query, e.g. 'ti:\"Ricci flow\" AND au:Perelman'"
    )

    ids = commands.add_parser("ids", parents=[common], help="select papers by arXiv id")
    ids.add_argument(
        "ids", nargs="*", type=_arxiv_id, metavar="ID", help="e.g. 1706.03762 math/0211159v1"
    )
    ids.add_argument("--from-file", type=Path, metavar="FILE", help="file with one id per line")
    return parser


def _selection(args: argparse.Namespace) -> SearchQuery | list[ArxivId]:
    if args.command == "search":
        return SearchQuery(
            categories=tuple(args.category),
            date_from=args.date_from,
            date_to=args.date_to,
            query=args.query,
        )
    ids: list[ArxivId] = list(args.ids)
    if args.from_file:
        ids += _read_ids(args.from_file)
    if not ids:
        raise ValueError("no ids given")
    return ids


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )
    try:
        settings = Settings(
            selection=_selection(args),
            out_dir=args.out_dir,
            pdf=not (args.no_pdf or args.metadata_only),
            source=not (args.no_source or args.metadata_only),
            keep_archives=args.keep_archives,
            require_source=args.require_source,
            enrich=args.enrich,
            limit=args.limit,
            delay=args.delay,
            retries=args.retries,
            contact=args.contact,
            resume=not args.no_resume,
        )
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    try:
        counts = run(settings)
    except (ApiError, requests.RequestException) as exc:
        log.error("Could not list the papers: %s", exc)
        return 1
    log.info("Summary: %s", dict(counts))
    return 1 if counts["error"] or counts["not_found"] else 0


if __name__ == "__main__":
    sys.exit(main())
