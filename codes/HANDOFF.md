# Handoff — where to continue (written 2026-11-26)

For Claude (or anyone) resuming the thesis experiments on a new machine. Read this first, then
`milestones.md` (full state + "Decisions taken (do not re-ask)") and `experiment_plan.md` (§5 E1).

## 1. Set up the new machine

```bash
git clone git@github.com:brunomartins03/bachelorThesis.git && cd bachelorThesis
git checkout exp/e1                      # all current work; branched off exp/e0 (PR to develop pending)
cd codes/autoformalizer
uv sync --extra anthropic                # Python deps (DeepSeek via the openai-compatible client)
cd lean_workspace && lake exe cache get && cd ..   # Lean v4.32.2 + Mathlib 905b958 (pinned)
tar -xzf results/runs_2026-11-26.tar.gz  # restores runs/ (git-ignored): E0, E1, E1_pilot, search_cache, logs
```

Copy by hand (never committed, all git-ignored): `codes/deepseek_key`, `codes/anthropic_key`,
`codes/vast/` (rental SSH key `bruno-vas` + `ssh_cmd`), and the MathAtlas data
`codes/autoformalizer/data/benchmarks/mathatlas/` (61 MB; e1.py reads its parquet files).

Verify: `uv run pytest -q` (36 fast tests) and `uv run pytest -m lean -q` (Lean tests; first run
imports Mathlib, slow). `uv run ruff check . && uv run mypy src` should be clean.

Note: `autoformalizer/README.md` still mentions Mathlib v4.35 in the setup line — stale; the pin
in `lean_workspace/` (v4.32.2 / 905b958) is the truth.

## 2. Where things stand

E1 DeepSeek generation is **complete** (120 entities × S1, S2a, S2b, S3b), Haiku back-translation
judged (`runs/E1/backtrans.jsonl`). Results so far (Haiku only):

| Cond. | Compiles | @1 | Compiles ∧ Haiku-OK | Haiku-OK, depth ≥ 1 (/70) |
|---|---|---|---|---|
| S1  | 117 | 56 | 48 | 26 |
| S2a | 116 | 70 | 45 | 24 |
| S2b | 118 | 77 | 45 | 24 |
| S3b | 119 | 75 | 47 | 22 |

Budgets left: DeepSeek **$0.70**, Anthropic ≈ **$4.33** (Haiku spent $0.668).

Partial: local CriticLean-8B (`runs/E1/critic_8b.jsonl`) has S1 117, S2a 116, S2b 118, S3b 55/119.
Side result only; finish with `uv run python experiments/e1.py critic --judge 8b` if a ≥16 GB GPU
serves `criticlean` on `localhost:8000` (resumable — fills gaps only).

## 3. Next step: rental #1

Automated: open the rental's terminal, start `tmux`, clone the repo, `git checkout exp/e1`, put
`codes/anthropic_key` and `codes/autoformalizer/data/benchmarks/mathatlas/` in place, then
`bash codes/autoformalizer/infra/rental_run.sh 2>&1 | tee rental.log`. When the log says DONE,
commit + push the snapshot it wrote (`git add -f codes/autoformalizer/results/runs_*_rental1.tar.gz`)
or copy it off, then stop the instance. Locally: untar it to get the updated `runs/`.
Manual fallback: `autoformalizer/infra/rental.md`, i.e.:

1 × 80 GB GPU. Serve Goedel-Formalizer-V2-8B bf16 as `goedel`, tunnel to `localhost:8000`, run
```bash
for c in S1 S2a S3a; do uv run python experiments/e1.py generate goedel $c --workers 16; done
```
then swap to CriticLeanGPT-Qwen3-32B-RL as `criticlean` and run
```bash
uv run python experiments/e1.py critic --judge 32b --workers 32
uv run python experiments/e1.py backtrans        # Haiku, only the new Goedel rows (~cents)
uv run python experiments/e1.py report --judge 32b
```
Record both HF revisions in `milestones.md`. Stop the rental as soon as `critic_32b.jsonl` covers
every compiling output.

**Known blocker:** the university machine's network blocks outbound high ports, so Vast SSH
(`ssh -p 55579 root@142.252.100.33`) timed out there. Run the rental from a network that allows it.
Tunnelling around the university firewall (e.g. cloudflared) was refused — don't retry that.
The Vast instance from 2026-11-26 may still exist/bill: check the Vast console; its IP/port may
have changed (see `codes/vast/ssh_cmd`). If the local machine has no GPU, skip the 8B step and
the `kill ... vllm serve` line of the runbook.

## 4. Waiting on the user (ask, don't decide)

1. **E3 budget:** $0.70 DeepSeek is not enough (~$1 per condition per 120 entities). Options: top up
   (~$5), shrink E3 to ~50 entities, or use Haiku as E3 driver (deviates from the plan).
2. **E2 / AutoformBench:** keep, shrink, or drop (current budget can't fund it as planned).
3. Commit E0 + open PR `exp/e0` → `develop` (then `exp/e1` likewise).

## 5. After rental #1

- Write the E1 analysis into `milestones.md`: Correct = compiles ∧ CriticLean-32B OK ∧ Haiku OK;
  rates per depth stratum and type; H1 (repair: compile ↑, faithfulness flat), H2 (deps bundle —
  so far no help), H5 (search: compile@1 ↑, faithfulness flat); Cohen's κ between judges.
- Then E3 (needs Stage A extraction of thesis entities + a second rental, user decided).

## 6. Working rules

- Conventional, small atomic commits; **no Co-Authored-By lines** (`codes/CLAUDE.md`).
- Save tokens: cheap pilots (`--n N` writes to `runs/E1_pilot/`) before full runs; report actual
  costs (past estimates were ~2–3× too low).
- Never commit keys. After changing `runs/`, refresh the snapshot:
  `tar -czf results/runs_<date>.tar.gz runs && git add -f results/runs_<date>.tar.gz`.
- Update `milestones.md` at the end of every session.
