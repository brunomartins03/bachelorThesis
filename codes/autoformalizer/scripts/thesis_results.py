"""Tables, figures and facts sheet of the thesis results chapter (Ch. 6, ``results.tex``).

Run from ``codes/autoformalizer``::

    uv run --group thesis --group experiments python scripts/thesis_results.py

Every number is recomputed from the raw run files in ``experiments/E<n>/runs/`` (and the
frozen entity lists in ``data/``). The definitions are the experiments' own: outcome
resolution, judge merging and kappa are imported from ``E3/e3.py`` and ``E4/e4.py``. Before
anything is written, :func:`check` compares the recomputed numbers with the reports that the
experiments exported to ``experiments/E<n>/results/``; any difference stops the script.

Outputs (overwritten on every run; do not edit by hand):

* ``thesis/latex/editaveis/results_tables/*.tex``: tabular bodies (booktabs + tabularx), without
  the float, caption or label, as in the mapping chapter;
* ``thesis/latex/figuras/results/*.eps``: figures;
* ``results/thesis_facts.md`` and ``results/thesis_facts.json``: every number the chapter may
  cite, with how it was computed.

Conventions (thesis Ch. 5 and the decisions of ``thesis/results_chapter_outline.md``):

* Correct = compiles and CriticLean-32B ok and Haiku back-translation ok; a judge answer with
  no parseable verdict counts as not ok.
* Cost = logged tokens priced at the rates DeepSeek billed (``DS_BILL``, from the platform's
  usage export): half the list price for every run but the E0 smoke test, billed at list. The
  runs with tools did not log their cache reads; their cached share of input is estimated per
  billing period so that the logged runs and the bill agree (:func:`ds_cost`), and the calls
  missing from the logs are one item of the cost table. Claude Haiku 5.5 $0.10 / $0.50 per 1M
  input / output tokens (prompts < 100K tokens). The experiments themselves logged costs at the
  list price with all input uncached; those are kept as ``*_list_usd`` facts and checked.
* 95% intervals are Wilson score intervals; paired comparisons use the exact (binomial)
  McNemar test, two-sided.
* Proof outcomes of the whole-proof run that are not in the six-category taxonomy are mapped
  (decision D10): ``sorry_left`` -> Partial Structural, ``unsolved_goals`` -> Semantic-Type.
"""

from __future__ import annotations

import csv
import json
import math
import re
import sys
from collections import Counter
from collections.abc import Callable, Iterable
from pathlib import Path
from typing import Any

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]  # codes/autoformalizer
EXP = ROOT / "experiments"
sys.path.insert(0, str(EXP))
import E3.e3 as e3  # noqa: E402
import E4.e4 as e4  # noqa: E402
from E0.e0_smoke import read_jsonl  # noqa: E402

THESIS = ROOT.parents[1] / "thesis/latex"
TABLES = THESIS / "editaveis/results_tables"
FIGS = THESIS / "figuras/results"
FACTS = ROOT / "results/thesis_facts"
# Wilson intervals and McNemar p-values in the tables. Off for now: the facts sheet still has
# them, but the tables drop the "95% CI" and "$p$" columns and the p-values in the text cells.
STATS = False
STAT_COLUMNS = {"95\\% CI", "$p$"}
LEADERBOARD = ROOT / "data/benchmarks/autoformbench/leaderboard_data/deepseek-v4.1-flash.csv"

DEEPSEEK_PRICE = (0.30, 1.20)  # list $ per 1M input (uncached) / output tokens, as e2.py and e3.py
# DeepSeek's bill: usage export of the platform for 2026-11-26..29 (all DeepSeek calls of this
# work: 5,403 requests, 95,376,045 tokens, $26.12). $ per 1M tokens: cache miss, cache hit, output.
DS_RATES = {
    "list": {"miss": 0.30, "hit": 0.006, "out": 1.20},
    "billed": {"miss": 0.15, "hit": 0.003, "out": 0.60},
}
# Billed tokens per billing period. "e0": the slice billed at list price (2026-11-26), which is
# the E0 smoke test of DeepSeek (generation and the back-translation of its outputs) to within 50
# tokens; "nov26": the rest of 2026-11-26 (E0's back-translation of the Goedel outputs, pilot, E1,
# E2);
# "nov27_29": 2026-11-27..29 (E3, E4).
DS_BILL = {
    "e0": {"rates": "list", "miss": 11_999, "hit": 2_176, "out": 97_323},
    "nov26": {"rates": "billed", "miss": 2_758_648, "hit": 4_833_273, "out": 7_699_995},
    "nov27_29": {"rates": "billed", "miss": 7_369_937, "hit": 39_722_998, "out": 32_879_696},
}
DS_BILL_USD = 26.121171519
DS_BILL_REQUESTS = 5_403
# The DeepSeek run logs of each billing period: (path under experiments/, judge usage included,
# only the rows of this generator model). Not listed: E4/runs/bug_wholeproof_axioms.jsonl, a copy
# of the whole-proof rows (no new calls), and the Haiku back-translations.
DS_LOGS: dict[str, list[tuple[str, bool] | tuple[str, bool, str]]] = {
    "e0": [("E0/runs/gen_deepseek.jsonl", False), ("E0/runs/backtrans.jsonl", True, "deepseek")],
    "nov26": [
        ("E0/runs/backtrans.jsonl", True, "goedel"),
        ("E1/runs_pilot/gen_deepseek_S1.jsonl", False),
        ("E1/runs_pilot/gen_deepseek_S2b.jsonl", False),
        *[(f"E1/runs/gen_deepseek_{c}.jsonl", False) for c in ("S1", "S2a", "S2b", "S3b")],
        ("E2/runs/runs_deepseek.jsonl", False),
        ("E2/runs/bug_autoimplicit_runs_deepseek.jsonl", False),
        ("E2/runs/bug_universe_runs_deepseek.jsonl", False),
    ],
    "nov27_29": [
        *[
            (f"E3/runs/{f}.jsonl", False)
            for f in (
                "stageA_llm",
                "statements_deepseek",
                "mathlib_gap",
                "proofs_deepseek",
                "proofs_finish",
                "bug_proofs_goal_n8",
                "bug_proofs_pilot",
            )
        ],
        *[
            (f"E4/runs/{f}.jsonl", False)
            for f in (
                "statements_no_context_deepseek",
                "statements_no_bundle_deepseek",
                "proofs_wholeproof_deepseek",
            )
        ],
    ],
}
HAIKU_PRICE = (0.10, 0.50)  # as e1.py; Claude Haiku 5.5, prompts up to 100K tokens
Z = 1.959963984540054  # 97.5% normal quantile

DS_CONDS = ["S1", "S2a", "S2b", "S3b"]
GO_CONDS = ["S1", "S2a", "S3a"]
RUNS = [("deepseek", c) for c in DS_CONDS] + [("goedel", c) for c in GO_CONDS]
MODEL_NAME = {"deepseek": "DeepSeek-V4.1-Flash", "goedel": "Goedel-Formalizer-V2-8B"}
STRATA = ["0", "1-2", "3+"]
ISSUES = ["missing hypothesis", "extra hypothesis", "weaker conclusion", "wrong object", "other"]
OUTCOMES = [
    "full_success",
    "dependency_compromised",
    "partial_structural",
    "semantic_type",
    "syntactic",
    "context_overflow",
]
OUTCOME_LABEL = {
    "full_success": "Full Success",
    "dependency_compromised": "Dependency-Compromised",
    "partial_structural": "Partial Structural",
    "semantic_type": "Semantic-Type",
    "syntactic": "Syntactic",
    "context_overflow": "Context Overflow",
}
DOC_LABEL = {
    "unb-BrunoZabanSilva": "UnB doctoral thesis (algebra)",
    "unb-AryelKathleenDeAraujoSilva": "UnB master's dissertation (real analysis)",
    "arx2611.14162": "arXiv:2611.14162 (number theory)",
    "arx2611.13357": "arXiv:2611.13357 (algebra)",
    "arx2611.12688": "arXiv:2611.12688 (real analysis)",
}
DOC_SHORT = {
    "unb-BrunoZabanSilva": "UnB PhD",
    "unb-AryelKathleenDeAraujoSilva": "UnB MSc",
    "arx2611.14162": "2611.14162",
    "arx2611.13357": "2611.13357",
    "arx2611.12688": "2611.12688",
}
DOCS = list(e3.DOCS)
AREA_LABEL = {
    "algebra": "Algebra",
    "number_theory": "Number theory",
    "real_analysis": "Real analysis",
}

# MathAtlas (Patel et al., 2026, arXiv:2605.14061), read 2026-12-03 from the HTML version.
# Table 5 = the open split (the released data, from which the E1 sample is drawn); Table 4 =
# MA-Hard, all of which is in the open split. Correct = compiles and CriticLean (32B) faithful.
# Values: (compiles %, correct %).
MATHATLAS_PUBLISHED = {
    "statements_best": ("ReForm 8B", "Table 5(b)", 18.1, 9.2),
    "statements_goedel8b": ("Goedel 8B", "Table 5(b)", 18.9, 7.1),
    "definitions_best": ("gpt-oss-120b, tuned examples", "Table 5(a)", 27.4, 17.0),
    "hard_best": ("gpt-oss-120b, few-shot", "Table 4", 14.6, 2.6),
}

# ---------------------------------------------------------------------------- facts ---

FACT: dict[str, Any] = {}
NOTE: dict[str, str] = {}


def fact(key: str, value: Any, note: str = "") -> Any:
    assert key not in FACT, f"duplicate fact {key}"
    FACT[key] = value
    if note:
        NOTE[key] = note
    return value


# ------------------------------------------------------------------------ statistics ---


def wilson(k: int, n: int) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n, as fractions."""
    if n == 0:
        return (0.0, 1.0)
    p = k / n
    den = 1 + Z * Z / n
    centre = (p + Z * Z / (2 * n)) / den
    half = Z * math.sqrt(p * (1 - p) / n + Z * Z / (4 * n * n)) / den
    return (max(0.0, centre - half), min(1.0, centre + half))


def mcnemar(b: int, c: int) -> float:
    """Exact two-sided McNemar p-value for b and c discordant pairs."""
    n = b + c
    if n == 0:
        return 1.0
    tail = sum(math.comb(n, i) for i in range(min(b, c) + 1)) / 2**n
    return min(1.0, 2 * tail)


def paired(a: dict[str, bool], b: dict[str, bool]) -> tuple[int, int, float]:
    """(a right and b wrong, b right and a wrong, McNemar p) over the keys of a."""
    assert set(a) == set(b), "paired comparison on different entity sets"
    w = sum(a[k] and not b[k] for k in a)
    lo = sum(b[k] and not a[k] for k in a)
    return w, lo, mcnemar(w, lo)


def agreement(x: list[bool], y: list[bool]) -> tuple[int, int, float]:
    return sum(p == q for p, q in zip(x, y, strict=True)), len(x), e3.kappa(x, y)


# ------------------------------------------------------------------------- loading ---


def tokens_cost(inp: int, out: int, price: tuple[float, float] = DEEPSEEK_PRICE) -> float:
    return (inp * price[0] + out * price[1]) / 1e6


def attempts_tokens(attempts: Iterable[dict[str, Any]]) -> tuple[int, int]:
    att = list(attempts)
    return (
        sum(a["usage"].get("input_tokens", 0) for a in att),
        sum(a["usage"].get("output_tokens", 0) for a in att),
    )


def cache_priced(usages: Iterable[dict[str, Any]]) -> float:
    """DeepSeek cost with cached input at $0.006 / 1M, as logged for Stage A (lower than billed
    only if a call missed the cache report; reproduces stageA_llm.jsonl's cost_usd)."""
    total = 0.0
    for u in usages:
        cached = (u.get("input_token_details") or {}).get("cache_read", 0) or 0
        total += (u.get("input_tokens", 0) - cached) * 0.30 + cached * 0.006
        total += u.get("output_tokens", 0) * 1.20
    return total / 1e6


def usages(obj: Any, judge: bool = False) -> list[dict[str, Any]]:
    """Every per-call usage dict in a run row (attempts, skeleton, goals, Stage A). Judge usage
    (``backtrans_*``, ``critic_*``) only with ``judge``; a row's own token totals are skipped."""
    out: list[dict[str, Any]] = []

    def walk(o: Any) -> None:
        if isinstance(o, dict):
            if "input_tokens" in o and "output_tokens" in o and "attempts" not in o:
                out.append(o)
                return
            for k, v in o.items():
                if judge or not ("backtrans" in k or "critic" in k):
                    walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)

    walk(obj)
    return out


def cache_read(u: dict[str, Any]) -> int | None:
    """Cached input tokens of a call, or None if the call did not log them (tool loops)."""
    if "input_token_details" not in u:
        return None
    return (u["input_token_details"] or {}).get("cache_read", 0) or 0


def list_cost(us: Iterable[dict[str, Any]]) -> float:
    """List price, all input uncached: what the experiments logged as ``cost_usd``."""
    return sum(tokens_cost(u["input_tokens"], u["output_tokens"]) for u in us)


DS_LOGGED: dict[str, list[dict[str, Any]]] = {}
DS_HIT_SHARE: dict[str, float] = {}


def ds_logged() -> dict[str, list[dict[str, Any]]]:
    """Logged DeepSeek calls per billing period, and the cached share of the input whose cache
    reads were not logged: the billed cache hits not accounted for by logged reads, over the
    billed input not accounted for by calls that logged their reads (calls missing from the
    logs get the same share)."""
    if not DS_LOGGED:
        for g, files in DS_LOGS.items():
            DS_LOGGED[g] = [
                u
                for rel, judge, *model in files
                for r in read_jsonl(EXP / rel)
                if not model or r["model"] == model[0]
                for u in usages(r, judge)
            ]
            b = DS_BILL[g]
            known = [u for u in DS_LOGGED[g] if cache_read(u) is not None]
            rest_in = b["miss"] + b["hit"] - sum(u["input_tokens"] for u in known)
            rest_hit = b["hit"] - sum(cache_read(u) or 0 for u in known)
            DS_HIT_SHARE[g] = min(1.0, max(0.0, rest_hit / rest_in)) if rest_in > 0 else 0.0
    return DS_LOGGED


def ds_cost(us: Iterable[dict[str, Any]], period: str) -> float:
    """DeepSeek cost of logged calls at the rates billed in ``period`` (a ``DS_BILL`` key)."""
    ds_logged()
    rate, share = DS_RATES[DS_BILL[period]["rates"]], DS_HIT_SHARE[period]
    total = 0.0
    for u in us:
        inp = u["input_tokens"]
        hit = cache_read(u)
        hit = share * inp if hit is None else hit
        total += (inp - hit) * rate["miss"] + hit * rate["hit"] + u["output_tokens"] * rate["out"]
    return total / 1e6


def judge_tokens(rows: Iterable[dict[str, Any]], field: str) -> tuple[int, int]:
    usage = [u for r in rows for u in (r.get(field) or [])]
    return sum(u.get("input_tokens", 0) for u in usage), sum(
        u.get("output_tokens", 0) for u in usage
    )


def normalize_issue(issue: str | None) -> str:
    text = (issue or "").strip().lower()
    for label in ISSUES:
        if text.startswith(label):
            return label
    return "unparsed"


def first_ok(r: dict[str, Any]) -> int | None:
    """Attempt at which a unit was accepted (the run stops at the first acceptance)."""
    return len(r["attempts"]) if r["status"] == "success" else None


def doc_of(eid: str) -> str:
    return next(d for d in DOCS if eid.startswith(d + "_"))


def is_cited(e: dict[str, Any]) -> bool:
    """The printed header cites another work, e.g. "See [2, Theorem 1.16]" or "[BS10]"."""
    return bool(re.search(r"\[[^\]]+\]", e["provenance"].get("title") or ""))


def stratum(d: int) -> str:
    return "0" if d == 0 else "1-2" if d <= 2 else "3+"


def map_outcome(o: str) -> str:
    """Decision D10: whole-proof outcomes outside the six-category taxonomy."""
    return {"sorry_left": "partial_structural", "unsolved_goals": "semantic_type"}.get(o, o)


# ---------------------------------------------------------------------------- E0 -------


def compute_e0() -> None:
    rows = read_jsonl(EXP / "E0/runs/smoke.jsonl")
    for m in ("goedel", "deepseek"):
        rs = [r for r in rows if r["model"] == m]
        fact(f"e0.{m}.n", len(rs))
        fact(f"e0.{m}.compiles", sum(bool(r["compiles"]) for r in rs))
        fact(
            f"e0.{m}.definitions_compiled",
            sum(bool(r["compiles"]) for r in rs if r["type"] == "definition"),
        )
        judged = [r for r in rs if r["compiles"]]
        fact(
            f"e0.{m}.judged_by_both",
            sum(r["critic_ok"] is not None and r["backtrans_ok"] is not None for r in judged),
            "compiled outputs for which both E0 judging steps returned a verdict",
        )
    noname = read_jsonl(EXP / "E0/runs/gen_goedel_noname.jsonl")
    fact("e0.goedel_generic_prompt.compiles", sum(r["status"] == "success" for r in noname))
    fact("e0.goedel_generic_prompt.n", len(noname))
    for m in ("goedel", "deepseek"):
        rs = [r for r in rows if r["model"] == m]
        fact(
            f"e0.{m}.critic_ok",
            sum(bool(r["compiles"] and r["critic_ok"]) for r in rs),
            "FP8 CriticLean-8B",
        )
        fact(
            f"e0.{m}.backtrans_ok",
            sum(bool(r["compiles"] and r["backtrans_ok"]) for r in rs),
            "DeepSeek as judge",
        )
        fact(
            f"e0.{m}.both_ok",
            sum(bool(r["compiles"] and r["critic_ok"] and r["backtrans_ok"]) for r in rs),
        )
    gen = read_jsonl(EXP / "E0/runs/gen_deepseek.jsonl")
    bt = read_jsonl(
        EXP / "E0/runs/backtrans.jsonl"
    )  # DeepSeek back-translated both models' outputs
    us = [u for r in gen for u in usages(r)]
    us += [u for r in bt if r["model"] == "deepseek" for u in usages(r, judge=True)]
    later = [u for r in bt if r["model"] != "deepseek" for u in usages(r, judge=True)]
    fact(
        "e0.cost_usd",
        round(ds_cost(us, "e0") + ds_cost(later, "nov26"), 4),
        "DeepSeek generation + DeepSeek back-translation; at list price except the back-translation "
        "of the Goedel outputs, billed later at the half rate",
    )


# ------------------------------------------------------------------------- pilot ------


def compute_pilot() -> None:
    d = EXP / "E1/runs_pilot"
    bt = {(r["entity_id"], r["condition"]): r for r in read_jsonl(d / "backtrans.jsonl")}
    cost = 0.0
    for c in ("S1", "S2b"):
        rs = read_jsonl(d / f"gen_deepseek_{c}.jsonl")
        fact(f"pilot.{c}.n", len(rs))
        fact(f"pilot.{c}.compiles_at_1", sum(first_ok(r) == 1 for r in rs))
        fact(f"pilot.{c}.compiles", sum(r["status"] == "success" for r in rs))
        fact(
            f"pilot.{c}.haiku_ok",
            sum(
                r["status"] == "success"
                and bool(bt.get((r["entity_id"], c), {}).get("backtrans_ok"))
                for r in rs
            ),
        )
        tin, tout = attempts_tokens(a for r in rs for a in r["attempts"])
        fact(f"pilot.{c}.input_tokens", tin)
        fact(f"pilot.{c}.output_tokens", tout)
        searches = [len(a["searches"]) for r in rs for a in r["attempts"]]
        per_entity = [sum(len(a["searches"]) for a in r["attempts"]) for r in rs]
        fact(f"pilot.{c}.searched", sum(x > 0 for x in per_entity))
        fact(f"pilot.{c}.mean_searches", round(sum(searches) / len(rs), 2))
        cost += ds_cost((u for r in rs for u in usages(r)), "nov26")
    fact("pilot.cost_usd", round(cost, 4), "DeepSeek, at the billed rates")
    fact(
        "pilot.haiku_cost_usd",
        round(tokens_cost(*judge_tokens(bt.values(), "backtrans_usage"), HAIKU_PRICE), 4),
    )
    g = read_jsonl(d / "gen_goedel_S1.jsonl")
    fact("pilot.goedel_S1.n", len(g))
    fact("pilot.goedel_S1.success", sum(r["status"] == "success" for r in g))


# ---------------------------------------------------------------------------- E1 -------


def e1_rows() -> list[dict[str, Any]]:
    d = EXP / "E1/runs"
    key = lambda r: (r["entity_id"], r["model"], r["condition"])  # noqa: E731
    c32 = {key(r): r for r in read_jsonl(d / "critic_32b.jsonl")}
    c8 = {key(r): r for r in read_jsonl(d / "critic_8b_bf16.jsonl")}
    bt = {key(r): r for r in read_jsonl(d / "backtrans.jsonl")}
    fl = {key(r): r for r in read_jsonl(d / "flags.jsonl")}
    rows = []
    for m, c in RUNS:
        for g in read_jsonl(d / f"gen_{m}_{c}.jsonl"):
            k = key(g)
            ok = g["status"] == "success"
            if g["status"] == "error":
                assert "maximum context length" in g["error"], g["error"]
                fail = "context_overflow"
            elif g["status"] == "partial":
                fail = "sorry_forbidden"  # compiles, but with a sorry where the unit forbids one
            elif g["status"] == "failed":
                fail = e3._class_of(g)
            else:
                fail = None
            crit32 = c32[k]["critic_ok"] if ok else None
            crit8 = c8[k]["critic_ok"] if ok else None
            hk = bt[k]["backtrans_ok"] if ok else None
            if ok:
                assert k in c32 and k in c8 and k in bt, k
            tin, tout = attempts_tokens(g["attempts"])
            rows.append(
                {
                    "entity_id": g["entity_id"],
                    "model": m,
                    "condition": c,
                    "type": g["type"],
                    "stratum": g["stratum"],
                    "depth": g["depth"],
                    "hard": g["hard"],
                    "compiles": ok,
                    "turns": len(g["attempts"]),
                    "first_ok": first_ok(g),
                    "fail": fail,
                    "stop_reason": g["stop_reason"],
                    "c32": crit32,
                    "c8": crit8,
                    "haiku": hk,
                    "issue": bt[k]["backtrans_issue"] if ok else None,
                    "correct": bool(ok and crit32 and hk),
                    "correct8": bool(ok and crit8 and hk),
                    "searches": sum(len(a["searches"]) for a in g["attempts"]),
                    "dropped": sum(s["dropped"] for a in g["attempts"] for s in a["searches"]),
                    "tin": tin,
                    "tout": tout,
                    "flags": fl.get(k),
                }
            )
    return rows


def compute_e1(rows: list[dict[str, Any]]) -> None:
    for m, c in RUNS:
        rs = [r for r in rows if (r["model"], r["condition"]) == (m, c)]
        p = f"e1.{m}.{c}"
        n = fact(f"{p}.n", len(rs))
        ok = [r for r in rs if r["compiles"]]
        for N in (1, 2, 4, 8):
            fact(
                f"{p}.csr_at_{N}", sum(r["first_ok"] is not None and r["first_ok"] <= N for r in rs)
            )
        fact(f"{p}.compiles", len(ok))
        fact(f"{p}.critic32_ok", sum(bool(r["c32"]) for r in ok))
        fact(f"{p}.critic32_no_verdict", sum(r["c32"] is None for r in ok))
        fact(f"{p}.critic8_ok", sum(bool(r["c8"]) for r in ok))
        fact(f"{p}.critic8_no_verdict", sum(r["c8"] is None for r in ok))
        fact(f"{p}.haiku_ok", sum(bool(r["haiku"]) for r in ok))
        fact(f"{p}.haiku_no_verdict", sum(r["haiku"] is None for r in ok))
        k = fact(f"{p}.correct", sum(r["correct"] for r in rs))
        lo, hi = wilson(k, n)
        fact(f"{p}.correct_ci95", [round(100 * lo, 1), round(100 * hi, 1)], "Wilson, percent")
        fact(f"{p}.correct8", sum(r["correct8"] for r in rs))
        for N in (1, 2, 4, 8):
            fact(
                f"{p}.correct_at_{N}",
                sum(r["correct"] and r["first_ok"] <= N for r in rs),
                "Correct and accepted within N attempts (the run stops at the first acceptance)",
            )
        withv = [r for r in ok if r["c32"] is not None]
        fact(f"{p}.correct_given_verdict", f"{sum(r['correct'] for r in withv)}/{len(withv)}")
        # MathAtlas-comparable: compiles and CriticLean-32B only (no back-translation judge)
        for label, sel in [
            ("theorems", lambda r: r["type"] == "theorem"),
            ("definitions", lambda r: r["type"] == "definition"),
            ("hard", lambda r: r["hard"]),
        ]:
            sub = [r for r in rs if sel(r)]
            fact(f"{p}.{label}.n", len(sub))
            fact(f"{p}.{label}.s0_compiles", sum(r["first_ok"] == 1 for r in sub))
            fact(
                f"{p}.{label}.s0_critic32_correct",
                sum(r["first_ok"] == 1 and bool(r["c32"]) for r in sub),
            )
            fact(f"{p}.{label}.compiles", sum(r["compiles"] for r in sub))
            fact(
                f"{p}.{label}.critic32_correct", sum(r["compiles"] and bool(r["c32"]) for r in sub)
            )
            fact(f"{p}.{label}.correct", sum(r["correct"] for r in sub))
        for s in STRATA:
            sub = [r for r in rs if r["stratum"] == s]
            fact(f"{p}.stratum_{s}.n", len(sub))
            fact(f"{p}.stratum_{s}.correct", sum(r["correct"] for r in sub))
            fact(f"{p}.stratum_{s}.correct8", sum(r["correct8"] for r in sub))
        fact(
            f"{p}.mats",
            round(sum(r["turns"] for r in ok) / len(ok), 2),
            "mean attempts over accepted units",
        )
        fails = [r for r in rs if not r["compiles"]]
        cls = Counter(r["fail"] for r in fails)
        for f in (
            "syntactic",
            "semantic_type",
            "unsolved_goals",
            "timeout",
            "sorry_forbidden",
            "context_overflow",
        ):
            fact(f"{p}.fail.{f}", cls.get(f, 0))
        assert sum(cls.values()) == len(fails) and set(cls) <= {
            "syntactic",
            "semantic_type",
            "unsolved_goals",
            "timeout",
            "sorry_forbidden",
            "context_overflow",
        }, cls
        stops = Counter(r["stop_reason"] for r in fails)
        fact(f"{p}.fail.stop_repetition", stops.get("repetition", 0))
        fact(f"{p}.fail.stop_budget", stops.get("budget", 0))
        fact(f"{p}.searched", sum(r["searches"] > 0 for r in rs))
        fact(f"{p}.mean_searches", round(sum(r["searches"] for r in rs) / n, 2))
        fact(f"{p}.search_hits_dropped", sum(r["dropped"] for r in rs))
        fact(f"{p}.input_tokens", sum(r["tin"] for r in rs))
        fact(f"{p}.output_tokens", sum(r["tout"] for r in rs))
        issues = Counter(normalize_issue(r["issue"]) for r in ok if r["haiku"] is False)
        for i in [*ISSUES, "unparsed"]:
            fact(f"{p}.issue.{i}", issues.get(i, 0))
        checked = [r for r in ok if r["flags"] is not None]
        fact(f"{p}.flags.checked", len(checked))
        fact(f"{p}.flags.trivial", sum(r["flags"]["trivial_tactic"] is not None for r in checked))
        fact(f"{p}.flags.vacuous", sum(r["flags"]["vacuous_tactic"] is not None for r in checked))
        fact(
            f"{p}.flags.trivial_and_correct",
            sum(r["flags"]["trivial_tactic"] is not None and r["correct"] for r in checked),
        )
        fact(
            f"{p}.flags.trivial_and_correct_entities",
            sorted(
                {
                    r["entity_id"][:8]
                    for r in checked
                    if r["flags"]["trivial_tactic"] is not None and r["correct"]
                }
            ),
        )

    # paired comparisons (same 120 entities)
    def by(m: str, c: str, field: str) -> dict[str, bool]:
        return {r["entity_id"]: r[field] for r in rows if (r["model"], r["condition"]) == (m, c)}

    pairs = [
        ("H1", "deepseek", "S1", "S0"),
        ("H5", "deepseek", "S2a", "S1"),
        ("H5", "deepseek", "S2b", "S1"),
        ("H5", "deepseek", "S2b", "S2a"),
        ("H2", "deepseek", "S3b", "S2b"),
        ("H1", "goedel", "S1", "S0"),
        ("H5", "goedel", "S2a", "S1"),
        ("H2", "goedel", "S3a", "S2a"),
    ]
    for h, m, a, b in pairs:
        for field, tag in (("correct", "32"), ("correct8", "8")):
            if b == "S0":
                xa = by(m, a, field)
                first = {
                    r["entity_id"]: r["first_ok"] == 1
                    for r in rows
                    if (r["model"], r["condition"]) == (m, a)
                }
                xb = {k: v and first[k] for k, v in xa.items()}
            else:
                xa, xb = by(m, a, field), by(m, b, field)
            w, lo, pv = paired(xa, xb)
            fact(
                f"e1.paired.{m}.{a}_vs_{b}.{tag}",
                {
                    "hyp": h,
                    "a": sum(xa.values()),
                    "b": sum(xb.values()),
                    "wins": w,
                    "losses": lo,
                    "p": round(pv, 6),
                },
            )
    for m in ("deepseek", "goedel"):
        rs = [r for r in rows if r["model"] == m and r["compiles"]]
        fact(f"e1.{m}.compiled_outputs", len(rs))
    # S3 variant choice (Ch. 5): Haiku verdicts and compilation of S2a vs S2b, before the critic
    hk = {c: by("deepseek", c, "haiku") for c in ("S2a", "S2b")}
    fact(
        "e1.deepseek.S2a_vs_S2b.haiku_paired",
        {
            "S2a_only": sum(bool(hk["S2a"][e]) and not hk["S2b"][e] for e in hk["S2a"]),
            "S2b_only": sum(bool(hk["S2b"][e]) and not hk["S2a"][e] for e in hk["S2a"]),
        },
    )
    d = EXP / "E1/runs"
    for c in DS_CONDS:
        us = [u for g in read_jsonl(d / f"gen_deepseek_{c}.jsonl") for u in usages(g)]
        assert sum(u["input_tokens"] for u in us) == FACT[f"e1.deepseek.{c}.input_tokens"], c
        fact(f"e1.deepseek.{c}.cost_list_usd", round(list_cost(us), 2), "list, all input uncached")
        fact(f"e1.deepseek.{c}.cost_usd", round(ds_cost(us, "nov26"), 2), "at the billed rates")


def fact_get(key: str) -> Any:
    return FACT[key]


# ---------------------------------------------------------------------------- E2 -------


def compute_e2() -> None:
    ids = (ROOT / "data/e2_ids.txt").read_text().split()
    runs = {r["problem_id"]: r for r in read_jsonl(EXP / "E2/runs/runs_deepseek.jsonl")}
    assert set(runs) == set(ids)
    with LEADERBOARD.open(encoding="utf-8", newline="") as f:
        lb = {r["problem_id"]: r for r in csv.DictReader(f) if r["problem_id"] in ids}
    for pid in ids:
        assert lb[pid]["passed"] == "true" and float(lb[pid]["cost_usd"]) <= 0.12, pid
    tasks = []
    for pid in ids:
        r, b = runs[pid], lb[pid]
        tin, tout = attempts_tokens(r["attempts"])
        assert abs(tokens_cost(tin, tout) - r["cost_usd"]) < 1e-3, pid
        i, c, o = int(b["input_tokens"]), int(b["cached_read_tokens"]), int(b["output_tokens"])
        rate = DS_RATES["billed"]
        tasks.append(
            {
                "task": pid,
                "verdict": r["verdict"],
                "stop": r["stop_reason"],
                "attempts": len(r["attempts"]),
                "searches": sum(len(a["searches"]) for a in r["attempts"]),
                "cost_list": r["cost_usd"],
                "cost": ds_cost(usages(r), "nov26"),
                "lb_passed": b["passed"] == "true",
                "lb_cost": float(b["cost_usd"]),
                "lb_cost_billed": ((i - c) * rate["miss"] + c * rate["hit"] + o * rate["out"])
                / 1e6,
                "lb_turns": int(b["turns"]),
                "lb_end": b["end_reason"],
            }
        )
    fact("e2.tasks", tasks)
    fact("e2.solved", sum(t["verdict"] == "accepted" for t in tasks))
    fact("e2.n", len(tasks))
    fact("e2.cost_usd", round(sum(t["cost"] for t in tasks), 2), "at the billed rates")
    fact("e2.cost_list_usd", round(sum(t["cost_list"] for t in tasks), 2), "as logged")
    fact("e2.lb_solved", sum(t["lb_passed"] for t in tasks))
    fact(
        "e2.lb_cost_usd",
        round(sum(t["lb_cost"] for t in tasks), 2),
        "as published: (input - cached) x $0.30 + cached x $0.006 + output x $1.20 per 1M, checked per task",
    )
    for t in tasks:
        b = lb[t["task"]]
        i, c, o = int(b["input_tokens"]), int(b["cached_read_tokens"]), int(b["output_tokens"])
        assert abs((i - c) * 0.30 + c * 0.006 + o * 1.20 - 1e6 * t["lb_cost"]) / 1e6 < 6e-4, t[
            "task"
        ]
    fact(
        "e2.lb_cost_billed_usd",
        round(sum(t["lb_cost_billed"] for t in tasks), 2),
        "leaderboard tokens, with their logged cache reads, at the rates billed to this work",
    )
    bugs = [r for p in sorted((EXP / "E2/runs").glob("bug_*.jsonl")) for r in read_jsonl(p)]
    fact("e2.bug_rows", len(bugs))
    # priced from tokens: one discarded row logged cost_usd 0 for two calls
    fact("e2.bug_cost_usd", round(ds_cost((u for r in bugs for u in usages(r)), "nov26"), 4))


# ---------------------------------------------------------------------------- E3 -------


def e3_data() -> dict[str, Any]:
    d = EXP / "E3/runs"
    ents = {r["entity_id"]: r for r in read_jsonl(e3.ENTITIES)}
    ids = (ROOT / "data/e3_ids.txt").read_text().split()
    assert ids == list(ents), "entity order differs from the frozen id list"
    st = {r["entity_id"]: r for r in read_jsonl(d / "statements_deepseek.jsonl")}
    c32 = {r["entity_id"]: r for r in read_jsonl(d / "critic_32b_statements.jsonl")}
    c8 = {r["entity_id"]: r for r in read_jsonl(d / "critic_8b_bf16_statements.jsonl")}
    bt = {r["entity_id"]: r for r in read_jsonl(d / "backtrans_statements.jsonl")}
    gap = {r["entity_id"]: r for r in read_jsonl(d / "mathlib_gap.jsonl")}
    fl = {r["entity_id"]: r for r in read_jsonl(d / "flags.jsonl")}
    proofs = {r["entity_id"]: r for r in read_jsonl(d / "proofs_deepseek.jsonl")}
    correct, chain = e3.statement_correctness("critic_32b")
    correct8, chain8 = e3.statement_correctness("critic_8b_bf16")
    return dict(
        ents=ents,
        st=st,
        c32=c32,
        c8=c8,
        bt=bt,
        gap=gap,
        fl=fl,
        proofs=proofs,
        correct=correct,
        chain=chain,
        correct8=correct8,
        chain8=chain8,
        main=e3.proof_outcomes("proofs_assembled_main.jsonl"),
        fin=e3.proof_outcomes(),
        finish=read_jsonl(d / "proofs_finish.jsonl"),
        stagea=read_jsonl(d / "stageA_llm.jsonl"),
    )


def compute_e3(D: dict[str, Any]) -> None:
    ents, st, c32, c8, bt = D["ents"], D["st"], D["c32"], D["c8"], D["bt"]
    correct, chain = D["correct"], D["chain"]
    fact("e3.n", len(ents))

    def ok32(e: str) -> bool | None:
        return c32[e]["critic_ok"] if e in c32 else None

    for r in st.values():  # logged statement costs are priced with all input uncached
        assert abs(tokens_cost(*attempts_tokens(r["attempts"])) - r["cost_usd"]) <= 5e-6, r[
            "entity_id"
        ]  # logged rounded to 1e-5
    # independent recomputation of Correct, against e3.statement_correctness
    for e in ents:
        mine = st[e]["status"] == "success" and bool(ok32(e)) and bool(bt[e]["backtrans_ok"])
        assert mine == correct[e], e

    groups: dict[str, Callable[[dict[str, Any]], str]] = {
        "doc": lambda x: x["doc_id"],
        "source": lambda x: "UnB" if x["doc_id"].startswith("unb") else "arXiv",
        "type": lambda x: "definition" if x["type"] == "definition" else "result",
        "kind": lambda x: x["type"],
        "stratum": lambda x: stratum(x["depth"]),
        "area": lambda x: x["area"],
        "gap": lambda x: D["gap"][x["entity_id"]]["mathlib_gap"],
        "provenance": lambda x: "cited" if is_cited(x) else "original",
        "proof": lambda x: "with proof" if x["proof_tex"] else "without proof",
    }
    for gname, gf in groups.items():
        values = sorted({gf(x) for x in ents.values()})
        for v in values:
            ids = [e for e, x in ents.items() if gf(x) == v]
            p = f"e3.by_{gname}.{v}"
            fact(f"{p}.n", len(ids))
            fact(f"{p}.compiles", sum(st[e]["status"] == "success" for e in ids))
            fact(f"{p}.csr_at_1", sum(first_ok(st[e]) == 1 for e in ids))
            fact(f"{p}.critic32_ok", sum(bool(ok32(e)) for e in ids))
            fact(f"{p}.critic32_no_verdict", sum(ok32(e) is None for e in ids))
            fact(f"{p}.haiku_ok", sum(bool(bt[e]["backtrans_ok"]) for e in ids))
            k = fact(f"{p}.correct", sum(correct[e] for e in ids))
            lo, hi = wilson(k, len(ids))
            fact(f"{p}.correct_ci95", [round(100 * lo, 1), round(100 * hi, 1)])
            fact(f"{p}.correct8", sum(D["correct8"][e] for e in ids))
            fact(f"{p}.chain_correct", sum(chain[e] for e in ids))
            withv = [e for e in ids if ok32(e) is not None]
            fact(f"{p}.correct_given_verdict", f"{sum(correct[e] for e in withv)}/{len(withv)}")
            fact(
                f"{p}.statement_cost_usd",
                round(ds_cost((u for e in ids for u in usages(st[e])), "nov27_29"), 2),
            )
    all_ids = list(ents)
    for N in (1, 2, 4, 8):
        fact(f"e3.csr_at_{N}", sum((first_ok(st[e]) or 99) <= N for e in all_ids))
        fact(
            f"e3.correct_at_{N}", sum(correct[e] and (first_ok(st[e]) or 99) <= N for e in all_ids)
        )
    fact("e3.compiles", sum(st[e]["status"] == "success" for e in all_ids))
    k = fact("e3.correct", sum(correct.values()))
    lo, hi = wilson(k, len(all_ids))
    fact("e3.correct_ci95", [round(100 * lo, 1), round(100 * hi, 1)])
    fact("e3.chain_correct", sum(chain.values()))
    fact("e3.chain_correct_entities", sorted(e for e in all_ids if chain[e]))
    fact("e3.correct8", sum(D["correct8"].values()))
    fact("e3.chain_correct8", sum(D["chain8"].values()))
    fact("e3.critic32_no_verdict", sum(ok32(e) is None for e in all_ids))
    fact("e3.critic8_no_verdict", sum(c8[e]["critic_ok"] is None for e in all_ids))
    fact("e3.haiku_no_verdict", sum(bt[e]["backtrans_ok"] is None for e in all_ids))

    def statement_depth(e: str, memo: dict[str, int] = {}) -> int:  # noqa: B006
        if e not in memo:
            memo[e] = max((statement_depth(d) + 1 for d in ents[e]["statement_deps"]), default=0)
        return memo[e]

    fact(
        "e3.deeper_stratum_than_statement_deps",
        sum(stratum(ents[e]["depth"]) != stratum(statement_depth(e)) for e in all_ids),
        "entities whose depth stratum (statement and proof dependencies) is above the one of "
        "their statement dependencies alone",
    )
    fact(
        "e3.mats",
        round(
            sum(len(st[e]["attempts"]) for e in all_ids if st[e]["status"] == "success")
            / sum(st[e]["status"] == "success" for e in all_ids),
            2,
        ),
    )
    issues = Counter(
        normalize_issue(bt[e]["backtrans_issue"]) for e in all_ids if bt[e]["backtrans_ok"] is False
    )
    for i in [*ISSUES, "unparsed"]:
        fact(f"e3.issue.{i}", issues.get(i, 0))

    # Stage A
    sa = D["stagea"]
    tin = sum(r["usage"].get("input_tokens", 0) for r in sa)
    tout = sum(r["usage"].get("output_tokens", 0) for r in sa)
    fact("e3.stage_a.llm_calls", len(sa))
    fact(
        "e3.stage_a.cost_usd",
        round(ds_cost((r["usage"] for r in sa), "nov27_29"), 2),
        f"at the billed rates; {tin:,} input / {tout:,} output tokens",
    )
    fact(
        "e3.stage_a.cost_logged_cached_usd",
        round(sum(r["cost_usd"] for r in sa), 2),
        "as logged, with DeepSeek's cached-input price",
    )
    assert (
        abs(
            round(cache_priced(r["usage"] for r in sa), 2)
            - FACT["e3.stage_a.cost_logged_cached_usd"]
        )
        < 0.006
    )
    for src, lab in (("unb", "UnB"), ("arx", "arXiv")):
        rs = [x for x in ents.values() if x["entity_id"].startswith(src)]
        fact(f"e3.stage_a.{lab}.entities", len(rs))
        fact(
            f"e3.stage_a.{lab}.page_found", sum(x["provenance"].get("page") is not None for x in rs)
        )
        fact(
            f"e3.stage_a.{lab}.llm_answer_ok",
            sum(bool(x["provenance"].get("llm_answer_ok")) for x in rs),
        )
        fact(
            f"e3.stage_a.{lab}.statement_cut",
            sum(x["provenance"].get("statement_cut") is True for x in rs),
            "UnB only: the statement was cut from the page text",
        )
    for d in DOCS:
        rs = [x for x in ents.values() if x["doc_id"] == d]
        p = f"e3.doc.{d}"
        fact(
            f"{p}.kinds",
            {
                k: sum(x["type"] == k for x in rs)
                for k in ("definition", "lemma", "proposition", "theorem", "corollary")
            },
        )
        fact(f"{p}.proofs", sum(bool(x["proof_tex"]) for x in rs))
        fact(f"{p}.deps_per_entity", round(sum(len(x["depends_on"]) for x in rs) / len(rs), 1))
        fact(f"{p}.max_depth", max(x["depth"] for x in rs))
        fact(f"{p}.cited", sum(is_cited(x) for x in rs))
        fact(f"{p}.gap", dict(Counter(D["gap"][x["entity_id"]]["mathlib_gap"] for x in rs)))
        fact(f"{p}.area", rs[0]["area"])
    for r in D["gap"].values():
        assert abs(list_cost(usages(r)) - r["cost_usd"]) < 1e-3, r["entity_id"]
    fact(
        "e3.gap_cost_usd",
        round(ds_cost((u for r in D["gap"].values() for u in usages(r)), "nov27_29"), 2),
    )
    fact(
        "e3.statement_cost_usd",
        round(ds_cost((u for r in st.values() for u in usages(r)), "nov27_29"), 2),
    )
    fact("e3.statement_cost_list_usd", round(sum(r["cost_usd"] for r in st.values()), 2))
    bt_tokens = judge_tokens(bt.values(), "backtrans_usage")
    fact("e3.haiku_cost_usd", round(tokens_cost(*bt_tokens, HAIKU_PRICE), 2))

    # flags
    fl = D["fl"]
    checked = [
        r
        for r in fl.values()
        if r["trivial_tactic"] is not None
        or r["vacuous_tactic"] is not None
        or ents[r["entity_id"]]["type"] != "definition"
    ]
    fact("e3.flags.result_statements_checked", len(checked))
    fact("e3.flags.trivial", sum(r["trivial_tactic"] is not None for r in fl.values()))
    fact("e3.flags.vacuous", sum(r["vacuous_tactic"] is not None for r in fl.values()))
    with_proof = [r for r in fl.values() if r["axiom_flag"] is not None]
    fact("e3.flags.proofs_checked", len(with_proof))
    fact("e3.flags.axiom_flag", sum(bool(r["axiom_flag"]) for r in with_proof))
    for k in ("stmt_dep_ref_rate", "dep_ref_rate"):
        xs = [r[k] for r in fl.values() if r[k] is not None]
        fact(f"e3.flags.{k}", round(sum(xs) / len(xs), 2))
        fact(f"e3.flags.{k}_n", len(xs))
        for d in DOCS:
            ys = [r[k] for r in fl.values() if r[k] is not None and doc_of(r["entity_id"]) == d]
            fact(f"e3.flags.{k}.{d}", round(sum(ys) / len(ys), 2) if ys else None)

    # proofs
    main, fin, proofs = D["main"], D["fin"], D["proofs"]
    assert set(main) == set(proofs) == set(fin)
    fact("e3.proofs.n", len(proofs))
    fact("e3.proofs.with_assembled_proof", sum(1 for r in proofs.values() if r.get("final")))
    fact("e3.proofs.no_assembled_proof", sorted(e for e, r in proofs.items() if not r.get("final")))
    for tag, res in (("main", main), ("finish", fin)):
        for d in [*DOCS, "all"]:
            ids = [e for e in res if d == "all" or doc_of(e) == d]
            cnt = Counter(res[e] for e in ids)
            assert set(cnt) <= set(OUTCOMES), cnt
            for o in OUTCOMES:
                fact(f"e3.proofs.{tag}.{d}.{o}", cnt.get(o, 0))
            fact(f"e3.proofs.{tag}.{d}.n", len(ids))
        fs = [e for e in res if res[e] == "full_success"]
        fact(f"e3.proofs.{tag}.full_success_entities", sorted(fs))
        fact(f"e3.proofs.{tag}.faithful_full_success", sum(correct[e] for e in fs))
        fact(f"e3.proofs.{tag}.faithful_full_success_8b", sum(D["correct8"][e] for e in fs))
        fact(
            f"e3.proofs.{tag}.full_success_statement_verdicts",
            {
                e: {
                    "critic32": ok32(e),
                    "critic8": c8[e]["critic_ok"],
                    "haiku": bt[e]["backtrans_ok"],
                }
                for e in fs
            },
        )
    for r in [*proofs.values(), *D["finish"]]:
        assert abs(list_cost(usages(r)) - r["cost_usd"]) < 1e-3, r["entity_id"]
    for d in DOCS:
        ids = [e for e in proofs if doc_of(e) == d]
        fact(
            f"e3.proofs.cost.{d}",
            round(ds_cost((u for e in ids for u in usages(proofs[e])), "nov27_29"), 2),
        )
        fact(
            f"e3.proofs.cost_list.{d}",
            round(sum(proofs[e]["cost_usd"] for e in ids), 2),
            "as logged",
        )
    fact(
        "e3.proofs.cost_usd",
        round(ds_cost((u for r in proofs.values() for u in usages(r)), "nov27_29"), 2),
    )
    fact(
        "e3.proofs.finish.cost_usd",
        round(ds_cost((u for r in D["finish"] for u in usages(r)), "nov27_29"), 2),
    )
    fact("e3.proofs.finish.goals", len(D["finish"]))
    fact("e3.proofs.finish.goals_proved", sum(r["status"] == "success" for r in D["finish"]))
    fact("e3.proofs.finish.entities", len({r["entity_id"] for r in D["finish"]}))
    # subgoals of the main run
    sk = [r for r in proofs.values() if r.get("skeleton")]
    fact("e3.proofs.skeleton_compiled", sum(r["skeleton"]["status"] == "success" for r in sk))
    ok = [r for r in sk if r["skeleton"]["status"] == "success"]
    attempted = sum(len(r["goals"]) for r in ok)
    proved = sum(r["goals_solved"] for r in ok)
    skipped = sum(r.get("goals_skipped_budget", 0) for r in ok)
    unextr = sum(r.get("goals_unextracted", 0) for r in ok)
    fact("e3.goals.total", attempted + skipped + unextr)
    fact("e3.goals.attempted", attempted)
    fact("e3.goals.proved", proved)
    fact("e3.goals.skipped_by_entity_cap", skipped)
    fact("e3.goals.not_extractable", unextr)
    fact(
        "e3.goals.entities_with_skipped_goals",
        sum(r.get("goals_skipped_budget", 0) > 0 for r in ok),
    )
    # The goal checker requires the goal's text verbatim, which a proof can satisfy while
    # redefining the names in it (e.g. with `local notation`); list such escape hatches.
    hatch = re.compile(r"\b(notation|macro|sorry|admit|axiom)\b")
    solved = [(r["entity_id"], g) for r in ok for g in r["goals"] if g["status"] == "success"]
    solved += [(g["entity_id"], g) for g in D["finish"] if g["status"] == "success"]
    fact("e3.goals.solved_total", len(solved), "main run and finish pass")
    fact(
        "e3.goals.solved_with_escape_hatch",
        sorted({e for e, g in solved if hatch.search(g["code"])}),
        "proved subgoals whose code contains notation/macro/sorry/admit/axiom; "
        "thm_B goal 2 redefines the goal's names with a local notation",
    )
    glue = [
        r["entity_id"]
        for r in ok
        if r["goals_solved"] == len(r["goals"])
        and not r.get("goals_skipped_budget")
        and not r.get("goals_unextracted")
        and main[r["entity_id"]] == "partial_structural"
    ]
    fact("e3.goals.all_goals_proved_but_assembly_failed", sorted(glue))
    fact(
        "e3.proofs.skeleton_cost_mean_usd",
        round(ds_cost((u for r in sk for u in usages(r["skeleton"])), "nov27_29") / len(sk), 4),
    )

    # chains and failure propagation
    def propagation(res: dict[str, str], tag: str) -> None:
        proved = {e for e, o in res.items() if o in ("full_success", "dependency_compromised")}
        groups: dict[str, list[str]] = {"all_deps_proved": [], "some_dep_unproved": []}
        for e in res:
            rdeps = [
                x for x in ents[e]["depends_on"] if x in ents and ents[x]["type"] != "definition"
            ]
            if not rdeps:
                continue
            groups[
                "all_deps_proved" if all(x in proved for x in rdeps) else "some_dep_unproved"
            ].append(e)
        for g, ids in groups.items():
            fact(f"e3.propagation.{tag}.{g}.n", len(ids))
            fact(f"e3.propagation.{tag}.{g}.proved", sum(e in proved for e in ids))
        nodep = [
            e
            for e in res
            if not [
                x for x in ents[e]["depends_on"] if x in ents and ents[x]["type"] != "definition"
            ]
        ]
        fact(f"e3.propagation.{tag}.no_result_deps.n", len(nodep))
        fact(f"e3.propagation.{tag}.no_result_deps.proved", sum(e in proved for e in nodep))

    propagation(main, "skeleton")
    NOTE["e3.propagation.skeleton.all_deps_proved.n"] = (
        "proof entities with at least one result (non-definition) dependency in depends_on; "
        "proved = Full Success or Dependency-Compromised; a dependency is proved under the same run; "
        "a result dependency without an informal proof is never proved (it stays a sorry stub)"
    )
    D["propagation"] = propagation


# ---------------------------------------------------------------------------- E4 -------


def compute_e4(D3: dict[str, Any]) -> None:
    sub = e4.subset()
    fact("e4.n", len(sub))
    ents = D3["ents"]
    assert sub == [e for e, x in ents.items() if x["depth"] > 0 and x["proof_tex"]]
    verdicts = e4.statement_verdicts("critic_32b")
    runs = {"full": [D3["st"][e] for e in sub]}
    for c in e4.CONDITIONS:
        runs[c] = read_jsonl(EXP / f"E4/runs/statements_{c}_deepseek.jsonl")
        assert sorted(r["entity_id"] for r in runs[c]) == sorted(sub)
        for r in runs[c]:
            assert abs(tokens_cost(*attempts_tokens(r["attempts"])) - r["cost_usd"]) <= 5e-6, r[
                "entity_id"
            ]  # logged rounded to 1e-5
    corr: dict[str, dict[str, bool]] = {}
    for c, rs in runs.items():
        p = f"e4.{c}"
        get = lambda r, k: e4.verdict(verdicts, r, k)  # noqa: E731
        fact(f"{p}.compiles", sum(r["status"] == "success" for r in rs))
        fact(f"{p}.csr_at_1", sum(first_ok(r) == 1 for r in rs))
        fact(f"{p}.critic32_ok", sum(bool(get(r, "critic_ok")) for r in rs))
        fact(
            f"{p}.critic32_no_verdict",
            sum(r["status"] == "success" and get(r, "critic_ok") is None for r in rs),
        )
        fact(f"{p}.haiku_ok", sum(bool(get(r, "backtrans_ok")) for r in rs))
        corr[c] = {
            r["entity_id"]: bool(get(r, "critic_ok")) and bool(get(r, "backtrans_ok")) for r in rs
        }
        k = fact(f"{p}.correct", sum(corr[c].values()))
        lo, hi = wilson(k, len(rs))
        fact(f"{p}.correct_ci95", [round(100 * lo, 1), round(100 * hi, 1)])
        fact(f"{p}.cost_usd", round(ds_cost((u for r in rs for u in usages(r)), "nov27_29"), 2))
        fact(f"{p}.cost_list_usd", round(sum(r["cost_usd"] for r in rs), 2), "as logged")
        if c != "full":
            w, lo_, pv = paired(corr[c], corr["full"])
            fact(f"{p}.vs_full", {"wins": w, "losses": lo_, "p": round(pv, 6)})
            hk = {r["entity_id"]: bool(get(r, "backtrans_ok")) for r in rs}
            hf = {r["entity_id"]: bool(get(r, "backtrans_ok")) for r in runs["full"]}
            w, lo_, pv = paired(hk, hf)
            fact(f"{p}.haiku_vs_full", {"wins": w, "losses": lo_, "p": round(pv, 6)})
            ck = {r["entity_id"]: bool(get(r, "critic_ok")) for r in rs}
            cf = {r["entity_id"]: bool(get(r, "critic_ok")) for r in runs["full"]}
            w, lo_, pv = paired(ck, cf)
            fact(f"{p}.critic32_vs_full", {"wins": w, "losses": lo_, "p": round(pv, 6)})
            f1 = {r["entity_id"]: first_ok(r) == 1 for r in rs}
            ff = {r["entity_id"]: first_ok(r) == 1 for r in runs["full"]}
            w, lo_, pv = paired(f1, ff)
            fact(f"{p}.csr_at_1_vs_full", {"wins": w, "losses": lo_, "p": round(pv, 6)})
    for N in (1, 2, 4, 8):
        csr = sum((first_ok(r) or 99) <= N for r in runs["full"])
        if N == 1:
            assert csr == FACT["e4.full.csr_at_1"]
        else:
            fact(f"e4.full.csr_at_{N}", csr)
        fact(
            f"e4.full.correct_at_{N}",
            sum(corr["full"][r["entity_id"]] and (first_ok(r) or 99) <= N for r in runs["full"]),
        )
    ab = [r for c in e4.CONDITIONS for r in runs[c]]
    fact(
        "e4.haiku_cost_usd",
        round(
            tokens_cost(
                *judge_tokens(
                    read_jsonl(EXP / "E4/runs/backtrans_statements.jsonl"), "backtrans_usage"
                ),
                HAIKU_PRICE,
            ),
            2,
        ),
    )
    x = [bool(e4.verdict(verdicts, r, "critic_ok")) for r in ab]
    y = [bool(e4.verdict(verdicts, r, "backtrans_ok")) for r in ab]
    agree, n, kap = agreement(x, y)
    fact("e4.kappa_32b_haiku", {"agree": agree, "n": n, "kappa": round(kap, 2)})

    # proofs: skeleton (E3 main) vs whole proof
    skel, wp = e4.proof_outcomes()
    assert skel == D3["main"]
    wp_raw = {
        r["entity_id"]: r for r in read_jsonl(EXP / "E4/runs/proofs_wholeproof_deepseek.jsonl")
    }
    fact("e4.wholeproof.raw_outcomes", dict(Counter(wp.values())))
    wpm = {e: map_outcome(o) for e, o in wp.items()}
    for label, keep in (("subset", set(sub)), ("all", set(skel))):
        for name, res in (("skeleton", skel), ("wholeproof", wpm)):
            ids = [e for e in res if e in keep]
            cnt = Counter(res[e] for e in ids)
            assert set(cnt) <= set(OUTCOMES), cnt
            for o in OUTCOMES:
                fact(f"e4.proofs.{label}.{name}.{o}", cnt.get(o, 0))
            fact(f"e4.proofs.{label}.{name}.n", len(ids))
            src = D3["proofs"] if name == "skeleton" else wp_raw
            cost = ds_cost((u for e in ids for u in usages(src[e])), "nov27_29")
            fact(f"e4.proofs.{label}.{name}.cost_usd", round(cost, 2))
            fact(
                f"e4.proofs.{label}.{name}.cost_list_usd",
                round(sum(src[e]["cost_usd"] for e in ids), 2),
                "as logged",
            )
        a = {e: skel[e] in ("full_success", "dependency_compromised") for e in keep}
        b = {e: wpm[e] in ("full_success", "dependency_compromised") for e in keep}
        fact(
            f"e4.proofs.{label}.paired",
            {
                "both": sum(a[e] and b[e] for e in keep),
                "skeleton_only": sum(a[e] and not b[e] for e in keep),
                "wholeproof_only": sum(b[e] and not a[e] for e in keep),
                "p": round(
                    mcnemar(
                        sum(a[e] and not b[e] for e in keep), sum(b[e] and not a[e] for e in keep)
                    ),
                    6,
                ),
            },
        )
    for src in ("unb", "arx"):
        ids = [e for e in skel if e.startswith(src)]
        fact(
            f"e4.proofs.by_source.{'UnB' if src == 'unb' else 'arXiv'}",
            {
                "n": len(ids),
                "skeleton_full_success": sum(skel[e] == "full_success" for e in ids),
                "skeleton_proved": sum(
                    skel[e] in ("full_success", "dependency_compromised") for e in ids
                ),
                "wholeproof_full_success": sum(wpm[e] == "full_success" for e in ids),
                "wholeproof_proved": sum(
                    wpm[e] in ("full_success", "dependency_compromised") for e in ids
                ),
            },
        )
    for d in DOCS:
        ids = [e for e in skel if doc_of(e) == d]
        fact(
            f"e4.proofs.by_doc.{d}",
            {
                "n": len(ids),
                "skeleton_proved": sum(
                    skel[e] in ("full_success", "dependency_compromised") for e in ids
                ),
                "wholeproof_proved": sum(
                    wpm[e] in ("full_success", "dependency_compromised") for e in ids
                ),
            },
        )
    for N in (1, 2, 4, 8):
        fact(
            f"e4.wholeproof.proved_at_{N}",
            sum(
                r["outcome"] == "proved" and len(r["proof"]["attempts"]) <= N
                for r in wp_raw.values()
            ),
        )
    for r in wp_raw.values():
        assert abs(list_cost(usages(r)) - r["cost_usd"]) < 1e-3, r["entity_id"]
    fact(
        "e4.wholeproof.mean_cost_usd",
        round(ds_cost((u for r in wp_raw.values() for u in usages(r)), "nov27_29") / len(wp_raw), 3),
    )
    fact(
        "e4.wholeproof.mean_cost_list_usd",
        round(sum(r["cost_usd"] for r in wp_raw.values()) / len(wp_raw), 3),
        "as logged: the unit of the E3 per-entity cap of $0.12",
    )
    stop = read_jsonl(EXP / "E4/runs/budget_stop_wholeproof.jsonl")
    fact("e4.wholeproof.budget_stop_rows", len(stop))
    D3["propagation"](wp, "wholeproof")


# -------------------------------------------------------------------------- judges -----


def compute_judges(e1rows: list[dict[str, Any]], D3: dict[str, Any]) -> None:
    ok = [r for r in e1rows if r["compiles"]]
    pairs = {
        "32b_haiku": ("c32", "haiku"),
        "8b_haiku": ("c8", "haiku"),
        "32b_8b": ("c32", "c8"),
    }
    for name, (a, b) in pairs.items():
        ag, n, k = agreement([bool(r[a]) for r in ok], [bool(r[b]) for r in ok])
        fact(f"judges.e1.{name}", {"agree": ag, "n": n, "kappa": round(k, 2)})
    ents = list(D3["ents"])
    v = {
        "c32": [bool(D3["c32"][e]["critic_ok"]) for e in ents],
        "c8": [bool(D3["c8"][e]["critic_ok"]) for e in ents],
        "haiku": [bool(D3["bt"][e]["backtrans_ok"]) for e in ents],
    }
    for name, (a, b) in pairs.items():
        ag, n, k = agreement(v[a], v[b])
        fact(f"judges.e3.{name}", {"agree": ag, "n": n, "kappa": round(k, 2)})
    fact("judges.e1.compiled", len(ok))
    fact("judges.e1.critic32_no_verdict", sum(r["c32"] is None for r in ok))
    fact("judges.e1.critic8_no_verdict", sum(r["c8"] is None for r in ok))
    fact("judges.e1.haiku_no_verdict", sum(r["haiku"] is None for r in ok))
    for tag, f in (
        ("e1", "E1/runs/critic_32b.jsonl"),
        ("e3", "E3/runs/critic_32b_statements.jsonl"),
    ):
        rs = read_jsonl(EXP / f)
        cap = [
            any(
                u.get("output_tokens", 0) >= 8192
                for u in (
                    r["critic_usage"]
                    if isinstance(r["critic_usage"], list)
                    else [r["critic_usage"]]
                )
            )
            for r in rs
        ]
        fact(f"judges.{tag}.critic32_answers", len(rs))
        fact(
            f"judges.{tag}.critic32_hit_token_cap", sum(cap), "an answer reached max_tokens = 8192"
        )
        fact(
            f"judges.{tag}.critic32_no_verdict_and_cap",
            sum(c and r["critic_ok"] is None for c, r in zip(cap, rs, strict=True)),
        )
        fact(
            f"judges.{tag}.critic32_with_cjk",
            sum(bool(re.search(r"[\u4e00-\u9fff]", r["critic_raw"] or "")) for r in rs),
            "raw answer contains Chinese characters",
        )
    # critic 32b acceptance with / without statement dependencies (E3)
    deps = [e for e in ents if D3["ents"][e]["statement_deps"]]
    nodeps = [e for e in ents if not D3["ents"][e]["statement_deps"]]
    fact(
        "judges.e3.critic32_ok_with_statement_deps",
        f"{sum(bool(D3['c32'][e]['critic_ok']) for e in deps)}/{len(deps)}",
    )
    fact(
        "judges.e3.critic32_ok_without_statement_deps",
        f"{sum(bool(D3['c32'][e]['critic_ok']) for e in nodeps)}/{len(nodeps)}",
    )
    fact(
        "judges.haiku_cost_e1_usd",
        round(
            tokens_cost(
                *judge_tokens(read_jsonl(EXP / "E1/runs/backtrans.jsonl"), "backtrans_usage"),
                HAIKU_PRICE,
            ),
            2,
        ),
    )


# ----------------------------------------------------------------------------- costs ---


def compute_costs() -> None:
    # the bill, from the platform's usage export
    billed = sum(
        (b["miss"] * DS_RATES[b["rates"]]["miss"] + b["hit"] * DS_RATES[b["rates"]]["hit"])
        / 1e6
        + b["out"] * DS_RATES[b["rates"]]["out"] / 1e6
        for b in DS_BILL.values()
    )
    assert abs(billed - DS_BILL_USD) < 1e-6, billed
    fact("costs.bill.usd", round(DS_BILL_USD, 2), "DeepSeek usage export, 2026-11-26..29")
    fact("costs.bill.requests", DS_BILL_REQUESTS)
    fact("costs.bill.tokens", sum(b["miss"] + b["hit"] + b["out"] for b in DS_BILL.values()))
    fact(
        "costs.bill.cache_hit_share",
        round(
            sum(b["hit"] for b in DS_BILL.values())
            / sum(b["miss"] + b["hit"] for b in DS_BILL.values()),
            3,
        ),
        "of billed input tokens",
    )
    logged = ds_logged()
    for g, us in logged.items():
        b = DS_BILL[g]
        fact(f"costs.{g}.hit_share_estimated", round(DS_HIT_SHARE[g], 3))
        fact(
            f"costs.{g}.unlogged_tokens",
            {
                "input": b["miss"] + b["hit"] - sum(u["input_tokens"] for u in us),
                "output": b["out"] - sum(u["output_tokens"] for u in us),
            },
            "billed minus logged",
        )
    logged_usd = sum(ds_cost(us, g) for g, us in logged.items())
    fact("costs.logged_usd", round(logged_usd, 2), "every logged DeepSeek call, at the billed rates")

    e3bug = [r for p in sorted((EXP / "E3/runs").glob("bug_*.jsonl")) for r in read_jsonl(p)]
    fact("costs.e3_bug_rows", len(e3bug))
    e3bug_usd = ds_cost((u for r in e3bug for u in usages(r)), "nov27_29")
    fact("costs.e3_bug_cost_usd", round(e3bug_usd, 2))
    items = [
        ("E0 smoke test (DeepSeek)", "e0.cost_usd"),
        ("E1 pilot (DeepSeek)", "pilot.cost_usd"),
        ("E1 DeepSeek S1", "e1.deepseek.S1.cost_usd"),
        ("E1 DeepSeek S2a", "e1.deepseek.S2a.cost_usd"),
        ("E1 DeepSeek S2b", "e1.deepseek.S2b.cost_usd"),
        ("E1 DeepSeek S3b", "e1.deepseek.S3b.cost_usd"),
        ("E2 AutoformBench", "e2.cost_usd"),
        ("E3 Stage A", "e3.stage_a.cost_usd"),
        ("E3 statements", "e3.statement_cost_usd"),
        ("E3 proofs, main run", "e3.proofs.cost_usd"),
        ("E3 proofs, finish pass", "e3.proofs.finish.cost_usd"),
        ("E3 Mathlib-gap tag", "e3.gap_cost_usd"),
        ("E4 no context file", "e4.no_context.cost_usd"),
        ("E4 no dependency bundle", "e4.no_bundle.cost_usd"),
        ("E4 whole proof", "e4.proofs.all.wholeproof.cost_usd"),
        ("Discarded rows (bugs, E2 and E3)", None),
        ("Calls missing from the logs (billed minus logged)", "unlogged"),
        ("Haiku judge, pilot", "pilot.haiku_cost_usd"),
        ("Haiku judge, E1", "judges.haiku_cost_e1_usd"),
        ("Haiku judge, E3", "e3.haiku_cost_usd"),
        ("Haiku judge, E4", "e4.haiku_cost_usd"),
    ]
    bug = round(FACT["e2.bug_cost_usd"] + e3bug_usd, 2)
    # every item to the cent, so that the printed items add up to the printed totals
    rows = [(label, bug if k is None else 0.0 if k == "unlogged" else round(FACT[k], 2)) for label, k in items]
    logged_items = sum(v for label, v in rows if not label.startswith("Haiku"))
    # the items cover every logged call: their sum differs from the total only by rounding
    assert abs(logged_items - logged_usd) < 0.005 * len(rows), (logged_items, logged_usd)
    unlogged = round(round(DS_BILL_USD, 2) - logged_items, 2)
    fact("costs.unlogged_usd", unlogged, "billed minus the logged items")
    rows = [(label, unlogged if k == "unlogged" else v) for (label, k), (_, v) in zip(items, rows)]
    fact("costs.items", rows)
    ds = sum(v for label, v in rows if not label.startswith("Haiku"))
    hk = sum(v for label, v in rows if label.startswith("Haiku"))
    assert abs(ds - round(DS_BILL_USD, 2)) < 1e-9, ds
    fact("costs.deepseek_total_usd", round(ds, 2))
    fact("costs.haiku_total_usd", round(hk, 2))
    fact("costs.total_usd", round(ds + hk, 2))


# ---------------------------------------------------------------------------- checks ---


def check() -> None:
    """Compare the recomputed numbers with the experiments' exported reports."""
    errors: list[str] = []

    def eq(label: str, ours: Any, theirs: Any) -> None:
        if ours != theirs:
            errors.append(f"{label}: recomputed {ours!r} vs exported {theirs!r}")

    for judge, crit, corr in (
        ("32b", "critic32_ok", "correct"),
        ("8b_bf16", "critic8_ok", "correct8"),
    ):
        s = json.loads((EXP / f"E1/results/summary_{judge}.json").read_text())
        for m, c in RUNS:
            p, x = f"e1.{m}.{c}", s[f"{m}/{c}"]
            n = FACT[f"{p}.n"]
            eq(f"E1 {judge} {m}/{c} compiles", f"{FACT[p + '.compiles']}/{n}", x["compiles"])
            eq(f"E1 {judge} {m}/{c} compiles@1", f"{FACT[p + '.csr_at_1']}/{n}", x["compiles_at_1"])
            eq(f"E1 {judge} {m}/{c} critic", f"{FACT[p + '.' + crit]}/{n}", x["critic_ok"])
            eq(f"E1 {judge} {m}/{c} haiku", f"{FACT[p + '.haiku_ok']}/{n}", x["backtrans_ok"])
            eq(f"E1 {judge} {m}/{c} correct", f"{FACT[p + '.' + corr]}/{n}", x["correct"])
            if judge == "32b":
                for st in STRATA:
                    eq(
                        f"E1 {m}/{c} stratum {st}",
                        f"{FACT[f'{p}.stratum_{st}.correct']}/{FACT[f'{p}.stratum_{st}.n']}",
                        x["by_stratum"][st],
                    )
                eq(
                    f"E1 {m}/{c} defs",
                    f"{FACT[p + '.definitions.correct']}/60",
                    x["by_type"]["definition"],
                )
                eq(
                    f"E1 {m}/{c} thms",
                    f"{FACT[p + '.theorems.correct']}/60",
                    x["by_type"]["theorem"],
                )
                eq(
                    f"E1 {m}/{c} tokens",
                    (FACT[p + ".input_tokens"], FACT[p + ".output_tokens"]),
                    (x["prompt_tokens"], x["completion_tokens"]),
                )
                eq(f"E1 {m}/{c} dropped", FACT[p + ".search_hits_dropped"], x["search_dropped"])
        if judge == "32b":
            eq("E1 Haiku cost", FACT["judges.haiku_cost_e1_usd"], round(s["haiku_usd"], 2))

    # E2
    rep = (EXP / "E2/results/report.txt").read_text()
    m = re.search(r"solved (\d+)/(\d+), cost \$([\d.]+)", rep)
    assert m
    eq(
        "E2 solved",
        (FACT["e2.solved"], FACT["e2.n"], FACT["e2.cost_list_usd"]),
        (int(m.group(1)), int(m.group(2)), float(m.group(3))),
    )

    # E3
    for judge, corr, chainkey in (
        ("critic_32b", "e3.correct", "e3.chain_correct"),
        ("critic_8b_bf16", "e3.correct8", "e3.chain_correct8"),
    ):
        txt = (EXP / f"E3/results/judges_{judge}.txt").read_text()
        tot = re.search(r"^TOTAL (.*)$", txt, re.M)
        assert tot
        cols = tot.group(1).split()
        eq(f"E3 {judge} correct", FACT[corr], int(cols[5]))
        eq(f"E3 {judge} chain", FACT[chainkey], int(cols[7]))
        if judge == "critic_32b":
            eq(
                "E3 32b ok",
                FACT["e3.by_source.UnB.critic32_ok"] + FACT["e3.by_source.arXiv.critic32_ok"],
                int(cols[2]),
            )
            eq("E3 32b no verdict", FACT["e3.critic32_no_verdict"], int(cols[3]))
            eq(
                "E3 haiku ok",
                FACT["e3.by_source.UnB.haiku_ok"] + FACT["e3.by_source.arXiv.haiku_ok"],
                int(cols[4]),
            )
            k = re.search(r"critic_32b vs Haiku: agree (\d+)/(\d+), kappa ([\d.-]+)", txt)
            assert k
            j = FACT["judges.e3.32b_haiku"]
            eq(
                "E3 kappa 32b/Haiku",
                (j["agree"], j["n"], j["kappa"]),
                (int(k.group(1)), int(k.group(2)), float(k.group(3))),
            )
            eq("E3 FS main", len(FACT["e3.proofs.main.full_success_entities"]), int(cols[8]))
            eq("E3 FFS main", FACT["e3.proofs.main.faithful_full_success"], int(cols[9]))
            eq("E3 FS finish", len(FACT["e3.proofs.finish.full_success_entities"]), int(cols[10]))
    for tag in ("main", "finish"):
        txt = (EXP / f"E3/results/proofs_{tag}.txt").read_text()
        for d in DOCS:
            m = re.search(rf"^{re.escape(d)} (\d+) (\{{.*\}}) \$([\d.]+)$", txt, re.M)
            assert m, (tag, d)
            exported = eval(m.group(2))  # noqa: S307 -- our own report file, a dict literal
            ours = {
                o: FACT[f"e3.proofs.{tag}.{d}.{o}"]
                for o in OUTCOMES
                if FACT[f"e3.proofs.{tag}.{d}.{o}"]
            }
            eq(
                f"E3 proofs {tag} {d}",
                (FACT[f"e3.proofs.{tag}.{d}.n"], ours),
                (int(m.group(1)), exported),
            )
            eq(f"E3 proof cost {d}", FACT[f"e3.proofs.cost_list.{d}"], float(m.group(3)))
    txt = (EXP / "E3/results/statements.txt").read_text()
    for d in DOCS:
        m = re.search(
            rf"^{re.escape(d)}: (\d+)/(\d+) compile \((\d+) at attempt 1\), \$([\d.]+)$", txt, re.M
        )
        assert m, d
        eq(
            f"E3 statements {d}",
            (
                FACT[f"e3.by_doc.{d}.compiles"],
                FACT[f"e3.by_doc.{d}.n"],
                FACT[f"e3.by_doc.{d}.csr_at_1"],
            ),
            (int(m.group(1)), int(m.group(2)), int(m.group(3))),
        )
    eq(
        "E3 statements cost",
        FACT["e3.statement_cost_list_usd"],
        float(re.search(r"total \$([\d.]+)", txt).group(1)),
    )  # type: ignore[union-attr]
    txt = (EXP / "E3/results/stageA.txt").read_text()
    for d in DOCS:
        m = re.search(
            rf"^{re.escape(d)} (\d+) (\{{.*?\}}) proofs=(\d+) .* deps/entity=([\d.]+) max depth=(\d+)$",
            txt,
            re.M,
        )
        assert m, d
        eq(
            f"Stage A {d}",
            (
                FACT[f"e3.by_doc.{d}.n"],
                FACT[f"e3.doc.{d}.kinds"],
                FACT[f"e3.doc.{d}.proofs"],
                FACT[f"e3.doc.{d}.deps_per_entity"],
                FACT[f"e3.doc.{d}.max_depth"],
            ),
            (
                int(m.group(1)),
                eval(m.group(2)),
                int(m.group(3)),
                float(m.group(4)),
                int(m.group(5)),
            ),
        )  # noqa: S307
    m = re.search(r"LLM calls (\d+), \$([\d.]+)", txt)
    assert m
    eq(
        "Stage A calls / logged cost",
        (FACT["e3.stage_a.llm_calls"], FACT["e3.stage_a.cost_logged_cached_usd"]),
        (int(m.group(1)), round(float(m.group(2)), 2)),
    )
    txt = (EXP / "E3/results/flags.txt").read_text()
    m = re.search(
        r"^TOTAL (\d+) (\d+) (\d+) (\d+) (\d+) (\d+) ([\d.]+) \(n=(\d+)\) ([\d.]+) \(n=(\d+)\)$",
        txt,
        re.M,
    )
    assert m
    eq(
        "E3 flags",
        (
            FACT["e3.flags.trivial"],
            FACT["e3.flags.vacuous"],
            FACT["e3.flags.proofs_checked"],
            FACT["e3.flags.axiom_flag"],
            FACT["e3.flags.stmt_dep_ref_rate"],
            FACT["e3.flags.stmt_dep_ref_rate_n"],
            FACT["e3.flags.dep_ref_rate"],
            FACT["e3.flags.dep_ref_rate_n"],
        ),
        (
            int(m.group(2)),
            int(m.group(4)),
            int(m.group(5)),
            int(m.group(6)),
            float(m.group(7)),
            int(m.group(8)),
            float(m.group(9)),
            int(m.group(10)),
        ),
    )

    # E4
    txt = (EXP / "E4/results/report.txt").read_text()
    for c in ("full", *e4.CONDITIONS):
        m = re.search(
            rf"^{c}\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\S+)\s+\$([\d.]+)$",
            txt,
            re.M,
        )
        assert m, c
        p = f"e4.{c}"
        ours = (
            FACT["e4.n"],
            FACT[p + ".compiles"],
            FACT[p + ".csr_at_1"],
            FACT[p + ".critic32_ok"],
            FACT[p + ".haiku_ok"],
            FACT[p + ".correct"],
            FACT[p + ".cost_list_usd"],
        )
        eq(
            f"E4 {c}",
            ours,
            (
                int(m.group(1)),
                int(m.group(2)),
                int(m.group(3)),
                int(m.group(4)),
                int(m.group(5)),
                int(m.group(6)),
                float(m.group(9)),
            ),
        )
        if c != "full":
            v = FACT[p + ".vs_full"]
            eq(f"E4 {c} wins/losses", f"{v['wins']}/{v['losses']}", m.group(8))
    m = re.search(
        r"all \(162\): N=1: (\d+)/(\d+)\s+N=2: (\d+)/(\d+)\s+N=4: (\d+)/(\d+)\s+N=8: (\d+)/(\d+)",
        txt,
    )
    assert m
    eq(
        "E3 retry budget",
        tuple(int(g) for g in m.groups()),
        tuple(FACT[f"e3.{k}_at_{N}"] for N in (1, 2, 4, 8) for k in ("csr", "correct")),
    )
    m = re.search(r"proved@N: N=1: (\d+)\s+N=2: (\d+)\s+N=4: (\d+)\s+N=8: (\d+)", txt)
    assert m
    eq(
        "E4 proved@N",
        tuple(int(g) for g in m.groups()),
        tuple(FACT[f"e4.wholeproof.proved_at_{N}"] for N in (1, 2, 4, 8)),
    )
    m = re.search(r"all E3 proofs\s+wholeproof n=\s*(\d+) (\{.*\}) \$([\d.]+)", txt)
    assert m
    eq(
        "E4 whole-proof raw outcomes",
        (FACT["e4.wholeproof.raw_outcomes"], FACT["e4.proofs.all.wholeproof.cost_list_usd"]),
        (eval(m.group(2)), float(m.group(3))),
    )  # noqa: S307

    if errors:
        sys.exit("check failed:\n  " + "\n  ".join(errors))
    print("check: every recomputed number matches the exported reports")


# --------------------------------------------------------------------------- LaTeX -----


def tex(s: object) -> str:
    esc = {"&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#", "_": r"\_"}
    return "".join(esc.get(ch, ch) for ch in str(s))


def pct(k: int, n: int, digits: int = 1) -> str:
    return f"{100 * k / n:.{digits}f}"


def kn(k: int, n: int) -> str:
    """'k (p\\%)'."""
    return f"{k} ({pct(k, n)}\\%)"


def ci(key: str) -> str:
    lo, hi = FACT[key]
    return f"[{lo:.1f}, {hi:.1f}]"


def pval(p: float) -> str:
    """Exact p-value with three decimals."""
    return "$<$0.001" if p < 0.001 else f"{p:.3f}"


def ptext(p: float, sep: str = ", ") -> str:
    """`sep` + the McNemar p-value in text cells, or nothing when STATS is off."""
    if not STATS:
        return ""
    return sep + ("$p < 0.001$" if p < 0.001 else f"$p = {p:.3f}$")


def usd(x: float, digits: int = 2) -> str:
    return f"\\${x:.{digits}f}"


def write_table(
    name: str,
    colspec: str,
    header: list[str],
    rows: list[list[str] | str],
    size: str = r"\small",
    notes: str = "",
    sep: str = "",
    legend: str = "",
) -> None:
    if not STATS and STAT_COLUMNS & set(header):
        cols = colspec.split()
        assert len(cols) == len(header), name
        keep = [i for i, h in enumerate(header) if h not in STAT_COLUMNS]
        colspec = " ".join(cols[i] for i in keep)
        header = [header[i] for i in keep]
        rows = [r if isinstance(r, str) else [r[i] for i in keep] for r in rows]
    colspec = colspec.replace("X", r">{\raggedright\arraybackslash}X")
    lines = [
        "% Generated by codes/autoformalizer/scripts/thesis_results.py. Do not edit by hand.",
        size,
        *([f"\\setlength{{\\tabcolsep}}{{{sep}}}"] if sep else []),
        f"\\begin{{tabularx}}{{\\textwidth}}{{{colspec}}}",
        r"\toprule",
        " & ".join(header) + r" \\",
        r"\midrule",
    ]
    for r in rows:
        lines.append(r if isinstance(r, str) else " & ".join(r) + r" \\")
    lines += [r"\bottomrule", r"\end{tabularx}"]
    # thesis fixos/comandos.tex: \tablelegend (the abbreviations of the table) is printed,
    # \tablenote (the other notes) is not
    if legend:
        lines.append(r"\tablelegend{" + legend + "}")
    if notes:
        lines.append(r"\tablenote{" + notes + "}")
    TABLES.mkdir(parents=True, exist_ok=True)
    (TABLES / f"{name}.tex").write_text("\n".join(lines) + "\n")


def tables() -> None:
    # --- E1 main
    rows: list[list[str] | str] = []
    for m, c in RUNS:
        p = f"e1.{m}.{c}"
        if c == "S1":
            if m == "goedel":
                rows.append(r"\midrule")
            ncol = 10 if STATS else 9
            rows.append(f"\\multicolumn{{{ncol}}}{{l}}{{\\textit{{{MODEL_NAME[m]}}}}} \\\\")
        n = FACT[p + ".n"]
        rows.append(
            [
                c,
                str(FACT[p + ".csr_at_1"]),
                str(FACT[p + ".compiles"]),
                str(FACT[p + ".critic32_ok"]),
                str(FACT[p + ".critic32_no_verdict"]),
                str(FACT[p + ".haiku_ok"]),
                kn(FACT[p + ".correct"], n),
                ci(p + ".correct_ci95"),
                str(FACT[p + ".correct_at_1"]),
                usd(FACT[p + ".cost_usd"]) if m == "deepseek" else "---",
            ]
        )
    write_table(
        "e1_main",
        "l r r r r r r r r r",
        [
            "Cond.",
            "CSR@1",
            "CSR",
            "32B ok",
            "No verd.",
            "Haiku ok",
            "Correct",
            "95\\% CI",
            "Correct@1",
            "Cost",
        ],
        rows,
        size=r"\footnotesize",
        legend="CSR@1 and Correct@1 are the single-pass setting S0 (the first attempt of S1). 32B ok and "
        "Haiku ok count compiled outputs accepted by each judge; No verd.\\ counts compiled outputs for "
        "which CriticLean-32B gave no parseable verdict (not ok).",
        notes="Counts of 120 entities. Correct = compiles "
        "$\\wedge$ CriticLean-32B ok $\\wedge$ Haiku ok"
        + (", with a 95\\% Wilson interval in percent" if STATS else "")
        + ". Cost: at the rates billed (Table~\\ref{tab:costs}); Goedel ran on local GPUs.",
        sep="4pt",
    )
    # --- E1 strata / type / hard
    head = ["Subset", "n"] + [f"{'DS' if m == 'deepseek' else 'Goedel'} {c}" for m, c in RUNS]
    rows = []
    sel = [(f"Depth {s}", f"stratum_{s}") for s in STRATA] + [
        ("Definitions", "definitions"),
        ("Theorems", "theorems"),
        ("MA-Hard", "hard"),
    ]
    for label, k in sel:
        n = FACT[f"e1.deepseek.S1.{k}.n"]
        rows.append([label, str(n)] + [str(FACT[f"e1.{m}.{c}.{k}.correct"]) for m, c in RUNS])
        if label == "Depth 3+":
            rows.append(r"\midrule")
    write_table(
        "e1_strata",
        "l r " + "r " * len(RUNS),
        head,
        rows,
        size=r"\footnotesize",
    )
    # --- E1 paired
    rows = []
    for key, v32 in sorted(
        (k, v) for k, v in FACT.items() if k.startswith("e1.paired.") and k.endswith(".32")
    ):
        _, _, m, pair, _ = key.split(".")
        a, b = pair.split("_vs_")
        v8 = FACT[key[:-3] + ".8"]
        rows.append(
            [
                "DeepSeek" if m == "deepseek" else "Goedel",
                f"{a} vs {b}",
                v32["hyp"],
                f"{v32['a']} vs {v32['b']}",
                f"{v32['wins']}/{v32['losses']}",
                pval(v32["p"]),
                f"{v8['a']} vs {v8['b']}",
                f"{v8['wins']}/{v8['losses']}",
                pval(v8["p"]),
            ]
        )
    order = ["S1 vs S0", "S2a vs S1", "S2b vs S1", "S2b vs S2a", "S3b vs S2b", "S3a vs S2a"]
    rows.sort(key=lambda r: (r[0] != "DeepSeek", order.index(r[1])))
    write_table(
        "e1_paired",
        "l l l r r r r r r",
        [
            "Model",
            "Comparison",
            "Hyp.",
            "Correct (32B)",
            "W/L",
            "$p$",
            "Correct (8B)",
            "W/L",
            "$p$",
        ],
        rows,
        size=r"\footnotesize",
        legend="W/L: entities correct in the first condition only / in the second only."
        + (" $p$: exact two-sided McNemar test." if STATS else "")
        + " The 8B columns use CriticLean-8B (bf16) in place of the 32B judge.",
        notes="Paired on the same 120 entities. The 8B columns are a sensitivity check.",
    )
    # --- E1 failures
    rows = []
    cls = [
        "syntactic",
        "semantic_type",
        "unsolved_goals",
        "timeout",
        "sorry_forbidden",
        "context_overflow",
    ]
    for m, c in RUNS:
        p = f"e1.{m}.{c}"
        if c == "S1":
            if m == "goedel":
                rows.append(r"\midrule")
            rows.append(f"\\multicolumn{{10}}{{l}}{{\\textit{{{MODEL_NAME[m]}}}}} \\\\")
        n_fail = FACT[p + ".n"] - FACT[p + ".compiles"]
        rows.append(
            [c, str(n_fail)]
            + [str(FACT[f"{p}.fail.{k}"]) for k in cls]
            + [str(FACT[p + ".fail.stop_repetition"]), str(FACT[p + ".fail.stop_budget"])]
        )
    write_table(
        "e1_failures",
        "l r r r r r r r r r",
        [
            "Cond.",
            "Failed",
            "Synt.",
            "Sem.-type",
            "Unsolved",
            "Timeout",
            "Sorry",
            "Overflow",
            "Rep. stop",
            "Budget stop",
        ],
        rows,
        size=r"\footnotesize",
        sep="4pt",
    )
    # --- E1 vs MathAtlas published
    rows = []
    P = MATHATLAS_PUBLISHED
    rows.append(
        [
            "\\multicolumn{5}{l}{\\textit{Published (open split; CriticLean 32B)}} \\\\".replace(
                " \\\\", ""
            )
        ]
    )
    rows[-1] = r"\multicolumn{5}{l}{\textit{Published, open split \cite{mathatlas_2026}}} \\"
    rows.append(
        [
            f"Best on statements: {P['statements_best'][0]}",
            P["statements_best"][1],
            f"{P['statements_best'][3]:.1f} ({P['statements_best'][2]:.1f})",
            "---",
            "---",
        ]
    )
    rows.append(
        [
            f"{P['statements_goedel8b'][0]}",
            P["statements_goedel8b"][1],
            f"{P['statements_goedel8b'][3]:.1f} ({P['statements_goedel8b'][2]:.1f})",
            "---",
            "---",
        ]
    )
    rows.append(
        [
            f"Best on definitions: {P['definitions_best'][0]}",
            P["definitions_best"][1],
            "---",
            f"{P['definitions_best'][3]:.1f} ({P['definitions_best'][2]:.1f})",
            "---",
        ]
    )
    rows.append(
        [
            f"On MA-Hard: {P['hard_best'][0]}",
            P["hard_best"][1],
            "---",
            "---",
            f"{P['hard_best'][3]:.1f} ({P['hard_best'][2]:.1f})",
        ]
    )
    rows.append(r"\midrule")
    rows.append(
        r"\multicolumn{5}{l}{\textit{This work, E1 sample (single judge: CriticLean-32B)}} \\"
    )

    def ours(m: str, c: str, s0: bool) -> list[str]:
        p = f"e1.{m}.{c}"
        cells = []
        for k in ("theorems", "definitions", "hard"):
            n = FACT[f"{p}.{k}.n"]
            corr = FACT[f"{p}.{k}.s0_critic32_correct" if s0 else f"{p}.{k}.critic32_correct"]
            comp = FACT[f"{p}.{k}.s0_compiles" if s0 else f"{p}.{k}.compiles"]
            cells.append(f"{pct(corr, n)} ({pct(comp, n)})")
        return cells

    rows.append(["DeepSeek-V4.1-Flash, single pass", "S0"] + ours("deepseek", "S1", True))
    rows.append(["Goedel-Formalizer-V2-8B, single pass", "S0"] + ours("goedel", "S1", True))
    rows.append(["DeepSeek-V4.1-Flash, repair loop", "S1"] + ours("deepseek", "S1", False))
    write_table(
        "e1_published",
        "X l r r r",
        ["System", "Source / cond.", "Statements", "Definitions", "MA-Hard"],
        rows,
        size=r"\footnotesize",
    )
    # --- retry budget
    rows = []
    series = [
        ("E1 DeepSeek S1", "e1.deepseek.S1", 120),
        ("E1 DeepSeek S3b", "e1.deepseek.S3b", 120),
        ("E3 documents", "e3", 162),
        ("E4 subset (E3 statements)", "e4.full", 79),
    ]
    for label, p, n in series:
        rows.append(
            [label, str(n)]
            + [str(FACT[f"{p}.csr_at_{N}"]) for N in (1, 2, 4, 8)]
            + [str(FACT[f"{p}.correct_at_{N}"]) for N in (1, 2, 4, 8)]
        )
    write_table(
        "retry_budget",
        "l r r r r r r r r r",
        ["Units", "n", "CSR@1", "@2", "@4", "@8", "Correct@1", "@2", "@4", "@8"],
        rows,
        size=r"\footnotesize",
        notes="Statements accepted within the first $N$ attempts, and those of them judged Correct "
        "(CriticLean-32B $\\wedge$ Haiku). Read from the logs of the $N = 8$ runs, which stop at "
        "the first acceptance.",
    )
    # --- E2
    rows = []
    for i, t in enumerate(FACT["e2.tasks"], 1):
        rows.append(
            [
                str(i),
                "\\texttt{" + tex(t["task"]).replace("\\_", "\\_\\allowbreak{}") + "}",
                "accepted" if t["verdict"] == "accepted" else "unsolved",
                t["stop"],
                str(t["attempts"]),
                usd(t["cost"], 3),
                "passed" if t["lb_passed"] else "not passed",
                usd(t["lb_cost_billed"], 3),
                str(t["lb_turns"]),
            ]
        )
    rows.append(r"\midrule")
    rows.append(
        [
            "",
            "Total",
            f"{FACT['e2.solved']}/{FACT['e2.n']}",
            "",
            "",
            usd(FACT["e2.cost_usd"]),
            f"{FACT['e2.lb_solved']}/{FACT['e2.n']}",
            usd(FACT["e2.lb_cost_billed_usd"]),
            "",
        ]
    )
    write_table(
        "e2_tasks",
        "r X l l r r l r r",
        ["\\#", "Task", "Ours", "Stop", "Att.", "Cost", "Leaderb.", "Cost", "Turns"],
        rows,
        size=r"\footnotesize",
        notes="Ours: whole-proof unit, 40 attempts, 8 Mathlib searches, graded by the benchmark's "
        "comparator with independent kernel replay. Leaderboard: AutoformBench's published "
        "DeepSeek-V4.1-Flash run (own scaffold, tools, budget and stopping policy). Both costs are "
        "priced at the rates billed to this work (Table~\\ref{tab:costs}); the leaderboard logs its "
        "cached input, ours is estimated (at list price, as published, the leaderboard's five runs "
        f"cost {usd(FACT['e2.lb_cost_usd'])}). Our "
        "attempts are compile-repair attempts; its turns are agent turns.",
    )
    # --- E3 Stage A
    rows = []
    tot = Counter()
    for d in DOCS:
        k = FACT[f"e3.doc.{d}.kinds"]
        g = FACT[f"e3.doc.{d}.gap"]
        n = FACT[f"e3.by_doc.{d}.n"]
        rows.append(
            [
                DOC_SHORT[d],
                AREA_LABEL[FACT[f"e3.doc.{d}.area"]],
                str(n),
                "/".join(
                    str(k[x])
                    for x in ("definition", "lemma", "proposition", "theorem", "corollary")
                ),
                str(FACT[f"e3.doc.{d}.proofs"]),
                str(FACT[f"e3.doc.{d}.cited"]),
                f"{FACT[f'e3.doc.{d}.deps_per_entity']:.1f}",
                str(FACT[f"e3.doc.{d}.max_depth"]),
                f"{g.get('missing', 0)}/{g.get('buildable', 0)}/{g.get('in_mathlib', 0)}",
            ]
        )
        tot["n"] += n
        tot["proofs"] += FACT[f"e3.doc.{d}.proofs"]
        tot["cited"] += FACT[f"e3.doc.{d}.cited"]
        for x in ("definition", "lemma", "proposition", "theorem", "corollary"):
            tot[x] += k[x]
        for x in ("missing", "buildable", "in_mathlib"):
            tot[x] += g.get(x, 0)
    rows.append(r"\midrule")
    rows.append(
        [
            "Total",
            "",
            str(tot["n"]),
            "/".join(
                str(tot[x]) for x in ("definition", "lemma", "proposition", "theorem", "corollary")
            ),
            str(tot["proofs"]),
            str(tot["cited"]),
            "",
            "",
            f"{tot['missing']}/{tot['buildable']}/{tot['in_mathlib']}",
        ]
    )
    write_table(
        "e3_stagea",
        "l l r l r r r r l",
        ["Document", "Area", "Ent.", "D/L/P/T/C", "Proofs", "Cited", "Deps", "Depth", "Gap M/B/I"],
        rows,
        size=r"\footnotesize",
        sep="4pt",
        legend="UnB PhD: doctoral thesis; UnB MSc: master's dissertation; the others are arXiv identifiers. "
        "D\\slash L\\slash P\\slash T\\slash C: definitions / lemmas / propositions / theorems / corollaries. "
        "Deps: mean number of dependencies per entity. "
        "Gap: Mathlib-gap tag, missing / buildable from Mathlib / in Mathlib.",
        notes="Cited: entities whose printed header cites another work (e.g.\\ ``See [2, Theorem 1.16]''), "
        "i.e.\\ background results. Depth: longest dependency chain.",
    )
    # --- E3 statements per document
    rows = []
    for d in [*DOCS, None]:
        p = f"e3.by_doc.{d}" if d else None
        if d is None:
            rows.append(r"\midrule")
            vals = {
                k: FACT[f"e3.by_source.UnB.{k}"] + FACT[f"e3.by_source.arXiv.{k}"]
                for k in (
                    "n",
                    "csr_at_1",
                    "compiles",
                    "critic32_ok",
                    "critic32_no_verdict",
                    "haiku_ok",
                    "correct",
                    "chain_correct",
                    "statement_cost_usd",
                )
            }
            label = "Total"
        else:
            vals = {
                k: FACT[f"{p}.{k}"]
                for k in (
                    "n",
                    "csr_at_1",
                    "compiles",
                    "critic32_ok",
                    "critic32_no_verdict",
                    "haiku_ok",
                    "correct",
                    "chain_correct",
                    "statement_cost_usd",
                )
            }
            label = DOC_SHORT[d]
        rows.append(
            [
                label,
                str(vals["n"]),
                str(vals["csr_at_1"]),
                str(vals["compiles"]),
                str(vals["critic32_ok"]),
                str(vals["critic32_no_verdict"]),
                str(vals["haiku_ok"]),
                kn(vals["correct"], vals["n"]),
                str(vals["chain_correct"]),
                usd(vals["statement_cost_usd"]),
            ]
        )
    write_table(
        "e3_statements",
        "l r r r r r r r r r",
        [
            "Document",
            "n",
            "CSR@1",
            "CSR",
            "32B ok",
            "No verd.",
            "Haiku ok",
            "Correct",
            "Chain",
            "Cost",
        ],
        rows,
        size=r"\footnotesize",
        legend="Chain: chain-correct entities (Correct, and every entity in the dependency chain of the "
        "statement Correct).",
        notes="Cost: statement pass, at the rates billed (Table~\\ref{tab:costs}).",
    )
    # --- E3 breakdown
    rows = []
    blocks = [
        ("Type", "type", [("definition", "Definitions"), ("result", "Results")]),
        ("Depth", "stratum", [("0", "0"), ("1-2", "1--2"), ("3+", "3+")]),
        (
            "Area",
            "area",
            [
                ("algebra", "Algebra"),
                ("number_theory", "Number theory"),
                ("real_analysis", "Real analysis"),
            ],
        ),
        (
            "Mathlib gap",
            "gap",
            [("in_mathlib", "In Mathlib"), ("buildable", "Buildable"), ("missing", "Missing")],
        ),
        ("Provenance", "provenance", [("original", "Original"), ("cited", "Cited background")]),
        ("Source", "source", [("UnB", "UnB (2025)"), ("arXiv", "arXiv (Nov.\\ 2026)")]),
    ]
    for bi, (title, g, vals) in enumerate(blocks):
        if bi:
            rows.append(r"\midrule")
        for j, (v, label) in enumerate(vals):
            p = f"e3.by_{g}.{v}"
            n = FACT[p + ".n"]
            rows.append(
                [
                    title if j == 0 else "",
                    label,
                    str(n),
                    kn(FACT[p + ".correct"], n),
                    ci(p + ".correct_ci95"),
                    str(FACT[p + ".correct8"]),
                ]
            )
    write_table(
        "e3_breakdown",
        "l l r r r r",
        ["Variable", "Value", "n", "Correct", "95\\% CI", "Correct (8B)"],
        rows,
        size=r"\footnotesize",
        legend="Correct (8B): with CriticLean-8B (bf16) in place of the 32B judge.",
        notes="All 162 statements compile.",
    )
    # --- E3 proofs
    rows = []
    for d in [*DOCS, "all"]:
        p = f"e3.proofs.main.{d}"
        if d == "all":
            rows.append(r"\midrule")
        rows.append(
            [DOC_SHORT.get(d, "Total"), str(FACT[p + ".n"])]
            + [str(FACT[f"{p}.{o}"]) for o in OUTCOMES[:4]]
            + [usd(FACT[f"e3.proofs.cost.{d}"] if d != "all" else FACT["e3.proofs.cost_usd"])]
        )
    p = "e3.proofs.finish.all"
    rows.append(
        ["Total, with finish pass", str(FACT[p + ".n"])]
        + [str(FACT[f"{p}.{o}"]) for o in OUTCOMES[:4]]
        + [f"+{usd(FACT['e3.proofs.finish.cost_usd'])}"]
    )
    for o in OUTCOMES[4:]:
        assert FACT[f"e3.proofs.main.all.{o}"] == 0 and FACT[f"e3.proofs.finish.all.{o}"] == 0
    write_table(
        "e3_proofs",
        "l r r r r r r",
        ["Document", "n", "FS", "DC", "PS", "ST", "Cost"],
        rows,
        size=r"\footnotesize",
        legend="FS: Full Success; DC: Dependency-Compromised; PS: Partial Structural; ST: Semantic-Type "
        "(Section~\\ref{subsubsec:failure_taxonomy}).",
        notes="No proof was Syntactic or Context Overflow. "
        "Main run: have-skeleton with subgoals; an entity starts no new subgoal once its cost, as "
        "estimated during the run (list price, all input uncached), reaches \\$0.12. "
        "Finish pass: the subgoals that the per-entity cap had skipped, on the entities where "
        "they were the only open ones.",
    )
    # --- E4 statements
    rows = []
    for c, label in (
        ("full", "Full (E3)"),
        ("no_context", "No context file"),
        ("no_bundle", "No bundle"),
    ):
        p = f"e4.{c}"
        v = FACT.get(p + ".vs_full")
        rows.append(
            [
                label,
                str(FACT[p + ".csr_at_1"]),
                str(FACT[p + ".compiles"]),
                str(FACT[p + ".critic32_ok"]),
                str(FACT[p + ".critic32_no_verdict"]),
                str(FACT[p + ".haiku_ok"]),
                kn(FACT[p + ".correct"], FACT["e4.n"]),
                f"{v['wins']}/{v['losses']}" if v else "---",
                pval(v["p"]) if v else "---",
                usd(FACT[p + ".cost_usd"]),
            ]
        )
    write_table(
        "e4_statements",
        "X r r r r r r r r r",
        [
            "Condition",
            "CSR@1",
            "CSR",
            "32B ok",
            "No verd.",
            "Haiku ok",
            "Correct",
            "W/L",
            "$p$",
            "Cost",
        ],
        rows,
        size=r"\footnotesize",
        legend="W/L: Correct in the ablation only / in the full pipeline only"
        + ("; $p$: exact McNemar test." if STATS else "."),
        notes=f"The {FACT['e4.n']} E3 entities with dependency depth $\\geq 1$ and an informal proof.",
    )
    # --- E4 proofs
    rows = []
    for label, lab in (
        ("subset", f"Subset ({FACT['e4.n']})"),
        ("all", f"All ({FACT['e3.proofs.n']})"),
    ):
        for name, nlab in (("skeleton", "Have-skeleton (E3)"), ("wholeproof", "Whole proof")):
            p = f"e4.proofs.{label}.{name}"
            proved = FACT[p + ".full_success"] + FACT[p + ".dependency_compromised"]
            rows.append(
                [lab if name == "skeleton" else "", nlab]
                + [str(FACT[f"{p}.{o}"]) for o in OUTCOMES[:4]]
                + [str(proved), usd(FACT[p + ".cost_usd"])]
            )
        pr = FACT[f"e4.proofs.{label}.paired"]
        rows.append(
            [
                "",
                f"Paired: both {pr['both']}, skeleton only {pr['skeleton_only']}, whole proof only "
                f"{pr['wholeproof_only']}" + ptext(pr["p"], "; "),
                "",
                "",
                "",
                "",
                "",
                "",
            ]
        )
        if label == "subset":
            rows.append(r"\midrule")
    raw = FACT["e4.wholeproof.raw_outcomes"]
    write_table(
        "e4_proofs",
        "l X r r r r r r",
        ["Entities", "Strategy", "FS", "DC", "PS", "ST", "Proved", "Cost"],
        rows,
        size=r"\footnotesize",
        legend="FS, DC, PS, ST: as in Table~\\ref{tab:e3_proofs}. Proved = FS + DC.",
        notes="Whole proof: one unit, $N = 8$ attempts, 8 searches, no per-entity cost cap, same context file and "
        "bundle. Its outcomes outside the taxonomy are mapped: a proof that compiles but keeps a "
        f"\\textit{{sorry}} ({raw.get('sorry_left', 0)}) is counted as PS, and unsolved goals "
        f"({raw.get('unsolved_goals', 0)}) as ST.",
    )
    # --- judges
    rows = []
    for ds, lab in (("e1", "E1 (MathAtlas)"), ("e3", "E3 (documents)")):
        for pair, plab in (
            ("32b_haiku", "CriticLean-32B vs Haiku"),
            ("8b_haiku", "CriticLean-8B vs Haiku"),
            ("32b_8b", "CriticLean-32B vs CriticLean-8B"),
        ):
            v = FACT[f"judges.{ds}.{pair}"]
            rows.append(
                [
                    lab if pair == "32b_haiku" else "",
                    plab,
                    str(v["n"]),
                    kn(v["agree"], v["n"]),
                    f"{v['kappa']:.2f}",
                ]
            )
        rows.append(r"\midrule")
    v = FACT["e4.kappa_32b_haiku"]
    rows.append(
        [
            "E4 (ablations)",
            "CriticLean-32B vs Haiku",
            str(v["n"]),
            kn(v["agree"], v["n"]),
            f"{v['kappa']:.2f}",
        ]
    )
    write_table(
        "judges_agreement",
        "l X r r r",
        ["Data", "Judges", "n", "Agreement", "$\\kappa$"],
        rows,
        size=r"\footnotesize",
        legend="$\\kappa$: Cohen's kappa.",
        notes="Over compiled outputs; an answer without a parseable verdict counts as a rejection. "
        "E4: the 158 ablated statements (no CriticLean-8B run).",
    )
    rows = []
    for m, c in RUNS[:4]:
        p = f"e1.{m}.{c}"
        rows.append(
            [
                f"E1 DeepSeek {c}",
                "120",
                str(FACT[p + ".correct"]),
                str(FACT[p + ".correct8"]),
                str(FACT[p + ".critic32_no_verdict"]),
                str(FACT[p + ".critic8_no_verdict"]),
            ]
        )
    rows.append(
        [
            "E3 documents",
            "162",
            str(FACT["e3.correct"]),
            str(FACT["e3.correct8"]),
            str(FACT["e3.critic32_no_verdict"]),
            str(FACT["e3.critic8_no_verdict"]),
        ]
    )
    write_table(
        "judges_sensitivity",
        "X r r r r r",
        ["Run", "n", "Correct (32B)", "Correct (8B)", "No verd. (32B)", "No verd. (8B)"],
        rows,
        size=r"\footnotesize",
        notes="Correct with each CriticLean model combined with the Haiku back-translation judge.",
    )
    rows = []
    cols = [
        ("E1 S1", "e1.deepseek.S1"),
        ("E1 S2a", "e1.deepseek.S2a"),
        ("E1 S2b", "e1.deepseek.S2b"),
        ("E1 S3b", "e1.deepseek.S3b"),
        ("E3", "e3"),
    ]
    for i in [*ISSUES, "unparsed"]:
        if all(FACT[f"{p}.issue.{i}"] == 0 for _, p in cols) and i == "unparsed":
            continue
        rows.append([i.capitalize()] + [str(FACT[f"{p}.issue.{i}"]) for _, p in cols])
    rows.append(r"\midrule")
    rows.append(
        ["Rejected by Haiku"]
        + [str(sum(FACT[f"{p}.issue.{i}"] for i in [*ISSUES, "unparsed"])) for _, p in cols]
    )
    write_table(
        "judges_issues",
        "X r r r r r",
        ["Issue"] + [c for c, _ in cols],
        rows,
        size=r"\footnotesize",
        notes="Issue named by the back-translation judge for each compiled statement it rejected "
        "(DeepSeek outputs). A free-text answer that begins with one of the labels is counted under it.",
    )
    # --- E5
    rows = []
    rows.append(
        [
            "MathAtlas (E1)",
            "S1",
            kn(FACT["e1.deepseek.S1.compiles"], 120),
            kn(FACT["e1.deepseek.S1.correct"], 120),
            ci("e1.deepseek.S1.correct_ci95"),
            "---",
        ]
    )
    rows.append(
        [
            "MathAtlas (E1)",
            "S3b",
            kn(FACT["e1.deepseek.S3b.compiles"], 120),
            kn(FACT["e1.deepseek.S3b.correct"], 120),
            ci("e1.deepseek.S3b.correct_ci95"),
            "---",
        ]
    )
    rows.append(
        [
            "AutoformBench (E2)",
            "Whole proof",
            "---",
            "---",
            "---",
            f"{FACT['e2.solved']}/{FACT['e2.n']} accepted",
        ]
    )
    for src, lab in (("UnB", "Documents, UnB (E3)"), ("arXiv", "Documents, arXiv (E3)")):
        p = f"e3.by_source.{src}"
        rows.append(
            [
                lab,
                "S3b + context",
                kn(FACT[p + ".compiles"], FACT[p + ".n"]),
                kn(FACT[p + ".correct"], FACT[p + ".n"]),
                ci(p + ".correct_ci95"),
                "---",
            ]
        )
    fs, dc = (
        FACT["e3.proofs.main.all.full_success"],
        FACT["e3.proofs.main.all.dependency_compromised"],
    )
    rows.append(
        [
            "Documents, all (E3)",
            "S3b + context",
            kn(FACT["e3.compiles"], 162),
            kn(FACT["e3.correct"], 162),
            ci("e3.correct_ci95"),
            f"FS {fs}/94, proved {fs + dc}/94",
        ]
    )
    wfs = FACT["e4.proofs.all.wholeproof.full_success"]
    wdc = FACT["e4.proofs.all.wholeproof.dependency_compromised"]
    rows.append(
        [
            "Documents, all (E4)",
            "Whole proof",
            "---",
            "---",
            "---",
            f"FS {wfs}/94, proved {wfs + wdc}/94",
        ]
    )
    write_table(
        "e5",
        "X l r r r l",
        ["Dataset", "Config.", "CSR", "Correct", "95\\% CI", "Proofs"],
        rows,
        size=r"\footnotesize",
        notes="Same model, toolchain and sampling settings throughout. Not directly comparable: the E3 "
        "statement configuration adds the context file; AutoformBench proofs are graded by the "
        "benchmark's comparator against given formal statements, E3/E4 proofs by the outcome taxonomy; "
        "proved = Full Success + Dependency-Compromised. The AutoformBench tasks were selected among "
        "those the same model solved cheaply on the leaderboard.",
    )
    # --- proofs of concept
    P = FACT
    rows = [
        [
            "Smoke test (E0)",
            "10 MathAtlas entities (5 definitions, 5 theorems), each model",
            f"DeepSeek compiles {P['e0.deepseek.compiles']}/10, both judges accept "
            f"{P['e0.deepseek.both_ok']}. Goedel compiles {P['e0.goedel_generic_prompt.compiles']}/10 with "
            f"the generic prompt (no declaration name) and {P['e0.goedel.compiles']}/10 with its model-card "
            f"prompt, no definition among them; both judges accept {P['e0.goedel.both_ok']}",
            "Toolchain adequate; Goedel prompt revisable (model-card prompt and a declaration name)",
        ],
        [
            "Pilot of the conditions",
            "10 MathAtlas entities, DeepSeek S1 and S2b",
            f"Compile {P['pilot.S1.compiles']}/10 and {P['pilot.S2b.compiles']}/10 "
            f"({P['pilot.S1.compiles_at_1']} and {P['pilot.S2b.compiles_at_1']} at attempt 1); Haiku accepts "
            f"{P['pilot.S1.haiku_ok']} and {P['pilot.S2b.haiku_ok']}; input tokens "
            f"{P['pilot.S1.input_tokens']:,} and {P['pilot.S2b.input_tokens']:,}".replace(
                ",", "{,}"
            ),
            "Adequate; S3 built on the better S2 variant only",
        ],
        [
            "Extraction spot check",
            "20 entities of the two UnB documents, sampled at random",
            "Statement boundaries and dependencies plausible in all 20. Page located for "
            f"{P['e3.stage_a.UnB.page_found']}/{P['e3.stage_a.UnB.entities']} UnB and "
            f"{P['e3.stage_a.arXiv.page_found']}/{P['e3.stage_a.arXiv.entities']} arXiv entities",
            "Adequate; entity list frozen",
        ],
    ]
    write_table(
        "poc",
        "p{2.4cm} p{3.2cm} X p{3.2cm}",
        ["PoC", "Sample", "Result", "Decision"],
        rows,
        size=r"\footnotesize",
        notes="E0 used the FP8 CriticLean-8B and DeepSeek as back-translation judge (a harness check only). "
        "The pilot's input tokens show the cost of agentic search.",
    )

    # --- hypotheses
    def pw(key: str) -> str:
        v = P[key]
        return f"{v['wins']}/{v['losses']}" + ptext(v["p"])

    pe = lambda k: P[k]  # noqa: E731
    s1 = "e1.deepseek.S1"
    strat = ", ".join(
        f"{pe(f'{s1}.stratum_{s}.correct')}/{pe(f'{s1}.stratum_{s}.n')}" for s in STRATA
    )
    e3strat = ", ".join(
        f"{pe(f'e3.by_stratum.{s}.correct')}/{pe(f'e3.by_stratum.{s}.n')}" for s in STRATA
    )
    rows = [
        [
            "H1",
            "E1 S1 vs S0; E3 retry budget",
            f"E1 DeepSeek: CSR {pe(s1 + '.csr_at_1')} $\\to$ {pe(s1 + '.compiles')}, Correct "
            f"{pe(s1 + '.correct_at_1')} $\\to$ {pe(s1 + '.correct')} ({pw('e1.paired.deepseek.S1_vs_S0.32')}). "
            f"E3: CSR {pe('e3.csr_at_1')} $\\to$ {pe('e3.csr_at_8')}, Correct {pe('e3.correct_at_1')} $\\to$ "
            f"{pe('e3.correct_at_8')}",
            "Supported",
        ],
        [
            "H2",
            "E1 S3 vs S2; E4 without bundle",
            f"DeepSeek S3b {pe('e1.deepseek.S3b.correct')} vs S2b {pe('e1.deepseek.S2b.correct')} "
            f"({pw('e1.paired.deepseek.S3b_vs_S2b.32')}); Goedel S3a {pe('e1.goedel.S3a.correct')} vs S2a "
            f"{pe('e1.goedel.S2a.correct')} ({pw('e1.paired.goedel.S3a_vs_S2a.32')}). E4: without bundle "
            f"{pe('e4.no_bundle.correct')} vs full {pe('e4.full.correct')} of {pe('e4.n')} ({pw('e4.no_bundle.vs_full')})",
            "Not supported",
        ],
        [
            "H3 (depth)",
            "E1 and E3 by depth stratum",
            f"E1 DeepSeek S1, depth 0 / 1--2 / 3+: {strat}; 3+ lowest in all four DeepSeek conditions. "
            f"E3: {e3strat}",
            "Supported on MathAtlas only",
        ],
        [
            "H3 (documents)",
            "E5",
            f"Correct: MathAtlas S3b {pe('e1.deepseek.S3b.correct')}/120, documents {pe('e3.correct')}/162 "
            f"(UnB {pe('e3.by_source.UnB.correct')}/{pe('e3.by_source.UnB.n')}, arXiv "
            f"{pe('e3.by_source.arXiv.correct')}/{pe('e3.by_source.arXiv.n')}); CSR does not drop. Proofs: "
            f"{pe('e2.solved')}/{pe('e2.n')} AutoformBench tasks vs Full Success "
            f"{pe('e3.proofs.main.all.full_success')}/{pe('e3.proofs.n')}",
            "Partially supported",
        ],
        [
            "H4",
            "E4 without context file",
            f"Correct {pe('e4.no_context.correct')} vs full {pe('e4.full.correct')} ({pw('e4.no_context.vs_full')}); "
            f"Haiku ok {pe('e4.no_context.haiku_ok')} vs {pe('e4.full.haiku_ok')} ({pw('e4.no_context.haiku_vs_full')}); "
            f"CSR@1 {pe('e4.no_context.csr_at_1')} vs {pe('e4.full.csr_at_1')} ({pw('e4.no_context.csr_at_1_vs_full')}); "
            f"32B ok {pe('e4.no_context.critic32_ok')} vs {pe('e4.full.critic32_ok')} "
            f"({pw('e4.no_context.critic32_vs_full')})",
            "Not supported on Correct",
        ],
        [
            "H5",
            "E1 S2 vs S1",
            f"DeepSeek S2a {pe('e1.deepseek.S2a.correct')} and S2b {pe('e1.deepseek.S2b.correct')} vs S1 "
            f"{pe('e1.deepseek.S1.correct')} ({pw('e1.paired.deepseek.S2a_vs_S1.32')}; "
            f"{pw('e1.paired.deepseek.S2b_vs_S1.32')}); Goedel S2a {pe('e1.goedel.S2a.correct')} vs S1 "
            f"{pe('e1.goedel.S1.correct')} ({pw('e1.paired.goedel.S2a_vs_S1.32')})",
            "Not supported",
        ],
    ]
    pr = P["e4.proofs.all.paired"]
    wfs, wdc = (
        P["e4.proofs.all.wholeproof.full_success"],
        P["e4.proofs.all.wholeproof.dependency_compromised"],
    )
    sfs, sdc = (
        P["e4.proofs.all.skeleton.full_success"],
        P["e4.proofs.all.skeleton.dependency_compromised"],
    )
    rows.append(
        [
            "Design",
            "E4 skeleton vs whole proof",
            f"Proved (FS + DC) of {P['e3.proofs.n']}: skeleton {sfs + sdc}, whole proof {wfs + wdc} "
            f"({pr['skeleton_only']}/{pr['wholeproof_only']}" + ptext(pr["p"]) + ")",
            "Whole proof better at this budget",
        ]
    )
    write_table(
        "hypotheses",
        "l p{2.6cm} X p{2.4cm}",
        ["Hyp.", "Test", "Evidence", "Verdict"],
        rows,
        size=r"\footnotesize",
        notes="Counts of entities judged Correct unless stated. In parentheses: paired wins/losses of the "
        "first condition against the second"
        + (", and the exact McNemar $p$-value" if STATS else "")
        + ". Design: the choice of "
        "the have-skeleton decomposition (Subsection~\\ref{subsec:source_native_proof_decomposition}).",
    )
    # --- costs
    rows = [[tex(label), usd(v)] for label, v in FACT["costs.items"]]
    rows.append(r"\midrule")
    rows.append(["DeepSeek-V4.1-Flash, total", usd(FACT["costs.deepseek_total_usd"])])
    rows.append(["Claude Haiku 5.5, total", usd(FACT["costs.haiku_total_usd"])])
    rows.append(["Total", usd(FACT["costs.total_usd"])])
    write_table(
        "costs",
        "X r",
        ["Item", "Cost"],
        rows,
        size=r"\footnotesize",
        notes="DeepSeek: logged tokens at the rates billed, per million tokens \\$0.15 for uncached "
        "input, \\$0.003 for cached input and \\$0.60 for output (half the list price; the E0 smoke "
        "test was billed at the list price). The runs with search tools and the proof runs did not "
        "log their cached input; it is estimated from the bill as "
        f"{100 * FACT['costs.nov26.hit_share_estimated']:.0f}\\% of their input for the pilot, E1 and "
        f"E2, and {100 * FACT['costs.nov27_29.hit_share_estimated']:.0f}\\% for E3 and E4. The "
        f"DeepSeek total is the amount billed ({FACT['costs.bill.requests']:,} requests, "
        f"{FACT['costs.bill.tokens'] / 1e6:.1f} million tokens). Haiku: \\$0.10 / \\$0.50 per million "
        "input / output tokens. Open-weight models (Goedel, CriticLean) ran on local GPUs and have "
        "no API cost.",
    )


# --------------------------------------------------------------------------- figures ---

SERIES = ["#257de0", "#f47230", "#00b894", "#f2a600", "#8e44ad"]  # as codes/mapping_analysis/src/mapping_analysis/figures.py
TEXT, TEXT_2, GRID = "#191919", "#666666", "#e6e6e6"
OUTCOME_COLOR = {
    "full_success": "#00b894",
    "dependency_compromised": "#9dc8f7",
    "partial_structural": "#f2a600",
    "semantic_type": "#f47230",
}
WIDTH = 6.0


def style() -> None:
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "font.size": 9,
            "axes.edgecolor": TEXT_2,
            "axes.labelcolor": TEXT,
            "axes.titlesize": 10,
            "axes.titlecolor": TEXT,
            "xtick.color": TEXT_2,
            "ytick.color": TEXT,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "legend.frameon": False,
            "ps.fonttype": 42,
            "pdf.fonttype": 42,
            "savefig.bbox": "tight",
            "savefig.pad_inches": 0.05,
        }
    )


def save(fig: Any, name: str) -> None:
    FIGS.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIGS / f"{name}.eps")
    plt.close(fig)


def figures() -> None:
    style()
    # Fig: Correct by depth stratum (E1, DeepSeek)
    fig, ax = plt.subplots(figsize=(WIDTH, 2.8))
    x = range(len(STRATA))
    for i, c in enumerate(DS_CONDS):
        ys = [
            100
            * FACT[f"e1.deepseek.{c}.stratum_{s}.correct"]
            / FACT[f"e1.deepseek.{c}.stratum_{s}.n"]
            for s in STRATA
        ]
        ax.plot(list(x), ys, marker="o", color=SERIES[i], label=c, linewidth=1.6)
    ax.set_xticks(
        list(x),
        [f"{s.replace('-', '–')}\n(n = {FACT[f'e1.deepseek.S1.stratum_{s}.n']})" for s in STRATA],
    )
    ax.set_xlabel("Dependency depth stratum")
    ax.set_ylabel("Correct (%)")
    ax.set_ylim(0, 35)
    ax.yaxis.grid(True, color=GRID)
    ax.set_axisbelow(True)
    ax.legend(title="DeepSeek condition", ncols=4, loc="lower center", bbox_to_anchor=(0.5, 1.0))
    save(fig, "results_e1_depth")
    # Fig: proof outcomes per document (E3 main run)
    fig, ax = plt.subplots(figsize=(WIDTH, 2.4))
    docs = list(reversed(DOCS))
    left = [0] * len(docs)
    for o in OUTCOMES[:4]:
        vals = [FACT[f"e3.proofs.main.{d}.{o}"] for d in docs]
        ax.barh(
            [DOC_SHORT[d] for d in docs],
            vals,
            left=left,
            color=OUTCOME_COLOR[o],
            label=OUTCOME_LABEL[o],
            edgecolor="white",
            linewidth=0.6,
        )
        for j, v in enumerate(vals):
            if v:
                ax.text(
                    left[j] + v / 2, j, str(v), ha="center", va="center", fontsize=7, color=TEXT
                )
        left = [a + b for a, b in zip(left, vals, strict=True)]
    ax.set_xlabel("Proof entities")
    ax.legend(ncols=4, loc="lower center", bbox_to_anchor=(0.45, 1.0), fontsize=8)
    ax.xaxis.grid(True, color=GRID)
    ax.set_axisbelow(True)
    save(fig, "results_e3_proofs")
    # Fig: retry budget
    fig, axes = plt.subplots(1, 2, figsize=(WIDTH, 2.6), sharex=True)
    series = [
        ("E1 DeepSeek S1", "e1.deepseek.S1", 120),
        ("E1 DeepSeek S3b", "e1.deepseek.S3b", 120),
        ("E3 documents", "e3", 162),
    ]
    Ns = [1, 2, 4, 8]
    for i, (label, p, n) in enumerate(series):
        axes[0].plot(
            Ns,
            [100 * FACT[f"{p}.csr_at_{N}"] / n for N in Ns],
            marker="o",
            color=SERIES[i],
            label=label,
        )
        axes[1].plot(
            Ns,
            [100 * FACT[f"{p}.correct_at_{N}"] / n for N in Ns],
            marker="o",
            color=SERIES[i],
            label=label,
        )
    for ax, title in zip(
        axes, ("(a) Compiles within N attempts", "(b) Correct within N attempts"), strict=True
    ):
        ax.set_xscale("log", base=2)
        ax.set_xticks(Ns, [str(N) for N in Ns])
        ax.set_xlabel("Attempts N")
        ax.set_ylim(0, 105)
        ax.set_title(title, fontsize=9)
        ax.yaxis.grid(True, color=GRID)
        ax.set_axisbelow(True)
    axes[0].set_ylabel("Statements (%)")
    axes[1].legend(loc="upper right", fontsize=8)
    save(fig, "results_retry_budget")
    # Fig: benchmarks to documents
    fig, ax = plt.subplots(figsize=(WIDTH, 2.6))
    groups = [
        ("MathAtlas\nS1", "e1.deepseek.S1", 120),
        ("MathAtlas\nS3b", "e1.deepseek.S3b", 120),
        ("Documents\nUnB", "e3.by_source.UnB", FACT["e3.by_source.UnB.n"]),
        ("Documents\narXiv", "e3.by_source.arXiv", FACT["e3.by_source.arXiv.n"]),
    ]
    w = 0.38
    for j, (metric, lab) in enumerate((("compiles", "Compiles"), ("correct", "Correct"))):
        vals = [100 * FACT[f"{p}.{metric}"] / n for _, p, n in groups]
        xs = [i + (j - 0.5) * w for i in range(len(groups))]
        ax.bar(xs, vals, width=w, color=SERIES[j], label=lab)
        for xx, v in zip(xs, vals, strict=True):
            ax.text(xx, v + 1.5, f"{v:.0f}", ha="center", fontsize=7, color=TEXT)
    ax.set_xticks(range(len(groups)), [g for g, _, _ in groups])
    ax.set_ylabel("Statements (%)")
    ax.set_ylim(0, 112)
    ax.yaxis.grid(True, color=GRID)
    ax.set_axisbelow(True)
    ax.legend(ncols=2, loc="lower center", bbox_to_anchor=(0.5, 1.0))
    save(fig, "results_e5")


# ----------------------------------------------------------------------------- facts ---


def write_facts() -> None:
    FACTS.parent.mkdir(parents=True, exist_ok=True)
    FACTS.with_suffix(".json").write_text(
        json.dumps(FACT, indent=1, ensure_ascii=False, default=str)
    )
    lines = [
        "# Facts of the thesis results chapter",
        "",
        "Generated by `scripts/thesis_results.py` from `experiments/E<n>/runs/`; checked against the",
        "exported reports in `experiments/E<n>/results/`. Do not edit by hand. Every number the chapter",
        "cites must appear here.",
        "",
    ]
    section = None
    for k, v in FACT.items():
        top = k.split(".")[0]
        if top != section:
            section = top
            lines += ["", f"## {top}", ""]
        val = json.dumps(v, ensure_ascii=False, default=str)
        note = f"  *({NOTE[k]})*" if k in NOTE else ""
        lines.append(f"- `{k}` = {val}{note}")
    FACTS.with_suffix(".md").write_text("\n".join(lines) + "\n")


def main() -> None:
    compute_e0()
    compute_pilot()
    rows = e1_rows()
    compute_e1(rows)
    compute_e2()
    D3 = e3_data()
    compute_e3(D3)
    compute_e4(D3)
    compute_judges(rows, D3)
    compute_costs()
    check()
    tables()
    figures()
    write_facts()
    print(f"{len(FACT)} facts; tables in {TABLES}; figures in {FIGS}")


if __name__ == "__main__":
    main()
