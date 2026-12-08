"""Command line: `uv run mapping-analysis build` (from codes/mapping_analysis)."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .data import load


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="mapping-analysis", description=__doc__)
    parser.add_argument("command", choices=["build", "check"],
                        help="build: figures, tables and summary; check: parse and print "
                             "the warnings only")
    parser.add_argument("--config", type=Path,
                        default=Path(__file__).resolve().parents[2] / "config.toml")
    parser.add_argument("--strict", action="store_true",
                        help="exit with status 1 if there are warnings")
    args = parser.parse_args(argv)

    data = load(args.config)
    print(f"{len(data.included)} included, {len(data.excluded)} excluded, "
          f"{len(data.borderline)} borderline")

    if args.command == "build":
        from .figures import render_all
        from .report import write_exports, write_summary
        from .tables import write_all

        out = data.path("out_dir")
        preview = out / "preview" if data.config.get("png_previews", True) else None
        written = render_all(data, data.config.get("figure_formats", ["eps"]),
                             data.path("figures_dir"), preview)
        written += write_all(data, data.path("tables_dir"))
        written += write_exports(data, out)
        summary = write_summary(data, out, written)
        print(f"{len(written)} files written; summary: {summary}")

    for w in data.warnings:
        print(f"warning: {w}", file=sys.stderr)
    return 1 if args.strict and data.warnings else 0


if __name__ == "__main__":
    sys.exit(main())
