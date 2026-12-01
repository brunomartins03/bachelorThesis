"""E2 -- proofs on AutoformBench (plan §5, E2), shrunk to a low-budget subset.

Usage (from experiments/E2/): ``python e2.py run [ID ...] | grade ID FILE | report``

Outputs go to runs/ here (runs_deepseek.jsonl; bug_*.jsonl are the runs discarded for the
autoImplicit / universe bugs); ids come from codes/autoformalizer/data/e2_ids.txt.

The agent is the E1 S2b unit loop (compile-repair with ``loogle`` / ``leansearch``) at level
``lean_proof``: the model sees ``ChallengeDeps.lean`` and ``Submission.lean`` and returns the
completed file. Lean checks each attempt as ``import Mathlib`` + ChallengeDeps + the attempt; the
first sorry-free attempt that compiles is graded with the benchmark's own Comparator +
independent-kernel check (``verify.py``'s logic, run natively; tools from
``scripts/build_grader.sh``).

Budget (decided 2026-11-26): 5 tasks, $10 total. Each task's cost is priced from its tokens (all
input at the uncached rate, so an upper bound); no new task starts once $10 is spent.

The benchmark lakefile sets ``autoImplicit = false``; the fast check does the same, else it
accepts files (e.g. ones missing ``universe u v``) that the grader rejects.
"""

from __future__ import annotations

import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
import threading
from pathlib import Path

# e0_smoke and E1/ live one level up, in experiments/
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from e0_smoke import append, read_jsonl, spec  # noqa: E402
from E1.e1 import CACHE, LockedServer  # noqa: E402

from autoformalizer.graph import build_unit_graph, run_unit  # noqa: E402
from autoformalizer.lean import DEFAULT_WORKSPACE  # noqa: E402
from autoformalizer.llm import make_llm  # noqa: E402
from autoformalizer.prompts import Task  # noqa: E402
from autoformalizer.search import MathlibSearch  # noqa: E402

HERE = Path(__file__).resolve().parent  # experiments/E2
ROOT = HERE.parents[1]  # codes/autoformalizer
BENCH = ROOT / "data/benchmarks/autoformbench"
IDS = ROOT / "data/e2_ids.txt"
OUT = HERE / "runs"
TOOLS = Path(os.environ.get("AFB_TOOLS", Path.home() / "tools/autoformbench")) / "bin"

N_ATTEMPTS = 40  # plan §5 E2: 40 turns per task
MAX_SEARCHES = 8  # as E1 S2b
BUDGET_USD = 10.0
GRADE_TIMEOUT = 1800
# $ per 1M input / output tokens: exact least-squares fit (max error 0.14%) to the leaderboard's
# deepseek-v4.1-flash.csv costs; cached input there is $0.006, here counted as uncached.
PRICE = (0.30, 1.20)

_spec = importlib.util.spec_from_file_location(
    "afb_verify", BENCH / "harbor/images/verifier/verify.py"
)
verify = importlib.util.module_from_spec(_spec)  # type: ignore[arg-type]
_spec.loader.exec_module(verify)  # type: ignore[union-attr]


def _body(path: Path) -> str:
    """A Lean file without its ``import`` lines."""
    return "".join(s for s in path.read_text().splitlines(True) if not s.startswith("import "))


def _imports(path: Path) -> str:
    return "".join(s for s in path.read_text().splitlines(True) if s.startswith("import "))


def grade(problem_id: str, code: str) -> tuple[str, str]:
    """(verdict, reason) from Comparator, as in the benchmark's ``verify.py``."""
    trusted = BENCH / "workspaces" / problem_id
    with tempfile.TemporaryDirectory(prefix=f"{problem_id}-") as tmp:
        ws = Path(tmp) / "workspace"
        shutil.copytree(trusted, ws, ignore=shutil.ignore_patterns(".lake"))
        (ws / "Submission.lean").write_text(_imports(trusted / "Submission.lean") + "\n" + code)
        config = json.loads((ws / "config.json").read_text())
        config["enable_nanoda"] = True
        (ws / "config.json").write_text(json.dumps(config, indent=2) + "\n")
        (ws / ".lake").mkdir()
        (ws / ".lake/packages").symlink_to(DEFAULT_WORKSPACE / ".lake/packages")
        env = {
            **os.environ,
            "COMPARATOR_BIN": str(TOOLS / "comparator"),
            "COMPARATOR_LANDRUN": str(TOOLS / "landrun"),
            "COMPARATOR_LEAN4EXPORT": str(TOOLS / "lean4export"),
            "COMPARATOR_NANODA": str(TOOLS / "nanoda_bin"),
        }
        try:
            p = subprocess.run(
                ["lake", "env", str(TOOLS / "comparator"), "config.json"],
                cwd=ws,
                env=env,
                capture_output=True,
                text=True,
                timeout=GRADE_TIMEOUT,
            )
            return verify.interpret_result(p.returncode, p.stdout + p.stderr)
        except subprocess.TimeoutExpired:
            return "error", f"comparator timed out after {GRADE_TIMEOUT} s"
        except verify.VerifierFailure as exc:
            return "error", f"{exc}\n{exc.grade_output[-2000:]}"


def run(ids: list[str]) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    out, lock = OUT / "runs_deepseek.jsonl", threading.Lock()
    rows = read_jsonl(out)
    done = {r["problem_id"] for r in rows}
    spent = sum(r["cost_usd"] for r in rows)
    with LockedServer(timeout=120.0) as lean:
        search = MathlibSearch(lean, CACHE, limit=MAX_SEARCHES)
        graph = build_unit_graph(
            make_llm(spec("deepseek")), lean, search=search, max_searches=MAX_SEARCHES
        )
        for pid in ids:
            if pid in done:
                continue
            if spent >= BUDGET_USD:
                print(f"budget spent (${spent:.2f}); stopping before {pid}")
                break
            ws = BENCH / "workspaces" / pid
            deps = ws / "ChallengeDeps.lean"
            task = Task(
                latex=_body(ws / "Submission.lean"),
                level="lean_proof",
                kind="Lean file",
                lean_context="set_option autoImplicit false\n\n"
                # A section keeps ChallengeDeps' `universe` lines out of the attempt's scope,
                # as the real (separate-module) import does.
                + (f"section\n{_body(deps)}\nend\n" if deps.exists() else ""),
                name=pid,
            )
            record = run_unit(graph, task, max_attempts=N_ATTEMPTS)
            usage = [a["usage"] for a in record["attempts"]]
            tokens = [sum(u.get(k, 0) for u in usage) for k in ("input_tokens", "output_tokens")]
            cost = round(sum(t * p for t, p in zip(tokens, PRICE, strict=True)) / 1e6, 4)
            verdict, reason = (
                grade(pid, record["code"]) if record["status"] == "success" else ("unsolved", "")
            )
            spent += cost
            append(
                out,
                {
                    "problem_id": pid,
                    "verdict": verdict,
                    "reason": reason,
                    "cost_usd": cost,
                    **record,
                },
                lock,
            )
            print(
                f"{pid}: {record['status']} after {len(record['attempts'])} attempts, "
                f"{verdict}, ${cost:.3f} (total ${spent:.2f})"
            )


def report() -> None:
    rows = read_jsonl(OUT / "runs_deepseek.jsonl")
    for r in rows:
        print(
            f"{r['problem_id']:<50} {r['verdict']:<9} attempts {len(r['attempts']):>2} "
            f"${r['cost_usd']:.3f} {r['stop_reason']}"
        )
    ok = sum(r["verdict"] == "accepted" for r in rows)
    print(f"solved {ok}/{len(rows)}, cost ${sum(r['cost_usd'] for r in rows):.2f}")


if __name__ == "__main__":
    cmd, *args = sys.argv[1:] or ["report"]
    if cmd == "run":
        run(args or IDS.read_text().split())
    elif cmd == "grade":
        print(*grade(args[0], Path(args[1]).read_text()), sep="\n")
    else:
        report()
