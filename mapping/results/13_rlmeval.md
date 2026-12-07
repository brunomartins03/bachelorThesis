# RLMEval: Evaluating Research-Level Neural Theorem Proving

*Auguste Poiroux, Antoine Bosselut, Viktor Kunčak* — 2025 — Findings of the Association for Computational Linguistics: EMNLP 2025

## Bibliographic data

| Field | Value | Basis | Confidence | Location |
|---|---|---|---|---|
| Study ID | 13 | — | high | File prefix (`13_rlmeval.md`) |
| Title | RLMEval: Evaluating Research-Level Neural Theorem Proving | stated | high | Title, p.1 (proc. p.10946) |
| Authors | Auguste Poiroux; Antoine Bosselut; Viktor Kunčak | stated | high | Author block, p.1 |
| Year first version | 2025 | stated | medium | Page header, p.1 |
| Venue | Findings of the ACL: EMNLP 2025, pp. 10946–10957 | stated | high | Page header and footer, p.1 |
| Venue type | conference | stated | high | Page header, p.1 (Findings volume) |
| Peer review status | peer-reviewed | inferred | medium | Page header, p.1 |
| arXiv ID | not reported | stated | high | — |
| DOI | not reported | stated | high | — |

Notes:

- **Authors:** EPFL, Switzerland. File name is rlme_val.pdf.
- **Year first version:** The PDF is the proceedings version and gives no preprint date. Whether an earlier preprint exists is a researcher version-resolution step (protocol §5), not answerable from the PDF.
- **Venue type:** The paper appears in the Findings volume of EMNLP 2025, coded as conference.
- **Peer review status:** Findings papers go through the main-conference review. The PDF does not describe the process, so this is inferred.

## Eligibility

**Decision:** include  
**Exclusion codes:** none

*Notes:* borderline at extraction (E1 was the risk, see justification); included after discussion with the advisor (December 2026).

**Reason:** This is a benchmark for two tasks: neural theorem proving (formal statement → formal proof, with no translation) and *proof autoformalization* (informal proof + formal statement → formal Lean proof). The second task is informal → formal at the proof level, which your inclusion criterion covers ("any granularity"). English. E5 check: first version 2025 (per PDF), inside the protocol date range Jan 2022 – search date (2026).

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 3, p.3

> Proof Autoformalization: Given an informal (natural language) proof and its corresponding formal statement, generate a complete, verifiable Lean proof.

*Justification:* Why this is borderline:
- **The proof-autoformalization part is really guided proving.** It is scored only by whether Lean accepts *some* proof of the given statement. Nothing checks that the generated proof follows the informal proof.
- **The evaluated models are theorem provers.** They are existing provers (DeepSeek-Prover, Goedel, Kimina), not autoformalizers.
- **Half the paper has no translation step.** The NTP results fall under E1.
- **Why it still leans include:** proof autoformalization is named as a core task, has its own results, and the research-level, project-context setting is directly relevant to your document-level question.

## Paper type

resource

**Basis:** stated · **Confidence:** high · **Location:** Sec. 1 Contributions, p.1

> RLMEval: A novel evaluation benchmark for research-level neural theorem proving and proof autoformalization.

*Justification:* The contributions are the benchmark plus an evaluation of existing models. No new generation method is proposed. The supporting tool LeanInteract (a Lean REPL interface backported to 41 Lean versions) is infrastructure.

## AI strategy

- prompting

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. 4 p.3; Appendix A.1 p.7

> The evaluation of models for both Neural Theorem Proving (NTP) and Proof Autoformalization tasks was conducted using sampling-based decoding to compute pass@128.

*Justification:* Existing provers are used as released, with no weight updates (prompting). Repeated sampling (pass@k up to k = 128) is an evaluation protocol, not a separate strategy, so it is recorded here rather than as an `Other` value. Evaluation-only paper. The models were fine-tuned or RL-trained by their original authors, but nothing is trained here. There is no repair loop, no agent, and no retrieval. Models get in-file context, which is provided rather than retrieved. The prompt format (how the informal proof and context are inserted) is not described.

## Models used

| Name | Weights | Size | Role |
|---|---|---|---|
| Llemma 7B | not reported | 7B | Baseline (math-pretrained, not a prover) |
| DeepSeek-Prover-V1.5-RL | not reported | not reported | Evaluated prover |
| DeepSeek-Prover-V2-7B | not reported | 7B | Evaluated prover (best model) |
| Goedel-Prover-SFT | not reported | not reported | Evaluated prover |
| KiminaProver-Preview-7B | not reported | 7B | Evaluated prover |

**Basis:** stated · **Confidence:** high · **Location:** Sec. 4 p.3; Table 4 p.8

> Our baseline model is Llemma 7B (Azerbayev et al., 2023b), a model pretrained on mathematics, but not for proof-search specifically.

*Justification:* The paper never states weight openness or links weights; local serving ("accessed via a local vLLM server on H100 80GB GPUs", A.1) suggests open weights, but per protocol §7.3 openness is recorded as "not reported". Sizes come from the model names; the paper does not state the sizes of DeepSeek-Prover-V1.5-RL and Goedel-Prover-SFT.

## Feedback signals

- none

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 4, p.3

> Our primary metric is pass@k, which measures the percentage of problems solved with at least one successful proof among k generated attempts.

*Justification:* Samples are independent and Lean is used only to score them. Prover output is the evaluation, not feedback to the generator.

## Context handling

In-file context, plus two library-access modes. Models receive everything preceding the target theorem in its file (definitions, lemmas, imports).
- **Easy mode:** all project lemmas are available, including auxiliary lemmas not in the blueprint.
- **Normal mode:** auxiliary (non-blueprint) lemmas are removed.

**Basis:** stated · **Confidence:** high · **Location:** Sec. 3 p.3; Sec. 4 p.3

> For each theorem, models receive the full in-file context up to the point where the proof is to be generated, including all preceding definitions, lemmas, and imports within that specific file.

*Justification:* The context is the ground-truth project, not the model's own earlier outputs. The authors state that cross-file or project-wide context is not provided (Limitations, "Context").

## Formalized object

- proof

**Basis:** stated · **Confidence:** high · **Location:** Sec. 3, p.3

> generate a complete, verifiable Lean proof.

*Justification:* The formal statement is given, so only the proof is generated.

## Scope

set of independent problems

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. 3 p.2–3; Sec. 4 p.3

> RLMEval comprises 613 theorems from the 6 Lean projects detailed in Table 1.

*Justification:* Individual blueprint theorems from six projects, each solved separately with the ground-truth project context that precedes it. The items depend on each other in the source projects, but the model does not formalize a chain, so "section/chapter" would overstate what the model does. Coded like RLM25 in #15 (Reliable eval) for consistency; the dependency structure is recorded here and under Document-level relevance.

## Granularity level (derived)

- Proof

**Basis:** inferred · **Confidence:** high · **Location:** —

*Justification:* derived per protocol §7.2 from formalized_object=proof and scope=set of independent problems.

## Input domain

graduate/research-level

**Basis:** stated · **Confidence:** high · **Location:** Abstract p.1; Table 1 p.3

> focusing on research-level mathematics from real-world Lean formalization projects.

*Justification:* Projects cover analysis (Carleson), number theory (FLT, FLT3), combinatorics (PFR), analytic number theory (PNT) and information/probability theory (testing-lower-bounds).

## Input format

- natural language
- Other: formal Lean statement and in-file Lean context

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. 3 p.3; Appendix A.3 pp.11–12

> RLMEval leverages existing Lean blueprint projects (Massot, 2025), which curate high-quality alignments between natural language mathematics and their formal counterparts.

*Justification:* The informal input is the natural-language proof from the project blueprint; the formal statement and preceding in-file Lean context are also given. The appendix samples show informal proofs with mathematical notation and blueprint labels (e.g. `lmm:lambda_not_dvd_y`). The paper does not say whether the raw LaTeX or rendered text is passed to the model.

## Target formal system

- Lean 4

**Basis:** stated · **Confidence:** high · **Location:** Sec. 1 p.1; Sec. 3 p.2; Table 1 p.3

> a benchmark for evaluating neural theorem proving and proof autoformalization on research-level mathematics within contemporary Lean 4 projects.

*Justification:* LeanInteract supports Lean v4.7.0-rc1 to v4.19.0. The projects use v4.7.0-rc2 to v4.14.0-rc3.

## Libraries used

The six Lean blueprint projects (Carleson, FLT, PFR, PNT, FLT3, testing-lower-bounds) with their dependencies. Mathlib is never named in the paper.

**Basis:** stated · **Confidence:** medium · **Location:** Table 1, p.3

> Lean Blueprint projects used to build RLMEval. We obtained agreement from the primary authors of these projects to evaluate our models on them.

*Justification:* Mathlib is implied by the appendix code (e.g. `Finset`, `Icc`), but the paper does not state it. Code it as implicit only if your scheme allows that.

## Datasets / benchmarks

| Name | Status |
|---|---|
| RLMEval (613 blueprint theorems from 6 Lean projects) | introduced by this paper |

**Basis:** stated · **Confidence:** high · **Location:** Sec. 2 p.2; Sec. 3 p.2; Table 1 p.3

> RLMEval comprises 613 theorems from the 6 Lean projects detailed in Table 1.

*Justification:* Per-project counts in Table 1 sum to 613 (110 + 52 + 144 + 99 + 84 + 124). RLM25 (research-level statement autoformalization; cited as Poiroux et al., 2024) is cited only as design inspiration for RLMEval, and miniF2F, ProofNet, PutnamBench and miniCTX are discussed only in related work (Sec. 2); none is used in any experiment, so they are not listed.

## Evaluation types

- syntactic

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. 4, p.3

> Our primary metric is pass@k, which measures the percentage of problems solved with at least one successful proof among k generated attempts.

*Justification:* The score is whether Lean accepts the generated proof of the given statement. Per protocol §7.3, checking that a produced artifact (statement or proof) compiles/type-checks is *syntactic*; for a proof, Lean acceptance also means the proof is valid for the given statement. **The paper evaluates ONLY syntactic validity in this sense.** **No check of semantic alignment with the informal proof is done**, so for proof autoformalization this is proof validity only. Proof length is also analysed (Table 3, Fig. 3).

## Metrics

- pass@k (%) for k = 1, 32, 128; pass@128 is the headline
- Proof length in lines (average and maximum, comments trimmed), compared with human proofs

**Basis:** stated · **Confidence:** high · **Location:** Sec. 4 p.3; Tables 3, 5, 6 pp.5, 8–9

> For our main results, we use k = 128 samples per problem

## Headline results

- **Best model (DeepSeek-Prover-V2-7B), pass@128:** proof autoformalization 10.3% (normal) and 16.7% (easy); neural theorem proving 8.8% (normal) and 14.7% (easy).
- **Per project:** up to 32.1% on FLT3; Carleson at most 2.73% in normal mode (Table 5 shows 3.64% in easy mode, p@128; see flag 10).
- **Value of the informal proof:** it adds about 1.5 points (8.8% → 10.3%, normal mode).

**Basis:** stated · **Confidence:** high · **Location:** Abstract p.1; Sec. 4 p.4; Fig. 1 p.4; Table 5 p.8

> DeepSeek-Prover-V2-7B, the best-performing model, achieves only 10.3 % pass@128 on proof autoformalization (normal mode)

## Human in the loop

fully automatic

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 4, p.3

> We evaluate several LLMs on the RLMEval tasks.

*Justification:* Generation and scoring are automatic. Humans only supplied the source data (expert-written blueprint projects) and did a manual inspection of proof verbosity (Sec. 4).

## Research type

validation research

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. 4, p.3

> Our evaluation on RLMEval examines their ability to generalize to research-level mathematics.

*Justification:* Models are evaluated offline on a benchmark. "Evaluation research" is arguable because the data come from real projects, but the models are not used in practice.

## Research method

controlled experiment/benchmark evaluation

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 4, p.3

> Figure 1 presents the main pass@128 rates for both neural theorem proving and proof autoformalization tasks, comparing “easy” and “normal” modes.

## Quality checklist

| Question | Answer | Basis | Confidence | Location | Justification |
|---|---|---|---|---|---|
| Q1 method clearly described | partial | inferred | medium | Sec. 3–4; App. A | Tasks, modes, models and sampling hyperparameters are clear. Missing: prompt format (how the informal proof is inserted), how blueprint theorems were extracted and aligned (only "inspired by RLM25"), and how the "Total" column is computed. |
| Q2 empirical evidence | yes | stated | high | Fig. 1; Tables 5–6 | Five models, two tasks, two modes, three k values. |
| Q3 peer review status identifiable | yes | stated | high | p.1 header | Findings of EMNLP 2025. |

## Artifacts released

| Item | Value |
|---|---|
| Code | LeanInteract Python interface released (cited as a GitHub project; the URL is a hyperlink and is not printed) |
| Data | RLMEval released under Apache 2.0 (hyperlinked from the name; the URL is not printed) |
| Models | not applicable (no models trained) |

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 1 footnote 1 p.1; Sec. 3 p.2; references p.6

> We release it along with a dedicated Python interface, LeanInteract, for robust communication with the Lean proof assistant

## Stated limitations

- Possible data contamination for models released after the projects started (only Llemma 7B predates them)
- Limited scaling: pass@128 and the 7B DeepSeek-Prover-V2 (not the 671B one), so results likely underestimate the state of the art
- Context: only in-file context is given, which may disadvantage provers trained on self-contained theorems
- Informal proofs in the blueprints can be cryptic without broader project context (e.g. the PFR sample)

**Basis:** stated · **Confidence:** high · **Location:** Limitations, pp.5–6

> some informal proofs in RLMEval can be cryptic without broader project context, using shorthand references to other theorems or principles.

## Stated future work

- New annual RLMEval versions with more recent projects, to limit contamination
- Better context retrieval (RAG, summarizing or filtering premises from the whole project and its dependencies)
- Better use of informal proofs, possibly with added context
- Techniques for lemma discovery or generation

**Basis:** stated · **Confidence:** high · **Location:** Sec. 3 p.2; Sec. 5 p.5; Limitations p.6

> Future work should investigate optimal context retrieval strategies for these research-level tasks, moving beyond simple in-file truncation.

## Document-level relevance

direct

**Basis:** stated · **Confidence:** high · **Location:** Sec. 4 p.4; Sec. 5 p.5; Limitations p.6

> Access to these intermediate results improved performance by up to 6%, suggesting that enhanced techniques for lemma discovery or generation could be valuable directions for future research.

*Justification:*
- **Research-level, real projects:** items come from real formalization projects whose results depend on each other.
- **Easy vs normal mode:** this directly measures how much access to auxiliary lemmas matters.
- **Informal proofs refer to other items:** they cite other blueprint items by label, which shows why cross-item context is needed.
- **Context:** the authors identify project-wide context retrieval as the open problem.
- **Caveat:** only proofs are formalized; statements and definitions are given.

## Candidate keywords

- research-level benchmark
- proof autoformalization
- neural theorem proving
- Lean blueprint projects
- project / in-file context
- auxiliary lemma access (easy vs normal mode)
- pass@k sampling
- data contamination control (versioned benchmark)
- Lean 4 multi-version tooling (LeanInteract)

**Basis:** inferred · **Confidence:** high · **Location:** Abstract, p.1

> RLMEval targets the evaluation of neural theorem proving and proof autoformalization on challenging research-level theorems by leveraging real Lean Blueprint formalization projects.

*Justification:* Keywords chosen to describe the approach.

## Reviewer flags

1. HEADLINE IS A PROJECT AVERAGE: the "Total" column in Tables 5–6 is the unweighted mean of the six project scores, not the share of the 613 theorems. For DeepSeek-Prover-V2-7B (proof autoformalization, normal, pass@128) the per-project counts are 3/144, 27/84, 3/110, 6/52, 13/124, 3/99 = 55/613 = **9.0%** over theorems, while the mean of project percentages is 10.33%. The abstract reports "10.3% pass rate" next to "613 theorems". This is my arithmetic; the paper does not say how Total is computed. *(Abstract p.1; Table 5 p.8)*
2. CONTRADICTION IN TEXT: "virtually all LLM-generated proofs are **longer** than the corresponding human proofs" contradicts Table 3 (models 2.5–6.0 lines vs 16.6 for humans) and the sentence's own conclusion (models succeed on theorems with "concise proof strategies"). It should probably read "shorter". *(Sec. 4, p.5)*
3. THE "PROOF AUTOFORMALIZATION" SCORE ONLY CHECKS PROOF VALIDITY: any Lean-accepted proof counts, whether or not it follows the informal proof. The informal proof adds only about 1.5 points over plain NTP, and KiminaProver does better without project lemmas than with them (4.17 vs 3.59). The task is barely distinguishable from guided theorem proving. *(Sec. 4 p.4; Table 5 p.8)*
4. CONTAMINATION RISK FOR RECENT PROVERS: blueprint projects (formal proofs included) are public on GitHub. The paper says only that the other models "have been released more recently" than Llemma (it cites DeepSeek-Prover-V2, Goedel and Kimina as 2025 works; no release dates are given). The authors acknowledge this but give no overlap analysis. Their argument that contamination would only inflate already-low scores is fair. *(Limitations, p.5)*
5. PROMPT NOT DESCRIBED: how the informal proof and in-file context are put into each model's prompt is not reported, and the provers were trained on different prompt formats. Differences between models may partly reflect formatting. *(Sec. 4; App. A.1)*
6. COPY-PASTE ERROR: the Table 4 caption says "128 samples per **RLM25** entry"; RLM25 is the authors' separate statement-autoformalization benchmark. *(Table 4, p.8)*
7. CROSS-PAPER (not from this PDF; source: #15 Reliable eval, Table 3 p.5): #15 builds RLM25 from the same six projects with 619 items (Carleson 111, FLT 56, PFR 145) vs 613 here (110, 52, 144). This PDF does not explain the difference; it may come from filtering theorems that have proofs. *(Table 1 p.3)*
8. BENCHMARK DETAILS ARE THIN: this is a Findings paper of about 5 pages. Extraction and alignment of blueprint items are not described here, apparently inherited from RLM25. *(Sec. 3, p.2)*
9. CODING DIFFICULTY: scope and formalized object do not fit the categories well: proof-only formalization, with items that depend on each other but are evaluated one at a time with gold context. Scope is coded "set of independent problems" (protocol v1.1; previously "Other"). *(—)*
10. INTERNAL INCONSISTENCY (CARLESON): Sec. 4 text says Carleson "presents a greater challenge (max 2.73 %)", which matches normal mode, but Table 5 (DeepSeek-Prover-V2-7B, easy, p@128) gives 3.64% on Carleson. *(Sec. 4 p.4; Table 5 p.8)*

## Revision log (protocol v1.1, 2026-11-24)

| # | Field | Old → New | Reason |
|---|---|---|---|
| 1 | Study ID | (absent) → 13 | §7.1: Study ID = file prefix |
| 2 | Eligibility decision | "borderline (leaning include)" → "borderline"; "leaning include" moved to notes | §7 cell rule; decision unchanged (researcher has not decided) |
| 3 | Exclusion codes | "none applied (E1 is the risk)" → "none"; E1 risk moved to notes | §7 cell rule |
| 4 | Eligibility reason (E5) | "inside the protocol range" → explicit Jan 2022 – search date (2026), in range | §5 / §7.3 date range |
| 5 | Year first version note | "any earlier version would be in range" → version resolution flagged as researcher step | §5 version rule |
| 6 | AI strategy | prompting + "Other: repeated sampling" → prompting; qualifier and sampling moved to justification | §7 cell rule; repeated sampling is evaluation protocol, a fitting value exists |
| 7 | Models used (weights, 5 models) | "open (inferred)" → "not reported" | §7.3 model openness: not stated, no weights linked |
| 8 | Scope | "Other: individual blueprint theorems …" → "set of independent problems" | §7.1 controlled value fits; consistent with RLM25 coding in #15 |
| 9 | Granularity level (derived) | (absent) → Proof | §7.2 from formalized_object=proof, scope=set of independent problems |
| 10 | Input format | "Other: NL informal proof + formal statement + context" → natural language; Other: formal Lean statement and in-file Lean context | §7 cell rule, multi-valued |
| 11 | Datasets | "MiniF2F" → "miniF2F"; RLM25 status qualifier "same authors" replaced by citation from this PDF | §7.3 canonical names |
| 12 | Evaluation types | downstream → syntactic | §7.3: proof compile/type-check = syntactic |
| 13 | Headline results | "at most 2.73% on Carleson" → normal mode 2.73%, easy mode 3.64% (Table 5) | Verification report; confirmed in PDF Table 5 p.8 |
| 14 | Reviewer flag 4 | "released in 2025" → "cited as 2025 works; 'released more recently'" | Only the PDF is a source (Limitations p.5) |
| 15 | Reviewer flag 7 | labelled as cross-paper (source #15 Reliable eval) | §7.3 cross-references |
| 16 | Reviewer flag 9 | scope note updated | follows change 8 |
| 17 | Reviewer flag 10 | (new) Carleson text vs Table 5 inconsistency | Verification report; confirmed in PDF |
| 18 | Venue type (2026-11-26) | "conference (Findings volume)" → "conference"; Findings note moved to location/notes | cell rule §7.1 |
| 19 | Datasets (2026-11-26) | removed RLM25 ("existing (design inspiration only)") and miniF2F, ProofNet, PutnamBench, miniCTX ("existing (discussed only)"); mentioned in justification | §7.3 consistency (datasets only discussed are not listed, as in #1, #2, #4, #11); cell rule §7.1 for the status qualifiers |
