"""E1 (plan §5): statement formalization on MathAtlas.

Phases:

  sample                       -> data/e1_ids.txt (120 entities, frozen; seed 0)
  generate MODEL COND [--n N]  -> runs/gen_<model>_<cond>.jsonl
  critic [--judge J]           -> runs/critic_<J>.jsonl (CriticLeanGPT served as `criticlean`;
                                  J = 32b (default; INT8, the headline judge) or 8b_bf16;
                                  critic_8b.jsonl is the superseded FP8 8B run)
  backtrans                    -> runs/backtrans.jsonl  (Claude Haiku 5.5, two calls per item)
  report [--judge J]           -> runs/e1_<J>.jsonl + summary_<J>.json, using critic_<J>.jsonl
  flags [--judge J]            -> runs/flags.jsonl (plan §4.3 trivial / vacuous tactic per
                                  compiling theorem), counts per model/condition from e1_<J>.jsonl

Any phase takes --workers N (parallel model requests; default 4 for generate, 8 for judging).
With --n N (any phase), only N evenly spaced ids are used and outputs go to
runs_pilot/.

Paths in this docstring are relative to experiments/E1/, except data/ (codes/autoformalizer/data).

MODEL is goedel (local vLLM) or deepseek. Conditions (S0 = attempt 1 of S1):

  S1   compile-repair loop, N = 8
  S2a  S1 + LeanSearch top-8 for the entity's text, in the prompt (passive retrieval)
  S2b  S1 + loogle / leansearch tools, 8 searches per entity (agentic; not for goedel)
  S3a  S2a + dependency bundle      S3b  S2b + dependency bundle

The dependency bundle is the LaTeX of the entity's direct ``entity_links``. Search hits are
filtered against the pinned Mathlib and cached in runs/search_cache. Only compiling outputs are
judged; every phase skips rows it already wrote, so it can be re-run after an interruption.

Sample: 60 definitions + 60 theorems, stratified by dependency depth. Depth is the longest chain
of ``entity_links`` inside MathAtlas (0 = no links). The plan's strata 0 / 1-2 / 3-5 / 6+ cannot
be filled (the test split has 3 theorems and 0 definitions at depth 6+), so the strata are
0 / 1-2 / 3+, with 25 / 25 / 10 entities per type. About 1/6 of each cell comes from MA-Hard
(a subset of the test split), i.e. 20 hard entities in total. Depth >= 1 is oversampled on
purpose (it is where S3's dependency bundle can matter), so overall rates are reported per
stratum, not as one number comparable to MathAtlas's natural distribution.
"""

from __future__ import annotations

import json
import random
import sys
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

import pyarrow.parquet as pq

# E0/ (shared helpers in e0_smoke) lives one level up, in experiments/
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from E0.e0_smoke import append, read_jsonl, spec  # noqa: E402

from autoformalizer.flags import VACUOUS_TACTICS, trivial_tactic, vacuous_tactic
from autoformalizer.graph import build_unit_graph, run_unit
from autoformalizer.judge import back_translate, critic
from autoformalizer.lean import Diagnostic, LeanServer
from autoformalizer.llm import LLMSpec, make_llm
from autoformalizer.prompts import Task
from autoformalizer.search import MathlibSearch
from autoformalizer.skeleton import split_target

HERE = Path(__file__).resolve().parent  # experiments/E1
ROOT = HERE.parents[1]  # codes/autoformalizer
BENCH = ROOT / "data/benchmarks/mathatlas/data"
IDS = ROOT / "data/e1_ids.txt"
OUT = HERE / "runs"
CACHE = ROOT / "runs/search_cache"
ANTHROPIC_KEY = ROOT.parent / "anthropic_key"

N_ATTEMPTS = 8  # plan §2.3
TOP_K = 8  # S2a premises; also the S2b search budget per entity
MAX_DEP_CHARS = 1500  # per dependency
CONDITIONS = {  # name -> (passive premises, search tools, dependency bundle)
    "S1": (False, False, False),
    "S2a": (True, False, False),
    "S2b": (False, True, False),
    "S3a": (True, False, True),
    "S3b": (False, True, True),
}
JUDGE = "32b"  # CriticLean run name; set with --judge
WORKERS = 0  # parallel requests (--workers); 0 = 4 for generate, 8 for judging
HAIKU_PRICE = (0.10, 0.50)  # $ per 1M input / output tokens (prompts < 100K tokens)

QUOTA = {"0": 25, "1-2": 25, "3+": 10}  # per entity type
MIN_LEN, MAX_LEN = 50, 2000  # characters of `text`; drops stubs and very long blocks


def load() -> tuple[dict[str, dict[str, Any]], set[str]]:
    cols = ["uuid", "type", "file_id", "identifier", "text", "entity_links"]
    test = pq.read_table(BENCH / "test-00000-of-00001.parquet", columns=cols).to_pylist()
    hard = pq.read_table(BENCH / "hard-00000-of-00001.parquet", columns=["uuid"]).to_pylist()
    return {r["uuid"]: r for r in test}, {r["uuid"] for r in hard}


def depths(ents: dict[str, dict[str, Any]]) -> dict[str, int]:
    """Longest ``entity_links`` chain from each entity; a link that closes a cycle counts as 0."""
    memo: dict[str, int] = {}

    def depth(u: str, stack: frozenset[str]) -> int:
        if u in memo:
            return memo[u]
        if u in stack:
            return 0
        links = [v for v in ents[u]["entity_links"] if v in ents and v != u]
        d = 1 + max(depth(v, stack | {u}) for v in links) if links else 0
        memo[u] = d
        return d

    sys.setrecursionlimit(10_000)
    return {u: depth(u, frozenset()) for u in ents}


def stratum(d: int) -> str:
    return "0" if d == 0 else "1-2" if d <= 2 else "3+"


def sample() -> None:
    ents, hard = load()
    depth = depths(ents)
    rng = random.Random(0)
    picked: list[str] = []
    for kind in ("definition", "theorem"):
        for s, quota in QUOTA.items():
            cell = sorted(
                u
                for u, e in ents.items()
                if e["type"] == kind
                and stratum(depth[u]) == s
                and MIN_LEN <= len(e["text"]) <= MAX_LEN
            )
            h_pool = [u for u in cell if u in hard]
            h = rng.sample(h_pool, min(round(quota / 6), len(h_pool)))
            rest = rng.sample([u for u in cell if u not in hard], quota - len(h))
            picked += h + rest
            print(f"{kind:<10} depth {s:<3}: {len(h)} hard + {len(rest)} (cell size {len(cell)})")
    IDS.write_text("".join(u + "\n" for u in picked))
    print(f"{len(picked)} ids -> {IDS}")


class LockedServer(LeanServer):
    """One Lean server shared by worker threads: every elaboration (checks and the search
    filter's ``#check`` batches) runs one at a time."""

    _lock = threading.Lock()

    def _run(self, text: str) -> tuple[list[Diagnostic], bool]:
        with self._lock:
            return super()._run(text)


def dependency_bundle(e: dict[str, Any], ents: dict[str, dict[str, Any]]) -> str:
    parts = []
    for v in e["entity_links"]:
        d = ents.get(v)
        if d is None or v == e["uuid"]:
            continue
        text = d["text"].strip()
        text = text[:MAX_DEP_CHARS] + (" ..." if len(text) > MAX_DEP_CHARS else "")
        parts.append(f"{d['identifier']} ({d['type']}):\n{text}")
    return "\n\n".join(parts)


def generate(model: str, cond: str, n: int | None) -> None:
    passive, tools, deps = CONDITIONS[cond]
    if tools and model == "goedel":
        sys.exit("goedel cannot call tools; S2b/S3b are for API models only")
    ents, hard = load()
    depth = depths(ents)
    ids = IDS.read_text().split()
    if n:
        ids = ids[:: len(ids) // n][:n]
    out, lock = OUT / f"gen_{model}_{cond}.jsonl", threading.Lock()
    done = {r["entity_id"] for r in read_jsonl(out)}
    with LockedServer(timeout=60.0) as lean:
        search = MathlibSearch(lean, CACHE, limit=TOP_K)
        graph = build_unit_graph(
            make_llm(spec(model)),
            lean,
            style="goedel" if model == "goedel" else "default",
            search=search if tools else None,
            max_searches=TOP_K,
        )

        def one(uuid: str) -> None:
            e = ents[uuid]
            premises = search.leansearch(e["text"]) if passive else None
            task = Task(
                latex=e["text"],
                level="definition" if e["type"] == "definition" else "statement",
                kind=e["type"],
                name=f"e1_{uuid[:8]}",
                premises=premises.render() if premises and premises.hits else "",
                dependencies=dependency_bundle(e, ents) if deps else "",
            )
            record = run_unit(graph, task, max_attempts=N_ATTEMPTS)
            row = {
                "entity_id": uuid,
                "model": model,
                "condition": cond,
                "type": e["type"],
                "depth": depth[uuid],
                "stratum": stratum(depth[uuid]),
                "hard": uuid in hard,
                "premises": premises.to_dict() if premises else None,
                **record,
            }
            append(out, row, lock)
            searches = sum(len(a["searches"]) for a in record["attempts"])
            print(
                f"{uuid[:8]} {e['type']:<10} d{depth[uuid]} {record['status']:<8} "
                f"attempts {len(record['attempts'])} searches {searches}"
            )

        with ThreadPoolExecutor(WORKERS or 4) as pool:
            list(pool.map(one, [i for i in ids if i not in done]))


def haiku() -> LLMSpec:
    # Haiku 5.5 rejects non-default sampling parameters, so no temperature is set.
    return LLMSpec(
        "anthropic",
        model="claude-haiku-5-5",
        api_key=ANTHROPIC_KEY.read_text().strip(),
        options={"max_tokens": 4096},
    )


def generations() -> list[dict[str, Any]]:
    return [r for path in sorted(OUT.glob("gen_*.jsonl")) for r in read_jsonl(path)]


def key(r: dict[str, Any]) -> tuple[str, str, str]:
    return r["entity_id"], r["model"], r["condition"]


def judge(kind: str) -> None:
    ents, _ = load()
    name = f"critic_{JUDGE}" if kind == "critic" else kind
    out, lock = OUT / f"{name}.jsonl", threading.Lock()
    done = {key(r) for r in read_jsonl(out)}
    llm = make_llm(spec("criticlean") if kind == "critic" else haiku())
    fn = critic if kind == "critic" else back_translate
    todo = [r for r in generations() if r["status"] == "success" and key(r) not in done]

    def one(r: dict[str, Any]) -> None:
        verdict = fn(llm, ents[r["entity_id"]]["text"], r["code"])
        ident = {"entity_id": r["entity_id"], "model": r["model"], "condition": r["condition"]}
        append(out, {**ident, **verdict}, lock)
        print(*key(r), {k: v for k, v in verdict.items() if k[-3:] == "_ok"})

    with ThreadPoolExecutor(WORKERS or 8) as pool:
        list(pool.map(one, todo))


def rate(rows: list[dict[str, Any]], field: str) -> str:
    return f"{sum(bool(r[field]) for r in rows)}/{len(rows)}"


def report() -> None:
    crit = {key(r): r for r in read_jsonl(OUT / f"critic_{JUDGE}.jsonl")}
    bt = {key(r): r for r in read_jsonl(OUT / "backtrans.jsonl")}
    rows, haiku_tokens = [], [0, 0]
    for g in generations():
        c, b = crit.get(key(g), {}), bt.get(key(g), {})
        for u in b.get("backtrans_usage", []):
            haiku_tokens[0] += u.get("input_tokens", 0)
            haiku_tokens[1] += u.get("output_tokens", 0)
        attempts = g["attempts"]
        searches = [s for a in attempts for s in a["searches"]]
        rows.append(
            {
                **{k: g[k] for k in ("entity_id", "model", "condition", "type", "depth")},
                **{k: g[k] for k in ("stratum", "hard", "status", "stop_reason")},
                "compiles": g["status"] == "success",
                # accepted on the first attempt (a raw `compiles` also passes a disallowed `sorry`)
                "compiles_at_1": g["status"] == "success" and len(attempts) == 1,
                "critic_ok": c.get("critic_ok"),
                "backtrans_ok": b.get("backtrans_ok"),
                "correct": bool(c.get("critic_ok") and b.get("backtrans_ok")),
                "backtrans_issue": b.get("backtrans_issue"),
                "turns": len(attempts),
                "searches": len(searches),
                "search_dropped": sum(s["dropped"] for s in searches),
                "prompt_tokens": sum(a["usage"].get("input_tokens", 0) for a in attempts),
                "completion_tokens": sum(a["usage"].get("output_tokens", 0) for a in attempts),
                "seconds": round(sum(a["llm_seconds"] for a in attempts), 1),
                "lean_code": g["code"],
            }
        )
    lines = "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows)
    (OUT / f"e1_{JUDGE}.jsonl").write_text(lines)
    haiku_usd = sum(t * p for t, p in zip(haiku_tokens, HAIKU_PRICE, strict=True)) / 1e6
    summary: dict[str, Any] = {
        "critic_judge": JUDGE,
        "haiku_tokens": haiku_tokens,
        "haiku_usd": round(haiku_usd, 4),
    }
    for model, cond in sorted({(r["model"], r["condition"]) for r in rows}):
        rs = [r for r in rows if (r["model"], r["condition"]) == (model, cond)]
        fields = ("compiles_at_1", "compiles", "critic_ok", "backtrans_ok", "correct")
        summary[f"{model}/{cond}"] = {
            **{f: rate(rs, f) for f in fields},
            "by_stratum": {s: rate([r for r in rs if r["stratum"] == s], "correct") for s in QUOTA},
            "by_type": {
                t: rate([r for r in rs if r["type"] == t], "correct")
                for t in ("definition", "theorem")
            },
            "searched": f"{sum(r['searches'] > 0 for r in rs)}/{len(rs)}",
            "mean_searches": round(sum(r["searches"] for r in rs) / len(rs), 2),
            "search_dropped": sum(r["search_dropped"] for r in rs),
            "prompt_tokens": sum(r["prompt_tokens"] for r in rs),
            "completion_tokens": sum(r["completion_tokens"] for r in rs),
        }
    (OUT / f"summary_{JUDGE}.json").write_text(json.dumps(summary, indent=2))
    print(json.dumps(summary, indent=2))


def flags() -> None:
    """Trivial / vacuous tactic (:mod:`autoformalizer.flags`) for every compiling output whose
    last declaration is a ``sorry`` theorem; then counts per model/condition, also among Correct
    rows of the last ``report``."""
    out, lock = OUT / "flags.jsonl", threading.Lock()
    done = {key(r) for r in read_jsonl(out)}
    todo = [
        (r, t)
        for r in generations()
        if r["status"] == "success" and key(r) not in done
        if (t := split_target(r["code"])) is not None
    ]
    local, servers = threading.local(), []

    def one(item: tuple[dict[str, Any], Any]) -> None:
        r, target = item
        if not hasattr(local, "lean"):
            local.lean = LeanServer(timeout=300.0)
            servers.append(local.lean)
        trivial = trivial_tactic(local.lean, target)
        vacuous = vacuous_tactic(local.lean, target)
        ident = {"entity_id": r["entity_id"], "model": r["model"], "condition": r["condition"]}
        append(out, {**ident, "trivial_tactic": trivial, "vacuous_tactic": vacuous}, lock)
        print(*key(r), trivial, vacuous, flush=True)

    try:
        with ThreadPoolExecutor(WORKERS or 4) as pool:
            list(pool.map(one, todo))
    finally:
        for lean in servers:
            lean.close()
    res = {key(r): r for r in read_jsonl(out)}
    rows = read_jsonl(OUT / f"e1_{JUDGE}.jsonl")
    print("model/cond checked trivial vacuous(plan) vacuous(any) | among Correct: trivial vacuous")
    for model, cond in sorted({(r["model"], r["condition"]) for r in rows}):
        mine = [r for r in rows if (r["model"], r["condition"]) == (model, cond) and key(r) in res]
        rs = [res[key(r)] for r in mine]
        ok = [res[key(r)] for r in mine if r["correct"]]
        print(
            f"{model}/{cond}",
            len(rs),
            sum(x["trivial_tactic"] is not None for x in rs),
            sum((x["vacuous_tactic"] or "").split("; ")[-1] in VACUOUS_TACTICS[:2] for x in rs),
            sum(x["vacuous_tactic"] is not None for x in rs),
            "|",
            sum(x["trivial_tactic"] is not None for x in ok),
            sum(x["vacuous_tactic"] is not None for x in ok),
        )


if __name__ == "__main__":
    args = sys.argv[1:]
    phase = args[0] if args else ""
    if "--n" in args:
        OUT = HERE / "runs_pilot"
    if "--judge" in args:
        JUDGE = args[args.index("--judge") + 1]
    if "--workers" in args:
        WORKERS = int(args[args.index("--workers") + 1])
    OUT.mkdir(parents=True, exist_ok=True)
    if phase == "sample":
        sample()
    elif phase == "generate" and len(args) >= 3 and args[2] in CONDITIONS:
        generate(args[1], args[2], int(args[args.index("--n") + 1]) if "--n" in args else None)
    elif phase in ("critic", "backtrans"):
        judge(phase)
    elif phase == "report":
        report()
    elif phase == "flags":
        flags()
    else:
        sys.exit(__doc__)
