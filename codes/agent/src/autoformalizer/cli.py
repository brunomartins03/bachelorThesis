"""Command-line interface: ``autoformalize {run,snippet,batch,resume,doctor}``."""

from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path
from typing import Any

from autoformalizer.api import RunResult, formalize_file, formalize_snippet, make_deps, resume
from autoformalizer.batch import run_batch
from autoformalizer.config import ROLES, Settings, load_settings


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    if args.command == "resume":
        return _summary(resume(args.run_dir, _progress))
    settings = _settings(args)
    if args.command == "run":
        return _summary(formalize_file(args.input, settings, args.out, _progress))
    if args.command == "snippet":
        latex = sys.stdin.read() if args.latex == "-" else args.latex
        result = formalize_snippet(latex, settings, args.out, _progress)
        print(result.state.lean_file)
        return _summary(result)
    if args.command == "batch":
        counts = run_batch(args.scraper_dir, settings, args.out, args.limit, _progress)
        print(f"batch: {counts}", file=sys.stderr)
        return 1 if counts["error"] else 0
    return _doctor(settings)


def _parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="autoformalize", description="Formalize LaTeX mathematics in Lean 4 + Mathlib."
    )
    sub = p.add_subparsers(dest="command", required=True)

    def common(sp: argparse.ArgumentParser) -> None:
        sp.add_argument("-c", "--config", type=Path, help="YAML settings file")
        sp.add_argument("--no-prove", action="store_true", help="skip the proving stage")
        sp.add_argument("--no-judge", action="store_true", help="skip the faithfulness judge")
        sp.add_argument("--output-dir", type=Path, help="parent directory of run directories")

    run = sub.add_parser("run", help="formalize a .tex file (and its \\input files)")
    run.add_argument("input", type=Path)
    run.add_argument("-o", "--out", type=Path, help="run directory (default: a new one)")
    common(run)

    snip = sub.add_parser("snippet", help="formalize LaTeX given as an argument ('-' = stdin)")
    snip.add_argument("latex")
    snip.add_argument("-o", "--out", type=Path, help="run directory (default: a new one)")
    common(snip)

    batch = sub.add_parser("batch", help="formalize the papers of an arxiv_scraper output dir")
    batch.add_argument("scraper_dir", type=Path)
    batch.add_argument("-o", "--out", type=Path, help="batch directory")
    batch.add_argument("--limit", type=int, help="at most this many papers in this call")
    common(batch)

    res = sub.add_parser("resume", help="continue an interrupted run")
    res.add_argument("run_dir", type=Path)

    doc = sub.add_parser("doctor", help="check the models and the Lean service")
    common(doc)
    return p


def _settings(args: argparse.Namespace) -> Settings:
    overrides: dict[str, Any] = {}
    if args.no_prove:
        overrides["prove"] = False
    if args.no_judge:
        overrides["judge"] = False
    if args.output_dir:
        overrides["output_dir"] = args.output_dir
    return load_settings(args.config, **overrides)


def _progress(message: str) -> None:
    print(message, file=sys.stderr, flush=True)


def _summary(result: RunResult) -> int:
    r = result.report
    print(
        f"\n{r['accepted']}/{r['units']} accepted, {r['failed']} failed, {r['skipped']} skipped, "
        f"{r['proved']} proved, {r['sorries_left']} sorries left; final file compiles: "
        f"{r['final_ok']}\nrun directory: {result.run_dir}",
        file=sys.stderr,
    )
    return 0 if r["final_ok"] else 1


def _doctor(settings: Settings) -> int:
    ok = True
    deps = make_deps(settings)
    try:
        health = deps.lean.health()
        print(f"lean service {settings.lean.url}: {health}")
        result = deps.lean.check("theorem doctor_check : 1 + 1 = 2 := by norm_num")
        print(f"  check 1 + 1 = 2: {'ok' if result.ok else result.error_text()}")
        ok &= result.ok
    except Exception as e:
        print(f"lean service {settings.lean.url}: FAILED ({e})")
        ok = False
    seen: set[str] = set()
    for role in ROLES:
        spec = settings.models.for_role(role)
        key = spec.model_dump_json()
        label = f"{spec.provider}:{spec.model}"
        if key in seen:
            print(f"model {role}: {label} (same as above)")
            continue
        seen.add(key)
        start = time.monotonic()
        try:
            reply = deps.llm.models[role].invoke("Reply with the single word OK.")
            elapsed = time.monotonic() - start
            print(f"model {role}: {label} -> {reply.text.strip()[:40]!r} ({elapsed:.1f}s)")
        except Exception as e:
            print(f"model {role}: {label} FAILED ({type(e).__name__}: {e})")
            ok = False
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
