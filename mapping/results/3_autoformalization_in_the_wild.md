# Autoformalization in the Wild: Assessing LLMs on Real-World Mathematical Definitions

*Lan Zhang, Marco Valentino, André Freitas* — 2025 — EMNLP 2025 (Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing), pp. 1720–1738

## Bibliographic data

| Field | Value | Basis | Confidence | Location |
|---|---|---|---|---|
| Title | Autoformalization in the Wild: Assessing LLMs on Real-World Mathematical Definitions | stated | high | Title, p.1 (proc. p.1720) |
| Authors | Lan Zhang; Marco Valentino; André Freitas | stated | high | Author block, p.1 |
| Year first version | 2025 | inferred | medium | Header/footer, p.1 |
| Venue | EMNLP 2025 (Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing), pp. 1720–1738 | stated | high | Footer, p.1 |
| Venue type | conference | stated | high | Footer, p.1 |
| Peer review status | peer-reviewed | inferred | high | Footer, p.1 |
| arXiv ID | not reported | stated | high | — |
| DOI | not reported | stated | high | — |

Notes:

- **Authors:** Affiliations: University of Manchester; University of Sheffield; Idiap Research Institute; CRUK Manchester Institute.
- **Year first version:** Only the proceedings version is visible and the PDF mentions no earlier preprint. The first-version year may be earlier, so please check (relevant to E5).
- **Venue type:** The PDF does not say whether this is the main conference or Findings; the footer reads as main proceedings.
- **Peer review status:** Published in ACL-anthology EMNLP proceedings.
- **arXiv ID:** No arXiv identifier for this paper in the PDF.
- **DOI:** No DOI in the PDF.

## Eligibility

**Decision:** include  
**Exclusion codes:** none

**Reason:** Introduces datasets of real-world mathematical definitions and evaluates and improves LLM translation of LaTeX definitions into Isabelle/HOL (and Lean 4). English. E5 cannot be checked because of the placeholder date range.

**Basis:** stated · **Confidence:** high · **Location:** Abstract, p.1

> we investigate the task of autoformalizing real-world mathematical definitions ... analyzing their ability to formalize definitions into Isabelle/HOL.

## Paper type

method+resource

**Basis:** stated · **Confidence:** high · **Location:** Sec. 1 (contributions), p.2

> We introduce and release two novel datasets for autoformalization ... We investigate refinement-based strategies ... We explore the role of formal definition grounding

*Justification:* Two new datasets (Def_Wiki, Def_ArXiv) plus proposed interventions: Categorical Refinement, Symbolic Refinement and Formal Definition Grounding.

## AI strategy

- prompting
- fixed-pipeline-with-feedback
- neuro-symbolic
- retrieval-augmented

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. 3.2, p.6; Sec. 3.3-3.4, pp.7-8; Appendix D, p.14

> (iii) Detailed: instead of just the binary correctness status, provide LLMs with the details of type, message, and line location of individual errors in the code.

*Justification:* Prompting: zero-shot generation with greedy decoding. Fixed-pipeline-with-feedback: a fixed generate → Isabelle check → refine step (plain/binary/detailed feedback plus category-specific instructions), usually one round (a second round appears once in Table 10). The authors fix the control flow and the LLM chooses no tools, so it is not agentic. Neuro-symbolic: Symbolic Refinement is a rule-based rewrite of Isabelle symbols, and Post-FDG swaps in library imports outside the model. Retrieval-augmented (weak): Prompt-FDG puts library definitions into the context, but they are chosen MANUALLY per instance, so this is oracle grounding rather than automatic retrieval. Not fine-tuning.

## Models used

| Name | Weights | Size | Note |
|---|---|---|---|
| DeepSeekMath-7B | open | 7B | — |
| Llama3-8B | open | 8B | — |
| GPT-4o | closed | not reported | Also used to estimate dataset statistics (Table 5) and the only model for refinement, SR, FDG and Lean 4 experiments |

**Basis:** stated · **Confidence:** high · **Location:** Sec. 3 Empirical Setup, p.4

> We evaluate three LLMs with different features: DeepSeekMath-7B (Shao et al., 2024), Llama3-8B (Llama Team, 2024) and GPT-4o

*Justification:* Open/closed status: the paper calls DeepSeekMath-7B and Llama3-8B 'open-sourced'. GPT-4o's closed status is not stated in the paper. Exact model versions/checkpoints are not reported.

## Feedback signals

- compiler/type-checker errors

**Basis:** stated · **Confidence:** high · **Location:** Sec. 1, p.2; Sec. 3.2, p.6

> investigating the self-correction capabilities of LLMs by incorporating errors found by the supporting Proof Assistant.

*Justification:* Isabelle feedback comes either as a binary correct/incorrect status or as detailed error type, message and line. No LLM judge, back-translation or human feedback is used in the loop.

## Context handling

Formal Definition Grounding (FDG): definitions are extracted from the Isabelle/HOL library and filtered, then the relevant ones are MANUALLY assigned to each instance. (a) Post-FDG replaces the LLM-generated preamble/imports with the theory files holding those definitions. (b) Prompt-FDG (Appendix D) puts the formal definition code in the prompt, with a soft or hard instruction to use it. The prompt can also include natural-language 'preliminaries' that accompany a definition (important for Def_ArXiv 'specialized definitions'). Each definition is otherwise formalized independently.

**Basis:** stated · **Confidence:** high · **Location:** Sec. 3.4, p.8; Appendix D, p.14; Table 8, p.15

> for each individual instance in Def_Wiki and Def_ArXiv, we manually determined which formal definitions should be provided as contextual elements.

## Formalized object

- definition
- theorem/lemma statement

**Basis:** stated · **Confidence:** high · **Location:** Abstract, p.1

> we investigate the task of autoformalizing real-world mathematical definitions

*Justification:* Definitions are the focus. Theorem statements appear only through the miniF2F comparison set.

## Scope

set of independent problems

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 2.2, pp.3-4

> This process yielded 56 definitions for Def_Wiki and 30 definitions for Def_Arxiv.

*Justification:* Each definition is a separate instance, though Def_ArXiv definitions may come with local preliminaries from the source paper. Def_ArXiv's 30 definitions come from only 7 papers, but they are not formalized as interdependent sets.

## Input domain

mixed

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. 2.2, p.3

> we focus on definitions from the field of machine learning ... Wikipedia for common definitions (Def_Wiki) and Arxiv Papers for specialized definitions (Def_ArXiv)

*Justification:* Def_ArXiv: research-level ML definitions from ICML papers. Def_Wiki: encyclopedic ML definitions (roughly textbook/graduate). miniF2F: competition math, used for comparison. Could also be coded 'Other: machine-learning definitions'.

## Input format

- LaTeX
- natural language

**Basis:** stated · **Confidence:** high · **Location:** Sec. 2.2, p.4; Appendix A, p.12

> The proposed benchmarks contain only definitions in LaTeX format.

*Justification:* Natural-language text with LaTeX math. The authors converted Wikipedia definitions to LaTeX by hand.

## Target formal system

- Isabelle/HOL
- Lean 4

**Basis:** stated · **Confidence:** high · **Location:** Sec. 3, p.4; Sec. 3.5, pp.8-9

> Isabelle/HOL was chosen as the representative formal language ... We further explore the generalizability of our methods ... We select Lean4

*Justification:* Isabelle/HOL is primary. Lean 4 is used only in a secondary experiment (GPT-4o, Categorical Refinement only, Table 4).

## Libraries used

Isabelle/HOL library (e.g., HOL.Main, HOL.Real theory files) for FDG. Lean 4 library not reported.

**Basis:** stated · **Confidence:** high · **Location:** Sec. 3.4, p.8; Appendix B, p.12

> For implementing FDG, we first extracted external formal definitions of mathematical items and their sources from the Isabelle/HOL library.

*Justification:* The Archive of Formal Proofs is not mentioned. For Lean 4 the paper does not say whether Mathlib was available.

## Datasets / benchmarks

| Name | Status |
|---|---|
| Def_Wiki (56 ML definitions from Wikipedia; 10 dev / 46 test) | introduced by this paper |
| Def_ArXiv (30 ML definitions from 7 ICML papers, 2019–2021; no split) | introduced by this paper |
| miniF2F (test set, 244 items) | existing |

**Basis:** stated · **Confidence:** high · **Location:** Appendix A, p.12; Table 5, p.12

> we obtained 56 qualified natural language definitions in LaTeX and divided them into development and test sets, containing 10 and 46 samples ... ultimately obtained 30 definitions from 7 papers.

*Justification:* No ground-truth formalizations are provided, on purpose (leakage and multiple-correct-answers argument, Sec. 2.2).

## Evaluation types

- syntactic

**Basis:** stated · **Confidence:** high · **Location:** Appendix B, p.12 (proc. p.1731)

> In this paper we mainly quantitatively evaluate the syntactic aspects of formalizations because syntactic correctness can be systematically and fully validated through the theorem prover.

*Justification:* Quantitative evaluation is ONLY syntactic: pass rate, first-error position, error-category rates. Semantic faithfulness is discussed only qualitatively, in an appendix case study and manual error analysis, and is not measured.

## Metrics

- Pass rate (passes the Isabelle check)
- FEO: proportion of correct lines up to the first error
- Error-category rates: TRO (time run-out), IVI (invalid input / fake theory), SYN (syntax), UDF (undefined item), TUF (type unification failed)
- Overall error rate and per-category gain vs. direct test (Figs. 2–3)
- Lean 4 pass rate (Table 4)

**Basis:** stated · **Confidence:** high · **Location:** Sec. 3 Evaluation Metrics, p.4; Table 2, p.5

> The success rate of passing the check by the Isabelle Proof Assistant across the tested dataset is used as the first metric.

## Headline results

Isabelle/HOL, GPT-4o zero-shot pass rate: miniF2F-test 25.41%, Def_Wiki-test 10.87%, Def_ArXiv 13.33%. Best Direct (no FDG) GPT-4o: 41.39% miniF2F ((ZS)+Detailed+CR-TUF), 21.74% Def_Wiki, 26.67% Def_ArXiv. With Post-FDG (manual import grounding): up to 83.61% / 45.65% / 33.33%. Lean 4 (GPT-4o): zero-shot 13.93 / 5.36 / 0.00, best 16.80 / 10.71 / 6.67.

**Basis:** stated · **Confidence:** high · **Location:** Table 2 p.5; Tables 9–11 pp.16–18; Table 4 p.9

> GPT-4o achieves a significantly lower success rates (-13.78% on average) and FEO (-31.90% on average) compared to results on miniF2F-Test.

*Justification:* Numbers were copied from the tables. The 'best' rows were picked by me as the maximum Pass in each table.

## Human in the loop

fully automatic (zero-shot, refinement, Symbolic Refinement); human assists during generation for FDG variants (definitions chosen by hand per instance)

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. 3.4, p.8

> for each individual instance in Def_Wiki and Def_ArXiv, we manually determined which formal definitions should be provided as contextual elements.

*Justification:* The core pipeline is automatic. For FDG, a human chooses which library definitions and imports to supply, which is oracle input. The error analysis is also manual, but it shaped method design and is not evaluation of outputs.

## Research type

validation research

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 3, p.4

> We evaluate three LLMs with different features ... For reproducibility, greedy decoding is used for generation in all settings.

*Justification:* New datasets and techniques evaluated in a lab/benchmark setting.

## Research method

controlled experiment/benchmark evaluation

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 3.1, p.4

> we perform a preliminary analysis on miniF2F (Zheng et al., 2022), Def_Wiki and Def_ArXiv using zero-shot prompting (ZS) and binary refinement.

*Justification:* Systematic comparison of models and strategies across three datasets, plus qualitative error analysis.

## Quality checklist

| Question | Answer | Basis | Confidence | Location | Justification |
|---|---|---|---|---|---|
| Q1 method clearly described | yes | inferred | medium | Sec. 3.2 p.6; Table 8 p.15 | Prompts, models, decoding, SR rules and the FDG procedure are given. Minor gaps: Isabelle/Lean versions, timeout for TRO, exact list of FDG definitions per instance, and the Lean 4 library setup. |
| Q2 empirical evidence | yes | stated | high | Table 2 p.5; Tables 9–13 pp.16–19 | — |
| Q3 peer review status identifiable | yes | stated | high | Footer, p.1 | — |

## Artifacts released

| Item | Value |
|---|---|
| Code | https://github.com/lanzhang128/definition_autoformalization |
| Data | https://github.com/lanzhang128/definition_autoformalization (same repository) |
| Models | not applicable (no trained models) |

**Basis:** stated · **Confidence:** high · **Location:** Footnote 1, p.1

> Code and datasets are available at https://github.com/lanzhang128/definition_autoformalization

## Stated limitations

- Error analysis done in Isabelle/HOL only; may not generalize to Lean or other assistants
- Definition datasets are small
- Refinements do not eliminate semantic inconsistencies between NL and formal definitions
- Semantic consistency is not quantitatively evaluated (out of scope)
- SR and FDG need system-specific designs and were not tested on Lean 4
- SR is tied to specific error patterns (no effect on miniF2F)
- Only the machine-learning domain is covered

**Basis:** stated · **Confidence:** high · **Location:** Sec. 6 p.10; Sec. 3.3 p.8; Sec. 3.5 p.9; Appendix B p.12

> Second, the definition datasets proposed, though diverse, are relatively small scale.

## Stated future work

- Expand datasets and cover more scientific domains
- Study autoformalization in other formal systems
- Develop reliable quantitative measures of semantic alignment
- Improve LLM self-correction
- Integrate stronger contextual understanding, including how to use in-context formal definitions

**Basis:** stated · **Confidence:** high · **Location:** Sec. 5 p.9; Sec. 2.2 p.4; Appendix B p.13; Appendix D p.14

> Future research could focus on improving self-correction capabilities and integrating more robust contextual understanding into LLM-based formalization systems.

## Document-level relevance

High relevance. (1) Definitions are the building blocks later results depend on. (2) The paper separates 'common' definitions with implicit preliminaries from 'specialized' definitions with explicit local preliminaries, which the model must also formalize. That is the dependency problem of formalizing papers, and Def_ArXiv is taken from research papers. (3) FDG links concepts to existing library definitions and imports. Correct imports alone raise miniF2F pass rate by over 40 points, i.e. library/context grounding is a major bottleneck. (4) A negative result: putting the relevant formal definitions in the prompt LOWERS pass rate (Def_Wiki-test 34.78 → 19.57 with Post-FDG), so LLMs fail to use supplied dependencies. (5) Errors become entangled in more complex inputs.

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. 2.2 p.3; Sec. 3.4 p.8; Appendix D Table 6 p.14

> In the latter, the model must not only formalize the definition but also the associated preliminaries.

*Justification:* The paper does not frame itself as document-level, so mapping these findings to document-level formalization is my interpretation.

## Candidate keywords

- mathematical definitions
- Isabelle/HOL
- error taxonomy
- compiler-feedback refinement
- categorical refinement
- symbolic refinement
- formal definition grounding
- library/preamble grounding
- real-world benchmark
- zero-shot LLM evaluation

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 5, p.9

> we proposed interventions such as Categorical Refinement and Formal Definition Grounding to enhance performance.

*Justification:* Keywords chosen to describe the approach.

## Reviewer flags

1. EVALUATION IS SYNTACTIC ONLY in its quantitative results: pass, FEO and error categories. The authors admit outputs that pass can still be semantically wrong (e.g., the Bradley–Terry example drops 'probability' and positivity). All improvement claims are therefore about Isabelle acceptance, not faithfulness. *(Appendix B, pp.12-13; Sec. 6, p.10)*
2. Abstract numbers need care. 'Up to 16% on self-correction' seems to come from miniF2F (GPT-4o ZS 25.41 → (ZS)+Detailed+CR-TUF 41.39 = +15.98 pp), not from the new definition datasets, whose best gains are about +10.9 (Def_Wiki) and +13.3 pp (Def_ArXiv). '43% reduction of undefined errors' matches Def_ArXiv GPT-4o ZS UDF 56.66 → 13.33 with Post-FDG (−43.3 pp), which relies on MANUALLY chosen definitions. Both are absolute percentage points. This mapping is my inference, so please verify. *(Abstract p.1; Tables 9 and 11, pp.16, 18)*
3. FDG is oracle-like: relevant library definitions are chosen by hand per instance (for miniF2F only real/complex numbers). The big Post-FDG gains (e.g., miniF2F 25.41 → 67.21) are an upper bound on what automatic grounding would achieve, and Post-FDG changes only the imports, not the model's output body. *(Sec. 3.4, p.8)*
4. Symbolic Refinement lowers the SYN error share but does not change pass rate in any configuration in Table 12 (e.g., Def_Wiki ZS stays 10.87, Def_ArXiv ZS stays 13.33). On Def_ArXiv, UDF rises (56.66 → 66.67), i.e. errors move to another category. The text's 'effective' claim is about SYN rates only. *(Table 12, p.19; Sec. 3.3, pp.7-8)*
5. Very small test sets: one item is 2.17 pp on Def_Wiki-test (n=46) and 3.33 pp on Def_ArXiv (n=30). Single greedy run, no variance or significance tests, so many between-strategy differences are 1–2 items. The Lean 4 Def_ArXiv results (0.00 → 6.67) amount to 0 → 2 items. *(Table 5 p.12; Tables 2, 4, 10, 11)*
6. Notation is confusing: 'ZS + CR-X' (zero-shot with CR instruction) vs '(ZS) + CR-X' (plain refinement of zero-shot output with CR instruction), and '(ZS)' alone = plain refinement. Table 9 has separate 'ZS' and '(ZS)' rows with different numbers (FEO 48.90 vs 53.15). Easy to misread when extracting numbers. *(Fig. 2 caption p.7; Tables 9–11)*
7. The CR instructions were designed from an error analysis of the Def_Wiki dev set (10 items) using GPT-4o. Def_ArXiv has no dev/test split. Refinement, SR, FDG and Lean experiments use only GPT-4o. *(Sec. 3.1.1 p.6; Appendix A p.12)*
8. The claim that 'DeepSeekMath-7B can achieve a similar success rate as GPT-4o' holds for the definition sets (10.87 vs 10.87; 13.33 vs 13.33) but not miniF2F (3.28 vs 25.41). *(Sec. 3.1 and Table 2, p.5)*
9. Important negative result appears only in an appendix: Prompt-FDG (formal definitions in context) lowers pass rate (34.78 → 19.57 on Def_Wiki-test, with Post-FDG applied). *(Appendix D, Table 6 / Table 13, pp.14, 19)*
10. Contamination: miniF2F is public. The authors avoided releasing gold formal code to limit future leakage, but the informal Wikipedia sources are likely in training data. This does not affect formal outputs directly, since there is no gold formal code to memorize. *(Sec. 2.2, p.4)*
11. Year of first version cannot be confirmed from the PDF (proceedings only). Please check for an earlier arXiv preprint because of E5. The file name also lacks a year. *(p.1)*
12. Lean 4 setup (library/Mathlib availability, how errors were categorised for CR) is not described. *(Sec. 3.5, pp.8-9)*
13. Categorization difficulty: ai_strategy 'retrieval-augmented' is weak because grounding is manual, not retrieved. 'neuro-symbolic' rests on rule-based SR and import substitution. human_in_the_loop differs between core and FDG variants. *(—)*
