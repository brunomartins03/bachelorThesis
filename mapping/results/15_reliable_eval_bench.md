# Reliable Evaluation and Benchmarks for Statement Autoformalization

*Auguste Poiroux, Gail Weiss, Viktor Kunčak, Antoine Bosselut* — 2025 — Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing (EMNLP 2025)

## Bibliographic data

| Field | Value | Basis | Confidence | Location |
|---|---|---|---|---|
| Study ID | 15 | — | high | File prefix (`15_reliable_eval_bench.md`) |
| Title | Reliable Evaluation and Benchmarks for Statement Autoformalization | stated | high | Title, p.1 (proc. p.17947) |
| Authors | Auguste Poiroux; Gail Weiss; Viktor Kunčak; Antoine Bosselut | stated | high | Author block, p.1 |
| Year first version | 2025 | stated | low | Page header, p.1 |
| Venue | EMNLP 2025 (main proceedings), pp. 17947–17969 | stated | high | Page header and footer, p.1 |
| Venue type | conference | stated | high | Page header, p.1 |
| Peer review status | peer-reviewed | inferred | high | Page header p.1; App. A.2 p.12 ("before the reviewing process") |
| arXiv ID | not reported | stated | high | — |
| DOI | not reported | stated | high | — |

Notes:

- **Authors:** EPFL, Switzerland. File name is reliable_eval_bench.pdf.
- **Year first version:** Confidence is low. The PDF shows only the 2025 proceedings and gives no preprint date or arXiv ID; it says only that ProofNetVerif/ProofNet# were "publicly shared with the Lean community several months before the reviewing process" (App. A.2). An earlier preprint cannot be established from this PDF. **Researcher check required** in the version-resolution step (§5), because RQ3 timelines depend on it; a cross-paper hint is in reviewer flag 10. Inside the range either way.

## Eligibility

**Decision:** include  
**Exclusion codes:** none

**Reason:** About evaluating and improving NL → Lean 4 statement autoformalization. It introduces a metric (BEq+), a metric-validation dataset (ProofNetVerif) and two benchmarks (ProofNet#, RLM25), and runs a systematic evaluation of sampling, filtering and selection methods. English. E5 check: first version 2025 (per PDF), inside the protocol date range Jan 2022 – search date (2026).

**Basis:** stated · **Confidence:** high · **Location:** Abstract, p.1

> In this work, we present a comprehensive approach combining improved metrics, robust benchmarks, and systematic evaluation, to fill this gap.

## Paper type

method+resource

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 1 Contributions, p.2

> We develop BEq+, a reference-based metric for statement autoformalization based on deterministic symbolic computation and running exclusively on a CPU.

*Justification:*
- **Method:** BEq+, an evaluation method.
- **Resources:** ProofNetVerif, ProofNet# and RLM25.
- **Evaluation:** the generation pipeline (sample → type-check filter → select) combines existing techniques; the authors present it as evaluation standards, not a new generator.
- **Alternative codes:** "resource" (evaluation-focused) is also defensible, as is "evaluation-only" for the autoformalization experiments specifically.

## AI strategy

- prompting
- neuro-symbolic
- fine-tuning

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 5, pp.5–6; App. A.3 pp.12–13

> The method is composed of three steps: (1) sampling, (2) type-check filtering, and then (3) selecting.

*Justification:* The paper's object of study is a set of evaluated generation approaches, so their strategies are coded (qualifiers below, not in the values).
- **Prompting:** 12-shot ICL (ProofNet#) and in-file-context prompting (RLM25), with no weight updates.
- **Neuro-symbolic:** symbolic equivalence used for *candidate selection* inside generation (Li et al.'s equivalence-class method, re-implemented in Lean with BEq+; Sec. 5 p.5, App. A.3.3) — this is a generation-side use per §7.3. Qualifier: tested only (n ≤ 50); it did not beat Self-BLEU and was dropped. BEq+ used as the evaluation metric is coded in evaluation_types (semantic-automatic), not here.
- **Fine-tuning:** qualifier: evaluated baselines only (MMA- and Lean-Workbook-fine-tuned Llemma-7B / Llama3-8B; "coupled with … a fine-tuning on either MMA … or Lean Workbook", App. A.8). Who fine-tuned them and how is not described. Drop if the researcher codes baselines out.
- **Pipeline:** sample → type-check filter → selection (majority voting / Self-BLEU), up to n = 1000 samples; previously coded as `Other`, now described here because prompting + selection covers it.
- **Filtering is not fixed-pipeline-with-feedback:** type-check filtering discards candidates. There is no repair loop and nothing goes back to the generator.
- **Not included:** no agents, no retrieval.

## Models used

| Name | Weights | Size | Role |
|---|---|---|---|
| Llemma-7B | open | 7B | Main evaluated model (ICL, MMA and Lean Workbook fine-tunes) |
| Llemma-34B | open | 34B | Evaluated model |
| Llama3-8B-Instruct | not reported | 8B | Evaluated model (ICL, MMA fine-tune) |
| GPT-4o (gpt-4o-2024-05-13) | not reported | not reported | Evaluated model |
| GPT-4-turbo (gpt-4-turbo-2024-04-09) | not reported | not reported | Baseline (Table 8) |
| Codex | not reported | not reported | Numbers copied from Azerbayev et al. (Lean 3) for comparison |
| DeepSeek-Prover-V1.5 | not reported | not reported | Used only while building ProofNet#, to find exploitable flaws in reference formalizations |

**Basis:** stated · **Confidence:** high · **Location:** Sec. 6.1 p.6; Table 8 p.15; App. A.2 p.12

> These open models are based on CodeLlama 7B and 34B (Rozière et al., 2024) and have been further pre-trained on the ProofPile-2 collection of mathematical data

*Justification:* Llemma-7B/34B are stated as open ("These open models", Sec. 6.1; "open-source models Llemma-7B and Llemma-34B", App. A.12). No other model's openness is stated or linked, so per §7.3 it is "not reported". App. A.17 also lists an "ensemble-12shot-top50" model that is never defined (flag 4).

## Feedback signals

- compiler/type-checker errors
- semantic equivalence check

**Basis:** stated · **Confidence:** medium · **Location:** App. A.3.2, p.12

> Otherwise, the tool will return error messages explaining why the formal statement is ill-formed, which we use as an indicator to filter out such statements.

*Justification:* Type-check is pass/fail only, used to filter samples; semantic equivalence check appears only in the symbolic-equivalence selection variant. Neither signal is fed back into generation. If your scheme reserves "feedback" for signals that drive regeneration or repair, code "none".

## Context handling

- **ProofNet#:** none (self-contained statements, 12-shot prompt).
- **RLM25:** in-file context, i.e. the Lean file content preceding the target. The ablation shows the best variant keeps everything except proofs. No retrieval.

**Basis:** stated · **Confidence:** high · **Location:** Sec. 5.1 p.5; Sec. 6.3 pp.7–8; Table 5 p.8

> As shown in Table 5, the best performance across models is achieved when proofs are removed while retaining all other contextual elements.

*Justification:* The authors note that open namespaces and local variables are missing without file context, and that "current retrieval-based methods" cannot recover them (Sec. 6.3).

## Formalized object

- theorem/lemma statement

**Basis:** stated · **Confidence:** high · **Location:** Limitations, p.9

> our newly introduced RLM25 benchmark is focused on statement autoformalization

## Scope

set of independent problems

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. 4.1 p.5; Sec. 6.3 p.8

> we curate RLM25, a novel benchmark comprising 619 pairs from real-world, research-level formalization projects

*Justification:* ProofNet#, PDA, miniF2F: independent problems. For RLM25, each statement is formalized separately with the ground-truth preceding file context. RLM25 items are interdependent in their source projects, but the model formalizes one statement at a time with gold context, not a chain.

## Granularity level (derived)

- Statement

**Basis:** inferred · **Confidence:** high · **Location:** —

*Justification:* derived per protocol §7.2 from formalized_object=theorem/lemma statement and scope=set of independent problems.

## Input domain

mixed

**Basis:** stated · **Confidence:** high · **Location:** Abstract p.1; App. A.11 p.15

> ProofNet#, a corrected version of ProofNet, and RLM25, with 619 new pairs of research-level mathematics from six formalization projects.

*Justification:* Undergraduate (ProofNet#), research-level (RLM25), competition and other (miniF2F, PDA in the appendix).

## Input format

- natural language
- LaTeX
- Other: Lean in-file context

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 4.1, p.5

> We use plasTeX (plasTeX Development Team, 2024) to extract natural language statements from blueprint latex files along with the Lean labels.

*Justification:* Natural-language statements with LaTeX math; RLM25 statements are extracted from LaTeX blueprints and come with Lean in-file context.

## Target formal system

- Lean 4

**Basis:** stated · **Confidence:** high · **Location:** Sec. 2, p.2

> In this work, we focus on Lean (specifically, its current version, Lean 4)

*Justification:* ProofNet# is compatible with Lean 4.7.0 to 4.16.0-rc2. RLM25 projects use Lean 4.7.0-rc2 to 4.14.0-rc3.

## Libraries used

Mathlib (named as Lean's library; versions not given); the six Lean blueprint projects for RLM25

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 2 p.2; Table 3 p.5

> a powerful interactive theorem prover with a growing formal library of definitions and proven statements known as Mathlib

## Datasets / benchmarks

| Name | Status |
|---|---|
| ProofNetVerif (3,752 pairs, 1,142 equivalent; human binary labels) | introduced by this paper |
| ProofNet# (corrected Lean 4 ProofNet, 371 entries, 118 corrected) | introduced by this paper |
| RLM25 (619 pairs from 6 Lean blueprint projects) | introduced by this paper |
| ProofNet (Lean 3 original; Lean 4 ports cited as Vishwakarma 2024 and Xin et al. 2024) | existing |
| miniF2F | existing |
| PDA (Process-Driven Autoformalization; 50 sampled per split × 3) | existing |
| MMA, Lean Workbook | existing |
| Con-NF | existing |

**Basis:** stated · **Confidence:** high · **Location:** Sec. 1 p.1–2; Sec. 3.1 p.4; Sec. 4 p.5; App. A.11 p.15

> We release BEq+, ProofNetVerif, and ProofNet# with an MIT license. RLM25 is released under an Apache 2.0 license

*Justification:* miniF2F and PDA are used in the appendix only; MMA and Lean Workbook are fine-tuning data for baselines; Con-NF is discussed only.

## Evaluation types

- syntactic
- semantic-automatic
- semantic-human

**Basis:** stated · **Confidence:** high · **Location:** Sec. 3 pp.3–4; App. A.2 pp.11–12

> Throughout this paper, accuracy exclusively refers to the proportion of statements evaluated as correct by manual annotation.

*Justification:*
- **Syntactic:** type-check rate.
- **Semantic-automatic:** BEqL and BEq+ (symbolic equivalence with the reference; coded here, not as an ai_strategy, per §7.3), validated on ProofNetVerif and by benchmark-level correlation.
- **Semantic-human:** manual accuracy on ProofNet# and PDA, plus "low-correction-effort" accuracy.
- **RLM25 gap:** RLM25 is scored with BEq+ only; no human accuracy is reported for it.

## Metrics

- Type-check rate (%)
- Accuracy (% manually judged semantically equivalent)
- BEqL, BEq+ (%); BEq+ pass@n
- Precision, recall, F1 of metrics on ProofNetVerif (overall and by statement length)
- Pearson and Kendall correlation between metrics and human accuracy (65 benchmark-level points)
- Low-correction-effort accuracy (correct or "fixable in a matter of seconds")
- "Hyp. Rej." (App. A.17; undefined)

**Basis:** stated · **Confidence:** high · **Location:** Tables 1–2 p.4; Table 7 p.14; Table 13 p.18; App. A.17 p.23

> pass@n measures the percentage of tasks where at least one of the n outputs is correct, as measured by BEq+ here.

## Headline results

- **BEq+ on ProofNetVerif:** P 98.0 / R 48.3 / F1 64.7 (BEqL: 100 / 30.9 / 47.2).
- **Benchmark-level Kendall correlation with human accuracy:** 0.872 (BEq+) vs 0.560 (type-check).
- **GPT-4o on ProofNet# test (manual accuracy):** 31.0% greedy → 45.1% with n = 50 + type-check filter + Self-BLEU.
- **RLM25 without context:** BEq+ ≤ 2.78%.
- **RLM25 with in-file context (proofs removed):** BEq+ 20.3–30.3% greedy; best 33.4% (Llemma-34B, filter + Self-BLEU).

**Basis:** stated · **Confidence:** high · **Location:** Abstract p.1; Tables 1–2 p.4; Tables 4–6 pp.7–8

> Notably, the performance of GPT-4o on ProofNet# improves from 31.0% (single generation) to 45.1% (using 50 samples and a selection heuristic).

## Human in the loop

human only in evaluation

**Basis:** stated · **Confidence:** high · **Location:** App. A.2, p.12

*Justification:* Generation is automatic; one annotator labels outputs and builds the datasets (counts as "fully automatic" in the §7.1 correspondence table).

> This annotation process was conducted by a single annotator and required a total of ∼ 200 human-hours for the results and datasets presented in this paper.

## Research type

validation research

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 6, p.6

> We evaluate statement autoformalization across models and methods using BEq+ and human annotations.

## Research method

controlled experiment/benchmark evaluation

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 6, pp.6–8

> Our experiments test (i) optimal temperature, (ii) various selection methods, (iii) how performance scales with the number of attempts, and (iv) the effect of contextual information on research-level tasks.

## Quality checklist

| Question | Answer | Basis | Confidence | Location | Justification |
|---|---|---|---|---|---|
| Q1 method clearly described | yes | stated | medium | Alg. 1 p.4; App. A.1–A.3, A.15 | Metric algorithm, tactics, annotation protocol, sampling setup and prompt are all given. Gaps: how the MMA and Lean-Workbook baselines were fine-tuned, the undefined "ensemble" model and "Hyp. Rej." column, and the RLM25 prompt format. |
| Q2 empirical evidence | yes | stated | high | Sec. 6; App. A.7–A.17 | Large evaluation with manual labels. |
| Q3 peer review status identifiable | yes | stated | high | p.1 header | EMNLP 2025 main proceedings. |

## Artifacts released

| Item | Value |
|---|---|
| Code | BEq+ implementation released (MIT; hyperlinked, URL not printed) |
| Data | ProofNetVerif and ProofNet# (MIT); RLM25 (Apache 2.0); hyperlinked, URLs not printed |
| Models | not applicable (no new models released) |

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 1 p.2; App. A.6.1 p.13

> We release BEq+, ProofNetVerif, and ProofNet# with an MIT license. RLM25 is released under an Apache 2.0 license

*Justification:* Resource names are hyperlinks in the PDF, so get the URLs from the links.

## Stated limitations

- RLM25 covers statements only; proof autoformalization is not addressed, although the projects would support it
- BEq+ and BEqL lose recall on long statements (BEq+ recall 62.5% short vs 29.6% long), so they over-penalize long formalizations
- Both metrics need accurate ground-truth formalizations, which do not exist when formalizing new mathematics
- Data contamination is judged unlikely after the authors' study (A.16)

**Basis:** stated · **Confidence:** high · **Location:** Limitations, p.9

> These metrics also require accurate ground truth formalizations, which are not available when formalizing completely new mathematics.

## Stated future work

- Powerful but efficient proof search to reduce BEq+ false negatives, while keeping alignment with humans
- Context-aware formalization datasets for research-level projects
- Evaluating across inference-time compute budgets as standard practice
- (Implied) extending RLM25 to proof autoformalization

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 6.3 p.8; Sec. 7 p.9; App. A.6.2 p.14

> fine-tuning on existing autoformalization datasets does not yield improvement over base models on RLM25, suggesting that context-aware formalization datasets are needed

## Document-level relevance

direct

**Basis:** stated · **Confidence:** high · **Location:** Sec. 6.3, pp.7–8; Table 5

> without in-file context, autoformalization methods lack access to crucial information.

*Justification:*
- **Research-level data:** RLM25 is a statement-autoformalization benchmark from real research-level projects.
- **Context matters most:** BEq+ rises from ≤ 2.8% without context to 20–30% with in-file context.
- **What context helps:** the context ablation shows preceding theorem *statements* matter more than proofs.
- **Training data:** existing autoformalization fine-tuning data do not help on RLM25.
- **Metric limitation:** BEq+ recall falls on long statements, which matters for research-level material.
- **Limit:** context is gold, and items are formalized one at a time.

## Candidate keywords

- evaluation metric for autoformalization (BEq+, symbolic equivalence)
- metric meta-evaluation (ProofNetVerif)
- benchmark correction (ProofNet#)
- research-level benchmark (RLM25, Lean blueprints)
- test-time compute / sampling scaling
- type-check filtering
- self-consistency selection (majority voting, Self-BLEU)
- in-file context prompting
- Lean 4

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 1 Contributions, p.2

> We demonstrate that BEq+ correlates strongly with human annotations at the benchmark level, making it reliable to compare different autoformalization models.

*Justification:* Keywords chosen to describe the approach.

## Reviewer flags

1. SINGLE ANNOTATOR: every human label (all "accuracy" numbers, all 3,752 ProofNetVerif labels, the ProofNet# corrections) comes from one person. "Annotated twice" means twice by the same annotator, and no inter-annotator agreement is possible. This is a major validity issue for a paper about *reliable* evaluation. *(App. A.2, p.12)*
2. THE CORRELATION CLAIM IS WEAKER THAN IT LOOKS: the Kendall 0.872 uses 65 benchmark-level points that are not independent. They are the same models on validation and test splits, nested sample sizes (top5/top20/top50) and overlapping strategies (I counted the 65 rows in A.17). At the instance level BEq+ recall is only 48.3%, so it reports roughly half of the human accuracy (e.g. GPT-4o test: accuracy 45.1 vs BEq+ 23.4). *(Sec. 3.2 p.4; Table 1; App. A.17)*
3. RLM25 HAS NO HUMAN ACCURACY: all RLM25 results are BEq+ only. BEq+ under-counts long statements, and research-level statements tend to be long. With context, RLM25 BEq+ (20–33%) is actually *higher* than ProofNet# BEq+ (at most 23.5% for a single model; 26.6% for the undefined ensemble), which complicates the abstract's claim that models "struggle with research-level content". The abstract adds "without proper context", which is accurate, but the context is gold preceding file content. *(Abstract; Tables 4–6)*
4. UNDEFINED ITEMS IN A.17: an "ensemble-12shot-top50" row reaches 48.4% test accuracy, higher than the 45.1% headline, and is never defined. The "Hyp. Rej." column is never explained. *(App. A.17, p.23)*
5. CONTRADICTION ABOUT LEAN WORKBOOK: Sec. 5.1 says Lean-Workbook-fine-tuned models are evaluated "only … on the RLM25 benchmark" because of training on ProofNet/miniF2F. Tables 8, 9 and 12 nevertheless report them on ProofNet# and miniF2F (BEq only, no accuracy). The leakage is acknowledged in the appendix: App. A.11 states the Lean Workbook dataset "has been synthetically generated by a model finetuned on the MiniF2F and ProofNet benchmarks, some data leakage might have happened"; Table 8 marks "Lean Workbook¹" and the Table 12 footnote repeats the miniF2F concern. The contradiction is with Sec. 5.1 only. *(Sec. 5.1 p.6; Table 8 p.15; App. A.11 p.16; Table 12 p.18)*
6. MINOR ERRORS:
   - Text claims relative improvements "between 1.4x and 3x", but Llama3-8B goes 3.3 → 12.0 (3.6x).
   - The Table 9 caption says "2x 185 statements", while Sec. 4.2 gives 185 validation + 186 test.
   - *(App. A.9 p.15; Table 9 p.16; Sec. 4.2 p.5)*
7. BEq+ VS BEq IS NOT A HEAD-TO-HEAD: the claim that BEq+ "very likely" beats the LLM-based BEq of Liu et al. is argued from recall on *different* samples (Liu's 200 pairs vs ProofNetVerif). The authors say the numbers are not directly comparable. *(App. A.5, p.13)*
8. BENCHMARK PROVENANCE: ProofNetVerif labels come from this paper's own model predictions, and ProofNet# was corrected by the same single annotator, with DeepSeek-Prover-V1.5 used to find exploitable flaws. The authors shared both publicly for months before review, and no errors were reported. *(App. A.2, p.12)*
9. CONTAMINATION ARGUMENT: RLM25 projects started after the models' cutoff or release dates. Here Llemma's release is given as August 2023, while the RLMEval paper says only that it predates the projects. ProofNet# contamination was checked by fuzzy matching (≤ 2.2% hits). Four 12-shot prompt examples were found in the benchmark and removed. *(Sec. 6.1 p.6; App. A.16 pp.21–22)*
10. CROSS-PAPER (not from this PDF): RLM25 uses the same six projects as #13 RLMEval but with 619 vs 613 items. #13 RLMEval and #14 Rethinking AF cite "Poiroux et al., 2024, *Improving Autoformalization using Type Checking*" (arXiv:2406.07222 per #16 SITA's reference list) for RLM25 / type-check filtering, which suggests an earlier 2024 version of this work under a different title. **Researcher check** on arXiv before RQ3 coding; year_first_version stays 2025 (PDF-supported) until then. *(cross-paper)*

## Revision log (protocol v1.1, 2026-11-24)

| # | Field | Old → New | Reason |
|---|---|---|---|
| 1 | Study ID | (absent) → 15 | §7.1: Study ID = file prefix |
| 2 | Year first version note | cross-paper inference "earlier version is arXiv:2406.07222" → only PDF-supported facts (2025; datasets shared months before review); researcher check flagged; hint moved to flag 10 | §5 version rule; §7.3 no claims about other papers in extraction fields |
| 3 | Eligibility reason (E5) | "inside the protocol range" → explicit Jan 2022 – search date (2026), in range | §5 / §7.3 date range |
| 4 | AI strategy | qualified values → prompting; neuro-symbolic; fine-tuning (qualifiers in justification); "Other: sample → filter → select" removed (covered by prompting + selection, described in justification) | §7 cell rule |
| 5 | AI strategy (neuro-symbolic) | kept, justified only by symbolic-equivalence *candidate selection*; BEq+/BEqL as metric explicitly not counted here | §7.3 neuro-symbolic rule; consistent with #14 (BEq metric → evaluation_types); verified Sec. 5 / App. A.3.3 |
| 6 | Models used (weights) | Llama3-8B-Instruct open → not reported; GPT-4o, GPT-4-turbo, Codex closed → not reported; DeepSeek-Prover-V1.5 "open (inferred)" → not reported; Llemma-7B/34B stay open (stated) | §7.3 model openness; Llemma stated open (Sec. 6.1, App. A.12) |
| 7 | Feedback signals | qualifiers moved to justification | §7 cell rule |
| 8 | Scope | qualified value → set of independent problems | §7 cell rule |
| 9 | Granularity level (derived) | (absent) → Statement | §7.2 from formalized_object=theorem/lemma statement, scope=set of independent problems |
| 10 | Input domain | qualified value → mixed | §7 cell rule |
| 11 | Input format | free-text value → natural language; LaTeX; Other: Lean in-file context (RLM25) | §7 cell rule, multi-valued |
| 12 | Datasets | "MiniF2F" → "miniF2F"; status qualifiers ("appendix", "fine-tuning data for baselines", "discussed only") → existing, qualifiers in justification | §7.3 canonical names; cell rule |
| 13 | Evaluation types justification | noted BEq+/BEqL coded here per §7.3 | consistency rule BEq/BEq+ (#14, #15) |
| 14 | Human in the loop | value unchanged (human only in evaluation); justification added | value is valid in §7.1 |
| 15 | Reviewer flag 5 | "leakage footnote only for MiniF2F" → App. A.11 also acknowledges ProofNet leakage; Table 8 marks Lean Workbook¹; contradiction is with Sec. 5.1 only | Verification report; confirmed in PDF (A.11 is on PDF p.16, proc. p.17962, not p.17 as the report says) |
| 16 | Reviewer flag 10 | labelled cross-paper (#13, #14, #16), researcher arXiv check flagged | §7.3 cross-references |
| 17 | Input format (2026-11-26) | "Other: Lean in-file context (RLM25)" → "Other: Lean in-file context"; RLM25 scope already stated in justification | cell rule §7.1 |
