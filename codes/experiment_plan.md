# Experiment Plan — Bachelor Thesis (TCC2)

**Formalizing Mathematics: an agentic LLM with neuro-symbolic feedback for the autoformalization of mathematical statements and proofs in Lean 4**

Author: Bruno Martins Valério Bomfim · Advisor: Prof. Vinícius de Carvalho Rispoli
Plan date: 2026-11-19 · Results freeze: 2026-11-29 · Draft to advisor: 2026-12-02 · Defense: 2026-12-11

---

## 0. How to use this document

- Experiments are labeled **E0–E8** and ranked **Must / Should / Could**. If time runs out, cut from the bottom: E7 → AutoformBench part of E6 → shrink E5. **E0–E4 and E8 are never cut.**
- Every experiment section has the same structure: *Goal → Data → Conditions → Procedure → Metrics → Outputs → Done when*.
- Every number in the thesis must come from the JSONL logs (Section 3.4). Don't type a number into the thesis that a script didn't produce.

---

## 1. Positioning

### 1.1 What changed since the TCC1 proposal

Between June and November 2026, several large efforts showed that document-level autoformalization is feasible with frontier models and large budgets:

| Work | What it did | Why it matters here |
|---|---|---|
| *Automatic Textbook Formalization* (Gloeckle et al., Meta, Apr 2026) | Multi-agent formalization of a graduate textbook | Document-level agentic pipelines exist |
| *AutoformBot / ATLAS* (Rammal et al., May 2026) | 26 textbooks → >45k Lean 4 declarations, mostly with a frontier model | Scale is solved for frontier budgets |
| *MathAtlas* (May 2026) | ~52k entities from 103 graduate textbooks (Nougat-converted), with a dependency graph; best statement correctness ≈ 9.8%; raw preceding-text context *hurt* | **Closest benchmark: statements + definitions with dependencies** |
| *AutoformBench* (NeurIPS 2026) | 341 tasks from 24 graduate/research sources; the agent gets the informal proof plus context and must build missing infrastructure | **Closest benchmark: proofs in context** |
| *Formalizing Numerical Analysis* (Meek et al., Jun 2026) | Audit beyond compilation: 18–42% of compiling statements diverge from the source | Compilation ≠ correctness; faithfulness must be measured |

### 1.2 The claim this thesis makes

> Recent document-level autoformalization results come from frontier models with large budgets, on textbooks or curated benchmarks. This work builds an **open, low-budget agentic pipeline**, anchors it against **MathAtlas** (statements) and **AutoformBench** (proofs), and measures how its performance changes on **recent (2025–2026), post-training-cutoff research documents**: arXiv theses and UnB papers in algebra, number theory and real analysis. Evaluation covers single statements and dependency chains, and checks faithfulness explicitly, not just compilation.

Local contribution: the first autoformalization pipeline and dataset at UnB, released openly.

### 1.3 Scope decisions

| Kept | Dropped (future work) |
|---|---|
| Stage A: extraction + dependency bundles | Stage C: expert iteration / RL (ReST) |
| Stage B: agentic compile–repair loop | LoRA fine-tuning (baseline B3) |
| Failure taxonomy, CSR / MATS / FRC | Formal comparison of OCR sources |
| Baselines B1 (single pass) and B2 (agentic loop) | Full-scale AutoformBench runs |
| Statement + definition formalization | |
| Proof formalization (scoped subset) | |

**About Mathpix:** UnB doesn't keep LaTeX sources, so the UnB papers are converted with Mathpix. That is a data-preparation step, not a research question. Source type (`native` / `mathpix`) is recorded as a covariate, reported descriptively in E8, and discussed under threats to validity.

---

## 2. Research questions and hypotheses

| RQ | Question | Answered by |
|---|---|---|
| **RQ1** | To what extent can an open, agentic, neuro-symbolic pipeline translate informal statements, definitions and proofs from recent research documents (algebra, number theory, real analysis) into **faithful**, compiling Lean 4? | E3, E4, E6 |
| **RQ2** | How does performance change from published benchmarks (MathAtlas, AutoformBench) to recent research documents, and from isolated statements to **dependency-chained sections**? | E2 vs. E3, E5, E6 |
| **RQ3** | Which pipeline components (context type, compiler-feedback loop, proof decomposition) account for the gains? | E3, E6, E7 |

| Hypothesis | Statement | Test |
|---|---|---|
| **H1** | Faithful-correct rate on the UnB/arXiv corpus is lower than on the MathAtlas subset under the same configuration. | E2 vs. E3, two-proportion test / bootstrap CI |
| **H2** | Dependency-bundle context (C2) beats both isolated (C0) and raw preceding-text context (C1); C1 doesn't beat C0. | E3, McNemar on paired entities |
| **H3** | The compile–repair loop (B2) raises compile rate much more than faithful-correct rate. | E3 + E4 |
| **H4** | In chains, an incorrect upstream definition significantly raises downstream failure. | E5 |
| **H5** | Source-native proof decomposition (P-C) closes more subgoals than whole-proof repair (P-B). | E6 |

Negative results are fine to report. What matters is a clean measurement.

---

## 3. Shared setup (applies to every experiment)

### 3.1 Environment

- **Lean / Mathlib:** pin **one** version for everything, ideally the one MathAtlas used (Lean v4.24.0 with its matching Mathlib commit), so numbers are directly comparable. Record the exact `lean-toolchain` and Mathlib commit hash in the thesis.
- **Type-checker:** a REPL server (e.g. `leanprover-community/repl` or a Kimina-style Lean server) that loads `import Mathlib` **once** and reuses the environment. Timeout: 60 s for statements, 300 s for proofs.
- **Inference:** vLLM for open models; API for the optional frontier model. Record GPU, quantization, temperature and seed.
- **Repository layout:**

```
tcc-autoformalization/
├── data/
│   ├── corpus/            # LaTeX (native or Mathpix) per document
│   ├── entities.jsonl     # extracted targets (E1)
│   ├── bundles.jsonl      # dependency bundles (E1)
│   ├── mathatlas_subset.jsonl
│   └── autoformbench_subset.jsonl
├── harness/               # type-checker client, agent loop, judges
├── runs/                  # one JSONL per experiment/condition
├── labels/                # human faithfulness labels (E4)
├── analysis/              # notebooks/scripts → tables & figures
└── lean/                  # Lean project (toolchain pinned)
```

### 3.2 Models

| ID | Model | Role |
|---|---|---|
| **M1** | Goedel-Formalizer-V2-8B (or 32B if GPU allows) | Specialized open formalizer — statements & definitions |
| **M2** | Qwen3-32B *or* gpt-oss-120b | General open model — statements & definitions |
| **M3** *(optional)* | One frontier API model | Reference ceiling, run only at C2 |
| **P1** | Goedel-Prover-V2-8B (32B if GPU allows) | Proofs (E6) |
| **J1** | CriticLean (as used by MathAtlas) | Faithfulness judge — for comparability |
| **J2** *(optional)* | Frontier model as judge | Second judge |

### 3.3 Agent loop (from thesis Section 5.4)

| Parameter | Value |
|---|---|
| Retry budget | N = 8 per unit (statement, or proof subgoal) |
| History window | M = 3 most recent (attempt, error) pairs |
| Stopping | compile success · repetition detection (identical output) · budget exhausted |
| Error injection | preprocessed compiler messages (raw in the E7 ablation) |
| Premise retrieval | top-k = 10 Mathlib declarations (off in the E7 ablation) |
| Context overflow | truncation protocol from Section 5.4.5, else `context_overflow` failure |

**B1 for free:** attempt 1 of every B2 trajectory is the single-pass baseline. Always log attempt-level results so B1 can be computed from B2 runs.

### 3.4 Compilation criteria

| Unit | Counts as "compiles" when |
|---|---|
| Statement | `theorem <name> <binders> : <stmt> := by sorry` compiles; the only warning is the `sorry` one |
| Definition | `def` / `structure` / `class` / `abbrev` compiles with **no** `sorry` (`noncomputable` allowed) |
| Proof | compiles with **no** `sorry`, no `admit`, and `#print axioms` shows only `propext`, `Classical.choice`, `Quot.sound` |

### 3.5 Logging schema (one JSON line per attempt)

```json
{
  "run_id": "E3-C2-M1-B2-seed0",
  "experiment": "E3",
  "entity_id": "arx2507.01234-thm-3.2",
  "doc_id": "arx2507.01234",
  "source_type": "native",
  "entity_type": "theorem",
  "domain": "number_theory",
  "mathlib_gap": "a",
  "dep_depth": 2,
  "condition": {"context": "C2", "loop": "B2", "model": "M1", "proof_mode": null},
  "attempt": 3,
  "prompt_tokens": 2310,
  "completion_tokens": 412,
  "latency_s": 7.4,
  "cost_usd": 0.0,
  "output_lean": "theorem ... := by sorry",
  "compile_ok": false,
  "errors": ["unknown identifier 'Nat.Prime.two_le'"],
  "error_category": "semantic_type",
  "stop_reason": null,
  "final": false
}
```

Write a final line per trajectory with `"final": true`, `stop_reason`, `turns_used` and the outcome category from the failure taxonomy.

### 3.6 Metrics (thesis Section 5.6, extended)

| Metric | Definition |
|---|---|
| **CSR** (compile success rate) | compiled units / all units |
| **FCR** (faithful-correct rate) | units that compile **and** are judged faithful / all units — *the headline metric* |
| **MATS** | mean turns to success, over successful units |
| **FRC(fᵢ)** | share of failures in taxonomy category fᵢ |
| **Partial Structural score** | closed skeleton subgoals / total skeleton subgoals (E6) |
| **Chain completion** | correct entities in a chain / chain length (E5) |
| **Cost per correct** | (GPU-hours × rate + API cost) / correct units |

Report 95% bootstrap confidence intervals (1,000 resamples over entities) for CSR and FCR. Use McNemar's test for paired condition comparisons on the same entities.

### 3.7 Prompt templates (fixed across all runs)

**Statement / definition — first attempt**

```
[SYSTEM]
You are formalizing mathematics in Lean 4 with Mathlib (version: <commit>).
Translate the target into ONE Lean declaration.
- Theorems/lemmas: end with `:= by sorry`. Do NOT prove.
- Definitions: give a complete definition (no sorry).
- Preserve every hypothesis and quantifier. Do not strengthen or weaken.
- Prefer existing Mathlib definitions over new ones.
Output only a ```lean block.

[CONTEXT]            # C0: empty | C1: raw preceding text | C2: dependency bundle
<context>

[PREMISES]           # top-k Mathlib declarations (#check format)
<premises>

[TARGET]
Type: <theorem|lemma|definition|...>   Label: <label>
<LaTeX statement>
```

**Repair turn**

```
[PREVIOUS ATTEMPTS]  # last M = 3
--- attempt k ---
<lean code>
--- compiler errors (preprocessed) ---
<errors>

Fix the errors. Keep the mathematical meaning of the TARGET unchanged.
Output only a ```lean block.
```

**Faithfulness judge (J2; J1 uses CriticLean's own format)**

```
Compare the informal TARGET (with its CONTEXT) and the LEAN declaration.
Answer one of: FAITHFUL | MINOR_DEVIATION | UNFAITHFUL.
If not FAITHFUL, list deviation types from:
added_hypothesis, missing_hypothesis, wrong_quantifier, weakened_claim,
strengthened_claim, wrong_definition, trivialized, other.
Then give a one-sentence justification.
```

---

## 4. Experiments

### E0 — Harness validation · **Must** · ~0.5 day

**Goal.** Make sure the measuring instrument is correct before measuring anything.

**Procedure.**
1. Type-check 30 gold formalizations from MathAtlas. **Expected: 30/30 compile.**
2. Type-check 10 deliberately broken files, one per failure type: syntax error, unknown identifier, type mismatch, leftover `sorry` in a definition, added `axiom`, `admit`, timeout, and so on. **Expected: each gets the right category.**
3. Measure throughput: median and 95th-percentile seconds per check, with a warm environment.
4. Run 5 entities end to end through the agent loop and inspect the JSONL by hand.

**Outputs.** A validation paragraph for Chapter 4; a throughput figure used to estimate run times for E2–E6.

**Done when.** 40/40 classification checks pass and the 5-entity smoke test produces well-formed logs.

---

### E1 — Extraction and dependency-bundle audit (Stage A PoC) · **Must** · ~1 day

**Goal.** Show that the agent's inputs are trustworthy (thesis Section 5.2.2.3), and attach the covariates used later.

**Data.** 6–8 documents (arXiv theses with native LaTeX + UnB papers converted with Mathpix), covering algebra, number theory and real analysis.

**Procedure.**
1. Extract environments (definition, lemma, theorem, proposition, corollary) with labels, statement text, proof text and position. For native LaTeX, parse `\begin{...}`/`\end{...}` and resolve `\newcommand` macros; for Mathpix output, use the same parser on the converted text.
2. Select **~150 targets**: ~100 theorem/lemma statements and ~50 definitions, balanced across domains and documents.
3. Build a dependency bundle per target (targeted mode by default, full-context mode for short documents).
4. **Audit 40 targets** (stratified by document and source type) on:
   - symbol-level fidelity (correct transcription)
   - boundary correctness (environment start and end)
   - dependency completeness (bundle contains everything needed)
5. Label all 150 targets with:
   - `mathlib_gap`: **a** = expressible with existing Mathlib · **b** = needs new definitions built on Mathlib · **c** = needs theory missing from Mathlib. Use LeanSearch / Loogle plus your judgment.
   - `dep_depth`: number of thesis-internal items it transitively depends on.
6. Pick 4–6 **chains** for E5: contiguous sections of 5–10 entities (definitions → lemmas → main theorem).

**Metrics.** Error rate per audit criterion, by document and by source type.

**Outputs.**
- Table: extraction error rates by category × document.
- Histogram: Mathlib-gap classes; dependency-depth distribution.
- **Decision gate** (as promised in Section 4.3): *adequate / revisable / open problem*, dated.
- Files `entities.jsonl`, `bundles.jsonl`, chain list.

**Done when.** The decision gate is written down and 150 targets are frozen. No changes to the target set after this point.

---

### E2 — External reference: MathAtlas subset · **Must** · ~1 day (mostly runtime)

**Goal.** Anchor your pipeline to a published benchmark. This is the reference side of RQ2 / H1.

**Data.** ~150 entities from the MathAtlas **open split**, filtered to algebra, number theory and analysis, with roughly your corpus's statement/definition proportions. Fix the seed and publish the entity IDs.

**Step 1 — Reproduction check.**
- Run M1 zero-shot, single pass, with MathAtlas's own prompt and judge (CriticLean).
- Compare with their reported number for the closest model (Goedel 8B).
- **Rule:** if your result is far from theirs (outside your bootstrap CI), find the cause (version, prompt, parsing, judge settings) before continuing. Otherwise the comparison can't be defended.

**Step 2 — Your pipeline on the benchmark.**

| Factor | Levels |
|---|---|
| Context | C0, C2 (MathAtlas provides references to build bundles from) |
| Model | M1, M2 |
| Loop | B1, B2 |

= 150 × 2 × 2 trajectories (B1 comes from attempt 1).

**Metrics.** CSR, FCR (CriticLean), MATS, FRC.

**Outputs.** Table *"Reference: MathAtlas subset"*, with their reported numbers next to your reproduction and your configurations.

**Done when.** Reproduction is within tolerance (or the gap is explained) and all four configurations have finished.

---

### E3 — Main experiment: statements and definitions on the UnB/arXiv corpus · **Must** · ~1.5 days (runtime)

**Goal.** Answer RQ1 and test H2 and H3.

**Context conditions.**

| ID | Context given to the agent |
|---|---|
| C0 | Target statement only |
| C1 | Raw preceding text (~4k tokens before the target), as in MathAtlas |
| C2 | Dependency bundle from Stage A |

(C3, the thesis context file, needs ordered processing and is tested in E5.)

**Design.** 150 targets × {C0, C1, C2} × {M1, M2} × B2 (B1 from attempt 1) = **900 trajectories**. Optionally add M3 at C2 only (+150).

**Procedure.**
1. Run all conditions with a fixed seed; log per Section 3.5.
2. Judge every compiling output with J1 (and J2 if used), as described in E4.
3. Run the trivialization check (E4, step 4) on every compiling statement.

**Metrics.** CSR, FCR, MATS, FRC, cost per correct, each with a 95% CI.

**Breakdowns.** entity type (statement vs. definition) · domain · `mathlib_gap` · `dep_depth` · `source_type` (descriptive only).

**Free ablation.** Success as a function of the allowed budget (N = 1…8), recomputed from attempt-level logs → *attempts-to-success curve*.

**Statistical tests.**
- H2: McNemar C2 vs. C0, C2 vs. C1, C1 vs. C0 on FCR (paired by entity), per model.
- H3: (CSR_B2 − CSR_B1) vs. (FCR_B2 − FCR_B1), with bootstrap CI on the difference.

**Outputs.**
- **Main results table** (condition × model → CSR, FCR, MATS, cost).
- Figure: FCR by context × model with CIs.
- Figure: attempts-to-success curve for CSR and FCR.
- Figure: FCR by `mathlib_gap` and by `dep_depth`.

**Done when.** All 900 trajectories are final and judged, and the tables regenerate from scripts.

---

### E4 — Faithfulness evaluation · **Must** · ~1.5 days (your time; runs in parallel with E3/E5)

**Goal.** Turn "it compiles" into "it means the same thing as the source", and validate the automatic judge used for every FCR number.

**Procedure.**
1. **Human labels.** Draw a stratified sample of **~200 compiling outputs** (across E2/E3, conditions, models, domains). For each: FAITHFUL / MINOR_DEVIATION / UNFAITHFUL plus deviation types (template in Section 3.7). Label blind to condition and model: hide those columns.
2. **Second rater.** Your advisor, or a math student, labels **50** of the same items independently. Report **Cohen's κ** (three-class and binary). This addresses the single-coder threat in Section 4.6.
3. **Judge calibration.** Run J1 (and J2) on the same 200. Report agreement with human labels: accuracy, precision and recall for UNFAITHFUL, κ. Decide the judge rule (e.g. "J1 FAITHFUL ⇒ correct") and **freeze it** before computing the final FCR tables.
4. **Automatic trivialization check.** For each compiling statement, try closing the goal with `simp`, `decide`, `norm_num`, `aesop` and `exact?` (timeout 20 s each). If any succeeds on a non-trivial source theorem, flag it as `trivialized` (counts as unfaithful). Also flag statements whose hypotheses `aesop` can refute: vacuous statements.
5. Decision rule for MINOR_DEVIATION: count as **not** correct in FCR. Also report a lenient FCR where it counts as correct.

**Outputs.**
- Table: inter-rater κ; judge-vs-human agreement.
- Bar chart: frequency of deviation types (expect added hypotheses, missing conditions, weakened claims).
- Counts of trivialized and vacuous outputs.
- Frozen judge rule used in E2/E3/E5.

**Done when.** κ is reported, the judge rule is frozen, and all FCR columns are filled.

---

### E5 — Dependency chains (document-level evaluation) · **Should** · ~1 day

**Goal.** Measure behavior when entities depend on each other: the secondary unit of analysis (Section 5.6.1), RQ2, H4.

**Data.** The 4–6 chains selected in E1 (5–10 entities each; ~30–50 entities total, overlapping with E3 targets).

**Conditions.**

| ID | Description |
|---|---|
| **C3 (ordered)** | Process the chain in the four-layer order (definitions → lemmas → main theorems → corollaries). Each entity imports all declarations already produced for that document (*thesis context file*). Failed predecessors are stubbed with `sorry`. |
| **C2 (independent)** | Same entities, each formalized alone with its dependency bundle; results reused from E3. |

Use the best model from E3.

**Metrics.**
- Chain completion (C3 vs. C2).
- Full Success vs. Dependency-Compromised Success (taxonomy, Section 5.4.6.2).
- **Error propagation (H4):** P(downstream entity incorrect | some upstream incorrect) vs. P(downstream incorrect | all upstream correct). Use Fisher's exact test.
- **Reuse rate:** share of entities whose Lean code references earlier declarations from the context file, vs. redefining them locally.

**Outputs.**
- Per-chain table.
- One fully worked chain as a case-study figure: LaTeX → Lean per entity, with outcome labels.

**Done when.** All chains run in both conditions and propagation statistics are computed.

---

### E6 — Proof formalization · **Should** (own corpus) · **Could** (AutoformBench) · ~1–1.5 days

**Goal.** Keep proofs in scope with a feasible design, and test your source-native decomposition (Section 5.4.2, H5).

**Data.**
- **Own corpus:** 20–40 statements that are **FAITHFUL** (E4) and `mathlib_gap = a`, each with its LaTeX proof. Use the faithful Lean statement as the proof target.
- **AutoformBench subset (optional):** 20–25 tasks in algebra, number theory and analysis. **Timebox: if the repo isn't running within ~2 hours, drop this part.**

**Conditions (model P1).**

| ID | Mode |
|---|---|
| **P-A** | Whole proof, single pass, pass@4 |
| **P-B** | Whole proof + compiler-feedback loop (N = 8) |
| **P-C** | Source-native decomposition: generate a `have` skeleton from the LaTeX proof (all `sorry`), check that the skeleton compiles, then close each `sorry` independently with its own budget (N = 8 per subgoal) |

**Metrics.** Full Success rate · Partial Structural score (closed subgoals / total, P-C only) · MATS · FRC.

**Test.** H5: P-C vs. P-B on full success (McNemar) and on subgoal progress.

**Outputs.** Proof results table (own corpus; AutoformBench if run, shown as a lower bound for low-budget open models next to their reported frontier numbers).

**Done when.** All three modes are complete on the own-corpus subset.

---

### E7 — Component ablations · **Could** · ~0.5 day

**Goal.** Attribute gains to individual components (RQ3). **Pick at most two.**

**Setting.** Best E3 configuration with M1, on a fixed 60-entity subset.

| Ablation | Levels |
|---|---|
| Error preprocessing | formatted vs. raw compiler messages |
| Premise retrieval | top-k = 10 vs. none |
| History window | M = 1 vs. M = 3 |

**Metrics.** CSR, FCR, MATS (paired McNemar for each ablation).

**Outputs.** One ablation table.

---

### E8 — Failure analysis · **Must** · ~0.5 day (logs only, no new runs)

**Goal.** Explain the results; this becomes the core of the Discussion chapter.

**Procedure.**
1. FRC per experiment and condition, using the six-category taxonomy (Section 5.4.6.2) plus deviation types from E4.
2. Correctness vs. `mathlib_gap` and vs. `dep_depth`. Check whether the MathAtlas finding (correctness falls with depth; Mathlib-grounded entities do better) holds on research documents.
3. Results split by `source_type` (native vs. Mathpix) — **descriptive only**; report in threats to validity.
4. Select 5–6 qualitative examples, one per main failure mode, each showing LaTeX → Lean → error/deviation → explanation.
5. Cost analysis: GPU-hours and API cost per correct entity, compared with the budgets reported by the large efforts where available.

**Outputs.** FRC table; depth and gap figures; qualitative examples; cost table.

---

## 5. Schedule

| Day | Work | Experiments |
|---|---|---|
| **Thu 19 Nov (pm)** | Pin Lean/Mathlib; REPL server; log schema; smoke test | E0 |
| **Fri 20 Nov** | Entity extraction; bundles; select MathAtlas subset | E1 |
| **Sat 21 Nov** | E1 audit and labels; freeze targets; E2 reproduction check | E1, E2 step 1 |
| **Sun 22 Nov** | E2 configurations; start E3 overnight | E2 step 2, E3 |
| **Mon 23 Nov** | E3 runs; select chains; start human labeling | E3, E4 |
| **Tue 24 Nov** | E3 finishes; E5 runs; labeling continues | E3, E5, E4 |
| **Wed 25 Nov** | Second rater; judge calibration; trivialization check; freeze judge rule | E4 |
| **Thu 26 Nov** | Proof experiments (own corpus → AutoformBench if repo works) | E6 |
| **Fri 27 Nov** | Ablations (optional); failure analysis; tables and figures | E7, E8 |
| **Sat 28 – Sun 29 Nov** | Buffer; **results freeze**; start Results chapter | — |
| **Mon 30 Nov – Wed 2 Dec** | Write Results & Discussion; revise Chapters 1, 4, 5; **draft to advisor 2 Dec** | — |
| **3 – 10 Dec** | Advisor revisions; slides; rehearsal | — |
| **11 Dec** | Defense | — |

Run experiments overnight; use daytime for labeling, analysis and the mapping study.

**Cut order if behind:** E7 → AutoformBench part of E6 → E5 down to 2 chains → M2 in E3 restricted to C2. Never cut E0–E4 or E8.

---

## 6. Thesis document changes required

| Location | Change |
|---|---|
| Title | Remove "RL-based self-improvement" |
| Abstract / Resumo | SLR → systematic mapping study; rewrite the gap claim against 2026 work; corpus = arXiv theses + UnB papers; typos "Antificial", "Artifical" |
| 1.1.4, 1.3 | Reposition per Section 1.2 of this plan; cite AutoformBot, MathAtlas, AutoformBench, the numerical-analysis audit |
| 1.2 | Replace RQs with RQ1–RQ3 above; include real analysis |
| 1.4.2 | Objective 2: mapping study paper; add "benchmark-anchored evaluation" objective |
| Ch. 2 / Ch. 3 | Move RL/ReST, Axolotl, TRL, Nougat to future work or remove; add the REPL server, CriticLean, MathAtlas, AutoformBench |
| 4.2 | Mapping-study protocol (Petersen et al.), PRISMA kept for the selection flow; second search round (Jun 7 – Nov 30 2026) |
| 4.6 | Add threats: judge validity, benchmark-subset representativeness, Mathpix conversion noise, single-version pinning |
| 4.7 | Replace sprints 6–8 with the actual E0–E8 schedule |
| 5.2.1 | Corpus definition: arXiv theses (2025–26, native LaTeX) + UnB papers (Mathpix) |
| 5.3 | **Statements need a formalizer** (Goedel-Formalizer-V2), proofs a prover (Goedel-Prover-V2) |
| 5.5 | Remove (RL) → future work |
| 5.6 | Add FCR, judge protocol, MathAtlas/AutoformBench as external references; fix "five conditions" in Table 8 (there are four, and B3/EC are now future work) |
| New Ch. 6–7 | Results (E0–E8) and Discussion |

---

## 7. Threats to validity (draft for Section 4.6)

1. **Judge validity.** FCR depends on the LLM judge; mitigated by human labels on ~200 items, a second rater on 50, and reporting judge–human agreement.
2. **Benchmark subset.** MathAtlas/AutoformBench are subsampled to matching domains; results may not generalize to the full benchmarks. Subset IDs are published.
3. **Conversion noise.** UnB papers are Mathpix-converted (no LaTeX sources exist); symbol errors may propagate. Audited in E1 and reported by source type in E8.
4. **Contamination.** Documents are from 2025–2026, after the models' training cutoffs, but overlap with arXiv preprints can't be fully ruled out.
5. **Single annotator for taxonomy.** Mitigated partially by the second rater in E4.
6. **Version pinning.** All results hold for one Lean/Mathlib version; Mathlib evolves quickly.
7. **Small samples.** ~150 entities and 4–6 chains; all results reported with CIs and treated as exploratory where CIs overlap.

---

## 8. Deliverables checklist

- [ ] `entities.jsonl`, `bundles.jsonl`, chain list, subset IDs (released)
- [ ] All run logs (`runs/*.jsonl`) and analysis scripts
- [ ] Human labels (`labels/`) with κ
- [ ] Lean outputs for all correct entities (open-source repository)
- [ ] Tables: E1 audit · E2 reference · E3 main · E4 agreement · E5 chains · E6 proofs · E7 ablations · E8 failures and cost
- [ ] Figures: context × model FCR · attempts-to-success curve · FCR vs. depth/gap · deviation types · worked chain example
- [ ] Results and Discussion chapters
- [ ] Paper 2 outline (venues to check: CICM 2027, BRACIS 2027, AI4Math workshop @ ICML 2027)

---

## 9. References added in this plan

- Gloeckle, F. et al. *Automatic Textbook Formalization.* arXiv:2604.03071, 2026. https://arxiv.org/abs/2604.03071
- Rammal, A. et al. *Formalizing Mathematics at Scale* (AutoformBot / ATLAS). arXiv:2605.29955, 2026. https://arxiv.org/abs/2605.29955
- *MathAtlas: A Benchmark for Autoformalization in the Wild.* arXiv:2605.14061, 2026. https://arxiv.org/abs/2605.14061
- Arnal, C. et al. *AutoformBench: A Lean Formalization Benchmark for Advanced Mathematics.* NeurIPS 2026. https://github.com/facebookresearch/autoformbench
- Meek, T. et al. *Formalizing Numerical Analysis: An Agent Pipeline and Quality Audit Beyond Kernel Acceptance.* arXiv:2606.14000, 2026. https://arxiv.org/abs/2606.14000
- Goedel-LM. *Goedel-Formalizer-V2* (8B / 32B). https://huggingface.co/Goedel-LM/Goedel-Formalizer-V2-32B
- Lin, Y. et al. *Goedel-Prover-V2.* 2025.
- Weng, K. et al. *Autoformalization in the Era of Large Language Models: A Survey.* arXiv:2505.23486, 2025.
- Petersen, K. et al. *Guidelines for conducting systematic mapping studies in software engineering: An update.* IST, 2015.

