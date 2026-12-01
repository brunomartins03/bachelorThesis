# Bachelor Thesis — Execution Plan (Nov 24 → Dec 11, 2026)

**Thesis:** Formalizing Mathematics: An Agentic LLM with Neuro-Symbolic Feedback for the Autoformalization of Mathematical Proofs
**Author:** Bruno Martins Valério Bomfim · **Advisor:** Prof. Vinícius de Carvalho Rispoli, Ph.D.
**Defense:** December 11, 2026 · **Full draft to advisor:** December 2, 2026

> **Status 2026-11-30.** This is the plan as written on Nov 24. Notes marked *Actual* record where
> execution departed from it. Decisions and findings: `milestones.md`; numbers:
> `autoformalizer/results/` (rebuilt from `autoformalizer/runs/`). Runs done: E0–E4. Not done:
> E5 table, E6, ProofNet, advisor spot check, analysis tables/figures (§10), `results-v1` tag.
> Hypotheses so far: H1 supported (repair buys compilation, not faithfulness); H2 not supported
> (E1, E4); H3 partly supported (DeepSeek S1 Correct falls with depth, 30% → 18% → 10%, but other
> conditions are not monotone; S3b 15% on MathAtlas vs 10% on the documents); H4 supported on
> the Haiku judge only, a tie on Correct; H5 (added: Mathlib search) not supported.

---

## 0. TL;DR

1. Keep the original scope: **Stage A (extraction) → Stage B (agentic autoformalization) → case study on recent theses**. Remove RL; fine-tuning only if everything else is done.
2. Make results comparable to the field by running the **same pipeline on public benchmarks**:
   - **MathAtlas**: statement formalization (the statement half of the pipeline).
   - **AutoformBench**: proofs + missing infrastructure (the proof half).
3. Evaluate faithfulness **automatically** (no manual math auditing): CriticLeanGPT-32B (the MathAtlas judge) + a back-translation LLM judge + mechanical Lean checks.
4. OCR (Mathpix) is assumed correct. One sentence in Threats to Validity.
5. Two papers: (1) mapping study, (2) this experimental study.

---

## 1. Positioning (what to write in Ch. 1 and in Paper 2)

### 1.1 Why the work is still worth doing
- Between June and November 2026 the field moved to textbook- and document-scale autoformalization (Meta's Automatic Textbook Formalization, AutoformBot/ATLAS, AutoformBench, MathAtlas, LeanMarathon, the UW numerical-analysis audit). The gap "nobody evaluated beyond single-statement benchmarks" is no longer true, so **rewrite the gap paragraph in §1.1.4**.
- The contribution is therefore **not "first ever"**. It is:
  1. An **open, low-budget agentic pipeline** (open-weight formalizer + inexpensive API driver + 1 consumer GPU), described and released.
  2. Evaluated on **two current public benchmarks**, so numbers sit next to published ones.
  3. Plus a **case study on recent research documents (2025–26 arXiv theses + UnB papers)**, released after the models' training data, quantifying the **benchmark → real-document drop** (RQ2) and dependency-chain behaviour.
- Institutional value: the first autoformalization project at UnB. That belongs in the Justifications section, not in the paper's novelty claim.

### 1.2 Research questions (keep, lightly edited)
- **RQ1:** To what extent can an agentic, compiler-feedback-driven pipeline translate informal mathematics (LaTeX) from recent theses and papers in algebra, number theory and **real analysis** into faithful Lean 4 code?
- **RQ2:** How much do compilation success and faithfulness degrade from curated benchmarks (MathAtlas, AutoformBench, optionally ProofNet) to heterogeneous, dependency-chained research documents?

### 1.3 Hypotheses (add to Ch. 4)
- **H1:** The compile-repair loop raises compile rate much more than judge-faithful correctness.
- **H2:** A structured dependency bundle improves statement correctness, whereas raw preceding text does not (MathAtlas reported that raw local context *reduced* performance).
- **H3:** Performance drops from benchmarks to theses and decreases with dependency depth.
- **H4:** The thesis context file (earlier declarations available as imports) improves success on later items in a chain.

All four are publishable whether confirmed or rejected.

*Actual (2026-11-26):* added **H5**: Mathlib search (passive top-k premises S2a, or agentic
Loogle/LeanSearch tool calls S2b) improves statement correctness. Not supported in E1.

---

## 2. Fixed configuration (decide once, never change mid-experiment)

### 2.1 Toolchain
| Item | Value |
|---|---|
| Lean | `v4.32.2` (same as AutoformBench) |
| Mathlib | commit `905b95818eb32af7874a58b427f50c1711a5e96c` (same as AutoformBench) |
| Type-checker | `leanprover-community/repl` (or Pantograph), N parallel workers |
| Inference server | vLLM (OpenAI-compatible endpoint), same API for local/rented/API models |
| Tracking | JSONL logs + Weights & Biases (optional) |

> Use one toolchain for **everything** (benchmarks + theses). Saves setup time and removes a confounder.

### 2.2 Models
| Role | Model | Where |
|---|---|---|
| Statement formalizer (open) | `Goedel-LM/Goedel-Formalizer-V2-8B` | dev: local, quantized · final: rented GPU, bf16 |
| Statement formalizer (API) | Same API model as the agent driver | API |
| Agent driver for proofs | DeepSeek V4.1 Flash (on the AutoformBench leaderboard: 180/341 = 52.8%, so it's an anchor) | API |
| Tactic helper (optional) | `Goedel-LM/Goedel-Prover-V2-8B` | local, quantized |
| Faithfulness judge 1 | `m-a-p/CriticLeanGPT-Qwen3-32B-RL` | rented GPU (dev with the 8B variant locally) |
| Faithfulness judge 2 | API model, back-translation prompt (§4.2) | API |

**Why these:** models that already appear in the MathAtlas/AutoformBench tables let you attribute differences to **your scaffold**, not the model.

*Actual:* the API model is `deepseek-flash` (= DeepSeek-V4.1-Flash, `reasoning_effort = "low"`).
Judge 2 is **Claude Haiku 5.5**, which is cross-family, so DeepSeek never grades its own output.
No GPU was rented: the final Goedel runs (bf16) and the 32B judge ran on a 2× A10 machine. The
32B was served as INT8 W8A16 (group 128) after a fidelity test; FP8 was rejected. The 8B judge
was re-run in bf16 because the local FP8 copy had a vLLM q/k/v scale bug. Goedel-Prover-V2 was
not used.

### 2.3 Agent loop (from Ch. 5, frozen)
- Formalization order per document: definitions → auxiliary lemmas (dependency order) → main theorems → corollaries.
- Proof strategy: source-native decomposition into a `have`-skeleton with `sorry`s, then close each subgoal independently.
- Retry budget **N = 8** per unit; history window **M = 3** attempt/error pairs; early stop on repeated identical submission.
- Context: system block + theorem block (LaTeX statement, proof, dependency annotation) + Mathlib premises (top-k) + rolling history. Truncation protocol as in §5.4.5.
- Tools: Lean REPL, Mathlib search (LeanSearch or premise retrieval), thesis context file as import.

*Actual:* Mathlib search = LeanSearch + Loogle, cached on disk, every hit filtered by `#check` on
the pinned Mathlib, at most 8 searches per unit. E3 proofs: skeleton N = 8 / 8 searches, each
goal N = 4 / 4 searches, no new goal after $0.12 per entity. That cap left 164 of 375 goals
unattempted.

### 2.4 Sampling settings (identical across conditions)
- Temperature, top-p, max new tokens and max context: fix once (e.g. T = 0.6, top-p = 0.95, max_new_tokens = 8k, max_model_len = 16k) and record them in the repo.
- Seed fixed where the server supports it. 1 sample per condition (pass@1); report pass@k only if time allows.

*Actual:* fixed as T = 0.6, top_p = 0.95, max_tokens = 8192, max_model_len = 16384, vLLM
`--seed 0`; pass@1 only. With these limits, 20 Goedel E1 prompts (mostly long LeanSearch premise
blocks) did not fit and are logged as `context_overflow`.

---

## 3. Compute plan

| Job | Where | Notes |
|---|---|---|
| Lean REPL / type-checking | Local CPU + RAM | Each REPL with Mathlib loaded uses several GB of RAM, so run 2–4 workers. |
| Development & smoke tests | Local 16 GB GPU | Goedel-Formalizer-V2-8B in 8-bit/AWQ-4bit; CriticLeanGPT-8B for testing the judge script. bf16 8B ≈ 16 GB of weights alone, so it doesn't fit with KV cache. |
| Final statement generations (E1, E3) | **Rental block #1** (1× A100/H100 80 GB, ~4–6 h, Thu Nov 26) | bf16, like MathAtlas, so quantization doesn't confound the comparison. |
| Judging all outputs | **Rental block #2** (~4–6 h, Sun Nov 29) | CriticLeanGPT-Qwen3-32B-RL. One judging pass at the end. |
| Agent proof runs (E2, E3 proofs, E4) | API from your machine | Run in parallel with rentals. |

**Rental checklist:** download weights first (~16 GB formalizer, ~65 GB judge) → start vLLM → run batch → copy JSONL results out → shut down. Keep launch commands in `infra/`.
**Fallback:** if rental fails, use CriticLeanGPT-Qwen3-14B-RL (quantized locally) and state that it differs from the MathAtlas judge; report agreement with the back-translation judge.

*Actual:* the rental failed on Nov 26 (the university network blocks Vast's SSH ports). Both
rental blocks ran on a 2× NVIDIA A10 (2 × 23 GB, 470 GB RAM) on Nov 28–29: Goedel bf16
generation, then CriticLean-32B (INT8) on E1, E3 and E4, then CriticLean-8B (bf16) on E1 and
E3. The 32B was used, not the 14B fallback; it is quantized, unlike MathAtlas's judge.
Agent runs used the DeepSeek API as planned.

---

## 4. Evaluation without manual math auditing

### 4.1 Definitions
- **Compiles**: type-checks with zero errors (statements checked as `theorem X ... := by sorry`; definitions checked as-is).
- **Faithful**: CriticLeanGPT says correct **AND** back-translation judge says equivalent (conservative).
- **Correct** = Compiles ∧ Faithful. Report each judge separately too, plus the inter-judge agreement (% agreement and Cohen's κ between the two judges).
- **Proof Full Success**: no errors, no `sorry`, `#print axioms` shows only `propext`, `Classical.choice`, `Quot.sound`, and all predecessor items are also sorry-free.

*Actual:* a CriticLean answer with no parseable verdict counts as not ok. The 32B gave no verdict
on 82/503 E1 and 18/162 E3 outputs. Added for E3: **chain-correct** (Correct and every transitive
statement dependency Correct) and **Faithful Full Success** (Full Success and statement Correct).
Headline Correct uses CriticLean-32B ∧ Haiku. κ 32B vs Haiku: E1 0.37, E3 0.13.

### 4.2 Back-translation judge (two API calls)
1. *Informalize:* "Translate this Lean 4 declaration into precise mathematical English. Do not add or remove hypotheses. Lean: `<code>`"
2. *Compare:* "Statement A (original LaTeX): `<latex>`. Statement B (from Lean): `<english>`. Are A and B mathematically equivalent (same objects, same hypotheses, same conclusion, same quantifiers)? Answer JSON: `{"equivalent": true|false, "issue": "<missing hypothesis | extra hypothesis | weaker conclusion | wrong object | other>"}`"

Store both outputs. The `issue` field gives you a free faithfulness-error taxonomy.

### 4.3 Mechanical flags (pure Lean / scripting, no math needed)
| Flag | How | Meaning |
|---|---|---|
| `axiom_flag` | `#print axioms X` contains `sorryAx` or non-standard axioms | Not a real proof |
| `trivial_flag` | Try closing the statement with each of `simp`, `aesop`, `decide`, `norm_num`, `omega`, `exact?` (time limit 20 s) | Possibly weakened/trivialized statement |
| `vacuous_flag` | Same hypotheses, goal `False`, try `simp_all` / `aesop` | Contradictory hypotheses |
| `dep_ref_rate` | For item k, fraction of its declared dependencies whose Lean names appear in its code (regex) | Is the chain actually used? |

*Actual:* tactics run under Lean's default `maxHeartbeats`, not a 20 s wall clock. A tactic
counts only if `#print axioms` shows no `sorryAx`. Vacuity also tries `omega` / `linarith`
(recorded separately, so the plan-only count stays available). `dep_ref_rate` is split into
`stmt_dep_ref_rate` (statement deps in the statement code) and `dep_ref_rate` (all deps in
statement + proof code, entities with a proof). Results: E1 20 trivial / 0 vacuous of 256
checked; E3 0 / 0 of 131, axiom_flag 92/93 proofs, rates 0.72 / 0.47.

### 4.4 Optional sanity check
Advisor looks at 20 random (LaTeX, Lean, judge verdict) triples for ~30 min. Report as "spot check: x/20 agreed with the automated verdict". Not a κ study.

*Actual:* not done yet.

---

## 5. Experiments

### E0 — Setup & smoke test (Nov 24–25)
- [x] Install Lean v4.32.2 + pinned Mathlib; `lake exe cache get`; REPL compiles `import Mathlib` + a trivial theorem.
- [ ] Clone AutoformBench; run `lake test` on one workspace unchanged (should fail on `sorry`), then on one trivially fixed toy edit. *Actual:* cloned; `lake test` not run, superseded by E2's grader (the benchmark's Comparator + nanoda).
- [x] Download MathAtlas open split (link in the paper, arXiv:2605.14061).
- [x] Serve Goedel-Formalizer-V2-8B (quantized) and CriticLeanGPT-8B locally via vLLM (FP8, vLLM 0.11).
- [x] Harness: `generate → typecheck → log` works end-to-end on **10 MathAtlas entities × 2 models**.
- **Done when:** 20 JSONL rows with compile results and judge verdicts exist. *Actual:* done
  (`runs/E0/smoke.jsonl`). Correct: Goedel 1/10 (2 compile, it fails all definitions), DeepSeek 3/10.

### E1 — Statement formalization on MathAtlas (comparison #1)
- **Data:** ~120 entities from the open split, stratified by dependency depth (0, 1–2, 3–5, 6+), ~60 definitions + ~60 theorems, including ~20 from MA-Hard. Freeze the ID list in `data/e1_ids.txt`.
- **Conditions:**
  | ID | Description |
  |---|---|
  | S0 | Single pass, statement only (reproduces their baseline setting) |
  | S1 | S0 + compile-repair loop (N = 8) |
  | S2 | S1 + Mathlib retrieval (top-k premises) |
  | S3 | S2 + dependency bundle built from MathAtlas's dependency graph |
- **Models:** Goedel-Formalizer-V2-8B, API model.
- **Runs:** 120 × 4 × 2 = 960 (S0 = attempt 1 of S1, so it's cheaper in practice).
- **Metrics:** compile rate; CriticLean correctness; Correct (both judges); correctness by depth; by entity type.
- **Compare with published:** best single-pass 9.8% (statements), 16.7% (definitions), 2.6% (MA-Hard).
- **Tests:** H1 (S0 vs S1), H2 (S2 vs S3), H3 (depth trend).
- *Actual:* 120 entities (60 definitions + 60 theorems; depth strata 0 / 1–2 / 3+ with 25/25/10
  per type, because depth 6+ has only 3 theorems; 20 from MA-Hard; `data/e1_ids.txt`). S2 was
  split into **S2a** (passive LeanSearch premises, all models) and **S2b** (agentic search, API
  model only). S3 was run only on the better S2: S3b for DeepSeek (S2a/S2b tied on Haiku, compile
  rate broke the tie), S3a for Goedel (it cannot call tools). 840 rows in total. Correct
  (Compiles ∧ 32B ∧ Haiku) of 120: DeepSeek S1 26, S2a 21, S2b 20, S3b 18; Goedel S1 4, S2a 0,
  S3a 2. DeepSeek compiles 116–119/120 (S1 at attempt 1: 56). S1 Correct by depth stratum: 15/50,
  9/50, 2/20. H2 and H5 are not supported with either CriticLean.

### E2 — Proofs & infrastructure on AutoformBench (comparison #2)
- **Data:** 30 tasks stratified by source group via `MANIFEST.csv`. Freeze IDs in `data/e2_ids.txt`.
- **Condition:** your agent + DeepSeek V4.1 Flash, budget cap **40 turns or $3/task**, whichever first.
- **Procedure:** agent edits `Submission.lean` (+ `Submission/` helpers) → `lake test` is the grader.
- **Metrics:** solve rate, cost per solved task, turns, wall-clock.
- **Comparison table must list:** model, scaffold, tools, token budget, stopping policy (the benchmark authors warn that pass rates are only comparable with these stated).
- **Compare with:** leaderboard row for DeepSeek V4.1 Flash (52.8% on the full 341) and the solve-rate-vs-budget curve. Frame yours as "at a low budget".
- **First experiment to cut** if time runs short.
- *Actual:* 30 tasks × $3 was infeasible (on the leaderboard DeepSeek costs a median $13.6/task).
  Instead: **5 tasks**, $10 total cap, chosen among those DeepSeek solved on the leaderboard for
  ≤ $0.12. That is a selection bias, so report "solve rate on the cheapest-solved tasks". The agent
  is E1's S2b loop at `lean_proof` level (40 attempts, 8 searches), graded by the benchmark's
  Comparator + nanoda instead of `lake test`. Result: **3/5 accepted, $1.86** (token-priced).

### E3 — Case study on recent theses/papers (core of RQ1)
- **Corpus:** 3–5 documents: 2–3 arXiv theses (2025–26; algebra / number theory / real analysis) + 1–2 UnB papers (Mathpix LaTeX). Target ~100–150 entities total.
- **Stage A:** extract environments (`definition`, `lemma`, `proposition`, `theorem`, `corollary` + `proof`) → build dependency bundles (full-context or targeted mode, §5.2.2.2) → JSON per entity with provenance.
- **Stage B:** full pipeline per document, in layer order, with the context file.
- **Per-entity metrics:**
  - Statement: compiles, CriticLean, back-translation, Correct, flags.
  - Proof outcome: Full Success / Dependency-Compromised / Partial Structural / Semantic-Type / Syntactic / Context Overflow.
  - MATS (mean turns to success), cost, time.
- **Per-chain metrics (secondary unit):** % chains fully verified; mean `dep_ref_rate`; failure propagation (P(success | ≥1 sorry-stubbed dependency) vs P(success | all deps verified)).
- **Breakdowns:** by area, by entity type, by depth.
- **Mathlib-gap tag (LLM-assisted, no expertise needed):** ask the API model "Is this concept/result already in Mathlib, buildable from Mathlib, or does it need theory missing from Mathlib?" + LeanSearch hit. Use it only as a stratification variable.
- *Actual corpus:* 2 UnB theses via Mathpix: Bruno Zaban Silva (PhD 2025, algebra, 32 entities)
  and Aryel K. de Araújo Silva (MSc 2025, real analysis / time scales, 80; mostly cited
  background). Plus 3 arXiv papers from Nov 2026: 2611.14162 (number theory, 30), 2611.13357
  (algebra, 16), 2611.12688 (real analysis, 4). In total **162 entities, 94 with proofs**. The
  UnB folder had no recent number-theory thesis.
- *Actual results:* statements 162/162 compile (132 at attempt 1). Correct (32B ∧ Haiku) **16/162**,
  chain-correct 6. Proofs (have-skeleton, main run): **1 Full Success, 7 Dependency-Compromised**,
  85 Partial Structural, 1 Semantic-Type; with a budget-sensitivity finish pass: 3 FS / 8 DC.
  **Faithful Full Success 0.** Mathlib-gap: 142 missing / 17 buildable / 3 in Mathlib, so it
  barely stratifies. Logged DeepSeek cost: Stage A $0.60, statements $2.44, proofs $17.36 +
  finish $2.33.

### E4 — Ablations on the thesis corpus (~60 entities subset)
| Ablation | Compare | Hypothesis |
|---|---|---|
| Context file | on vs off | H4 |
| Proof strategy | `have`-skeleton vs whole-proof | design choice §5.4.2 |
| Dependency bundle (statements) | on vs off | H2 on real data |
| Retry budget | success at N = 1, 2, 4, 8 | H1; **no new runs**, read from E3 logs |

*Actual:* subset = the **79** E3 entities with depth ≥ 1 and an informal proof (`data/e4_ids.txt`).
The context-file ablation covers statements only (the proof version would cost ≈ $11). Whole-proof
ran on all 94 proof entities so chains resolve. Results, Correct (32B ∧ Haiku) of 79: full 5,
no_context 7, no_bundle 7, so H2 and H4 are not separable on Correct; without the context file,
Haiku ok halves (38 → 19). Retry budget: compiles@N 132 / 155 / 162 / 162 while correct@N stays
16 at N = 1 / 2 / 4 / 8 (all 162), which supports H1. Proved (FS + DC) on 94: whole-proof 22 vs
have-skeleton 8, at a similar logged cost ($22.66 vs $17.36).

### E5 — Benchmark → real-document drop (RQ2; falls out of E1–E3)
- Same configuration across MathAtlas, AutoformBench, theses (+ optionally 50 ProofNet items as an easy reference).
- **Deliverables:** Table "dataset × {compile, correct, proof success}" and one grouped bar plot.
- *Actual:* not assembled yet; the inputs exist. E3's statements use E1's S3b setup plus the
  context file: DeepSeek S3b Correct is 18/120 (15%) on MathAtlas and 16/162 (10%) on the
  documents; E2 proofs 3/5 vs E3 1/94 Full Success. ProofNet was not run.

### E6 — Fine-tuning (optional, only if Dec 1 has slack)
- LoRA on Herald/FormL4 for the 8B formalizer, 1 epoch, compare on E1 S0. Otherwise → Future Work.
- *Actual:* not started (→ Future Work).

---

## 6. Priorities (cut from the bottom)
| Priority | Experiments |
|---|---|
| **Must** | E0, E3 (statements + proofs), E1 S0/S1 |
| **Should** | E5, E1 S2/S3, judge agreement |
| **Could** | E2, E4, ProofNet reference |
| **Won't (now)** | RL / expert iteration, E6 fine-tuning |

*Actual (2026-11-30):* Must: all done. Should: E1 S2/S3 and judge agreement done; E5 not yet
assembled. Could: E2 done (5 tasks), E4 done; ProofNet not run.

---

## 7. Day-by-day schedule

| Day | Tasks | Done when |
|---|---|---|
| **Tue 24** | E0 toolchain + downloads; send advisor the 1-page summary (§1, §5 headers, §7) | `import Mathlib` compiles in REPL |
| **Wed 25** | Agent loop + logging; local vLLM; smoke test 10 entities; Stage A extraction on theses; freeze E1/E2/E3 ID lists | 20 smoke-test rows; `data/*_ids.txt` committed |
| **Thu 26** | **Rental #1**: E1 all conditions (formalizer bf16) + E3 statements. In parallel: E3 proofs via API start | E1 + E3 statement JSONLs saved |
| **Fri 27** | E2 in background (API); E3 proofs continue | E2 ≥ 50% done |
| **Sat 28** | Finish E3 + E2; E4 ablations; mechanical flags script | All generation done |
| **Sun 29** | **Rental #2**: CriticLeanGPT-32B on all outputs; back-translation judge via API | Every row has both verdicts |
| **Mon 30** | Analysis notebook → tables & plots; failure taxonomy counts; advisor spot check (optional) | Results tables final |
| **Tue Dec 1** | Buffer: reruns, missing cells; optional E6; **freeze results** (git tag `results-v1`) | No more runs after this |
| **Wed Dec 2** | Write Results + Discussion; send full draft to advisor | Draft sent |
| **Thu 3 – Fri 4** | Revise Ch. 1, 4, 5 (see §9); mapping-study chapter final | Advisor comments addressed |
| **Dec 5–10** | Final formatting, slides, rehearsal ×2 | Slides done |
| **Fri Dec 11** | Defense | — |

*Actual:* Nov 24–26: E0, all DeepSeek E1 generation, E2. Nov 27–28: E3 Stage A, statements and
proofs; E4 generation; the Vast rental failed. Nov 28–29: Goedel bf16 and both CriticLean judges
on the 2× A10 (instead of rentals #1/#2). Nov 30: repository cleanup (`exp/fix`) and merge of the
three machines' runs into `autoformalizer/runs/`. Results not frozen yet (no `results-v1` tag);
analysis tables are next.

---

## 8. Engineering details

### 8.1 Repository layout
```
thesis-autoformalization/
├── infra/                 # vLLM launch scripts, rental notes, lean-toolchain, lakefile
├── data/
│   ├── raw/               # arXiv sources, Mathpix LaTeX (UnB papers)
│   ├── entities/          # one JSON per extracted entity (Stage A output)
│   ├── e1_ids.txt  e2_ids.txt  e3_ids.txt
├── src/
│   ├── extract/           # Stage A: environment parser + dependency bundles
│   ├── agent/             # Stage B: loop, prompts, context manager, stopping rules
│   ├── lean/              # REPL client, axiom/trivial/vacuous checks
│   ├── judge/             # CriticLean client, back-translation judge
│   └── analysis/          # notebooks → tables & figures
├── runs/                  # JSONL logs, one file per experiment × condition × model
├── results/               # final CSVs, figures (frozen at results-v1)
└── README.md              # how to reproduce
```

*Actual layout* (`codes/autoformalizer/`): `src/autoformalizer/` (agent graph, Lean client,
search, flags, skeleton), `experiments/` (`e0_smoke.py`, `e1.py` … `e4.py`, one command per
phase), `scripts/` (vLLM serve/stop, INT8 quantizer, fidelity test, grader build, results
export), `data/` (`e1_ids.txt`, `e2_ids.txt`, `e3_ids.txt`, `e4_ids.txt`, `e3/entities.jsonl`,
`corpus/`, `benchmarks/`), `runs/` (raw JSONL per experiment), `results/` (CSVs and reports
per experiment + `runs_final.tar.gz`), `REPRODUCE.md`. Run rows nest every attempt in an
`attempts` list instead of one row per attempt (§8.3).

### 8.2 Entity JSON (Stage A output)
```json
{
  "entity_id": "thesisA_thm_3_2",
  "doc_id": "thesisA",
  "source": "arxiv_latex | mathpix",
  "area": "algebra | number_theory | real_analysis",
  "type": "definition | lemma | proposition | theorem | corollary",
  "statement_tex": "...",
  "proof_tex": "...",
  "depends_on": ["thesisA_def_2_1", "thesisA_lem_3_1"],
  "depth": 2,
  "macros": {"\\Z": "\\mathbb{Z}"},
  "provenance": {"page": 34, "env_label": "thm:main"}
}
```

### 8.3 Attempt log row (JSONL)
```json
{
  "run_id": "e3_full_deepseekv41flash_2026-11-27",
  "experiment": "E3", "condition": "full", "model": "deepseek-v4.1-flash",
  "entity_id": "thesisA_thm_3_2", "unit": "statement | subgoal_3 | whole_proof",
  "attempt": 2, "lean_code": "...", "compiles": false,
  "errors": ["unknown identifier 'Foo.bar'"], "error_class": "semantic_type",
  "prompt_tokens": 5120, "completion_tokens": 1830, "cost_usd": 0.004, "seconds": 11.2,
  "stop_reason": null
}
```

### 8.4 Final per-entity row (after judging)
`entity_id, experiment, condition, model, compiles, critic_ok, backtrans_ok, correct, backtrans_issue, axiom_flag, trivial_flag, vacuous_flag, proof_outcome, dep_ref_rate, turns, cost_usd, depth, area, type, mathlib_gap`

### 8.5 Error classification (automatic, from Lean messages)
- `syntactic`: parse errors (`unexpected token`, `expected ...`).
- `semantic_type`: `type mismatch`, `unknown identifier`, `unknown constant`, `failed to synthesize`, tactic failures.
- `unsolved_goals`: `unsolved goals` with otherwise valid code.
- `timeout`: REPL/heartbeat limit.
- `context_overflow`: aborted before first turn.

---

## 9. Thesis document changes

- [ ] **Title:** remove "and RL-based self-improvement".
- [ ] **Abstract / Resumo:** SLR → systematic mapping study; corpus = recent arXiv theses + UnB papers; mention MathAtlas & AutoformBench comparison; fix typos ("Antificial", "Artifical").
- [ ] **§1.1.4:** rewrite gap paragraph against 2026 work (§1.1 above).
- [ ] **§1.2:** RQ1 adds real analysis; RQ2 names the benchmarks.
- [ ] **§1.4.2:** Objective 2 → "mapping study paper"; Objective 5 → new corpus.
- [ ] **§2.8 RL / ReST:** shorten to background or move to Future Work.
- [ ] **Ch. 3:** drop Axolotl/TRL (unless E6); Nougat → Mathpix as the OCR used; add vLLM, Lean REPL, CriticLeanGPT.
- [ ] **§4.2:** mapping-study methodology (Petersen et al. 2008/2015), PRISMA only for the flow diagram; second search round (Jun 7 – Nov 30, 2026).
- [ ] **§4.6 Threats to validity:** add (a) OCR assumed correct, (b) automated judges instead of experts (mitigated by two-judge agreement + spot check), (c) budget-limited agent runs, (d) subset sampling of benchmarks.
- [ ] **§4.7 schedule:** replace sprints 6–10 with the actual timeline (§7).
- [ ] **§5.2.1 corpus:** arXiv theses (2025–26) + UnB papers; drop DEPMAT-only criteria or keep UnB as the "no LaTeX source" subset.
- [ ] **§5.3:** separate *formalizer* (Goedel-Formalizer-V2) from *prover/agent driver*; Goedel-Prover-V2 is a prover, not a LaTeX→Lean translator.
- [ ] **§5.5:** remove (RL) or move to Future Work.
- [ ] **§5.6:** add faithfulness metrics (§4), benchmark comparison, E1–E5 design; fix Table 8 ("five conditions" but four listed; replace with E1 conditions + E3/E4).
- [ ] **New Ch. 6 Results**, **Ch. 7 Discussion**, **Ch. 8 Conclusion & Future Work** (fine-tuning, RL, full proofs at scale, human expert audit).

---

## 10. Results tables & figures to produce

1. **Table R1** (E1): model × condition → compile %, CriticLean %, Correct %; last rows = MathAtlas published baselines.
2. **Fig. R1** (E1): Correct % vs dependency depth, one line per condition.
3. **Table R2** (E2): your run vs leaderboard rows, with model/scaffold/budget/stopping columns.
4. **Table R3** (E3): per area × entity type → compile, Correct, proof outcome distribution.
5. **Fig. R2** (E3): stacked bar of the 6-category proof taxonomy per document.
6. **Table R4** (E3 chains): % chains verified, dep_ref_rate, failure propagation.
7. **Table R5** (E4): ablations (Δ vs full pipeline).
8. **Fig. R3** (E4): success vs retry budget N.
9. **Fig. R4 / Table R6** (E5): benchmark → thesis drop.
10. **Table R7:** judge agreement (CriticLean vs back-translation, κ) + spot check.
11. **Table R8:** faithfulness issue taxonomy (from back-translation `issue` field) + mechanical flags counts.
12. **Table R9:** total cost and GPU hours (supports the "accessible/open" claim).

*Actual (2026-11-30):* none of R1–R9 / Fig. R1–R4 is drawn yet. The data for all of them except
the spot check (R7) and E5 (R6) is in `autoformalizer/results/` (`summary_32b.json`,
`judges_critic_32b.txt`, `flags.txt`, `E4/report.txt`, the CSVs).

---

## 11. Paper 1 — mapping study (in parallel, low effort per day)

- [ ] Re-run the same search strings for **Jun 7 – Nov 30, 2026**; screen titles/abstracts; log as identification round 2.
- [ ] Classification facets: formal system · task (statement / proof / both) · input level (competition → undergraduate → graduate → research; isolated vs document) · technique (prompting / RAG / fine-tuning / RL / agentic / multi-agent) · model openness · evaluation (compile / BLEU / human / LLM judge / back-translation / kernel-checked comparator) · artifact release.
- [ ] Bubble plots (facet × year, technique × evaluation).
- [ ] Gaps section that points to Paper 2: faithfulness evaluation, open/low-cost systems, real-document evaluation.

---

## 12. Venues & dissemination

- **arXiv:** post both papers in December 2026 (field moves monthly).
- **CICM 2027:** regular papers (Paper 2) and project/survey papers (Paper 1). The 2026 deadline was mid-April, so expect a similar date in 2027. Check the CfP.
- **BRACIS 2027:** Springer LNAI, double-anonymous; deadlines historically in May.
- **AI4Math workshop @ ICML 2027:** good fit for Paper 2.
- Release: GitHub repo (code + frozen IDs + logs) and the formalized Lean files as an open repository (Objective 6).

---

## 13. Risks & mitigations

| Risk | Mitigation |
|---|---|
| Lean REPL slow / RAM-bound | Limit workers; cache Mathlib env; time limit per check (e.g. 60 s) |
| Rental unavailable | Second provider ready; fallback 14B judge (§3) |
| API cost overrun | Hard per-task budget; log cost per row; stop E2 first |
| Extraction errors on theses | Spot-check 20 entities' JSON on Wed; fix the parser, not the data |
| Very low success numbers | Fine. The paper is a measurement study; low numbers on research documents match MathAtlas and support RQ2 |
| Judges disagree a lot | Report both + agreement; use the conservative "both agree" as headline |
| Time slip | Follow §6 priorities strictly; results freeze Dec 1 |

*Actual:* "Rental unavailable" happened and was handled with the 2× A10. API cost overran the
plan: the DeepSeek balance was topped up several times and E2 was cut to 5 tasks. Logged
(token-priced, upper bound) spend: E3 ≈ $23 (Stage A, statements, proofs, finish pass, gap tag),
E4 $24.94. The real bill is lower thanks to the prefix cache (E4: real ≈ 0.4× logged). "Judges disagree a lot" happened:
κ 32B vs Haiku is 0.13 on E3, and the conservative "both agree" is the headline as planned.

---

## 14. Daily checklist (copy each morning)

- [ ] What is today's "done when" (§7)?
- [ ] All runs logging to `runs/` with the schema (§8.3)?
- [ ] Commit + push code and frozen ID lists.
- [ ] Note any config change in `CHANGELOG.md` (should be none after Wed).
- [ ] 15 min on the mapping study (§11).
- [ ] Message advisor if a decision is needed.

---

## 15. Key references (for Ch. 1, related work, and comparisons)

- Arnal et al. *AutoformBench: A Lean Formalization Benchmark for Advanced Mathematics* (NeurIPS 2026). Code/data: https://github.com/facebookresearch/autoformbench
- Patel et al. *MathAtlas: A Benchmark for Autoformalization in the Wild* (2026). https://arxiv.org/abs/2605.14061
- Gloeckle et al. *Automatic Textbook Formalization* (2026). https://arxiv.org/abs/2604.03071
- Rammal et al. *Formalizing Mathematics at Scale* (AutoformBot/ATLAS, 2026). https://arxiv.org/abs/2605.29955
- Meek et al. *Formalizing Numerical Analysis: An Agent Pipeline and Quality Audit Beyond Kernel Acceptance* (2026). https://arxiv.org/abs/2606.14000
- *LeanMarathon* (2026). https://arxiv.org/abs/2606.05400
- Peng et al. *CriticLean: Critic-Guided Reinforcement Learning for Mathematical Formalization* (ACL 2026). https://arxiv.org/abs/2507.06181 · Models: https://huggingface.co/collections/m-a-p/criticlean
- Lin et al. *Goedel-Prover-V2* (2025); Goedel-Formalizer-V2: https://huggingface.co/Goedel-LM/Goedel-Formalizer-V2-32B (8B variant also available)
- Lu et al. *Process-Driven Autoformalization in Lean 4* (FormL4, 2024). https://arxiv.org/abs/2406.01940
- Gao et al. *Herald* (2025). https://arxiv.org/abs/2410.10878
- Azerbayev et al. *ProofNet* (2023). https://arxiv.org/abs/2302.12433
- Weng et al. *Autoformalization in the Era of LLMs: A Survey* (2025). https://arxiv.org/abs/2505.23486
- Petersen et al. *Guidelines for conducting systematic mapping studies in software engineering* (IST 2015).
