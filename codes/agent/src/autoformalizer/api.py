"""Python entry points: run a file or snippet, resume a run, write its outputs."""

from __future__ import annotations

import json
import re
import sqlite3
from collections.abc import Callable
from contextlib import closing
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any

from langchain_core.runnables import RunnableConfig
from langgraph.checkpoint.serde.jsonplus import JsonPlusSerializer
from langgraph.checkpoint.sqlite import SqliteSaver

from autoformalizer.config import Settings, load_settings
from autoformalizer.graph.document import build_document_graph
from autoformalizer.graph.state import CHECKPOINT_TYPES, Deps, DocState
from autoformalizer.lean.assemble import write_package
from autoformalizer.lean.checker import HttpLeanChecker, LeanChecker, TracedChecker
from autoformalizer.llm.models import LLM
from autoformalizer.llm.trace import Tracer
from autoformalizer.report import build_report, report_markdown

THREAD: RunnableConfig = {"configurable": {"thread_id": "main"}, "recursion_limit": 1_000_000}


@dataclass(frozen=True)
class RunResult:
    run_dir: Path
    state: DocState
    report: dict[str, Any]

    @property
    def lean_file(self) -> Path:
        return self.run_dir / "lean" / "Autoformalized.lean"


Progress = Callable[[str], None]


def formalize_file(
    path: Path,
    settings: Settings | None = None,
    run_dir: Path | None = None,
    progress: Progress | None = None,
) -> RunResult:
    settings = settings or load_settings()
    run_dir = run_dir or new_run_dir(settings, path.stem)
    return _run(DocState(source=str(path.resolve())), settings, run_dir, progress)


def formalize_snippet(
    latex: str,
    settings: Settings | None = None,
    run_dir: Path | None = None,
    progress: Progress | None = None,
) -> RunResult:
    settings = settings or load_settings()
    run_dir = run_dir or new_run_dir(settings, "snippet")
    return _run(DocState(source="<snippet>", text=latex), settings, run_dir, progress)


def resume(run_dir: Path, progress: Progress | None = None) -> RunResult:
    settings = Settings.model_validate_json((run_dir / "settings.json").read_text())
    return _run(None, settings, run_dir, progress)


def new_run_dir(settings: Settings, name: str) -> Path:
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    slug = re.sub(r"[^A-Za-z0-9_.-]+", "_", name)[:60]
    return settings.output_dir / f"{stamp}-{slug}"


def make_deps(settings: Settings, run_dir: Path | None = None) -> Deps:
    trace = run_dir / "trace.jsonl" if run_dir else None
    lean: LeanChecker = HttpLeanChecker(settings.lean.url, settings.lean.timeout)
    if trace:
        lean = TracedChecker(lean, Tracer(trace))
    return Deps(llm=LLM.from_settings(settings, trace), lean=lean, settings=settings)


def _run(
    initial: DocState | None, settings: Settings, run_dir: Path, progress: Progress | None
) -> RunResult:
    run_dir.mkdir(parents=True, exist_ok=True)
    if initial is not None:
        (run_dir / "settings.json").write_text(settings.model_dump_json(indent=2))
    deps = make_deps(settings, run_dir)
    conn = sqlite3.connect(run_dir / "checkpoints.sqlite", check_same_thread=False)
    with closing(conn):
        serde = JsonPlusSerializer(allowed_msgpack_modules=CHECKPOINT_TYPES)
        graph = build_document_graph(deps, SqliteSaver(conn, serde=serde))
        for update in graph.stream(initial, THREAD, stream_mode="updates"):
            if progress:
                for node, values in update.items():
                    progress(_describe(node, values))
        state = DocState.model_validate(graph.get_state(THREAD).values)
    return RunResult(run_dir, state, write_outputs(run_dir, state))


def _describe(node: str, values: Any) -> str:
    if node == "ingest" and values:
        return f"ingest: {len(values['order'])} units"
    if node == "formalize_unit" and values:
        r = list(values["results"].values())[-1]
        return f"{r.status:>8}  {r.name}  ({r.attempts} attempts)"
    if node == "prove_unit" and values:
        if "results" in values:
            proved = [r.name for r in values["results"].values() if r.proved]
            return f"  proved  {proved[-1] if proved else '?'}"
        return "   proof  attempt failed"
    if node == "final_check" and values:
        return f"final check: {'ok' if values['final'].ok else 'errors'}"
    return node


def write_outputs(run_dir: Path, state: DocState) -> dict[str, Any]:
    write_package(run_dir / "lean", state.lean_file)
    report = build_report(state)
    (run_dir / "report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False))
    (run_dir / "report.md").write_text(report_markdown(report))
    return report
