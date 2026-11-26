"""E1 (plan §5): statement formalization on MathAtlas.

Phases:

  sample   -> data/e1_ids.txt (120 entities, frozen; seed 0)

Sample: 60 definitions + 60 theorems, stratified by dependency depth. Depth is the longest chain
of ``entity_links`` inside MathAtlas (0 = no links). The plan's strata 0 / 1-2 / 3-5 / 6+ cannot
be filled (the test split has 3 theorems and 0 definitions at depth 6+), so the strata are
0 / 1-2 / 3+, with 25 / 25 / 10 entities per type. About 1/6 of each cell comes from MA-Hard
(a subset of the test split), i.e. 20 hard entities in total. Depth >= 1 is oversampled on
purpose (it is where S3's dependency bundle can matter), so overall rates are reported per
stratum, not as one number comparable to MathAtlas's natural distribution.
"""

from __future__ import annotations

import random
import sys
from pathlib import Path
from typing import Any

import pyarrow.parquet as pq

ROOT = Path(__file__).resolve().parents[1]
BENCH = ROOT / "data/benchmarks/mathatlas/data"
IDS = ROOT / "data/e1_ids.txt"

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


if __name__ == "__main__":
    phase = sys.argv[1] if len(sys.argv) > 1 else ""
    if phase == "sample":
        sample()
    else:
        sys.exit(__doc__)
