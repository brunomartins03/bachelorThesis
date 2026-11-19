# RLMEval: Evaluating Research-Level Neural Theorem Proving

*Auguste Poiroux, Antoine Bosselut, Viktor Kunčak* — 2025 — Findings of the Association for Computational Linguistics: EMNLP 2025

## Bibliographic data

| Field | Value | Basis | Confidence | Location |
|---|---|---|---|---|
| Title | RLMEval: Evaluating Research-Level Neural Theorem Proving | stated | high | Title, p.1 (proc. p.10946) |
| Authors | Auguste Poiroux; Antoine Bosselut; Viktor Kunčak | stated | high | Author block, p.1 |
| Year first version | 2025 | stated | medium | Page header, p.1 |
| Venue | Findings of the ACL: EMNLP 2025, pp. 10946–10957 | stated | high | Page header and footer, p.1 |
| Venue type | conference (Findings volume) | stated | high | Page header, p.1 |
| Peer review status | peer-reviewed | inferred | medium | Page header, p.1 |
| arXiv ID | not reported | stated | high | — |
| DOI | not reported | stated | high | — |

Notes:

- **Authors:** EPFL, Switzerland. File name is rlme_val.pdf.
- **Year first version:** The PDF is the proceedings version and gives no preprint date. Any earlier version would still be inside the range (2022 onwards).
- **Peer review status:** Findings papers go through the main-conference review. The PDF does not describe the process, so this is inferred.

## Eligibility

**Decision:** borderline (leaning include)  
**Exclusion codes:** none applied (E1 is the risk)

**Reason:** This is a benchmark for two tasks: neural theorem proving (formal statement → formal proof, with no translation) and *proof autoformalization* (informal proof + formal statement → formal Lean proof). The second task is informal → formal at the proof level, which your inclusion criterion covers ("any granularity"). English, 2025, inside the protocol range.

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

- prompting (existing provers used as released, with no weight updates)
- Other: repeated sampling, scored as pass@k up to k = 128

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. 4 p.3; Appendix A.1 p.7

> The evaluation of models for both Neural Theorem Proving (NTP) and Proof Autoformalization tasks was conducted using sampling-based decoding to compute pass@128.

*Justification:* Evaluation-only paper. The models were fine-tuned or RL-trained by their original authors, but nothing is trained here. There is no repair loop, no agent, and no retrieval. Models get in-file context, which is provided rather than retrieved. The prompt format (how the informal proof and context are inserted) is not described.

## Models used

| Name | Weights | Size | Role |
|---|---|---|---|
| Llemma 7B | open (inferred) | 7B | Baseline (math-pretrained, not a prover) |
| DeepSeek-Prover-V1.5-RL | open (inferred) | not reported | Evaluated prover |
| DeepSeek-Prover-V2-7B | open (inferred) | 7B | Evaluated prover (best model) |
| Goedel-Prover-SFT | open (inferred) | not reported | Evaluated prover |
| KiminaProver-Preview-7B | open (inferred) | 7B | Evaluated prover |

**Basis:** stated · **Confidence:** high · **Location:** Sec. 4 p.3; Table 4 p.8

> Our baseline model is Llemma 7B (Azerbayev et al., 2023b), a model pretrained on mathematics, but not for proof-search specifically.

*Justification:* Open weights are inferred from "accessed via a local vLLM server on H100 80GB GPUs" (A.1). Sizes come from the model names; the paper does not state the sizes of DeepSeek-Prover-V1.5-RL and Goedel-Prover-SFT.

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

Other: individual blueprint theorems from six projects, each solved separately, each with the ground-truth project context that precedes it

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. 3 p.2–3; Sec. 4 p.3

> RLMEval comprises 613 theorems from the 6 Lean projects detailed in Table 1.

*Justification:* The items depend on each other in the source projects, but the model does not formalize a chain. Each theorem is attempted alone, given the human-written context. "Set of independent problems" undersells the dependency structure, and "section/chapter" oversells what the model does.

## Input domain

graduate/research-level

**Basis:** stated · **Confidence:** high · **Location:** Abstract p.1; Table 1 p.3

> focusing on research-level mathematics from real-world Lean formalization projects.

*Justification:* Projects cover analysis (Carleson), number theory (FLT, FLT3), combinatorics (PFR), analytic number theory (PNT) and information/probability theory (testing-lower-bounds).

## Input format

Other: natural-language informal proof from the project blueprint, plus the formal Lean statement and in-file Lean context

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. 3 p.3; Appendix A.3 pp.11–12

> RLMEval leverages existing Lean blueprint projects (Massot, 2025), which curate high-quality alignments between natural language mathematics and their formal counterparts.

*Justification:* The appendix samples show informal proofs with mathematical notation and blueprint labels (e.g. `lmm:lambda_not_dvd_y`). The paper does not say whether the raw LaTeX or rendered text is passed to the model.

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
| RLM25 (research-level statement autoformalization) | existing (same authors; design inspiration only) |
| MiniF2F, ProofNet, PutnamBench, miniCTX | existing (discussed only) |

**Basis:** stated · **Confidence:** high · **Location:** Sec. 2 p.2; Sec. 3 p.2; Table 1 p.3

> RLMEval comprises 613 theorems from the 6 Lean projects detailed in Table 1.

*Justification:* Per-project counts in Table 1 sum to 613 (110 + 52 + 144 + 99 + 84 + 124).

## Evaluation types

- downstream (Lean-verified proof of the given statement)

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. 4, p.3

> Our primary metric is pass@k, which measures the percentage of problems solved with at least one successful proof among k generated attempts.

*Justification:* A proof that Lean accepts is correct for the given statement. That is stronger than "it compiles" and is closest to your "downstream/provability" code. **No check of semantic alignment with the informal proof is done**, so for proof autoformalization this is proof validity only. Proof length is also analysed (Table 3, Fig. 3).

## Metrics

- pass@k (%) for k = 1, 32, 128; pass@128 is the headline
- Proof length in lines (average and maximum, comments trimmed), compared with human proofs

**Basis:** stated · **Confidence:** high · **Location:** Sec. 4 p.3; Tables 3, 5, 6 pp.5, 8–9

> For our main results, we use k = 128 samples per problem

## Headline results

- **Best model (DeepSeek-Prover-V2-7B), pass@128:** proof autoformalization 10.3% (normal) and 16.7% (easy); neural theorem proving 8.8% (normal) and 14.7% (easy).
- **Per project:** up to 32.1% on FLT3, at most 2.73% on Carleson.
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
4. CONTAMINATION RISK FOR RECENT PROVERS: blueprint projects (formal proofs included) are public on GitHub. DeepSeek-Prover-V2, Goedel and Kimina were released in 2025, after the projects started. The authors acknowledge this but give no overlap analysis. Their argument that contamination would only inflate already-low scores is fair. *(Limitations, p.5)*
5. PROMPT NOT DESCRIBED: how the informal proof and in-file context are put into each model's prompt is not reported, and the provers were trained on different prompt formats. Differences between models may partly reflect formatting. *(Sec. 4; App. A.1)*
6. COPY-PASTE ERROR: the Table 4 caption says "128 samples per **RLM25** entry"; RLM25 is the authors' separate statement-autoformalization benchmark. *(Table 4, p.8)*
7. SAME PROJECTS AS RLM25, DIFFERENT COUNTS: the companion paper in this batch (Poiroux et al., "Reliable Evaluation…", file `reliable_eval_bench.pdf`) builds RLM25 from the same six projects with 619 items (Carleson 111, FLT 56, PFR 145) vs 613 here (110, 52, 144). The difference is not explained; it may come from filtering theorems that have proofs. *(Table 1 p.3; cross-paper)*
8. BENCHMARK DETAILS ARE THIN: this is a Findings paper of about 5 pages. Extraction and alignment of blueprint items are not described here, apparently inherited from RLM25. *(Sec. 3, p.2)*
9. CODING DIFFICULTY: scope and formalized object do not fit the categories well: proof-only formalization, with items that depend on each other but are evaluated one at a time with gold context. I used "Other" for scope. *(—)*
