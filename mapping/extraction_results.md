# Extraction Results — Systematic Mapping Study on AI-based Autoformalization

- **What this is:** the compiled extraction table for the mapping study: screening log, primary-study classification, datasets/metrics, Related Work list, aggregate counts and open items.
- **Protocol:** `mapping-protocol.md` v1.1 (2026-11-24). Controlled values follow Section 7.1; `granularity_level` is derived per Section 7.2; coding rules per Section 7.3.
- **Date:** 2026-11-26 (cell-rule and dataset cleanup of 2026-11-26 applied; see the per-paper revision logs).
- **Source:** `results/*.md` (22 per-paper files, all recoded to v1.1, each with a "Revision log (protocol v1.1, 2026-11-24)"). Every value below is copied from those files; evidence, confidence and the reasons for each change are in the per-paper files and their revision logs. No other source was used. Where this file and a per-paper file disagree, the per-paper file wins.
- **Study ID** = numeric prefix of the results file (stable, never renumbered).

## 1. Screening log (PRISMA-ScR support)

| Study ID | Short title | Results file | Decision | Exclusion codes | Recommendation (verification) |
|---|---|---|---|---|---|
| 1 | AutoForm4Lean: AI-assisted AF of combinatorics problems | `1_combinatorics.md` | include | — | — |
| 2 | An evaluation benchmark for AF in Lean4 | `2_evaluation_benchmark.md` | include | — | — |
| 3 | AF in the wild: real-world mathematical definitions | `3_autoformalization_in_the_wild.md` | include | — | — |
| 4 | Consistent AF for constructing mathematical libraries | `4_consistent_autoform.md` | include | — | — |
| 5 | Autoformalizing Euclidean geometry (LeanEuclid) | `5_autoform_euclidian.md` | include | — | — |
| 6 | AF by symbolic equivalence and semantic consistency | `6_autoform_symbolic_equivalence.md` | include | — | — |
| 7 | FormalAlign: automated alignment evaluation for AF | `7_formalalign.md` | include | — | — |
| 8 | FGeo-Parser: AF and solution of plane geometry problems | `8_fgeo_parser.md` | include | — | — |
| 9 | Don't Trust: Verify (DTV) | `9_dont_trust.md` | include | — | — |
| 10 | MASA: multi-agent systems for AF | `10_masa.md` | include | — | — |
| 11 | Multi-language diversity benefits AF (MMA) | `11_multilanguage_af.md` | include | — | — |
| 12 | Mathematical language models: a survey | `12_math_lms_survey.md` | exclude | E4, E1 | — |
| 13 | RLMEval: research-level neural theorem proving | `13_rlmeval.md` | borderline | — | include as resource paper |
| 14 | Rethinking and improving AF (BEq, RAutoformalizer) | `14_rethinking_af.md` | include | — | — |
| 15 | Reliable evaluation and benchmarks for statement AF (BEq+, ProofNet#, RLM25) | `15_reliable_eval_bench.md` | include | — | — |
| 16 | SITA: structure-to-instance theorem AF | `16_sita.md` | include | — | — |
| 17 | StepFun-Formalizer | `17_stepfun_formalizer.md` | include | — | — |
| 18 | Theorem prover as a judge for synthetic data generation | `18_theorem_prover_judge.md` | include | — | — |
| 19 | Towards AF of mathematics and code correctness | `19_af_math_code_correctness.md` | include | — | — |
| 20 | LELMA: logic-enhanced LM agents | `20_lelma.md` | borderline | E1 | exclude E1 |
| 21 | Towards a common framework for AF | `21_common_framework_af.md` | exclude | E4, E1 | — |
| 22 | Thinking machines: mathematical reasoning in the age of LLMs | `22_thinking_machines.md` | exclude | E4 | — |
| — | Wang et al. 2020, Mizar NMT (CPP 2020) | none | exclude | E5 | — |

Totals: 23 records screened at full text. 17 include, 2 borderline (#13, #20), 4 exclude (3 × E4, 1 × E5). For #20, E1 is the candidate code and applies only if the decision becomes exclude.

## 2. Primary studies (included + borderline)

Borderline studies (#13, #20) are marked with *. Values are copied without qualifiers.

### 2a. Bibliographic data and classification

| ID | Short name | Year (first version) | Venue | venue_type | peer_review_status | paper_type | research_type | research_method | Q1/Q2/Q3 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | AutoForm4Lean | 2025 | ICSE-NIER 2025 | conference | peer-reviewed | method+resource | solution proposal | controlled experiment/benchmark evaluation | partial/yes/yes |
| 2 | Lean4 AF benchmark | 2024 | ICLR 2024 Tiny Papers Track | conference | peer-reviewed | resource | validation research | controlled experiment/benchmark evaluation | partial/yes/yes |
| 3 | AF in the wild | 2025 | EMNLP 2025 | conference | peer-reviewed | method+resource | validation research | controlled experiment/benchmark evaluation | yes/yes/yes |
| 4 | Consistent AF | 2024 | EMNLP 2024 (main) | conference | peer-reviewed | method+resource | validation research | controlled experiment/benchmark evaluation | partial/yes/yes |
| 5 | LeanEuclid | 2024 | ICML 2024 | conference | peer-reviewed | method+resource | validation research | controlled experiment/benchmark evaluation | partial/yes/yes |
| 6 | Symbolic equivalence | 2024 | NeurIPS 2024 | conference | peer-reviewed | method | validation research | controlled experiment/benchmark evaluation | yes/yes/yes |
| 7 | FormalAlign | 2024 | arXiv preprint | preprint | preprint-only | method | validation research | controlled experiment/benchmark evaluation | partial/yes/yes |
| 8 | FGeo-Parser | 2024 | Symmetry (MDPI) 2025, vol. 17, art. 8 | journal | peer-reviewed | method+resource | validation research | controlled experiment/benchmark evaluation | partial/yes/yes |
| 9 | Don't Trust: Verify | 2024 | ICLR 2024 | conference | peer-reviewed | method | validation research | controlled experiment/benchmark evaluation | yes/yes/yes |
| 10 | MASA | 2025 | EMNLP 2025 System Demonstrations | conference | peer-reviewed | method | validation research | controlled experiment/benchmark evaluation | partial/yes/yes |
| 11 | MMA (multi-language) | 2024 | NeurIPS 2024 | conference | peer-reviewed | method+resource | validation research | controlled experiment/benchmark evaluation | yes/yes/yes |
| 13* | RLMEval | 2025 | Findings of EMNLP 2025 | conference | peer-reviewed | resource | validation research | controlled experiment/benchmark evaluation | partial/yes/yes |
| 14 | Rethinking AF (BEq) | 2025 | ICLR 2025 | conference | peer-reviewed | method+resource | validation research | controlled experiment/benchmark evaluation | yes/yes/yes |
| 15 | Reliable eval (BEq+) | 2025 | EMNLP 2025 (main) | conference | peer-reviewed | method+resource | validation research | controlled experiment/benchmark evaluation | yes/yes/yes |
| 16 | SITA | 2026 | AAAI-26 | conference | peer-reviewed | method+resource | validation research | controlled experiment/benchmark evaluation | partial/yes/yes |
| 17 | StepFun-Formalizer | 2025 | AAAI-26 | conference | peer-reviewed | method+resource | validation research | controlled experiment/benchmark evaluation | partial/yes/yes |
| 18 | TP-as-a-Judge | 2025 | ACL 2025 (Long Papers) | conference | peer-reviewed | method+resource | validation research | controlled experiment/benchmark evaluation | partial/yes/yes |
| 19 | AF math & code | 2022 | MathNLP 2022 workshop (ACL) | workshop | peer-reviewed | method+resource | validation research | controlled experiment/benchmark evaluation | partial/yes/yes |
| 20* | LELMA | 2025 | IEEE ICTAI 2025 | conference | peer-reviewed | method | validation research | controlled experiment/benchmark evaluation | partial/yes/yes |

### 2b. Method, granularity and evaluation

| ID | ai_strategy | formalized_object | scope | granularity_level | target_formal_system | evaluation_types | human_in_the_loop |
|---|---|---|---|---|---|---|---|
| 1 | prompting; fixed-pipeline-with-feedback | theorem/lemma statement; definition | set of independent problems | Statement; Definition | Lean 4 | syntactic; semantic-automatic; semantic-human | human only in evaluation |
| 2 | prompting | theorem/lemma statement | set of independent problems | Statement | Lean 4 | semantic-human | human only in evaluation |
| 3 | prompting; fixed-pipeline-with-feedback | definition; theorem/lemma statement | set of independent problems | Definition; Statement | Isabelle/HOL; Lean 4 | syntactic | human assists during generation |
| 4 | prompting; retrieval-augmented; fixed-pipeline-with-feedback | theorem/lemma statement; definition | set of independent problems | Statement; Definition | Other: Isabelle/ZF | syntactic; semantic-automatic | fully automatic |
| 5 | prompting; neuro-symbolic | theorem/lemma statement; proof | set of independent problems | Statement; Proof | Lean 4 | semantic-automatic; semantic-human; syntactic | human only in evaluation |
| 6 | prompting; neuro-symbolic | theorem/lemma statement | set of independent problems | Statement | Isabelle/HOL | semantic-human; semantic-automatic | human only in evaluation |
| 7 | fine-tuning | theorem/lemma statement | set of independent problems | Statement | Lean 4 | semantic-automatic; semantic-human | human only in evaluation |
| 8 | fine-tuning | expression/formula; Other: geometry problem specification | set of independent problems | Expression; Other | Other: FormalGeo CDL | semantic-automatic; downstream | fully automatic |
| 9 | prompting; neuro-symbolic | theorem/lemma statement; proof | set of independent problems | Statement; Proof | Isabelle/HOL | downstream | fully automatic |
| 10 | prompting; multi-agent; fixed-pipeline-with-feedback; retrieval-augmented | theorem/lemma statement; definition | set of independent problems | Statement; Definition | Isabelle/HOL; Lean 4 | syntactic; semantic-automatic | fully automatic |
| 11 | fine-tuning; Other: LLM back-translation (informalization) for training-data synthesis | theorem/lemma statement | set of independent problems | Statement | Isabelle/HOL; Lean 4 | syntactic; semantic-human | human only in evaluation |
| 13* | prompting | proof | set of independent problems | Proof | Lean 4 | syntactic | fully automatic |
| 14 | fine-tuning; retrieval-augmented | theorem/lemma statement | set of independent problems | Statement | Lean 4 | syntactic; semantic-automatic; semantic-human | human only in evaluation |
| 15 | prompting; neuro-symbolic; fine-tuning | theorem/lemma statement | set of independent problems | Statement | Lean 4 | syntactic; semantic-automatic; semantic-human | human only in evaluation |
| 16 | prompting; retrieval-augmented; fixed-pipeline-with-feedback | definition; theorem/lemma statement; proof; Other: Lean typeclass `instance` declarations / algorithm classes | section/chapter | Section | Lean 4 | syntactic; semantic-automatic; downstream | fully automatic |
| 17 | fine-tuning; reinforcement-learning; Other: distillation-based data synthesis | theorem/lemma statement | set of independent problems | Statement | Lean 4 | semantic-automatic; semantic-human; downstream | human only in evaluation |
| 18 | prompting; fixed-pipeline-with-feedback; Other: SFT + DPO training of the downstream solver models (RLTPF) | definition; theorem/lemma statement; proof; Other: solution reasoning steps with `#eval` checks | set of independent problems | Definition; Statement; Proof; Other | Lean 4 | syntactic; semantic-human; downstream | human only in evaluation |
| 19 | pre-LLM neural | definition; theorem/lemma statement; proof; Other: Hoare-logic correctness proofs of Imp programs | set of independent problems | Definition; Statement; Proof; Other | Coq/Rocq | syntactic; semantic-automatic; semantic-human | human only in evaluation |
| 20* | prompting; fixed-pipeline-with-feedback | Other: claims from NL strategic reasoning, formalized as Prolog queries | set of independent problems | Other | Other: Prolog (SWI-Prolog) | downstream | human only in evaluation |

## 3. Datasets / benchmarks and metrics per study

**I** = introduced by this paper, **E** = existing. Names are the canonical names from the files, with sizes and splits left out (they are in the files).

| ID | Datasets / benchmarks | Metrics |
|---|---|---|
| 1 | Unnamed AutoForm4Lean combinatorics dataset, 100 problems (I); unnamed set of 10 seed problems (I) | # compiled, # correct (LLM verifier), # correct (human), out of 10 |
| 2 | Unnamed Lean 4 AF benchmark, 101 pairs (I) | correction-effort score 0–4 (mean, distribution, per topic) |
| 3 | Def_Wiki (I); Def_ArXiv (I); miniF2F (E) | Isabelle pass rate; FEO; error-category rates (TRO/IVI/SYN/UDF/TUF); Lean 4 pass rate |
| 4 | MathLibForm (I); IsarMathLib (E) | Pass; BLEU-2; ChrF; RUBY; CodeBERTScore; Pearson correlation between metrics |
| 5 | LeanEuclid (I); UniGeo (E); Euclid's Elements, Heiberg edition (E) | % equivalent to ground truth (E3 SMT); one-directional implications; approximate equivalence; E3 false-negative rate vs human; % proofs accepted by Lean; Levenshtein ratio |
| 6 | MATH (E); miniF2F (E) | n@k accuracy; pass@k; labelling cost / efficiency |
| 7 | FormL4 (E); MMA (E); miniF2F (E); misalignment-augmented FormL4/miniF2F test sets (I); 80-item human-evaluation sample (I) | Alignment-Selection score; precision/recall at θ = 0.7; correctness ratio vs human labels; Fleiss' κ; BLEU/BERTScore (case study) |
| 8 | FormalGeo7K-v2 (I); FormalGeo7K (E); Geometry3K and GeoQA+ (E) | BLEU-4; match accuracy; perfect accuracy; problem-solving accuracy |
| 9 | GSM8K (E); MATH (E); MultiArith (E); unnamed few-shot demonstration sets (I) | solve rate; correct-answer rate among verified solutions |
| 10 | miniF2F (E); ProofNet (E) | pass rate; BLEU-4, ChrF, RUBY; AF and FC (GPT-4.1-mini judge) |
| 11 | MMA (I); miniF2F (E); ProofNet (E) | validation loss / token accuracy; compilation rate; correction effort 0–4; % acceptable (effort 0–1) |
| 13* | RLMEval (I) | pass@k (k = 1, 32, 128); proof length |
| 14 | Con-NF (I); topologically informalized Mathlib 4 (I); Human Equivalence Benchmark (I); ProofNet (E); MMA, PDA, Lean Workbook (E) | Typecheck@1/@8; BEq@1/@8; Human@1; precision/recall/accuracy of metrics vs expert labels; retrieval Recall/Precision@k |
| 15 | ProofNetVerif (I); ProofNet# (I); RLM25 (I); ProofNet (E); miniF2F (E); PDA (E); MMA, Lean Workbook (E); Con-NF (E) | type-check rate; human accuracy; BEqL, BEq+; P/R/F1 on ProofNetVerif; Pearson/Kendall correlation with human accuracy |
| 16 | unnamed 42-problem optimization benchmark (I); Opt-bench (I); archive of intermediate artifacts (I) | Def/Thm/Instance success ratios; file success (FS); LLM majority-vote score (MV); SC; proof completion (PS) |
| 17 | Knowledge Dataset (I); Reasoning Dataset (I); NuminaMath-1.5, miniF2F, ProofNet, PutnamBench, Compfiles, FormalMATH-Train, FormalMATH-Lite, ProverBench, CombiBench (E) | BEq@1, BEq@16; error-type shares (GPT-4o and human); share of provable statements |
| 18 | SIMQA (I); GSM8K-Synthetic (I); GSM8K, MATH, SVAMP, MultiArith, GSM-Symbolic, MATH-500, AQUA, AIME 2024, OlympiadBench (E) | Lean execution rate; iterations needed; error rates; confusion matrix / F1 / recall vs manual labels; pass@1 accuracy |
| 19 | EVEN-ODD, COMPOSITES, POWERS, POLY (I); 45 hand-written LaTeX theorem–proof pairs, unnamed (I) | sequence-level accuracy (exact match); semantic-level accuracy (exact theorem match + Coq accepts the proof) |
| 20* | Unnamed obfuscated Hawk-Dove / Prisoner's Dilemma / Stag Hunt reasoning samples (I) | % correct reasoning (human-judged); error-detection accuracy and confusion matrices vs human labels; Fleiss' κ; attempts; cost |

Datasets used by more than one included study: miniF2F (3, 6, 7, 10, 11, 15, 17), ProofNet (10, 11, 14, 15, 17), MMA (7, 14, 15; introduced by 11), MATH (6, 9, 18), GSM8K (9, 18), MultiArith (9, 18), Lean Workbook (14, 15), PDA (14, 15), Con-NF (introduced by 14, used by 15). Datasets that a study only discusses or cites, and libraries such as Mathlib, are not listed (Section 7.3 consistency, 2026-11-26).

## 4. Related Work list (secondary studies, E4)

These are not counted as primary studies and do not appear in Sections 2, 3 or 5. They are used for snowballing (see their reviewer flags).

| ID | Reference | Venue | Codes | Note |
|---|---|---|---|---|
| 12 | Liu et al. 2025, *Mathematical Language Models: A Survey* | ACM Computing Surveys 58(6), Art. 146 (journal) | E4, E1 | Broad survey of math LMs; mentions AF only in passing |
| 21 | Mensfelt et al. 2025, *Towards a Common Framework for Autoformalization* | AAAI-26 (arXiv 2509.09810, 2025) | E4, E1 | Reviews 81 papers across math, logic programming, planning and knowledge representation, and proposes a unified definition. It has the largest snowballing list. |
| 22 | Asperti, Naibo & Sacerdoti Coen 2026, *Thinking Machines: Mathematical Reasoning in the Age of LLMs* | Big Data and Cognitive Computing (MDPI) 10(1), 38 (journal) | E4 | Review of mathematical reasoning with LLMs; Sec. 6 covers AF |

## 5. Aggregate counts

**Base:** 17 included studies (1–11, 14–19). The "+ if incl." column shows what changes if borderline #13 and/or #20 are included. Multi-valued fields count a study once per value, so those columns add up to more than 17. Each count was re-tallied by script from the per-paper values and checked by hand against the tables above.

**Year (first version)**

| Year | n | Studies | + if incl. |
|---|---|---|---|
| 2022 | 1 | 19 | |
| 2024 | 8 | 2, 4, 5, 6, 7, 8, 9, 11 | |
| 2025 | 7 | 1, 3, 10, 14, 15, 17, 18 | +2 (13, 20) |
| 2026 | 1 | 16 | |

**venue_type:** conference 14; journal 1 (#8); workshop 1 (#19); preprint 1 (#7). If #13 and #20 are included: conference +2.

**peer_review_status:** peer-reviewed 16; preprint-only 1 (#7), which is 94% / 6%. Both borderline studies are peer-reviewed (+2). This ratio depends on the version checks listed under Open items.

**paper_type:** method+resource 12; method 4 (6, 7, 9, 10); resource 1 (2); evaluation-only 0. Resource flag (resource or method+resource) = 13. If included: #13 resource +1, #20 method +1.

**ai_strategy**

| Value | n | Studies | + if incl. |
|---|---|---|---|
| prompting | 11 | 1, 2, 3, 4, 5, 6, 9, 10, 15, 16, 18 | +2 (13, 20) |
| fine-tuning | 6 | 7, 8, 11, 14, 15, 17 | |
| fixed-pipeline-with-feedback | 6 | 1, 3, 4, 10, 16, 18 | +1 (20) |
| retrieval-augmented | 4 | 4, 10, 14, 16 | |
| neuro-symbolic | 4 | 5, 6, 9, 15 | |
| reinforcement-learning | 1 | 17 | |
| multi-agent | 1 | 10 | |
| agentic | 0 | — | |
| pre-LLM neural | 1 | 19 | |
| Other | 3 | 11 (LLM back-translation for data synthesis), 17 (distillation-based data synthesis), 18 (SFT + DPO of downstream solvers) | |

- Agentic and multi-agent together: 1 (#10).
- **Hybrid** (derived, ≥ 2 `ai_strategy` values): **13** (1, 3, 4, 5, 6, 9, 10, 11, 14, 15, 16, 17, 18). If "Other" values are not counted, it is **12**, because #11 is hybrid only through its Other value. If included: +1 (#20).
- Single-strategy studies: 4 (2 prompting; 7 fine-tuning; 8 fine-tuning; 19 pre-LLM neural).

**granularity_level** (derived; studies per level)

| Level | n | Studies | + if incl. |
|---|---|---|---|
| Expression | 1 | 8 | |
| Definition | 6 | 1, 3, 4, 10, 18, 19 | |
| Statement | 15 | 1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 14, 15, 17, 18, 19 | |
| Proof | 4 | 5, 9, 18, 19 | +1 (13) |
| Section | 1 | 16 | |
| Document | 0 | — | |
| Other | 3 | 8, 18, 19 | +1 (20) |

- Scope: "set of independent problems" for 16 studies and "section/chapter" for 1 (#16). No included study has scope "whole document". The 0 for Document would not change if #13/#20 were included.
- Number of levels per study: 1 level in 8 studies, 2 in 7, 4 in 2 (#18, #19).

**target_formal_system:** Lean 4 12 (1, 2, 3, 5, 7, 10, 11, 14, 15, 16, 17, 18); Isabelle/HOL 5 (3, 6, 9, 10, 11); Coq/Rocq 1 (19); Other 2 (4 Isabelle/ZF, 8 FormalGeo CDL); Lean 3, Metamath, HOL Light and ACL2 0. Three studies target two systems (3, 10, 11: Isabelle/HOL + Lean 4). If included: Lean 4 +1 (13), Other +1 (20, Prolog).

**evaluation_types**

| Value | n | Studies | + if incl. |
|---|---|---|---|
| syntactic | 11 | 1, 3, 4, 5, 10, 11, 14, 15, 16, 18, 19 | +1 (13) |
| semantic-automatic | 12 | 1, 4, 5, 6, 7, 8, 10, 14, 15, 16, 17, 19 | |
| semantic-human | 11 | 1, 2, 5, 6, 7, 11, 14, 15, 17, 18, 19 | |
| downstream | 5 | 8, 9, 16, 17, 18 | +1 (20) |

- **Only syntactic:** 1 (#3). If #13 is included: +1.
- **Only downstream:** 1 (#9). If #20 is included: +1.
- **No semantic-human evaluation:** 6 (3, 4, 8, 9, 10, 16).

**human_in_the_loop**

| Codebook value | n | Studies | + if incl. |
|---|---|---|---|
| fully automatic | 5 | 4, 8, 9, 10, 16 | +1 (13) |
| human only in evaluation | 11 | 1, 2, 5, 6, 7, 11, 14, 15, 17, 18, 19 | +1 (20) |
| human assists during generation | 1 | 3 | |

Using the correspondence table (Section 7.1): **Fully automatic = 16**, **Semi-automatic = 1** (#3). If included: Fully automatic +2.

**research_type:** validation research 16; solution proposal 1 (#1). If included: validation research +2. **research_method:** controlled experiment/benchmark evaluation for all 17 (+2).

### 5.1 granularity_level × ai_strategy (bubble plot input, Section 9)

Each cell counts the included studies that have both values; multi-valued studies count in every cell they occupy. Cells that would change if the borderline studies were included are marked [+n: ID].

| Level \ Strategy | prompting | fine-tuning | RL | retrieval-aug. | fixed-pipeline | agentic | multi-agent | neuro-symbolic | pre-LLM neural | Other |
|---|---|---|---|---|---|---|---|---|---|---|
| Expression | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Definition | 5 | 0 | 0 | 2 | 5 | 0 | 1 | 0 | 1 | 1 |
| Statement | 10 | 5 | 1 | 3 | 5 | 0 | 1 | 4 | 1 | 3 |
| Proof | 3 [+1: 13] | 0 | 0 | 0 | 1 | 0 | 0 | 2 | 1 | 1 |
| Section | 1 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| Document | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Other | 1 [+1: 20] | 1 | 0 | 0 | 1 [+1: 20] | 0 | 0 | 0 | 1 | 1 |

Cell membership:
- **Definition:** prompting and fixed-pipeline {1, 3, 4, 10, 18}; RAG {4, 10}; multi-agent {10}; pre-LLM {19}; Other {18}.
- **Statement:** prompting {1, 2, 3, 4, 5, 6, 9, 10, 15, 18}; fine-tuning {7, 11, 14, 15, 17}; RL {17}; RAG {4, 10, 14}; fixed-pipeline {1, 3, 4, 10, 18}; multi-agent {10}; neuro-symbolic {5, 6, 9, 15}; pre-LLM {19}; Other {11, 17, 18}.
- **Proof:** prompting {5, 9, 18}; fixed-pipeline {18}; neuro-symbolic {5, 9}; pre-LLM {19}; Other {18}.
- **Section:** {16} for prompting, RAG and fixed-pipeline.
- **Expression:** fine-tuning {8}.
- **Other:** prompting {18}; fine-tuning {8}; fixed-pipeline {18}; pre-LLM {19}; Other {18}.

The research gap for RQ5 is the Section/Document rows. Only one study reaches Section (#16, a pipeline with fixed control flow), none reaches Document, and none of the agentic or multi-agent studies works above Statement/Definition.

## 6. Open items for the researcher

**Eligibility**
- **#13 RLMEval:** borderline, decision open. Verification recommends include as a resource paper. E1 risk: proof AF is close to guided proving.
- **#20 LELMA:** borderline, decision open. Verification recommends exclude (E1, revised v1.1 wording). If it is kept, decide whether formalized_object is Other or expression/formula; the latter would make the derived level Expression.
- **Wang et al. 2020 (Mizar):** log it as E5 in Zotero and in the PRISMA flow. It has no results file.

**Version resolution (Section 5; affects year_first_version, venue and peer_review_status)**
- **#7 FormalAlign:** arXiv v1 "Work in progress". Check for a peer-reviewed version (flag 12). This is the only preprint-only study.
- **#14 Rethinking AF:** a cross-paper hint ("Liu et al., 2024" in #15) suggests a 2024 preprint (flag 10).
- **#15 Reliable eval:** possible earlier 2024 version under another title (arXiv:2406.07222, cited by #13, #14, #16, #21). The year has low confidence (flag 10).
- **#3, #13, #16:** no earlier preprint is visible in the PDFs, so check. #21/#22 cite arXiv:2502.12065 as possibly a version of #3. Also unresolved for #3: main conference vs Findings.
- **#8 FGeo-Parser:** published online Dec 2024, journal issue 2025. 2024 is recorded; confirm for RQ3.
- **#17 StepFun:** year_first_version taken from the arXiv extended version (2508.04440, 2025). Confirm.

**Values that could not be confirmed against the PDF**
- **#3:** Def_ArXiv values in Table 11 (33.33 / 26.67); the text layer is garbled.
- **#4:** Table 9 / Table 1 values (Auto-SEF iteration 9: 70.80 / 38.01, Mistral BLEU-2 11.17; Mistral MS-RAG+CBD Pass 21.53); the text layer is garbled.
- **#1:** the Fig. 2 OpenAI-style logos (image only).
- **#2:** the per-model histogram readings (image only).
- **#16:** the Fig. 3 per-pass values (bars only). Appendices A–H are not in the PDF.

**Coding decisions left open**
- **#1:** research_type is "solution proposal"; the alternative is validation research (flag 10). paper_type method vs method+resource for an unnamed, unreleased dataset.
- **#5:** scope "set of independent problems" vs "section/chapter" (Book I is chapter-like), which would change granularity to Section. paper_type resource vs method+resource (flag 10).
- **#15:** fine-tuning comes only from evaluated baselines (MMA / Lean Workbook fine-tunes). Drop it if baselines are coded out. That would not change Hybrid, which stays at 2 values.
- **#16:** human_in_the_loop "fully automatic" has low confidence. The abstract structure can be chosen "via user input", and the experiments do not say which option was used.
- **#11, #17, #18 "Other:" ai_strategy values:** all three describe data-synthesis or training steps around the formalizer. Decide whether to add a category (e.g. "LLM data synthesis") or drop them. #11's Hybrid status depends on this.
- **Model-openness rule (Section 7.3):** applied strictly, most models are "not reported", including well-known open-weight models. The same model is coded differently across files depending on what each paper states: Llemma is "open" in #4/#15 and "not reported" in #6/#13; Mistral is "open" in #11 and "not reported" in #4/#6/#7. Decide whether to relax the rule before any RQ1 openness analysis.

**Zotero metadata fixes**
- **#2:** the record carries the Klein et al. 2018 CACM metadata. Correct it to Gulati et al. 2024, ICLR 2024 Tiny Paper, arXiv 2406.06555.
- **#9:** the item type is `preprint`; it should be ICLR 2024 conference paper.
- **#12:** the date is 2026-04-30; the PDF says December 2025.
- **#21:** typed `journalArticle` with no venue; it should be AAAI-26, pp. 40971–40980.
- **#4, #9, #19:** the DOIs come from Zotero only and are not printed in the PDFs.

## 7. Notes

- **Shared authors and groups (for clustering):**
  - #3, #4 and #10 share first author Lan Zhang (Freitas group).
  - #5 and #6 share Zhaoyu Li.
  - #9, #11 and #18 share Wenda Li.
  - #13 and #15 are by the same EPFL group (Poiroux, Bosselut, Kunčak). They use the same six Lean blueprint projects, with 613 vs 619 items.
  - #20 and #21 are by the same Royal Holloway group (Mensfelt, Stathis, Trencsenyi).
- **Metric lineage:** BEq (#14) is used as the RL reward and as the evaluation metric in #17, and #15's BEq+ builds on it. Under Section 7.3, BEq/BEq+ used as a metric is coded semantic-automatic, not neuro-symbolic.
- **Autoformalization as a means, not the goal:** #7 evaluates AF output rather than generating it. #9 and #18 use AF to verify reasoning. #8 targets a domain-specific geometry language (FormalGeo CDL).
- **#19** is the only pre-LLM study (a seq2seq model trained from scratch on synthetic data, Dec 2022). It sits near the start of the date range.
- **Source limits:** #16's PDF is the 9-page AAAI version without its appendices. #17 defers many details to its arXiv extended version.
- **Secondary descriptions:** #21 and #22 describe #19 (and #21 dates it 2023). Use the primary files for values.
