"""Command-line interface."""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
from collections.abc import Sequence
from pathlib import Path

from autoformalizer.bench import run_benchmark, summarize
from autoformalizer.graph import build_document_graph, build_unit_graph, run_document, run_unit
from autoformalizer.latex import load_document
from autoformalizer.lean import DEFAULT_WORKSPACE, LeanChecker, LeanServer
from autoformalizer.llm import LLMSpec, make_llm
from autoformalizer.prompts import LEVEL_INSTRUCTIONS, Task


def _common_options() -> argparse.ArgumentParser:
    common = argparse.ArgumentParser(add_help=False)
    llm = common.add_argument_group("LLM")
    llm.add_argument(
        "--provider",
        default="claude-code",
        help="claude-code (default), fake, or any LangChain provider: openai (also for "
        "OpenAI-compatible local servers via --base-url), anthropic, ollama, ...",
    )
    llm.add_argument("--model", help="model name (claude-code: e.g. sonnet, opus, haiku)")
    llm.add_argument("--base-url", help="endpoint, e.g. http://localhost:11434/v1 for Ollama")
    llm.add_argument("--api-key", help="API key (prefer --api-key-env)")
    llm.add_argument("--api-key-env", help="name of the environment variable holding the API key")
    llm.add_argument("--temperature", type=float)
    llm.add_argument(
        "--fake-response", action="append", default=[], help="canned answer for --provider fake"
    )
    lean = common.add_argument_group("Lean")
    lean.add_argument("--workspace", type=Path, default=DEFAULT_WORKSPACE, help="Lake workspace")
    lean.add_argument(
        "--lean-backend",
        choices=("server", "file"),
        default="server",
        help="server: one persistent lean --server (default); file: fresh lean per check",
    )
    lean.add_argument("--lean-timeout", type=float, default=300.0, help="seconds per check")
    common.add_argument("--max-attempts", type=int, default=3, help="generate+repair rounds")
    return common


def _llm_spec(args: argparse.Namespace) -> LLMSpec:
    api_key = args.api_key or (os.environ.get(args.api_key_env) if args.api_key_env else None)
    return LLMSpec(
        provider=args.provider,
        model=args.model,
        base_url=args.base_url,
        api_key=api_key,
        temperature=args.temperature,
        fake_responses=tuple(args.fake_response),
    )


def _checker(args: argparse.Namespace) -> LeanChecker:
    if args.lean_backend == "server":
        return LeanServer(args.workspace, args.lean_timeout)
    return LeanChecker(args.workspace, args.lean_timeout)


def _cmd_check_env(args: argparse.Namespace) -> int:
    code = (
        "theorem check_env (n : ℕ) : ∑ i ∈ Finset.range (n + 1), i = n * (n + 1) / 2 := by\n  sorry"
    )
    with _checker(args) as checker:
        for label in ("first check (imports Mathlib)", "second check"):
            result = checker.check(code)
            print(
                f"{label}: compiles={result.compiles} sorry={result.uses_sorry} "
                f"{result.seconds:.1f}s"
            )
            if not result.compiles:
                print(result.feedback())
                return 1
    return 0


def _cmd_formalize(args: argparse.Namespace) -> int:
    latex = sys.stdin.read() if args.latex == "-" else args.latex
    task = Task(latex=latex, level=args.level, proof=args.proof)
    start = time.monotonic()
    with _checker(args) as checker:
        record = run_unit(
            build_unit_graph(make_llm(_llm_spec(args)), checker), task, args.max_attempts
        )
    seconds = time.monotonic() - start
    llm_seconds = sum(a["llm_seconds"] for a in record["attempts"])
    lean_seconds = sum(a["lean_seconds"] for a in record["attempts"])
    if args.json:
        print(json.dumps(record, indent=2, ensure_ascii=False))
    else:
        print(record["code"] or record.get("error", ""))
        print(
            f"-- status: {record['status']} after {len(record['attempts'])} attempt(s) "
            f"in {seconds:.1f}s (llm {llm_seconds:.1f}s, lean {lean_seconds:.1f}s)",
            file=sys.stderr,
        )
    return 0 if record["status"] == "success" else 1


def _cmd_document(args: argparse.Namespace) -> int:
    document = load_document(args.path)
    print(f"{document.name}: {len(document.units)} units", file=sys.stderr)
    start = time.monotonic()
    with _checker(args) as checker:
        out = run_document(
            build_document_graph(make_llm(_llm_spec(args)), checker),
            document,
            args.max_attempts,
            args.prove,
        )
    args.out_dir.mkdir(parents=True, exist_ok=True)
    lean_path = args.out_dir / f"{document.name}.lean"
    lean_path.write_text(out["lean_file"])
    report = {
        "document": str(args.path),
        "llm": _llm_spec(args).label(),
        "seconds": round(time.monotonic() - start, 1),
        "final_check": out["final_check"],
        "summary": summarize(
            [{"level": "document", "units": out["results"], "final_check": out["final_check"]}]
        ),
        "units": out["results"],
    }
    (args.out_dir / "report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False))
    print(json.dumps(report["summary"], indent=2), file=sys.stderr)
    print(f"wrote {lean_path} and {args.out_dir / 'report.json'}", file=sys.stderr)
    return 0 if out["final_check"]["compiles"] else 1


def _cmd_bench(args: argparse.Namespace) -> int:
    spec = _llm_spec(args)
    with _checker(args) as checker:
        summary = run_benchmark(
            args.items,
            args.out_dir,
            make_llm(spec),
            checker,
            llm_label=spec.label(),
            max_attempts=args.max_attempts,
            prove=args.prove,
        )
    print(json.dumps(summary, indent=2))
    return 0


def build_parser() -> argparse.ArgumentParser:
    common = _common_options()
    parser = argparse.ArgumentParser(
        prog="autoformalizer", description="Autoformalize LaTeX mathematics into Lean 4 / Mathlib."
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("check-env", parents=[common], help="check that Lean + Mathlib work")
    p.set_defaults(func=_cmd_check_env)

    p = sub.add_parser("formalize", parents=[common], help="formalize one piece of LaTeX")
    p.add_argument("latex", help="LaTeX source, or - to read stdin")
    p.add_argument("--level", choices=sorted(LEVEL_INSTRUCTIONS), default="statement")
    p.add_argument("--proof", help="informal proof (for --level proof)")
    p.add_argument("--json", action="store_true", help="print the full record")
    p.set_defaults(func=_cmd_formalize)

    p = sub.add_parser("document", parents=[common], help="formalize a .tex document or thesis")
    p.add_argument("path", type=Path, help="main .tex file (\\input/\\include are followed)")
    p.add_argument("-o", "--out-dir", type=Path, default=Path("runs/document"))
    p.add_argument("--prove", action="store_true", help="also formalize the proofs")
    p.set_defaults(func=_cmd_document)

    p = sub.add_parser("bench", parents=[common], help="run a JSONL benchmark")
    p.add_argument("items", type=Path)
    p.add_argument("-o", "--out-dir", type=Path, required=True)
    p.add_argument("--prove", action="store_true", help="documents: also formalize the proofs")
    p.set_defaults(func=_cmd_bench)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    code: int = args.func(args)
    return code


if __name__ == "__main__":
    sys.exit(main())
