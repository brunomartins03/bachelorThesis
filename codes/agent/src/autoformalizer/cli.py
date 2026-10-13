"""Command-line interface."""

from __future__ import annotations

import argparse
import logging
import os
import sys
from collections.abc import Sequence
from pathlib import Path

from langchain_openai import ChatOpenAI

from autoformalizer.agent import build_graph
from autoformalizer.lean import LeanChecker
from autoformalizer.pipeline import run


def _parser() -> argparse.ArgumentParser:
    env = os.environ.get
    parser = argparse.ArgumentParser(
        prog="autoformalizer",
        description="Formalize LaTeX mathematics in Lean 4 with an LLM agent.",
    )
    parser.add_argument("input", help="LaTeX file, or - to read a snippet from stdin")
    parser.add_argument("-o", "--out-dir", type=Path, default=Path("out"), help="default: out")
    parser.add_argument(
        "--model",
        default=env("AUTOFORMALIZER_MODEL", "qwen2.5-coder:1.5b"),
        help="model name (env AUTOFORMALIZER_MODEL, default: %(default)s)",
    )
    parser.add_argument(
        "--base-url",
        default=env("AUTOFORMALIZER_BASE_URL", "http://localhost:11434/v1"),
        help="OpenAI-compatible endpoint (env AUTOFORMALIZER_BASE_URL, default: %(default)s)",
    )
    parser.add_argument(
        "--api-key-env",
        default="AUTOFORMALIZER_API_KEY",
        help="environment variable holding the API key (default: %(default)s)",
    )
    parser.add_argument("--temperature", type=float, default=0.0, help="default: 0")
    parser.add_argument(
        "--max-attempts", type=int, default=3, help="LLM attempts per item (default: 3)"
    )
    parser.add_argument(
        "--lean-dir", type=Path, default=Path("lean"), help="Lake workspace (default: lean)"
    )
    parser.add_argument(
        "--imports",
        nargs="+",
        default=["Mathlib"],
        metavar="MODULE",
        help="Lean modules imported by every check (default: Mathlib)",
    )
    parser.add_argument(
        "--lean-timeout", type=float, default=600, help="seconds per Lean check (default: 600)"
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    if not (args.lean_dir / "lakefile.toml").is_file():
        print(f"error: no Lake workspace at {args.lean_dir}", file=sys.stderr)
        return 2
    if args.input == "-":
        text, name = sys.stdin.read(), "stdin"
    else:
        text, name = Path(args.input).read_text(), Path(args.input).stem

    llm = ChatOpenAI(
        model=args.model,
        base_url=args.base_url,
        # Local servers ignore the key, but the client requires one.
        api_key=os.environ.get(args.api_key_env, "none"),  # type: ignore[arg-type]
        temperature=args.temperature,
    )
    checker = LeanChecker(args.lean_dir.resolve(), args.lean_timeout, args.imports)
    graph = build_graph(llm, checker, args.max_attempts)
    counts = run(graph, text, args.out_dir, name, checker.header)
    print(", ".join(f"{count} {status}" for status, count in counts.items()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
