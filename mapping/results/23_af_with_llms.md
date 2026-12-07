# Autoformalization with Large Language Models

*Yuhuai Wu, Albert Q. Jiang, Wenda Li, Markus N. Rabe, Charles Staats, Mateja Jamnik, Christian Szegedy* — 2022 — 36th Conference on Neural Information Processing Systems (NeurIPS 2022)

## Bibliographic data

| Field | Value | Basis | Confidence | Location |
|---|---|---|---|---|
| Study ID | 23 | stated | high | Results file prefix (`23_af_with_llms.md`) |
| Title | Autoformalization with Large Language Models | stated | high | Title, p.1 |
| Authors | Yuhuai Wu; Albert Q. Jiang; Wenda Li; Markus N. Rabe; Charles Staats; Mateja Jamnik; Christian Szegedy | stated | high | Author block, p.1 |
| Year first version | 2022 | stated | high | Footer, p.1 |
| Venue | NeurIPS 2022 (36th Conference on Neural Information Processing Systems) | stated | high | Footer, p.1 |
| Venue type | conference | stated | high | Footer, p.1 |
| Peer review status | peer-reviewed | stated | high | Footer, p.1; NeurIPS checklist, pp.15–16 |
| arXiv ID | 2205.12615 | stated | medium | `bibliografia.bib` entry `wu_autoformalization_2022` (from Zotero); not printed in the PDF |
| DOI | not reported | stated | high | — |

Notes:

- **Year first version:** the PDF is the NeurIPS 2022 camera-ready version ("36th Conference on Neural Information Processing Systems (NeurIPS 2022)", footer p.1). The arXiv version (2205.12615, May 2022) is also from 2022, so the year is 2022 either way.
- **Version:** the Scopus and Web of Science records in `mapping/temp/search_results.xlsx` give "Advances in Neural Information Processing Systems 35" (NeurIPS 2022, Nov 28–Dec 9, 2022). The PDF was added to Zotero from ResearchGate after screening, where it had been marked "Private paper" (not retrieved).
- **Appendices missing:** the text refers to Appendices A–E (prompts, PaLM outputs, informalization results); this PDF ends with the NeurIPS checklist and contains none of them.

## Eligibility

**Decision:** include  
**Exclusion codes:** none

**Reason:** Evaluates LLMs (Codex, PaLM) translating natural-language competition problems into Isabelle/HOL statements, with BLEU, human evaluation and a downstream use (training a neural prover on the autoformalized theorems). English; full text accessible; peer-reviewed (NeurIPS 2022). E5: first version 2022, inside the range Jan 2022 – search date (2026). The informalization experiment (Sec. 6.2) is an addition and does not make it E2.

**Basis:** stated · **Confidence:** high · **Location:** Abstract, p.1

> We make the surprising observation that LLMs can correctly translate a significant portion (25.3%) of mathematical competition problems perfectly to formal specifications in Isabelle/HOL.

## Paper type

method

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. 5, p.6

> we combine autoformalization with expert iteration algorithms [4], and achieve a new state of the art in miniF2F benchmark.

*Justification:* The paper evaluates few-shot LLM autoformalization and proposes using autoformalized statements to bootstrap expert iteration for a neural prover. The 3,908 autoformalized MATH problems are not presented as a named dataset contribution, so the resource flag does not apply. "evaluation-only" is a defensible alternative for Sec. 4, but Sec. 5 is a method.

## AI strategy

- prompting
- data-synthesis

**Basis:** stated · **Confidence:** high · **Location:** Sec. 3 "In-context Learning" p.3; Sec. 4.3 p.6; Sec. 5.1 p.7; Sec. 5.3 p.8

> here we use LLMs to autoformalize the theorems in order to kick off the self-improvement cycle.

*Justification:*
- **Prompting:** Codex and PaLM are used few-shot with greedy decoding and no weight updates (Sec. 4.2, 4.3).
- **Data synthesis:** Codex autoformalizes 3,908 MATH training problems; the 3,363 syntactically correct statements become proof-search targets whose found proofs fine-tune the neural prover over two expert-iteration rounds (Sec. 5.1, 5.3).
- **Not coded fine-tuning / RL:** weights are updated only in the downstream prover, never in the autoformalizer. Expert iteration is coded as data synthesis, consistently with #18 TP-as-a-Judge.
- **Not coded fixed-pipeline-with-feedback / neuro-symbolic:** autoformalization is a single greedy pass; Sledgehammer is used inside the prover's proof search, not in autoformalization.

## Models used

| Name | Weights | Size | Role |
|---|---|---|---|
| Codex | closed | not reported | Autoformalizer (case studies, BLEU, human evaluation, expert-iteration data); informalizer (Sec. 6.2) |
| PaLM | closed | 8B, 64B, 540B | Autoformalizer (case studies, BLEU comparison) |
| Neural theorem prover (authors' decoder-only transformer, LISA setup) | not reported | 700M non-embedding parameters | Downstream prover trained with expert iteration on the autoformalized theorems |

**Basis:** stated · **Confidence:** high · **Location:** Sec. 3 p.3; Sec. 4.3 Table 1 p.6; Sec. 5.2 p.7

> Our work relies heavily on large language models (LLMs), in particular on PaLM [10] and Codex [9].

*Justification:* Openness follows the public release status (instructions.md): Codex and PaLM were never released as weights. The prover is the authors' own model (GPT-2-style architecture, pre-trained on the GitHub + arXiv subsets of The Pile, fine-tuned on PISA); its release is not reported. Codex and PaLM versions/dates are not given.

## Feedback signals

- none

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 4.2, p.4

> For all our experiments, we use the standard greedy decoding (i.e., temperature 0, p = 1) to obtain the autoformalizations.

*Justification:* Each statement is autoformalized once, with no checker or critic in the loop. Prover results are used to select which proofs train the prover (expert iteration), not to correct the autoformalizations.

## Context handling

none

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 4.3 p.6; Sec. 4.2 Case Study 3 p.5

> For each subject (i.e., algebra and number_theory), we randomly sample 10 problems to construct the few shot prompt.

*Justification:* Each problem is formalized in isolation with fixed few-shot examples per subject; no library premises or definitions are retrieved. Case Study 3 shows that a related example in the prompt fixes a misaligned concept ("linear function"), and Sec. 6.1/7 name missing context (definitions, whole theories) as the main obstacle for advanced mathematics.

## Formalized object

- theorem/lemma statement

**Basis:** stated · **Confidence:** high · **Location:** Sec. 6.1, p.8

> In this paper, we only deal with autoformalization of theorem statements, where the model is mainly challenged by definition alignments.

*Justification:* Only statements are autoformalized; proofs are found by the prover, not translated. The informalization experiment (formal → informal, 38 theorems, lemmas and definitions) is the reverse direction and is not coded here.

## Scope

set of independent problems

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 4, p.3

> We first study autoformalization in a constrained setting – formalizing mathematical competition problem statements.

*Justification:* Each competition problem is formalized independently.

## Granularity level (derived)

- Statement

**Basis:** inferred · **Confidence:** high · **Location:** —

*Justification:* derived per protocol §7.2 from formalized_object=theorem/lemma statement and scope=set of independent problems.

## Input domain

competition math

**Basis:** stated · **Confidence:** high · **Location:** Sec. 4.1, p.4

> MATH [24] contains in total 12,500 (7,500 training and 5,000 test) middle school and high school mathematical competition problems.

*Justification:* MATH and miniF2F. Sec. 6.1 shows one advanced example (product of compact spaces) only as an outlook, not as an evaluated input domain.

## Input format

- natural language
- LaTeX

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 4.1, p.4

> Problem statements are written in LaTeX.

*Justification:* The prompt presents the "Natural language version" of each problem (Sec. 4, p.4); MATH statements contain LaTeX math.

## Target formal system

- Isabelle/HOL

**Basis:** stated · **Confidence:** high · **Location:** Abstract, p.1; Sec. 4, p.3

> we explore the capabilities of LLMs to turn natural language mathematics into formalized theorems for the interactive theorem prover Isabelle.

## Libraries used

Isabelle/HOL library; Archive of Formal Proofs

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 4 p.3; Sec. 5.2 p.7

> This setting has the advantage that most of the required background theory and definition has been formalized in the current libraries of Isabelle

*Justification:* The Isabelle libraries supply the background definitions the statements rely on (they are not given to the LLM). The Isabelle/HOL library and the AFP are also the source of the PISA proof-step data on which the prover is fine-tuned.

## Datasets / benchmarks

| Name | Status |
|---|---|
| miniF2F | existing |
| MATH | existing |
| PISA | existing |

**Basis:** stated · **Confidence:** high · **Location:** Sec. 4.1 p.4; Sec. 4.3 p.5; Sec. 5.2 p.7; Sec. 5.3 p.8

> We use Codex with greedy decoding to formalize 3908 mathematical problems in algebra, intermediate algebra, and number theory from the training set of MATH

*Justification:* miniF2F (Isabelle): 140 algebra + 120 number-theory problems for BLEU, and the valid/test sets for prover evaluation. MATH: 150 problems for the human evaluation and 3,908 training problems for expert iteration. PISA: prover fine-tuning data. GSM8K is mentioned only in the background (Sec. 3) and is not used.

## Evaluation types

- syntactic
- semantic-automatic
- semantic-human
- downstream

**Basis:** stated · **Confidence:** high · **Location:** Sec. 4.3 Table 1 p.6; Sec. 4.4 Table 2 p.6; Sec. 5.3 p.8

> Out of them, 3363 of the autoformalized theorems are syntactically correct. We then perform expert iteration on this dataset.

*Justification:*
- **Syntactic:** 3,363 of 3,908 autoformalizations are syntactically correct (Sec. 5.3).
- **Semantic-automatic:** BLEU against the human miniF2F formalizations (Table 1).
- **Semantic-human:** manual classification of 150 Codex formalizations (Table 2); also manual judgement of the 38 informalizations (Sec. 6.2).
- **Downstream:** proof success of a prover trained on the autoformalized statements, on miniF2F (Table 3), and the share of autoformalized theorems the prover proves.

## Metrics

- BLEU against human ground-truth formalizations
- perfect-translation rate (human evaluation, out of 150)
- failure-mode counts (human evaluation, Table 2)
- syntactic correctness rate (3,363 / 3,908)
- proof success rate on the autoformalized theorems (per expert-iteration round)
- proof success rate on miniF2F (valid, test)
- informalization correctness (out of 38, human judgement)

**Basis:** stated · **Confidence:** high · **Location:** Tables 1–3, pp.6–8; Sec. 6.2 p.9

> Using human formalizations as the reference, we compute the BLEU scores of the formalizations produced by several LLMs.

## Headline results

Codex translates 38 of 150 MATH problems perfectly (25.3%). BLEU on miniF2F: Codex 57.13 (algebra) / 43.33 (number theory), PaLM 540B 50.30 / 36.16. Expert iteration on the autoformalized theorems raises miniF2F proof rates to 37.3% (valid) / 35.2% (test), from 33.6% / 29.6% for the previous state of the art (FMSCL). Informalization: 29 of 38 (76%) more-or-less correct.

**Basis:** stated · **Confidence:** high · **Location:** Sec. 4.4 p.6; Table 1 p.6; Table 3 and Sec. 5.3 p.8; Sec. 6.2 p.9

> By doing two expert iterations on the autoformalized theorems, the neural prover achieves a success rate that is 5.6% higher than the previous state-of-the-art.

## Human in the loop

human only in evaluation

**Basis:** stated · **Confidence:** high · **Location:** Sec. 4.4, p.6

> we manually inspect Codex's autoformalizations of 150 random problems from the MATH dataset

*Justification:* Generation is automatic; humans pick the case-study problems and grade outputs. The informalization corpus of 38 items was "selected by an Isabelle expert" (Sec. 6.2), which is input selection for evaluation, not help during generation.

## Research type

validation research

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 4–5, pp.3–8

> We use this dataset to quantitatively compare different LLMs.

*Justification:* Techniques are evaluated in a lab/benchmark setting.

## Research method

controlled experiment/benchmark evaluation

**Basis:** inferred · **Confidence:** high · **Location:** Tables 1–3, pp.6–8

> We use PaLM models of varying sizes and Codex to perform the autoformalization, and compute the BLEU scores of the formalizations, shown in Table 1.

*Justification:* Benchmark comparisons plus case studies (Sec. 4.2) and a manual failure analysis.

## Quality checklist

| Question | Answer | Basis | Confidence | Location | Justification |
|---|---|---|---|---|---|
| Q1 method clearly described | partial | inferred | medium | Sec. 4.2 p.4; Sec. 5.2 p.7 | Decoding (greedy), prompt format, prover architecture and training hyperparameters are given. The prompts themselves are in Appendices A–B, which are not in this PDF; Codex/PaLM versions are not given; who graded the 150 outputs, and how, is not reported. |
| Q2 empirical evidence | yes | stated | high | Tables 1–3 | No error bars (checklist 3c: "expensive to run multiple times"). |
| Q3 peer review status identifiable | yes | stated | high | Footer, p.1 | — |

## Artifacts released

| Item | Value |
|---|---|
| Code | in the supplemental material (no URL in the paper) |
| Data | not released (the autoformalized MATH statements are not stated as released) |
| Models | not released |

**Basis:** stated · **Confidence:** medium · **Location:** NeurIPS checklist 3(a) and 4(c), p.15

> We include the code we used to train the models in the supplemental material.

*Justification:* Only the checklist mentions code; no repository URL is given.

## Stated limitations

- The formalization model is static; formalizing larger theories would require keeping whole theories in the context window, which exceeds current LLMs
- The approach is limited to fairly small pieces of formal mathematics; entire theories with their definitions need new research ideas
- Advanced mathematics fails mainly on aligning informal and formal definitions
- No error bars

**Basis:** stated · **Confidence:** high · **Location:** Sec. 7 "Limitations and future directions", p.10

> This limits our approach to the generation of fairly small pieces of formal mathematics and the automatic formalization of entire theories including their definitions will require new research ideas.

## Stated future work

- Continuous training or expert iteration, cycle-consistency-based training, or novel uses of in-context learning for larger theories
- Models that recall longer sequences; retrieval-augmented language models such as the memorizing transformer
- Back-translation, given that informalization works better than formalization

**Basis:** stated · **Confidence:** high · **Location:** Sec. 7 p.10; Sec. 6.2 p.9

> Retrieval-augmented language models, such as the memorizing transformer [51] offer one path to overcome this limitation.

## Document-level relevance

Direct, as a stated limitation. The authors say whole theories cannot be autoformalized because the model would need the newly introduced notions in context, and they point to retrieval-augmented and long-context models. Sec. 6.1 shows advanced statements failing because definitions and context are missing.

**Basis:** stated · **Confidence:** high · **Location:** Sec. 7, p.10; Sec. 6.1, p.8

> in order to utilize the newly added notions, the model would need to keep whole large theories in the current context window, which exceeds those of the current LLMs.

*Justification:* Earliest statement in the corpus of the document-level problem this thesis addresses.

## Candidate keywords

- few-shot prompting
- Codex
- PaLM scaling
- Isabelle/HOL
- BLEU
- human failure analysis
- expert iteration
- autoformalized training data
- informalization

**Basis:** inferred · **Confidence:** high · **Location:** Abstract, p.1

> We demonstrate the usefulness of this process by improving a previously introduced neural theorem prover via training on these autoformalized theorems.

*Justification:* Keywords chosen to describe the approach.

## Reviewer flags

1. UNVERIFIED: extracted on 2026-12-03 from the ResearchGate PDF; check against the PDF before use. *(—)*
2. MISSING APPENDICES: the PDF has no Appendices A–E, although the prompts (A.1, B.1–B.3), PaLM outputs (C) and the 38 informalizations (E.2) are referenced there. *(Sec. 4.2 p.4; Sec. 4.3 p.6; Sec. 6.2 p.9)*
3. ABSTRACT vs. EVIDENCE: "25.3% of mathematical competition problems" rests on 150 MATH training problems graded by unnamed annotators; intermediate_algebra used the algebra prompt. *(Abstract p.1; Sec. 4.4 p.6)*
4. CASE STUDIES are hand-picked ("We manually pick two interesting natural language mathematical statements", Sec. 4, p.3), so they illustrate rather than measure; the two prompt examples were selected randomly (Sec. 4.2, p.4). *(Sec. 4 p.3; Sec. 4.2 p.4)*
5. CONTAMINATION: the authors argue the Isabelle miniF2F formalizations (committed in March 2022) are unlikely to be in the pre-training data, and Googled the case-study outputs; this is a heuristic check. *(Sec. 4.1 p.4; Sec. 4.2 p.5)*
6. BLEU is a surface metric; the human evaluation is the only semantic check of faithfulness. *(Table 1 p.6)*
7. CODING: expert iteration coded as data-synthesis, not fine-tuning (only the prover is trained), consistently with #18 TP-as-a-Judge. Review together with that recoding. *(Sec. 5.1 p.7)*
8. PAPER TYPE: "method" vs "evaluation-only" is a judgement call (Sec. 4 evaluates existing LLMs; Sec. 5 proposes the expert-iteration use). *(—)*
