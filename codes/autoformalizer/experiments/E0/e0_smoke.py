"""E0 smoke test (plan §5, E0): 10 MathAtlas entities x 2 models -> compile + both judges.

The GPU holds one model at a time, so the test runs in phases:

  sample                          -> data/e0/smoke_ids.txt (5 definitions + 5 theorems, seed 0)
  generate goedel|deepseek        -> runs/gen_<model>.jsonl   (S1: compile-repair loop, N = 8)
                                     Goedel gets its model-card prompt (style "goedel")
  critic                          -> runs/critic.jsonl        (CriticLeanGPT on local vLLM)
  backtrans                       -> runs/backtrans.jsonl     (DeepSeek, two calls per item)
  report                          -> runs/smoke.jsonl + smoke_summary.json

Only outputs that compile are judged (Correct = Compiles AND Faithful, plan §4.1). Every phase
skips rows it has already written, so it can be re-run after an interruption.

Run from experiments/E0/. Paths: ``runs/`` is experiments/E0/runs; ``data/`` is
codes/autoformalizer/data. E1-E4 import this module's helpers (``append``, ``read_jsonl``,
``spec``) as ``E0.e0_smoke``.
"""

from __future__ import annotations

import json
import random
import sys
import threading
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

import pyarrow.parquet as pq

from autoformalizer.graph import build_unit_graph, run_unit
from autoformalizer.judge import back_translate, critic
from autoformalizer.lean import CheckResult, LeanServer
from autoformalizer.llm import LLMSpec, make_llm
from autoformalizer.prompts import Task

HERE = Path(__file__).resolve().parent  # experiments/E0
ROOT = HERE.parents[1]  # codes/autoformalizer
MATHATLAS = ROOT / "data/benchmarks/mathatlas/data/test-00000-of-00001.parquet"
IDS = ROOT / "data/e0/smoke_ids.txt"
OUT = HERE / "runs"
KEY = ROOT.parent / "deepseek_key"

N_ATTEMPTS = 8  # plan §2.3
TEMPERATURE = 0.6  # plan §2.4
OPTIONS = {"top_p": 0.95, "max_tokens": 8192}
LOCAL = "http://localhost:8000/v1"


def spec(name: str) -> LLMSpec:
    if name == "deepseek":
        return LLMSpec(
            "openai",
            model="deepseek-flash",
            base_url="https://api.deepseek.com",
            api_key=KEY.read_text().strip(),
            temperature=TEMPERATURE,
            options={**OPTIONS, "reasoning_effort": "low"},
        )
    # goedel / criticlean: whatever is being served by the local vLLM under that name
    return LLMSpec(
        "openai",
        model=name,
        base_url=LOCAL,
        api_key="EMPTY",
        temperature=TEMPERATURE,
        options=OPTIONS,
    )


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    # split on "\n" only: str.splitlines() also splits on U+2028 etc., which json.dumps with
    # ensure_ascii=False leaves raw inside strings (CriticLean-32B answers contain them)
    lines = path.read_text().split("\n") if path.exists() else []
    return [json.loads(line) for line in lines if line]


def append(path: Path, row: dict[str, Any], lock: threading.Lock) -> None:
    with lock, path.open("a") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")


def entities() -> dict[str, dict[str, Any]]:
    table = pq.read_table(MATHATLAS, columns=["uuid", "type", "file_id", "identifier", "text"])
    return {r["uuid"]: r for r in table.to_pylist()}


def sample() -> None:
    rows = sorted(entities().values(), key=lambda r: r["uuid"])
    rng = random.Random(0)
    picked = []
    for kind in ("definition", "theorem"):
        pool = [r for r in rows if r["type"] == kind and 150 <= len(r["text"]) <= 800]
        picked += rng.sample(pool, 5)
    IDS.parent.mkdir(parents=True, exist_ok=True)
    IDS.write_text("".join(r["uuid"] + "\n" for r in picked))
    print(f"{len(picked)} ids -> {IDS}")


class LockedChecker(LeanServer):
    """One Lean server shared by the worker threads; checks run one at a time."""

    _lock = threading.Lock()

    def check(self, code: str, context: str = "") -> CheckResult:
        with self._lock:
            return super().check(code, context)


def generate(model: str) -> None:
    ents, ids = entities(), IDS.read_text().split()
    out, lock = OUT / f"gen_{model}.jsonl", threading.Lock()
    done = {r["entity_id"] for r in read_jsonl(out)}
    graph_llm = make_llm(spec(model))
    with LockedChecker(timeout=60.0) as checker:
        graph = build_unit_graph(
            graph_llm, checker, style="goedel" if model == "goedel" else "default"
        )

        def one(uuid: str) -> None:
            e = ents[uuid]
            level = "definition" if e["type"] == "definition" else "statement"
            task = Task(latex=e["text"], level=level, kind=e["type"], name=f"e0_{uuid[:8]}")
            record = run_unit(graph, task, max_attempts=N_ATTEMPTS)
            append(out, {"entity_id": uuid, "model": model, "type": e["type"], **record}, lock)
            print(f"{uuid[:8]} {e['type']:<10} {record['status']:<8} {len(record['attempts'])}")

        with ThreadPoolExecutor(4) as pool:
            list(pool.map(one, [i for i in ids if i not in done]))


def judge(kind: str) -> None:
    ents = entities()
    out, lock = OUT / f"{kind}.jsonl", threading.Lock()
    done = {(r["entity_id"], r["model"]) for r in read_jsonl(out)}
    llm = make_llm(spec("criticlean" if kind == "critic" else "deepseek"))
    fn = critic if kind == "critic" else back_translate
    todo = [
        r
        for model in ("goedel", "deepseek")
        for r in read_jsonl(OUT / f"gen_{model}.jsonl")
        if r["status"] == "success" and (r["entity_id"], r["model"]) not in done
    ]

    def one(r: dict[str, Any]) -> None:
        verdict = fn(llm, ents[r["entity_id"]]["text"], r["code"])
        append(out, {"entity_id": r["entity_id"], "model": r["model"], **verdict}, lock)
        print(r["entity_id"][:8], r["model"], {k: v for k, v in verdict.items() if k[-3:] == "_ok"})

    with ThreadPoolExecutor(4) as pool:
        list(pool.map(one, todo))


def deepseek_balance() -> str:
    req = urllib.request.Request(
        "https://api.deepseek.com/user/balance",
        headers={"Authorization": f"Bearer {KEY.read_text().strip()}"},
    )
    with urllib.request.urlopen(req) as resp:
        return str(json.load(resp)["balance_infos"][0]["total_balance"])


def report() -> None:
    def by_key(name: str) -> dict[tuple[str, str], dict[str, Any]]:
        return {(r["entity_id"], r["model"]): r for r in read_jsonl(OUT / f"{name}.jsonl")}

    crit, bt = by_key("critic"), by_key("backtrans")
    rows = []
    for model in ("goedel", "deepseek"):
        for g in read_jsonl(OUT / f"gen_{model}.jsonl"):
            key = (g["entity_id"], model)
            c, b = crit.get(key, {}), bt.get(key, {})
            usage = [a["usage"] for a in g["attempts"]]
            rows.append(
                {
                    "entity_id": g["entity_id"],
                    "experiment": "E0",
                    "condition": "S1",
                    "model": model,
                    "type": g["type"],
                    "compiles": g["status"] == "success",
                    "critic_ok": c.get("critic_ok"),
                    "backtrans_ok": b.get("backtrans_ok"),
                    "correct": bool(c.get("critic_ok") and b.get("backtrans_ok")),
                    "backtrans_issue": b.get("backtrans_issue"),
                    "turns": len(g["attempts"]),
                    "stop_reason": g["stop_reason"],
                    "prompt_tokens": sum(u.get("input_tokens", 0) for u in usage),
                    "completion_tokens": sum(u.get("output_tokens", 0) for u in usage),
                    "seconds": round(sum(a["llm_seconds"] for a in g["attempts"]), 1),
                    "lean_code": g["code"],
                }
            )
    (OUT / "smoke.jsonl").write_text(
        "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows)
    )
    summary: dict[str, Any] = {"deepseek_balance_usd": deepseek_balance()}
    for model in ("goedel", "deepseek"):
        rs = [r for r in rows if r["model"] == model]
        counts = {
            k: sum(bool(r[k]) for r in rs)
            for k in ("compiles", "critic_ok", "backtrans_ok", "correct")
        }
        both = sum(r["critic_ok"] is not None and r["backtrans_ok"] is not None for r in rs)
        summary[model] = {"n": len(rs), **counts, "judged_by_both": both}
    (OUT / "smoke_summary.json").write_text(json.dumps(summary, indent=2))
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    phase = sys.argv[1]
    if phase == "sample":
        sample()
    elif phase == "generate":
        generate(sys.argv[2])
    elif phase in ("critic", "backtrans"):
        judge(phase)
    elif phase == "report":
        report()
    else:
        sys.exit(__doc__)
