"""Command-line interface."""

from __future__ import annotations

import argparse
import logging
import sys
from collections.abc import Sequence
from pathlib import Path

from repo_scraper.config import Settings
from repo_scraper.parser import DEFAULT_COLUMNS
from repo_scraper.pipeline import run


def _column(value: str) -> tuple[str, str]:
    field, sep, header_id = value.partition("=")
    if not sep or field not in DEFAULT_COLUMNS or not header_id:
        raise argparse.ArgumentTypeError(
            f"expected FIELD=HEADER_ID with FIELD in {sorted(DEFAULT_COLUMNS)}, got {value!r}"
        )
    return field, header_id


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="repo-scraper",
        description="Scrape metadata and PDFs from a DSpace (JSPUI) browse listing.",
    )
    parser.add_argument("browse_url", help="browse listing URL (its offset parameter is managed)")
    parser.add_argument("-o", "--out-dir", type=Path, default=Path("data"), help="default: data")
    parser.add_argument("--metadata-only", action="store_true", help="skip PDF downloads")
    parser.add_argument("--no-resume", action="store_true", help="reprocess finished records")
    parser.add_argument("--limit", type=int, help="stop after this many records")
    parser.add_argument("--delay", type=float, default=0.5, help="seconds between requests")
    parser.add_argument("--retries", type=int, default=5, help="retries on 429/5xx")
    parser.add_argument(
        "--column",
        type=_column,
        action="append",
        default=[],
        metavar="FIELD=HEADER_ID",
        help="override a table column mapping, e.g. authors=t3 (repeatable)",
    )
    parser.add_argument("-v", "--verbose", action="store_true")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )
    settings = Settings(
        browse_url=args.browse_url,
        out_dir=args.out_dir,
        columns={**DEFAULT_COLUMNS, **dict(args.column)},
        delay=args.delay,
        retries=args.retries,
        resume=not args.no_resume,
        metadata_only=args.metadata_only,
        limit=args.limit,
    )
    counts = run(settings)
    logging.getLogger(__name__).info("Summary: %s", dict(counts))
    return 1 if counts["error"] else 0


if __name__ == "__main__":
    sys.exit(main())
