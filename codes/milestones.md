# Milestones

Progress against `experiment_plan.md` (the Nov 24 → Dec 11 execution plan). Update at the end of
every work session. Code lives in `autoformalizer/`. Branches: `exp/e0` (PR pending), `exp/e1` (off `exp/e0`).

Last updated: 2026-11-26 (E1 started).

| Exp. | Status |
|---|---|
| E0 — setup & smoke test | **in progress**: smoke test done (20 judged rows); only the E2 decision is open |
| E1 — MathAtlas statements | **in progress**: decisions taken, `data/e1_ids.txt` frozen (120) |
| E2–E6 | not started |

---

## Decisions taken (do not re-ask)

- **Toolchain:** Lean `v4.32.2` + Mathlib `905b95818eb32af7874a58b427f50c1711a5e96c` (AutoformBench's
  pin) for every experiment. `lean_workspace/` is pinned to it; 4/4 `pytest -m lean` pass.
- **Sampling (plan §2.4):** T = 0.6, top_p = 0.95, max_tokens = 8192, max_model_len = 16384,
  vLLM `--seed 0`. DeepSeek also gets `reasoning_effort = "low"` (budget).
- **Branches:** `exp/eN` off `develop`. The old `experiments/e0`, `experiments/e1` branches (old
  E0–E8 plan, Lean v4.24) are abandoned.
- **Back-translation prompt (2026-11-26):** kept verbatim as in plan §4.2. Its strictness on
  Lean-only artifacts (e.g. `[DecidableEq F]` flagged as an extra hypothesis) is reported as a
  finding, not fixed; the conservative "both judges agree" stays the headline.
- **API model:** `deepseek-flash` (= DeepSeek-V4.1-Flash) at `https://api.deepseek.com`; key in
  `codes/deepseek_key` (git-ignored). Starting balance $5.00.

- **E1 decisions (2026-11-26):**
  - *Rental:* develop/debug E1 locally (Goedel FP8); final Goedel generations on a bf16 rental later.
  - *New hypothesis H5 (Mathlib search):* S2 splits into **S2a** = S1 + passive LeanSearch top-k
    in the prompt (all models) and **S2b** = S1 + agentic `loogle`/`leansearch` tool calls (API
    models only; Goedel cannot call tools). S3 builds on the better S2 variant. Every search hit is
    filtered by `#check` on the pinned Mathlib (public indexes track newer Mathlib); queries are
    cached on disk; MathAtlas `mathlib_links` never reach the prompt (oracle upper bound at most).
  - *Anthropic key* (`codes/anthropic_key`, git-ignored, ~$5): Claude Haiku is the back-translation
    judge (cross-family: DeepSeek never grades its own outputs). DeepSeek's budget goes to generation.
  - *Sample:* depth strata 0 / 1-2 / 3+ (6+ has only 3 theorems), 25/25/10 per type, 60 defs +
    60 theorems, 20 from MA-Hard, text 50–2000 chars, seed 0 (`experiments/e1.py sample`).
    Depth ≥ 1 is oversampled, so rates are reported per stratum.

## E0 — what exists

| Item | State |
|---|---|
| Lean + Mathlib, REPL compiles `import Mathlib` | done |
| AutoformBench clone (`data/benchmarks/autoformbench` @ `af1aa38`) | cloned; `lake test` **not run** (see open 2) |
| MathAtlas (`data/benchmarks/mathatlas`, HF rev `52bfda12`) | downloaded: test 35,566 + hard 698 entities |
| Goedel-Formalizer-V2-8B FP8 on vLLM 0.11 | serves (`~/models/goedel-formalizer-v2-8b-fp8`) |
| CriticLeanGPT-Qwen3-8B-RL FP8 on vLLM | serves (`~/models/criticlean-qwen3-8b-fp8`, from HF rev `2f9e8aa0`, quantized with `experiments/quantize_fp8.py`) |
| Harness `generate → typecheck → judge → log` | `experiments/e0_smoke.py` (phases: sample, generate, critic, backtrans, report) |

**Smoke test (10 MathAtlas entities, 5 defs + 5 theorems, seed 0, ids in `data/e0/smoke_ids.txt`):**

| Model | Compiles | CriticLean ok | Back-transl. ok | Correct (both) |
|---|---|---|---|---|
| Goedel-Formalizer-V2-8B (model-card prompt) | 2/10 | 2/2 | 1/2 | 1/10 |
| Goedel, generic prompt (first run, `gen_goedel_noname.jsonl`) | 0/10 | – | – | 0 |
| DeepSeek V4.1 Flash | 10/10 | 8/10 | 3/10 | 3/10 |

API spend for the whole smoke test: $0.13 (generation ≈ $0.04, back-translation ≈ $0.09); balance $4.87.
DeepSeek outputs were not regenerated for the Goedel fix (its prompt did not change).

**Findings**
- Goedel needs its model-card prompt: with the generic prompt it writes `theorem (F : Type*) …`
  with **no name** (0/10). Fixed with `build_unit_graph(..., style="goedel")`
  (`prompts.goedel_prompt`, no system message, `Task.name` = `e0_<uuid8>`): 2/10, both theorems.
  Thinking is on (`<think>` present) but short (≤ 1.4k tokens). Goedel fails all 5 definitions
  (it was trained on theorem statements only); most failures stop by repetition after 2–4 attempts.
- The back-translation judge (plan §4.2 prompt) is over-strict on Lean artifacts, e.g. it calls
  `[DecidableEq F]` an "extra hypothesis". Judge agreement on DeepSeek: 5/10.
- The CriticLean FP8 copy was missing `tokenizer_config.json` (no chat template) — copied from the
  bf16 download. Re-check this after any re-quantization.
- AutoformBench is source-free (no informal text), and `lake test` needs `comparator`,
  `lean4export`, `nanoda` and `landrun` built at pinned revisions (see `harbor/images/verifier/Dockerfile`).

## Open decisions

1. ~~Formalizer prompt~~ — done 2026-11-26 (Goedel model-card prompt).
2. **E2 / AutoformBench (user decides later):** building the grader is ~1 h; the $5 balance cannot fund E2 as planned
   (30 tasks × $3 cap). Keep, shrink, or drop E2?
3. ~~Back-translation prompt~~ — decided 2026-11-26: keep §4.2 verbatim.

## Next steps

1. E1: `search.py` (Loogle + LeanSearch clients, disk cache, `#check` filter) + tests.
2. E1: passive retrieval (S2a), tool-calling loop (S2b), dependency bundle (S3), `e1.py` phases.
3. E1: pilot 10 entities × S2b on DeepSeek to measure token cost before the full run.
4. Switch the back-translation judge to Claude Haiku; check the cost on the E0 rows.
5. Still open: E2 decision (user); commit E0 + open PR to `develop`.

## Environment notes

- GPU: NVIDIA A2, 16 GB. One vLLM model at a time on port 8000 (`--served-model-name goedel` or
  `criticlean`). Stop with `kill $(pgrep -f "[v]llm serve")`.
- Mathlib packages: `lean_workspace/.lake/packages`. AutoformBench workspaces can symlink to it
  (identical manifests).
