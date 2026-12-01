# Milestones

Progress against `experiment_plan.md` (the Nov 24 → Dec 11 execution plan). Update at the end of
every work session. Code lives in `autoformalizer/`. Branches: `exp/eN` per experiment (`exp/e4` has E0–E4
merged in); `exp/fix` (off `exp/e4`) is the repository cleanup.

Last updated: 2026-11-30 (the runs of the three machines merged into one `autoformalizer/runs/`,
and every number in this file re-checked against it, see "Merged runs" at the end; before:
repository cleanup on `exp/fix`, with one runs archive, human-readable `results/` and `REPRODUCE.md`).

| Exp. | Status |
|---|---|
| E0 — setup & smoke test | **done**: smoke test, 20 judged rows. AutoformBench `lake test` was never run; it is superseded by E2, which grades with the benchmark's own Comparator + nanoda |
| E1 — MathAtlas statements | **runs done**: DeepSeek S1/S2a/S2b/S3b + Goedel bf16 S1/S2a/S3a, judged by Haiku, CriticLean-32B (INT8, headline) and CriticLean-8B (bf16, side result); flags done. Next: analysis tables |
| E2 — AutoformBench proofs | **done** (5-task low-budget run): 3/5 accepted, $1.86 (branch `exp/e2`) |
| E3 — UnB theses + arXiv case study | **runs done**: Stage A + B; judged by Haiku, CriticLean-32B (INT8: Correct 16/162) and CriticLean-8B (bf16: 41/162); flags and Mathlib-gap tag done. Next: analysis tables |
| E4 — ablations on E3 corpus | **runs done**: statement ablations (Haiku + CriticLean-32B: Correct full 5 / no_context 7 / no_bundle 7 of 79), whole-proof 94/94. Next: analysis tables (branch `exp/e4`) |
| E5–E6 | not started |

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

## E1 — what exists

- `search.py`: Loogle + LeanSearch, disk cache (`runs/search_cache`), `#check` filter
  (`LeanChecker.existing`). `graph.py`: tool loop when `search=` is given (8 searches/unit,
  earlier results carried into repair prompts). `prompts.py`: premise + dependency blocks.
- `experiments/e1.py`: `sample | generate MODEL COND [--n N] | critic | backtrans | report`;
  `--n` = N evenly spaced ids into `runs/E1_pilot/` (since 2026-11-30: `experiments/E1/runs_pilot/`).

**Pilot (10 entities, DeepSeek, 2026-11-26, `experiments/E1/runs_pilot/`)**

| Cond. | Compiles@1 | Compiles | Back-transl. ok (Haiku) | Searched | Mean searches | Hits dropped (version skew) |
|---|---|---|---|---|---|---|
| S1 | 5/10 | 10/10 | 3/10 | – | – | – |
| S2b | 6/10 | 10/10 | 4/10 | 8/10 | 4.3 | 12 |

- Cost: DeepSeek $0.07 for both conditions (≈ $0.0035 per entity-condition; balance $4.80);
  Haiku judge $0.027 for 20 items. S2b sends ~10× more input tokens (136k vs 14k) but ~30% fewer
  output tokens. Full E1 on DeepSeek (120 × 5 conditions) ≈ $2.1.
- Haiku vs the E0 DeepSeek back-translation verdicts: 10/12 agree; vs CriticLean 8/12; $0.014.
- CriticLean on the pilot: only the old FP8 8B was run (`runs_pilot/critic_8b.jsonl`, superseded,
  see the A10 section). CriticLean ok S1 4/10, S2b 7/10; Correct 1/10, 4/10 (`e1_8b.jsonl`,
  `summary_8b.json`).
- `runs_pilot/gen_goedel_S1.jsonl` is a 5-entity Goedel S1 test with no success (3 partial,
  2 failed). It was not judged and is not used.
- Costs here and in the full-run table below are **billed** amounts (DeepSeek balance drops:
  $4.87 → $4.80 → $0.70). E2–E4 report token-priced upper bounds instead. Priced that way, the
  pilot would be $0.26 and the four full conditions $2.03 / $2.30 / $2.44 / $2.58 ($9.35).

- **S3 (2026-11-26):** run only the S3 variant built on the better S2, chosen by compile rate +
  Haiku back-translation (not CriticLean, so all DeepSeek generation finishes before the rental).
  If the final Correct (32B + Haiku) favours the other S2, report it as a limitation. Reason: the real DeepSeek cost is
  ~1.4× the pilot estimate (S1/S2a reason ~14–15k output tokens/entity); E3 needs the rest.

- **Rentals (2026-11-26):** rental #1 = Goedel bf16 (S1, S2a, S3a) + CriticLean-32B on all E1
  outputs, after all DeepSeek generation is done; runbook `autoformalizer/infra/rental.md`. E3
  gets a second rental. (Superseded: no rental ran, and all of it ran on the 2× A10, see below;
  `infra/rental*` were removed on `exp/fix`.) The local 8B judge keeps running (`critic_8b.jsonl`; 32B results go to
  `critic_32b.jsonl`) — 8B-vs-32B agreement is a side result.

**Full run, S1/S2a/S2b/S3b (DeepSeek, 120 each; Haiku only, CriticLean in the next table)**

| Cond. | Compiles | Compiles@1 | Compiles ∧ Haiku-ok | DeepSeek cost (billed) |
|---|---|---|---|---|
| S1 | 117 | 56 | 48 | ~$1.1 |
| S2a | 116 | 70 | 45 | ~$1.1 |
| S2b | 118 | 77 | 45 | $0.89 |
| S3b | 119 | 75 | 47 | $0.99 |

Depth ≥ 1 only (70 entities), compiles ∧ Haiku-ok: S1 26, S2a 24, S2b 24, S3b 22 — on Haiku
alone the dependency bundle does not help (H2 not supported so far; CriticLean pending).
All DeepSeek E1 generation done 2026-11-26. DeepSeek balance $0.70; Haiku total $0.67 (DeepSeek
outputs; with the later Goedel outputs E1's Haiku total is $0.70, `summary_32b.json`).

S2a vs S2b on Haiku: tie (45/45; paired 13 vs 13 wins) → tie-break compile rate → **S3b**
(done 2026-11-26).

**Full run with CriticLean-32B** (INT8, 2026-11-29, 503/503 compiling outputs judged,
`runs/E1/critic_32b.jsonl`; `e1.py report --judge 32b` → `e1.jsonl`, `summary.json`, copy in
`summary_32b.json`). Correct = Compiles ∧ 32B ok ∧ Haiku ok, out of 120:

| Model / cond. | Compiles | 32B ok | Haiku ok | **Correct** | depth 0 / 1–2 / 3+ | def / thm |
|---|---|---|---|---|---|---|
| DeepSeek S1 | 117 | 34 | 48 | **26** | 15/50, 9/50, 2/20 | 16, 10 |
| DeepSeek S2a | 116 | 28 | 45 | **21** | 10, 10, 1 | 12, 9 |
| DeepSeek S2b | 118 | 31 | 45 | **20** | 8, 12, 0 | 11, 9 |
| DeepSeek S3b | 119 | 26 | 47 | **18** | 12, 6, 0 | 10, 8 |
| Goedel S1 | 12 | 4 | 4 | **4** | 2, 2, 0 | 2, 2 |
| Goedel S2a | 10 | 0 | 6 | **0** | 0, 0, 0 | 0, 0 |
| Goedel S3a | 11 | 2 | 4 | **2** | 0, 2, 0 | 1, 1 |

- Paired Correct wins (DeepSeek, row beats column / loses): S2a vs S1 5/10, S2b vs S1 7/13,
  S2b vs S2a 7/8, S3b vs S2b 7/9. Neither the dependency bundle (H2), passive vs active search
  (H5) nor reflection (S3) beats plain S1; depth ≥ 1 (70 entities): S1 11, S2a 11, S2b 12, S3b 6.
- No verdict: 82/503 compiled outputs (DeepSeek 81/470, Goedel 1/33), counted as not-ok.
  Correct over outputs with a verdict: S1 26/98, S2a 21/99, S2b 20/96, S3b 18/96.
- κ over the 503: 32B vs Haiku **0.37**. On the 406 also judged by the 8B: 32B vs 8B 271
  agree, κ 0.33; 8B vs Haiku 0.29 (8B caveat in the A10 section).
- Wall time 7.5 h (00:30–07:58), ~66 outputs/h at 8 workers.
- **Fixed, Goedel `compiles_at_1`** (2026-11-30): `e1.py report` used to take `compiles_at_1`
  from Lean's raw flag on the first attempt, which also passes a `sorry` where the unit forbids
  one (e.g. a definition entity answered with a `theorem ... := by sorry`; status `partial`).
  Goedel's compiles@1 then read 14 / 22 / 21 (S1 / S2a / S3a), above its final `compiles`
  (12 / 10 / 11). It now means "accepted on the first attempt" (status `success` with one
  attempt), like `compiles`: Goedel **8 / 8 / 8**; DeepSeek unchanged (56 / 70 / 77 / 75).
  `results/E1/summary_*.json`, `e1_*.csv` and `runs/E1/e1_*.jsonl`, `summary_*.json` were
  regenerated; the copies inside `runs_final.tar.gz` still hold the old value, and
  `export_results.sh` overwrites them.

**Mechanical flags, E1** (plan §4.3; `e1.py flags` → `runs/E1/flags.jsonl`, 2026-11-29; module
`autoformalizer/flags.py`). Checked: the 256 compiling outputs of theorem entities (definitions
have no goal). A tactic counts only if the target's `#print axioms` has no `sorryAx`; tactics run
under Lean's default `maxHeartbeats` instead of the plan's 20 s wall clock.

| Model / cond. | checked | trivial | vacuous | trivial ∧ Correct |
|---|---|---|---|---|
| DeepSeek S1 / S2a / S2b / S3b | 58 / 57 / 57 / 57 | 4 / 5 / 5 / 3 | 0 | 1 / 1 / 1 / 1 |
| Goedel S1 / S2a / S3a | 9 / 9 / 9 | 1 / 2 / 0 | 0 | 0 |

- 20 trivial outputs over 12 entities (`aesop` 8, `exact?` 8, `simp` 4). The 4 Correct ones are
  two entities, e.g. MathAtlas Prop. 2.2.2 (monoidal unitor coherence), which Mathlib's simp set
  already proves: "trivial" here means "easy in Mathlib", not "weakened". Report as a flag
  count, not as a correction to Correct.

## E3 — decisions and state (2026-11-27)

- **Corpus (user, 2026-11-27):** Bruno Zaban Silva (PhD 2025, algebra: self-similar abelian
  groups) + Aryel Kathleen de Araújo Silva (MSc 2025, real analysis: Floquet theory on isolated
  time scales). Screening of all 71 Drive PDFs: `autoformalizer/data/corpus/unb_screening.csv`.
  The folder has no recent number theory (only a 2018 thesis). Aryel is used as-is (user,
  2026-11-27), cited background included.
- **arXiv (user, 2026-11-27):** one paper per area from the 30 scraped sources (all posted
  Nov 2026), Mathlib-friendly topics: 2611.14162 (NT, permutation binomials over finite fields,
  30 entities), 2611.13357 (algebra, commutators in free skew fields, 16), 2611.12688 (real
  analysis, second-order q-difference equations, 4; close to Aryel's time scales). Scraper output
  moved from `arxiv_scraper/data/` to `autoformalizer/data/corpus/arxiv/<area>/` (sources and
  paper lists in git since 2026-11-30, commit `281d40c`; PDFs git-ignored).
  The old `data/corpus/arx2611.*` folders (byte-identical duplicates of PDFs there) were deleted.
- Mathpix LaTeX in `data/corpus/<doc_id>/latex.tex` (in git since 2026-11-30, commit `281d40c`;
  PDFs git-ignored).
- **Stage A** (`experiments/e3.py stageA`): `latex.parse_mathpix` splits on printed headers
  ("Theorem 1.2.4 (...)."), `Proof.` ... square; intro restatements ("Theorem A:", 0.0.x) skipped,
  lettered body theorems (Bruno's A–F) kept. Dependency bundle = thesis §5.2.2.2 full-context
  mode: one DeepSeek call per entity, in reading order, sees the tagged text before it and returns
  `statement_deps`, `proof_deps`, prose `notation`, and the statement's last words (statements are
  cut there; the parser alone absorbs trailing commentary). Regex "Theorem 1.2.4" refs merged in;
  citations "[2, Theorem 1.16]" excluded. Page = PDF page with the header.
- arXiv Stage A uses `latex.parse_document` (real environments; claims/facts dropped), ids
  numbered by kept environment (`arx2611.14162_lem_5`), explicit refs from `\\ref{label}`, the
  preamble macros in the prompt, page from the statement's first plain words (monotone search).
  arXiv: 50 entities, 50/50 answers ok, 45/50 pages, $0.18.
- **Result (UnB part):** 112 entities (`data/e3/entities.jsonl`, ids `data/e3_ids.txt`): Bruno 32 (7 def,
  4 lem, 5 prop, 14 thm, 2 cor; 14 proofs; max depth 6), Aryel 80 (24 def, 11 lem, 43 thm,
  2 cor; 40 proofs; max depth 11). 111/112 statements cut, 112/112 pages found; spot check of
  20 entities (seed 0): boundaries and dependencies all plausible. Cost $0.42 for UnB, $0.60 total for Stage A (DeepSeek prefix
  cache hit ~95% of input; output/reasoning dominates). Raw answers: `runs/E3/stageA_llm.jsonl`.
- **Finding:** 73/80 Aryel entities and 12/32 Bruno entities are cited background results
  ("See [2, Theorem 1.16]"), often without proof; only Aryel ch. 3 (7 entities) is original.
  Stratify by `provenance.title` containing a citation.
- Statements refer to numbered equations ("assume (2.15)") that live in other entities or prose;
  the bundle has them only if the dependency's statement carries the `\tag`.

**Stage B — statements** (`e3.py statements`, E1's S3b setup + context file of earlier accepted
units): 162/162 compile (132 at attempt 1), $2.44 (uncached upper bound).

Judged here by the **old FP8 8B** (`critic_8b_statements.jsonl`, superseded, see the A10
section). The headline is CriticLean-32B: 24 ok, Correct 16/162 (table further down). The bf16
8B gives 63 ok and Correct 41/162.

| Document | n | CriticLean-8B (FP8) ok | Haiku back-transl. ok | Both (Correct) |
|---|---|---|---|---|
| Aryel | 80 | 34 | 37 | 25 |
| Bruno | 32 | 10 | 20 | 9 |
| arx2611.14162 | 30 | 6 | 15 | 5 |
| arx2611.13357 | 16 | 8 | 3 | 3 |
| arx2611.12688 | 4 | 2 | 0 | 0 |
| **Total** | 162 | 60 | 75 | **42 (26%)** |

Judge agreement 111/162, κ = 0.36; 5 CriticLean answers unparseable (counted not ok). Haiku $0.26.
Each statement's own code is judged (earlier declarations by name only).

**Stage B — proofs** (`e3.py proofs`; decisions 2026-11-27: have-skeleton per plan §2.3; skeleton
N = 8 / 8 searches, goals N = 4 / 4 searches, no new goal after $0.12 per entity, documents
interleaved, global cap raised $8 → $11 → $16). Goals via `extract_goal`; assembled proofs checked
with `#print axioms` (`autoformalizer/skeleton.py`); `e3.py reassemble` redoes assembly offline.

- 94/94 attempted, $17.36 (the last 4 — Aryel ch. 3 lem_3_2_1, thm_3_2_2/3/7 — after the user's
  top-up, cap $17.5; all 4 Partial Structural, 0/5 goals).
- Outcomes (main run, `runs/E3/outcomes_main.txt`, assembly `proofs_assembled_main.jsonl`):
  **1 Full Success** (Aryel thm_2_3_5), **7 Dependency-Compromised** (proved, but use an earlier
  result that is a `sorry` stub), 85 Partial Structural, 1 semantic_type (skeleton never compiled).
- **Finish pass** (`e3.py finish`, user 2026-11-28, balance $10.22): the 9 entities whose only open
  goals were skipped by the per-entity cap get those goals (same N = 4 / 4 searches, own $2.5 cap;
  `runs/E3/proofs_finish.jsonl`): 22 goals tried, $2.33. With it: **3 Full Success** (+ Aryel
  thm_1_2_4, thm_1_3_3), **8 Dependency-Compromised** (+ Aryel thm_2_2_8), 82 PS, 1 ST. Report the
  main run as the headline and the finish pass as a budget-sensitivity result.
- Skeletons compile 93/94. Goals: 375 total; 195 attempted, 102 proved (52%); **164 never attempted
  because of the $0.12 per-entity cap** (the main limiter); 16 not extractable (`extract_goal` hit
  the heartbeat limit); 2 entities have every goal proved but the glue fails under `let`s.
  (Corrected 2026-11-30. The earlier 89/90, 359 / 190 / 153 left out the last 4 entities: 4
  skeletons compiled, 5 goals attempted, 11 skipped by the cap.)
- Bugs found and fixed mid-run (rows kept in `runs/E3/bug_*.jsonl`): statements ending in
  `end <namespace>` were unparsed; goal answers re-opening/closing namespaces and a dangling
  docstring broke assembly (fixed by namespace stripping + `Goal_k` isolation, reassembled).
- DeepSeek spend for E3 (logged, all input uncached, so an upper bound): Stage A $0.60,
  statements $2.44, proofs $17.36 + finish $2.33 + ~$0.8 buggy rows. Balance $8.92 (user,
  2026-11-28); the user asked to finish E3's DeepSeek work with it, E4 comes later.
- **Mathlib-gap tag** (`e3.py gap`, 2026-11-28, `runs/E3/mathlib_gap.jsonl`, $0.19): LeanSearch
  top-5 (filtered) + one DeepSeek call with the plan's question. 142 missing / 17 buildable /
  3 in_mathlib (Aryel 72/7/1, Bruno 24/6/2, 14162 28/2/0, 13357 15/1/0, 12688 3/1/0). Reasons
  are specific and right (Mathlib has no time-scale calculus, no self-similar groups), so the
  skew is a finding — research documents mostly need theory Mathlib lacks — but the tag barely
  stratifies. 3 LeanSearch request errors (answered without hits).
- **CriticLean-32B (user, 2026-11-28): run by the user on another machine**, for E1, E3 and E4 (E4: `e4.py judge critic critic_32b`, inputs in `runs_2026-11-29_e4.tar.gz`, copy back `runs/E4/critic_32b_statements.jsonl`)
  (no rental from here). **Done 2026-11-29** on the 2× A10. The outputs are in `runs/`; the
  snapshots and `infra/rental.md` named below were removed on `exp/fix` and remain in git history. On that machine: restore `runs/` from the committed snapshots, serve
  `m-a-p/CriticLeanGPT-Qwen3-32B-RL` with vLLM as `criticlean` on `localhost:8000` (as in
  `infra/rental.md`), then `cd autoformalizer/experiments && uv run python e3.py judge critic
  critic_32b` (E3, writes `runs/E3/critic_32b_statements.jsonl`; the E3 inputs are in the snapshot
  `autoformalizer/results/runs_2026-11-28_e1_e3.tar.gz`) and the E1 judge per
  `infra/rental.md` (writes `runs/E1/critic_32b.jsonl`). Copy those two files back.

## Rental #1 replacement: 2× A10 machine (2026-11-28)

The user ran rental #1's work on a 2× NVIDIA A10 (2 × 23 GB, 470 GB RAM) instead of an 80 GB
GPU. Everything lives on `/mnt/sda4` (models in `/mnt/sda4/models`, HF cache `/mnt/sda4/hf`,
Mathlib cache `MATHLIB_CACHE_DIR=/mnt/sda4/cache/mathlib`; launch scripts and the fidelity
scripts in `/mnt/sda4/logs/criticlean/`). User decisions: Goedel generation first, then judge
(2026-11-28); 8-bit weight-only quantization for the 32B; chain handling (a) (see E3 judge plan).

- **Goedel-Formalizer-V2-8B bf16** (HF rev `fe2d362d`), vLLM 0.30.0, TP = 2, plan §2.4 sampling.
  S1/S2a/S3a × 120 done: success 12 / 10 / 11. **20 rows are `context_overflow`** (S1 1, S2a 10,
  S3a 9): the first prompt is already > 8192 tokens (mostly LeanSearch premises), so with
  max_tokens 8192 it no longer fits max_model_len 16384. Same limits as planned for the rental,
  so kept as the plan's §8.5 class.
- **CriticLeanGPT-Qwen3-32B-RL** (HF rev `cfb77676`), served as **INT8 W8A16, group size 128**
  (`experiments/quantize_int8.py`, llm-compressor 0.15 data-free RTN, compressed-tensors, Marlin),
  vLLM 0.30.0, TP = 2, bf16 KV cache, `--gpu-memory-utilization 0.95` (24k KV tokens).
- **Fidelity test** (`/mnt/sda4/logs/criticlean/fidelity_*.py`): one E3 critic prompt, vLLM
  samples 1200 tokens, the unquantized model in fp32 on the CPU scores the same tokens.

  | Served / simulated | mean \|Δ logprob\| | p99 | max | tokens off > 3 nats |
  |---|---|---|---|---|
  | bf16 on CPU (≈ MathAtlas precision) | 0.100 | 3.0 | 9.3 | ~12 |
  | FP8 per-tensor (`quantize_fp8.py`), vLLM | 0.372 | 12.1 | 49.8 | 33 |
  | FP8, dequantized into HF fp32 | 0.367 | 12.1 | 50.1 | 32 |
  | INT8 per-channel (simulated) | 0.175 | 4.5 | 16.6 | 21 |
  | INT8 group-128 (simulated) | 0.098 | 3.6 | 8.4 | 15 |
  | **INT8 group-128, vLLM (used)** | **0.036** | **0.87** | 12.5 | **4** |
  | INT8 group-128 + FP8 KV cache | 0.440 | 14.9 | 39.8 | 32 (rejected) |
  | control: Goedel-8B bf16, vLLM | 0.005 | 0.05 | 0.12 | 0 |

  FP8 e4m3 weights (3 mantissa bits) are too coarse for this 32B; the damage is in the weights,
  not the kernel (dequantized-in-HF reproduces it). In a 5-item test FP8 hit the 8192 cap on
  2/5 answers (no verdict); INT8 on 0/5. Both append junk after the JSON (`/contentassist`,
  Chinese), so that is the model's own habit (harmless: verdict comes first).
- **Finding about the 8B judge:** vLLM 0.11's FP8 Marlin path spreads per-shard scales evenly
  over the fused q/k/v columns (`marlin_utils_fp8.py`), but q/k/v have unequal widths (8B:
  4096/1024/1024), so half of q got k's scale. The local `critic_8b` results were produced with
  wrongly scaled attention weights (plus per-tensor FP8). The 8B stays a side result; say so when
  reporting 8B-vs-32B agreement. vLLM 0.30 splits by the real widths.
- vLLM 0.30 on the A10 also needed: `ninja` on PATH (venv `bin/`); for FP8 only,
  `VLLM_DISABLED_KERNELS` to force Marlin (CUTLASS W8A8 FP8 crashes on sm86).
- Throughput: ~105 tok/s aggregate (KV-bound, ~5 answers at once); the 32B writes ~5k tokens
  per answer, so E3 ≈ 2 h and E1 ≈ 6 h.

**CriticLean-8B re-judged in bf16** (user, 2026-11-29: the FP8 + vLLM 0.11 setup of `critic_8b`
cannot be reproduced and had the q/k/v scale bug, so all of E1 and E3 were judged again with one
clean setup instead of finishing S3b alone). `m-a-p/CriticLeanGPT-Qwen3-8B-RL` rev `2f9e8aa0`
(same as the old FP8 copy), bf16, vLLM 0.30, TP = 2; ~730 tok/s, 665 items in 37 min. Outputs
`runs/E1/critic_8b_bf16.jsonl` (503, incl. Goedel and all of S3b), `summary_8b_bf16.json`,
`runs/E3/critic_8b_bf16_statements.jsonl` (162). The old `critic_8b*` files are kept. Still a
side result; the 32B stays the headline judge.

| E1 (of 120) | DeepSeek S1 | S2a | S2b | S3b | Goedel S1 | S2a | S3a |
|---|---|---|---|---|---|---|---|
| 8B-bf16 ok | 60 | 50 | 63 | 58 | 3 | 6 | 5 |
| Correct (8B-bf16 ∧ Haiku) | 31 | 30 | 33 | 33 | 3 | 5 | 4 |
| Correct (32B ∧ Haiku), for comparison | 26 | 21 | 20 | 18 | 4 | 0 | 2 |

- E1 paired Correct wins (8B-bf16): S2a vs S1 10/11, S2b vs S1 12/10, S2b vs S2a 13/10, S3b vs S2b
  11/11 — still no condition effect (H2, H5 unsupported with either judge).
- No verdict: E1 10/503, E3 0/162 (32B: 82/503, 18/162).
- Agreement, E1 (503): 8B-bf16 vs Haiku 337, κ 0.34; vs 32B 343, κ 0.36; vs old FP8 8B 322/406,
  κ 0.59. E3 (162): vs Haiku 106, κ 0.30; vs 32B 111, κ 0.25; vs old FP8 8B 133, κ 0.62.
- E3 with 8B-bf16: 63 ok, Correct 41/162 (old FP8 8B: 42), chain-correct 17, Faithful Full
  Success 1 (Aryel thm_2_3_5; 32B: 0).
- The old FP8 8B agrees with bf16 on only ~80%: the scale bug changed verdicts, so quote 8B
  numbers from the bf16 files from now on.

## E2/E3 judge plan (user, 2026-11-28)

- **E2:** no CriticLean. AutoformBench has no informal text, and its Comparator already checks
  that the submission proves the given statement; "accepted" is the metric.
- **E3 statements:** `e3.py judge critic critic_32b` on the 162 compiling statements, same inputs
  as the 8B run (own code, earlier declarations by name only); run **before E1**.
- **E3 proofs:** not judged again; `skeleton.py` rejects changed statements, so
  **Faithful Full Success** = Full Success ∧ statement Correct (32B ∧ Haiku).
- **Chains, option (a):** keep by-name judging; add **chain-correct** = own Correct ∧ every
  transitive statement dependency Correct (derived, no calls); the gap feeds Table R4.
- Report κ 32B vs Haiku (headline) and 32B vs 8B (side result, caveat above).
- **No-verdict answers (user, 2026-11-28): keep as not-ok**, as in the plan and the 8B run.
  The 32B often switches to Chinese filler and loops until the 8192 cap (first 16 E3 rows:
  5 capped, 2 without a verdict); the fp32 model gives those tokens the same probabilities,
  so it is the model's behaviour, not quantization. Report the no-verdict rate per dataset
  and Correct over the items with a verdict as a secondary number.

**E3 result with CriticLean-32B** (`e3.py judge_report critic_32b`, 2026-11-29; 162/162 judged,
`runs/E3/critic_32b_statements.jsonl`):

| Document | n | 32B ok | no verdict | Haiku ok | Correct | Correct / with verdict | chain-correct |
|---|---|---|---|---|---|---|---|
| Bruno | 32 | 11 | 6 | 20 | 9 | 9/26 | 4 |
| Aryel | 80 | 9 | 8 | 37 | 5 | 5/72 | 0 |
| arx2611.14162 | 30 | 3 | 4 | 15 | 2 | 2/26 | 2 |
| arx2611.13357 | 16 | 0 | 0 | 3 | 0 | 0/16 | 0 |
| arx2611.12688 | 4 | 1 | 0 | 0 | 0 | 0/4 | 0 |
| **Total** | 162 | **24** | 18 | 75 | **16 (10%)** | 16/144 | **6** |

- With the old FP8 8B judge the same table gives 60 ok / 42 Correct (26%) / 17 chain-correct
  (bf16 8B: 63 / 41 / 17): the 32B is far stricter. κ: 32B vs Haiku 0.13 (FP8 8B vs Haiku 0.36,
  bf16 8B 0.30); 32B vs FP8 8B 108/162, κ 0.18 (vs bf16 8B 111/162, κ 0.25).
- **Faithful Full Success = 0** (main run: 1 Full Success; with the finish pass: 3). None of the
  proved theorems has a statement both judges accept.
- By-name judging (option a) is not the main cause: the 32B accepts 15/114 statements with
  dependencies and 9/48 without; ~40% of its rejections in both groups mention undefined names
  (crude regex), i.e. it also complains about notation the statement's own code defines.
- `read_jsonl` split on U+2028, which the 32B's answers contain (fixed: split on `\n`).

**Mechanical flags, E3** (`e3.py flags` → `runs/E3/flags.jsonl`, 2026-11-29): trivial / vacuous
checked on the 131 result statements inside their context file; vacuity tries the plan's
`simp_all` / `aesop` and then `omega` / `linarith` (the plan's two miss `n < 3 ∧ 5 < n`; the
tactic is recorded, so the plan-only count stays available).

| Document | n | trivial | vacuous | proofs | axiom_flag | stmt_dep_ref_rate | dep_ref_rate |
|---|---|---|---|---|---|---|---|
| Bruno | 32 | 0 | 0 | 14 | 14 | 0.72 (21) | 0.50 (12) |
| Aryel | 80 | 0 | 0 | 40 | 39 | 0.85 (77) | 0.68 (40) |
| arx2611.14162 | 30 | 0 | 0 | 25 | 25 | 0.09 (16) | 0.15 (20) |
| arx2611.13357 | 16 | 0 | 0 | 11 | 11 | – | 0.14 (7) |
| arx2611.12688 | 4 | 0 | 0 | 3 | 3 | – | – |
| **Total** | 162 | **0** | **0** | 93 | 92 | 0.72 (114) | 0.47 (79) |

- `axiom_flag` = main-run proof's axioms not only the standard three (all but the 1 Full Success).
- `stmt_dep_ref_rate`: share of `statement_deps` whose declared Lean names occur in the statement
  code; `dep_ref_rate`: `depends_on` in statement + proof code, entities with a proof only
  (n in brackets = entities with such deps). A first version mixed the two and gave proof-only
  deps of unproved entities 0 (`flags_v1.jsonl`, superseded).
- The low arXiv 14162 rate is mostly earlier *theorems* tagged as statement deps: a statement
  names the concepts it uses, rarely an earlier result (spot check lem_7, lem_8).

## E4 — decisions and state (2026-11-28)

- **Subset (user):** all 79 E3 entities of depth ≥ 1 with an informal proof (`data/e4_ids.txt`:
  36 thm, 25 lem, 10 prop, 8 cor; all 79 have an E3 statement that compiled and an E3 proof run).
- **Ablations** (one component off; the rest is the E3 pipeline):
  - *no_context* (H4): statements without the context file (none in the prompt, none in scope).
    **Statements only** (user): the proof version would cost ≈ $11.
  - *no_bundle* (H2 on real data): statements without the dependency bundle (dependency LaTeX
    *and* the notation list), context file = E3's fixed one, so entities are independent.
  - *wholeproof* (§5.4.2): the E3 statement proved in one `lean_proof` unit, N = 8 / 8 searches,
    same context file and bundle (user: N = 8, $0.12 cap). Run on all 94 E3 proof entities so
    chains resolve; reported on the 79 and on 94. Compared with the E3 **main** run (1 FS, 7 DC)
    via the same resolver. The $0.12 cap never binds in one unit (E3 skeleton alone: mean
    $0.018), so no in-unit cost stop was added; global DeepSeek guard $8.
  - *retry budget*: compiles@N / correct@N for N = 1, 2, 4, 8 from the E3 statement logs (the
    run stops at the first success, so the final code is the code at attempt N). E3 all 162:
    132/155/162/162 compile, 36/41/42/42 correct (8B + Haiku).
- **Judging (user):** Haiku back-translation here (`e4.py judge backtrans backtrans`); CriticLean-32B
  on the user's machine with the E3 batch (`e4.py judge critic critic_32b`, writes
  `runs/E4/critic_32b_statements.jsonl`). `e4.py report [critic_name]` (default `critic_32b`).

**Results (2026-11-28; logged cost = all input uncached, an upper bound)**

| Statements (79) | Compiles | Compiles@1 | Haiku back-transl. ok | Cost |
|---|---|---|---|---|
| E3 full | 79 | 70 | 38 | $0.92 |
| no_context | 79 | 56 | 19 | $1.34 |
| no_bundle | 79 | 73 | 41 | $0.94 |

- H4 supported on Haiku: without the context file the model re-defines the earlier notions inline
  (e.g. its own `Word`, `IsTreeAut` for Bruno thm_A); back-translation ok halves. H2 again not
  supported (no_bundle ≥ full). CriticLean-32B: see the table below.
- **Whole-proof** (94/94). Logged $22.66, ≈ $0.24/entity (my $0.02–0.05 estimate was wrong:
  one `lean_proof` unit reasons far longer than a skeleton). The first pass stopped at 86 on a
  DeepSeek 402 (Insufficient Balance; that row kept in `runs/E4/budget_stop_wholeproof.jsonl`);
  the last 8 (Aryel lem_2_4_2, thm_2_4_3, lem_3_1_1, thm_3_1_2, lem_3_2_1, thm_3_2_2/3/7) ran
  2026-11-29 after a top-up ($2.62 logged, none proved). Guard $8 → $21 → $27.5. Real/logged
  DeepSeek spend over E4 ≈ 0.4 (most input hits the prefix cache). Balance after E4 ≈ $2.9.
- Outcomes on 94: 1 FS, 21 DC, 20 sorry_left (compiles, `sorry` kept), 2 unsolved_goals,
  50 semantic_type. Skeleton (E3 main): 1 FS, 7 DC, 85 PS, 1 ST. Paired on the 94: proved
  (FS+DC) by both 5, skeleton only 3, whole-proof only 17 at similar logged cost ($22.7 vs
  $17.4). By doc (skeleton → whole): Bruno 0 → 0, Aryel 4 → 1, 14162 0 → 6, 13357 3 → 12,
  12688 1 → 3. On the 79-entity subset: skeleton 1 FS + 3 DC, whole-proof 1 FS + 13 DC.
  Proved@N: 11 / 17 / 20 / 22 at N = 1 / 2 / 4 / 8. Finding: at this budget, the have-skeleton
  is not better than one whole-proof unit, except on Aryel (cited time-scale background).
- E4 runs snapshot: `autoformalizer/results/runs_2026-11-29_e4.tar.gz` (complete; replaces the
  2026-11-28 one; extract after the others; needed for the 32B judge). Superseded on `exp/fix` by
  `results/runs_final.tar.gz`; the files are now in `runs/E4/`.

**E4 statements with CriticLean-32B** (INT8 on the 2× A10, 2026-11-29 13:29–15:42, 158/158
judged, `runs/E4/critic_32b_statements.jsonl`; `e4.py report critic_32b`). Full = E3's rows on
the same 79 entities; Correct = compiles ∧ 32B ok ∧ Haiku ok.

| Statements (79) | 32B ok | no verdict | Haiku ok | **Correct** | wins / losses vs full |
|---|---|---|---|---|---|
| E3 full | 7 | 4 | 38 | **5** | – |
| no_context | 16 | 7 | 19 | **7** | 5 / 3 |
| no_bundle | 10 | 7 | 41 | **7** | 4 / 2 |

- The two judges move in opposite directions on no_context: Haiku ok halves (38 → 19), the 32B
  more than doubles (7 → 16). Without the context file the model defines every notion inline,
  so the statement's own code is self-contained; the 32B judges that code alone (earlier
  declarations by name only) and rejects names it cannot see — the E3 "undefined names" finding.
  On Correct (both judges) the differences are 2 entities out of 79: **H4 and H2 are neither
  supported nor refuted on Correct**; H4 is supported on Haiku only.
- Retry budget with the 32B: correct@N is flat (subset 5/5/5/5, all 162: 16/16/16/16 at
  N = 1/2/4/8) while compiles@N rises 132 → 162: extra repair turns buy compilation, not
  faithfulness.
- Proof rows (skeleton vs whole-proof) unchanged: they are not judged (E3 judge plan).

## E2 — decisions and state (2026-11-26)

- DeepSeek balance topped up to $20.70: **E2 ≤ $10 on 5 tasks, ≥ $10 kept for E3**; more data
  later if funds are added.
- Why so small: on the leaderboard, DeepSeek V4.1 Flash costs a median $13.6/task ($3.59 per solved
  task, ~279 turns), so the planned 30 tasks × $3 was never feasible.
- Tasks (`data/e2_ids.txt`): 5 single-target tasks from 5 different books (algebra / number theory /
  analysis) that DeepSeek solved on the leaderboard for ≤ $0.12. **Selection bias:** report this as
  "solve rate on the leaderboard's cheapest-solved tasks, at a very low budget", not as a
  benchmark-level rate.
- Agent = E1 S2b unit loop at level `lean_proof` (40 attempts, 8 searches); grading = the
  benchmark's Comparator + nanoda, built natively by `autoformalizer/infra/build_grader.sh` into
  `~/tools/autoformbench/bin`. Runner: `experiments/e2.py run | grade ID FILE | report`.

**Result (2026-11-26, `runs/E2/runs_deepseek.jsonl`)** — cost from tokens, all input priced as
uncached ($0.30 / $1.20 per 1M in / out, exact fit to the leaderboard CSV), so an upper bound.

| Task | Ours | Attempts | Our cost | Leaderboard (DeepSeek, their scaffold) |
|---|---|---|---|---|
| noncomm_alg_proposition_6_5 | accepted | 1 | $0.011 | solved, $0.029, 15 turns |
| diff_analysis_lemma_5_2 | unsolved (repetition stop) | 6 | $0.182 | solved, $0.061, 24 turns |
| number_theory_Theorem18_29 | accepted | 4 | $0.135 | solved, $0.110, 30 turns |
| arith_geom_quadraticForm_equivalent_diagonal | accepted | 1 | $0.003 | solved, $0.092, 35 turns |
| lie_proposition_12_4 | unsolved (40 attempts, none compiled) | 40 | $1.529 | solved, $0.115, 45 turns |

- Two fast-check/grader mismatches were found and fixed before the final numbers (both made the fast
  check too lenient on a missing `universe u v`): `autoImplicit = false`, and ChallengeDeps'
  `universe` lines leaking into the attempt. Buggy rows kept in `runs/E2/bug_*.jsonl`. Task 1 was
  rerun after the second fix; task 5 was not (a more lenient check cannot cause a failure).
- DeepSeek spend for E2: ~$1.9 (+ ~$0.03 on the buggy rows; $0.014 of that is logged, and the
  autoImplicit bug row has no cost). ≥ $18 left; $10 stays reserved for E3.

## E0 — what exists

| Item | State |
|---|---|
| Lean + Mathlib, REPL compiles `import Mathlib` | done |
| AutoformBench clone (`data/benchmarks/autoformbench` @ `af1aa38`) | cloned; `lake test` **not run**, superseded by E2's grader (Comparator + nanoda, `scripts/build_grader.sh`). The smoke workspace is `runs/E0/autoformbench_smoke/`; its `.lake/packages` symlink pointed into one machine and was dropped in the merge |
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
2. ~~E2 scope~~ — decided 2026-11-26 (see E2 below).
3. ~~Back-translation prompt~~ — decided 2026-11-26: keep §4.2 verbatim.

## Repository cleanup (`exp/fix`, 2026-11-30)

User-approved plan; small commits on `exp/fix`.
- Removed: `HANDOFF.md`, `autoformalizer/infra/rental*` (the rental never ran), the FP8 quantizer
  `experiments/quantize_fp8.py` (its 8B results are superseded), the duplicate
  `autoformalizer/CLAUDE.md` (kept `codes/CLAUDE.md`), the seven runs snapshots.
- `autoformalizer/scripts/`: `build_grader.sh`, `quantize_int8.py`, `serve_vllm.sh` /
  `stop_vllm.sh` and `fidelity/` (moved in from `/mnt/sda4/logs/criticlean/`), `export_csv.py`,
  `export_results.sh`.
- `e1.py report --judge J` now writes `e1_<J>.jsonl` / `summary_<J>.json` (it overwrote
  `e1.jsonl` / `summary.json` for every judge; default J = 32b). Files renamed to match:
  `runs/E1/e1_32b.jsonl`, `e1_8b_bf16.jsonl`, `runs/E1_pilot/e1_8b.jsonl`, `summary_8b.json`.
  E1 logs moved to `runs/E1/logs/` (Goedel logs from `runs/rental/` as `goedel_gen_*.log`).
- `e3.py statements_report` and `proofs_report` are now commands.
- Left out of `runs_final.tar.gz`: the 11-19 E0 files (`step1/2.jsonl`, `summary.json`),
  `runs/baseline-haiku` (= `benchmarks/results/claude-code-haiku`), `runs/cli-thesis`,
  `runs/E3/flags_v1.jsonl`, a dangling `.lake` symlink.
- The E3 source documents were added on 2026-11-30 (commit `281d40c`: UnB `latex.tex` + images,
  arXiv sources and paper lists; PDFs stay git-ignored). Still missing from the repository:
  AutoformBench (`data/benchmarks/autoformbench`); `results/E2/report.txt` appears once it is there.

## Merged runs from three machines (2026-11-30)

The user committed each machine's `runs/` as `autoformalizer/runs_machine{1,2,3}/` (commits
`95a774a`, `281d40c`, `cdb2882`). They were merged into one `autoformalizer/runs/` (3,379 files)
after a per-file MD5 comparison:

| Folder | What it holds |
|---|---|
| `runs_machine1` | early state: E0, E1 pilot, the four DeepSeek E1 conditions with the FP8 8B judge and Haiku on 470 outputs; vLLM logs; 1,517 search-cache files. No Goedel, 32B, E2–E4 |
| `runs_machine2` | state after the 32B judge (2026-11-29), before the `exp/fix` renames (`E1/e1.jsonl`, `summary.json`, `E1_pilot/e1.jsonl`, `summary.json`) and without the flags; 3,267 cache files |
| `runs_machine3` | final state = `runs_final.tar.gz` without the logs (git ignores `*.log`), plus the files the archive left out on purpose |

- **No conflicting results.** Every file that exists on more than one machine is byte-identical
  under its final name. The one exception is machine 1's `E1/backtrans.jsonl` (470 rows), an
  exact prefix of the 503-row file (the Goedel rows were appended later); the 503-row file is
  kept. Machine 1's search cache is a strict subset of machines 2/3's (identical).
- `runs/` = `results/runs_final.tar.gz` (it contains machine 3 byte for byte, plus 27 logs from the
  runs that exist on no machine folder, e.g. `E3/proofs.log`, `E1/logs/goedel_gen_*.log`) + the
  extras the archive left out: `E0/step1.jsonl`, `step2.jsonl`, `summary.json` (11-19, old plan,
  Lean v4.24), `baseline-haiku/`, `cli-thesis/`, `E3/flags_v1.jsonl` (superseded). The dangling
  `.lake/packages` symlink is not copied.
- Checks: all 54 JSONL files parse, with no duplicate (entity, model, condition) rows.
  `scripts/export_results.sh` on the merged `runs/` rebuilds `results/` byte-identically
  (`git status results/` clean). Every count, rate, κ and logged cost in this file that can be
  derived from `runs/` was recomputed from it; the corrections are marked "2026-11-30" above.
  Not re-checkable from `runs/` (kept as recorded): wall times and throughput (the logs carry no
  timestamps), DeepSeek balances, the fidelity test, the E0-era Haiku-vs-DeepSeek agreement.
- The three machine folders were then deleted and `runs/` committed (2026-11-30); they stay in
  git history at `cdb2882`. `*.log` is still git-ignored, so the 27 archive-only logs and the
  other run logs are in git only inside `runs_final.tar.gz`.

## Next steps

1. ~~Rental #1~~ — done on the 2× A10 (2026-11-29): Goedel S1/S2a/S3a, CriticLean-32B on E1 + E3.
   Next: E1 analysis tables. (~~Refresh the runs snapshot tarball~~: `runs_final.tar.gz`, 2026-11-30.)
2. ~~E3/E1 mechanical flags + dep_ref_rate~~ — done 2026-11-29. Next: results tables R1, R3,
   R4, R7, R8 from the run files (no API needed). DeepSeek ≈ $8.7 left after the gap tag,
   kept for E4.
3. ~~Local 8B CriticLean~~ — superseded 2026-11-29: E1 + E3 re-judged by the bf16 8B (`critic_8b_bf16`).
4. Still open: PR(s) to `develop` (E2 scope was decided 2026-11-26).
5. ~~Delete `runs_machine1/2/3`, commit `runs/`~~ — done 2026-11-30 (see "Merged runs").
6. Not done from the plan: E5 (benchmark → document drop table), ProofNet reference, advisor
   spot check (plan §4.4), the analysis tables and figures R1–R9, the `results-v1` tag.

## Moving machines / restoring results

`runs/` was git-ignored until 2026-11-30 (commit `95a774a` comments the rule out); it is now
committed. The
repository's root `.gitignore` still ignores `*.log`, so the run logs exist in git only inside
`results/runs_final.tar.gz`. That archive holds all of `runs/` except the extras listed in
"Merged runs": `cd autoformalizer && tar -xzf results/runs_final.tar.gz` (recreates `runs/`);
then `bash scripts/export_results.sh` rebuilds `results/E0..E4/` byte-identically (`REPRODUCE.md`).
The seven older, overlapping `runs_2026-11-2*.tar.gz` snapshots were removed on `exp/fix` (they
remain in git history). After changing `runs/`, refresh `runs_final.tar.gz` and re-run the export.
Keys (`deepseek_key`, `anthropic_key`) and `vast/` are not in git — copy them by hand.

Rental #1 attempt 2026-11-26 failed: the university network blocks outbound high ports, so
`ssh -p 55579` to Vast times out. Run the rental session from a network without that restriction.

## Environment notes

- GPU: NVIDIA A2, 16 GB. One vLLM model at a time on port 8000 (`--served-model-name goedel` or
  `criticlean`). Stop with `kill $(pgrep -f "[v]llm serve")`.
- Mathlib packages: `lean_workspace/.lake/packages`. AutoformBench workspaces can symlink to it
  (identical manifests).
