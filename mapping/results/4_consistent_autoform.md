# Consistent Autoformalization for Constructing Mathematical Libraries

*Lan Zhang, Xin Quan, André Freitas* — 2024 — EMNLP 2024 (Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing), pp. 4020–4033

## Bibliographic data

| Field | Value | Basis | Confidence | Location |
|---|---|---|---|---|
| Title | Consistent Autoformalization for Constructing Mathematical Libraries | stated | high | Title, p.1 (proc. p.4020) |
| Authors | Lan Zhang; Xin Quan; André Freitas | stated | high | Author block, p.1 |
| Year first version | 2024 | inferred | medium | Header/footer, p.1 |
| Venue | EMNLP 2024 (Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing), pp. 4020–4033 | stated | high | Footer, p.1 |
| Venue type | conference | stated | high | Footer, p.1 |
| Peer review status | peer-reviewed | inferred | high | Footer, p.1 |
| arXiv ID | not reported | stated | high | — |
| DOI | not reported | stated | high | — |

Notes:

- **Authors:** University of Manchester; Idiap Research Institute; CRUK Manchester Institute. This is the same group and first author as Paper 3.
- **Year first version:** Only the proceedings version is visible and no earlier preprint is mentioned.
- **Venue type:** The PDF does not say whether this is the main conference or Findings.
- **Peer review status:** Published in the ACL-anthology EMNLP proceedings.

## Eligibility

**Decision:** include  
**Exclusion codes:** none

**Reason:** Proposes and evaluates LLM mechanisms (retrieval, denoising, syntax-error feedback) for translating natural-language library comments into Isabelle/ZF statements, and introduces a dataset. English. E5 cannot be checked because the date range is still a placeholder.

**Basis:** stated · **Confidence:** high · **Location:** Abstract, p.1

> This paper proposes the coordinated use of three mechanisms, most-similar retrieval augmented generation (MS-RAG), denoising steps, and autocorrection with syntax error feedback (AutoSEF) to improve autoformalization quality.

## Paper type

method+resource

**Basis:** stated · **Confidence:** high · **Location:** Sec. 1 (contributions), p.2

> Definition of a new task (formalization of mathematical libraries) and creation of a supporting dataset (MathLibForm); 3. Proposal of an evaluation methodology.

*Justification:* Method: MS-RAG, denoising and Auto-SEF. Resource: the MathLibForm dataset.

## AI strategy

- prompting
- retrieval-augmented
- fixed-pipeline-with-feedback
- Other: rule-based output post-processing (code-based denoising) plus an LLM post-hoc cleaning pass (prompt-based denoising)

**Basis:** inferred · **Confidence:** high · **Location:** Fig. 1 caption, p.2; Sec. 2.1–2.3, pp.3–4; Sec. 4.3, p.7

> Stage 1 contains one round for retrieval augmented autoformalization; Stage 2 contains one round for denoising; Stage 3 is composed of several iterative rounds to refine the code based on syntax errors.

*Justification:* Prompting: zero-shot and 3-shot baselines with greedy decoding. Retrieval-augmented: BM25 retrieves the top-3 most similar (NL, formal) pairs from a knowledge base made from the library's training split. Fixed-pipeline-with-feedback: three fixed stages, with the last one an iterative repair loop fed the first Isabelle syntax error, run for up to 9 cycles. It is not agentic, because the authors fix the control flow and the model never chooses actions; Sec. 3.2 says the integration is 'done on a ToolFormer setting', but the loop is still fixed. The authors call the framework 'neuro-symbolic', but the only symbolic parts beyond the checker are hand-written post-processing rules, so I did not code it neuro-symbolic (see reviewer_flags).

## Models used

| Name | Weights | Size | Note |
|---|---|---|---|
| Mistral (7B, instruction-tuned) | open | 7B | Also used to informalize KB statements and to make the zero-shot queries for retrieval |
| Llemma 7B | open | 7B | Also used as the representation model for CodeBERTScore |
| Mixtral | open | 8×7B (13B active) | — |
| GPT-3.5-Turbo | closed | 175B (as stated by the authors; no source given) | — |

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 4.1, p.4; Appendix A, p.11

> We establish baselines in zero-shot and 3-shot settings on several state-of-the-art LLMs: Mistral (Jiang et al., 2023a), Llemma 7B (Azerbayev et al., 2024), Mixtral (Jiang et al., 2024a), GPT-3.5-Turbo

*Justification:* The paper calls Llemma 'open' and says open models were prioritized; Mistral and Mixtral are not explicitly labelled open. The denoising and Auto-SEF experiments use only Mistral and GPT-3.5. Exact checkpoint versions are not reported.

## Feedback signals

- compiler/type-checker errors

**Basis:** stated · **Confidence:** high · **Location:** Sec. 2.3, p.4; Table 7 (Auto-SEF prompt: '{first syntax error details}'), p.13

> we design a prompt perr to add an auto-correction component to let LLMs recognize previously produced errors and correct mistakes.

*Justification:* Only the first Isabelle syntax error is fed back in each iteration. Informalization is used only to build retrieval indexes, not as feedback.

## Context handling

Retrieval of library items as exemplars. The knowledge base is the training split (90%) of the same library (IsarMathLib). For each test item, BM25 retrieves the top-3 most similar (NL, formal) pairs, using query and index variants over NL text, Mistral informalizations and formal statements. The same retrieved exemplars are reused in the denoising and Auto-SEF prompts to keep notation and style consistent with the library. Dependencies between definitions and lemmas are not resolved explicitly; each item is formalized on its own.

**Basis:** stated · **Confidence:** high · **Location:** Sec. 2.1, p.3; Sec. 3.1, p.4; Sec. 4.1, p.5

> with the assumption of the existence of KB, we propose to first retrieve a set of samples based on a similarity relevance function MS(s) ∈ KB

## Formalized object

- theorem/lemma statement
- definition

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 3.1, p.4; Table 5 prompt ('do not give any proof'), p.12

> Mathematical items, such as lemma, definition, corollary, theorem, along with textual comments and proofs, were first systematically extracted via a script.

*Justification:* Statements only; proofs are explicitly excluded in the prompt. The paper does not report how many test items are definitions versus lemmas.

## Scope

set of independent problems

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. 3.1, p.4

> This led to a total of 2,744 items, which were then randomly divided into training and test sets in a 90% to 10% split

*Justification:* Items come from one interdependent library, but each of the 274 test items is formalized individually, with neighbouring items available only as retrieved exemplars.

## Input domain

Other: formal-library content (IsarMathLib: e.g., topology, integer arithmetic in ZF)

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. 3.1, p.4; Fig. 1 and Table 3 examples, pp.2, 7

> the creation of mathematical libraries demands the autoformalization of statements which can be more specialized, conceptually more complex and potentially out-of-distribution.

*Justification:* Library-level mathematics, roughly undergraduate to graduate. The topic distribution is not reported.

## Input format

- natural language
- LaTeX

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. 3.1, p.4; Table 3, p.7

> Formal statements in IsarMathLib are frequently accompanied by textual comments, which serve as the corresponding natural language statements of the formal expressions.

*Justification:* The inputs are author comments from the library, which contain inline LaTeX (e.g., 'X = \bigcup T' in Table 3). Mistral-generated informalizations are added for indexing only.

## Target formal system

- Other: Isabelle/ZF

**Basis:** stated · **Confidence:** high · **Location:** Sec. 3.1, p.4

> we use IsarMathLib, as a reference setting within the environment of the Isabelle/ZF theorem prover framework.

*Justification:* Isabelle/ZF (Zermelo–Fraenkel set theory), not Isabelle/HOL, so it does not match the predefined category.

## Libraries used

IsarMathLib (source of the dataset and of the retrieval knowledge base)

**Basis:** stated · **Confidence:** high · **Location:** Sec. 3.1 and footnote 2 (https://github.com/SKolodynski/IsarMathLib), p.4

> In this work we use IsarMathLib2, as a reference setting

## Datasets / benchmarks

| Name | Status |
|---|---|
| MathLibForm (2,744 items from IsarMathLib; 2,470 train/KB, 274 test) | introduced by this paper |
| IsarMathLib | existing (source library) |
| miniF2F | existing (mentioned only, not used) |

**Basis:** stated · **Confidence:** high · **Location:** Sec. 3.1, p.4

> resulting in 2,470 training samples and 274 test samples for constructing the MathLibForm dataset.

## Evaluation types

- syntactic
- semantic-automatic

**Basis:** stated · **Confidence:** high · **Location:** Sec. 3.2, p.4

> we propose two distinct proxies to assess code correctness: semantic similarity and syntactic correctness.

*Justification:* Here 'semantic' means only reference-based surface similarity (BLEU-2, ChrF, RUBY, CodeBERTScore) to the ground-truth statement, not equivalence checking. There is no human evaluation (the authors argue it is subjective and costly) and no downstream evaluation.

## Metrics

- Pass (no Isabelle syntax errors)
- BLEU-2
- ChrF
- RUBY (string edit-distance implementation)
- CodeBERTScore (with Llemma 7B as the representation model)
- Pearson correlation between metrics

**Basis:** stated · **Confidence:** high · **Location:** Sec. 3.2, p.4; Appendix B, p.12; Sec. 4.4 / Fig. 4, p.8

> we measure semantic similarity using pairwise metrics, including BLEU (Papineni et al., 2002), ChrF (Popović, 2015), RUBY (Tran et al., 2019), and CodeBERTScore (CBS)

## Headline results

MathLibForm test set (274 items). GPT-3.5-Turbo Pass: 3-shot 38.69% → MS-RAG 64.60% → Auto-SEF iteration 9: 70.80% (BLEU-2 14.23 → 36.32 → 38.01). Mistral Pass: 3-shot 5.47% → MS-RAG+CBD 21.53% → PBD 1D 28.10% → Auto-SEF iteration 9: 33.58%; Mistral's BLEU-2 falls from 17.32 to 11.17 across the Auto-SEF iterations.

**Basis:** stated · **Confidence:** high · **Location:** Table 1 p.5; Table 8 and Table 9, p.14; Sec. 1, p.2

> can significantly enhance the syntactic correctness of formalization results, reaching improvements from 5.47% to 33.58%.

## Human in the loop

fully automatic

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 3.2, p.4

> Assessing the overall correctness of autoformalized code outputs requires resource intensive specialized/expert-level human feedback.

*Justification:* No human role in generation or evaluation; humans appear only in one illustrative case study (Table 3).

## Research type

validation research

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 1, p.2

> We conduct a systematic empirical analysis with a diverse sample of state-of-the-art LLMs

*Justification:* Novel mechanisms evaluated on a benchmark in a lab setting.

## Research method

controlled experiment/benchmark evaluation

**Basis:** inferred · **Confidence:** high · **Location:** Table 1 caption, p.5

> Greedy decoding is used in generation for reproducibility.

*Justification:* Comparison of models and configurations on a held-out test split, plus a correlation analysis of metrics.

## Quality checklist

| Question | Answer | Basis | Confidence | Location | Justification |
|---|---|---|---|---|---|
| Q1 method clearly described | yes | inferred | medium | Appendix C, pp.12–13 | Prompts, retriever, k=3 and decoding are given. Missing: the code-based denoising rules R, the Isabelle version, model checkpoints, and test-set composition by item type. |
| Q2 empirical evidence | yes | stated | high | Tables 1, 2, 8, 9 | Single greedy run, no variance reported. |
| Q3 peer review status identifiable | yes | stated | high | Footer, p.1 | — |

## Artifacts released

| Item | Value |
|---|---|
| Code | https://github.com/lanzhang128/retrieval_augmented_autoformalization |
| Data | https://github.com/lanzhang128/retrieval_augmented_autoformalization (same repository) |
| Models | not applicable (no trained models) |

**Basis:** stated · **Confidence:** high · **Location:** Footnote 1, p.1

> Code and datasets are available at https://github.com/lanzhang128/retrieval_augmented_autoformalization

## Stated limitations

- Some natural-language statements (library comments) are too general or informal to formalize
- More Auto-SEF iterations do not significantly improve Pass
- LLMs cannot generate syntactically correct complex formal representations
- Semantic correctness and consistency are too strict to evaluate with current LLMs, so proxies are used
- Human evaluation is costly and subjective (stated as motivation for automatic metrics)

**Basis:** stated · **Confidence:** high · **Location:** Limitations, p.9; Sec. 3.2, p.4

> Some natural language statements in our dataset are too general or informal, failing to provide a substantial content for autoformalization.

## Stated future work

not reported

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 6 Conclusion, p.9

*Justification:* The conclusion summarizes contributions only and states no future work.

## Document-level relevance

High. This is the only paper in the batch framed around building whole libraries. (1) It formally defines library-based autoformalization and 'semantic consistency' with respect to a knowledge base: terms that refer to library items must be used as the KB uses them. (2) It retrieves similar library items so outputs reuse the library's notation, locales (e.g., 'int0') and operator style. (3) The denoising ablations show that keeping the library's syntactic style needs retrieved, not fixed, examples. (4) It names 'library consistency and coherence' as a core challenge. However, KB-consistency is defined but never measured directly, and items are formalized one at a time from a random split.

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. 1, p.2; Sec. 2 definitions, p.3; Sec. 4.2, p.6

> new formalized need to be consistently built-up on previously statements, cohering terminologically, syntactically and semantically.

*Justification:* Mapping these points to document-level formalization is my interpretation.

## Candidate keywords

- library autoformalization
- retrieval-augmented generation (BM25)
- Isabelle/ZF
- IsarMathLib
- syntax-error feedback loop
- output denoising
- reference-based metrics (BLEU/ChrF/RUBY/CodeBERTScore)
- small vs large LLMs

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 1, p.2

> leverages LLMs with most-similar retrieval augmented generation (MS-RAG), denoising steps and iterative feedback-guided syntax error refinement cycles (Auto-SEF)

*Justification:* Keywords chosen to describe the approach.

## Reviewer flags

1. Possible leakage through retrieval: train/KB and test come from a RANDOM 90/10 split of one library. Retrieved exemplars may be near-variants of the test item (e.g., neighbouring lemmas in the same theory/locale), which could explain the large MS-RAG gains (GPT-3.5 Pass 38.69 → 64.60, BLEU-2 14.23 → 36.32). The paper does not analyse retrieval overlap. *(Sec. 3.1 p.4; Table 1 p.5)*
2. Contamination is not discussed. IsarMathLib is public on GitHub, so the ground-truth formal statements may be in the models' training data. *(Sec. 3.1, p.4)*
3. The abstract says results are 'syntactically, terminologically and semantically more consistent'. Semantics is measured only by n-gram/embedding similarity to the reference, and for Mistral, Auto-SEF LOWERS BLEU-2 (17.32 → 11.17) while raising Pass. The authors acknowledge this trade-off in Sec. 4.3. *(Abstract p.1; Table 9 p.14; Sec. 4.3 p.8)*
4. The intro claim 'improvements from 5.47% to 33.58%' is the Mistral Pass trajectory (3-shot baseline → final Auto-SEF), not a range of improvements across models. GPT-3.5 goes from 38.69 to 70.80. *(Sec. 1 p.2; Tables 1, 9)*
5. Pass can be gamed: GPT-3.5 zero-shot has higher Pass (40.51) than 3-shot (38.69) but much lower similarity scores. The authors note 'internal LLM style biases' and recommend combining Pass with BLEU. *(Table 1 p.5; Sec. 4.4 p.8)*
6. The inputs are library comments, which do not always state the formal content. In Table 3 the comment speaks of 'what we will prove later', and the ground truth adds conclusions the comment doesn't state. Reference-based metrics will penalize models for this mismatch. *(Table 3, p.7; Limitations, p.9)*
7. The formal definition of semantic correctness (∃M: M ⊨ s and M ⊨ φ) only requires a shared model, which is very weak. The KB 'semantic consistency' is defined but never measured. This is my reading of Sec. 2. *(Sec. 2, p.3)*
8. The denoising and Auto-SEF ablations use only Mistral and GPT-3.5; Llemma has two retrieval rows and Mixtral none. Claims 'across different models' therefore rest mostly on Table 1. *(Tables 1, 2, 8, 9)*
9. Minor: the Table 6 caption says 'Prompts for informalization', but the table contains the denoising prompts (PBD 1A–1D). The 175B size for GPT-3.5-Turbo is given without a source. *(Table 6 p.13; Appendix A p.11)*
10. Categorization: the authors call the framework 'neuro-symbolic'. I coded it as prompting + retrieval + fixed feedback pipeline + rule-based post-processing. You may prefer to add 'neuro-symbolic' if code-based denoising counts as a symbolic component. *(Sec. 1 contributions, p.2)*
11. Related work by the same group: Paper 3 (Zhang et al. 2025) is a follow-up by the same first author and cites this paper. Consider this when clustering contributions. *(—)*
