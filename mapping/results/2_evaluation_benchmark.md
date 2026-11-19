# An Evaluation Benchmark for Autoformalization in Lean4

*Aryan Gulati, Devanshu Ladsaria, Shubhra Mishra, Jasdeep Sidhu, Brando Miranda* — 2024 — ICLR 2024 Tiny Papers Track

## Bibliographic data

| Field | Value | Basis | Confidence | Location |
|---|---|---|---|---|
| Title | An Evaluation Benchmark for Autoformalization in Lean4 | stated | high | Title, p.1 |
| Authors | Aryan Gulati; Devanshu Ladsaria; Shubhra Mishra; Jasdeep Sidhu; Brando Miranda | stated | high | Author block, p.1 |
| Year first version | 2024 | stated | high | Header and arXiv stamp, p.1 |
| Venue | ICLR 2024 Tiny Papers Track | stated | high | Header, p.1; URM statement, p.3 |
| Venue type | conference (tiny-paper track) | inferred | high | URM Statement, p.3 |
| Peer review status | peer-reviewed (short-paper track) | inferred | medium | Header, p.1 |
| arXiv ID | 2406.06555v1 | stated | high | Margin stamp, p.1 |
| DOI | not reported | stated | high | — |

Notes:

- **Authors:** Stanford University. The file name 'Klein et al. - 2018' is wrong; Klein et al. (2018) is a cited reference.
- **Venue type:** Tiny Papers is a short-paper track of ICLR.
- **Peer review status:** 'Published at ICLR' implies acceptance after review. The PDF does not describe the review process for this track.
- **DOI:** No DOI in the PDF.

## Eligibility

**Decision:** include  
**Exclusion codes:** none

**Reason:** Introduces a benchmark of informal→Lean 4 statement pairs and evaluates LLM autoformalization on it. English. E5 cannot be checked because of the placeholder date range; 2024 is assumed to be in range.

**Basis:** stated · **Confidence:** high · **Location:** Abstract, p.1

> This paper introduces a novel evaluation benchmark designed for Lean4, applying it to test the abilities of state-of-the-art LLMs

## Paper type

resource

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 1 (Contribution), p.1

> we propose a benchmark of 101 pairs of mathematical formal-informal statements across 17 different topics in math. Then, we manually evaluated three different state of the art LLMs

*Justification:* No new method: it introduces a benchmark and evaluates existing LLMs on it. 'evaluation-only' is the closest alternative, but the benchmark is the main contribution.

## AI strategy

- prompting

**Basis:** stated · **Confidence:** high · **Location:** Sec. 2, p.2

> We employed a zero-shot prompting approach with three advanced LLMs: GPT-3.5, GPT-4, and Gemini Pro.

*Justification:* Single-shot zero-shot generation with no feedback loop, so neither fixed-pipeline nor agentic applies.

## Models used

| Name | Weights | Size |
|---|---|---|
| GPT-3.5 (gpt_3.5_turbo per Appendix C output keys) | closed | not reported |
| GPT-4 | closed | not reported |
| Gemini Pro (labelled 'Bard (Gemini)' in Fig. 1) | closed | not reported |

**Basis:** stated · **Confidence:** high · **Location:** Abstract p.1; Fig. 1 legend p.2; Appendix C p.4

> test the abilities of state-of-the-art LLMs, including GPT-3.5, GPT-4, and Gemini Pro.

*Justification:* 'Closed weights' rests on the model names, since the paper does not discuss weights. Model versions, dates and decoding settings are not reported.

## Feedback signals

- none

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 2, p.2

> This approach involved presenting each model with natural language statements from our dataset and analyzing the formalized outputs they generated

*Justification:* One-pass zero-shot generation; no compiler, judge or refinement step.

## Context handling

none

**Basis:** inferred · **Confidence:** high · **Location:** Appendix C (prompt), p.3

> "I am providing you with a mathematical statement in natural language. I want you to formalize it in the Lean4 language. \n" + natural_language_statement

*Justification:* The prompt contains only the NL statement; no Mathlib premises, imports or definitions are provided, even though the ground truths are Mathlib theorems that depend on Mathlib definitions.

## Formalized object

- theorem/lemma statement

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 2, pp.1-2

> we selected a dataset of 101 theorem statements from mathlib4

*Justification:* The target is theorem statements. Model outputs (and some ground truths, e.g., id 8) also contain proofs and ad-hoc definitions, and the paper does not say whether those parts were scored.

## Scope

set of independent problems

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 1, p.1

> a benchmark of 101 pairs of mathematical formal-informal statements across 17 different topics

*Justification:* Each statement is formalized on its own.

## Input domain

mixed

**Basis:** inferred · **Confidence:** medium · **Location:** Appendix B, Table 1, p.3

> Algebra 9 / Analysis 8 / Category Theory 6 / ... / Model Theory 6 / Rep. Theory 3 / Set Theory 5 / Topology 5

*Justification:* Library theorems from mathlib4 across 17 topics, from elementary (e.g., Hamming distance of an element to itself is 0) to graduate-level (category theory, model theory, representation theory). Could also be coded 'Other: Mathlib library theorems'.

## Input format

natural language

**Basis:** stated · **Confidence:** high · **Location:** Sec. 2, p.2

> The dataset includes formal statements, their corresponding natural language informalizations, and the specific mathematical topic.

*Justification:* How the informal statements were produced (by hand, from docstrings, by an LLM) is not reported.

## Target formal system

- Lean 4

**Basis:** stated · **Confidence:** high · **Location:** Abstract, p.1

> This paper introduces a novel evaluation benchmark designed for Lean4

## Libraries used

Mathlib (mathlib4) as the source of ground-truth statements; not provided to the models

**Basis:** stated · **Confidence:** high · **Location:** Sec. 2, pp.1-2

> we selected a dataset of 101 theorem statements from mathlib4, a comprehensive library of mathematical theorems formulated in Lean4.

## Datasets / benchmarks

| Name | Status |
|---|---|
| Lean4 autoformalization benchmark (unnamed; 101 NL–Lean 4 pairs, 17 topics, hosted on HuggingFace) | introduced by this paper |
| mathlib4 | existing (source of formal statements) |
| miniF2F | existing (mentioned only, not used) |
| ProofNet | existing (mentioned only, not used) |

**Basis:** stated · **Confidence:** high · **Location:** Sec. 1 p.1; Appendix A p.3; References p.3

> The evaluation benchmark can be accessed via HuggingFace here.

## Evaluation types

- semantic-human

**Basis:** stated · **Confidence:** high · **Location:** Sec. 1, p.1; Sec. 2, p.2

> we evaluate autoformalizations on a 0-4 scale based on correction effort, as proposed in (Jiang et al., 2023).

*Justification:* ONLY human judgment. There is no syntactic (compile/type-check) evaluation and no automatic metric. The authors reject perplexity/string matching.

## Metrics

- correction effort score 0–4 (0 = flawless, 4 = as much effort as formalizing from scratch)
- average correction effort per model
- distribution of correction-effort scores per model
- average correction effort per topic

**Basis:** stated · **Confidence:** high · **Location:** Sec. 2 p.2; Fig. 1 p.2; Appendix D p.6

> a score of 0 indicates a flawless autoformalization, while a score of 4 signifies an output requiring as much correction effort as formalizing a statement from scratch.

## Headline results

On the 101-statement benchmark (lower is better): average correction effort 2.238 for GPT-3.5 and GPT-4, 2.248 for Gemini Pro. All models did best on Information Theory and Logic and worst on category and model theory.

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 2, p.2; Fig. 1, p.2

> the correction efforts for autoformalizations were similar among GPT-3.5 and GPT-4, averaging 2.238. Gemini Pro showed a slightly higher average effort of 2.248.

*Justification:* 'Averaging 2.238' could mean each model or the two combined. My approximate reading of the Appendix D histograms gives about 2.24 for each of GPT-3.5 and GPT-4 separately.

## Human in the loop

human only in evaluation

**Basis:** stated · **Confidence:** high · **Location:** Sec. 1, p.1

> we manually evaluated three different state of the art LLMs (GPT-3.5, GPT-4, and Gemini Pro) on the benchmark.

## Research type

validation research

**Basis:** inferred · **Confidence:** medium · **Location:** Abstract, p.1

> applying it to test the abilities of state-of-the-art LLMs

*Justification:* Existing LLMs are evaluated in a lab/benchmark setting, not in real-world use. The scheme defines validation research as for *novel* techniques, so it fits imperfectly; the new artifact is the benchmark.

## Research method

controlled experiment/benchmark evaluation

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 2, p.1

> To assess the autoformalization capabilities of contemporary LLMs, we selected a dataset of 101 theorem statements from mathlib4

*Justification:* Benchmark evaluation of three models under one prompt.

## Quality checklist

| Question | Answer | Basis | Confidence | Location | Justification |
|---|---|---|---|---|---|
| Q1 method clearly described | partial | inferred | medium | Sec. 2, p.2 | The prompt and scoring scale are given. Not reported: how statements were selected from mathlib4, how the informalizations were written, how many graders there were and whether they agreed, model versions and dates, decoding settings, and how 'trimming' was done. |
| Q2 empirical evidence | yes | stated | high | Fig. 1 p.2; Appendix D p.6 | Yes, but small: 3 to 9 items per topic, one grading pass, and no statistics. |
| Q3 peer review status identifiable | yes | stated | high | Header, p.1 | — |

## Artifacts released

| Item | Value |
|---|---|
| Code | not released |
| Data | benchmark released on HuggingFace (the URL is only a hyperlink, 'HuggingFace' / 'here', and does not appear as text in the PDF) |
| Models | not applicable |

**Basis:** stated · **Confidence:** medium · **Location:** Abstract p.1; Appendix A p.3

> Benchmark Page: HuggingFace

*Justification:* Get the URL from the hyperlink in the PDF; I could not read it from the text.

## Stated limitations

- No dedicated limitations section
- Statements are not labelled by difficulty, so problem difficulty and autoformalization difficulty may be confounded
- LLMs still fall short of accurate autoformalization (a finding about LLMs, not about the study)

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 2, p.2

> To improve our dataset, we could label the difficulty of each problem statement to correct for correlation between problem- and autoformalization-difficulty.

*Justification:* Collected from the discussion, since there is no limitations section.

## Stated future work

- Label difficulty of each benchmark statement
- Investigate subject-dependence of LLM autoformalization performance
- Use Lean 4 as a testing ground to improve LLM autoformalization and automated theorem proving

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 2 and Sec. 3, p.2

> The overall variance suggests that the LLMs' performance is influenced by the subject matter of the theorem, pointing to potential avenues for future research.

## Document-level relevance

Limited but non-zero. The benchmark includes graduate/research-level library theorems (category, model, representation theory) whose statements depend on many Mathlib definitions. Without library context, models invent definitions from scratch: GPT-4 builds Category/Functor structures itself and claims Lean 4 lacks category theory. This illustrates how much dependency/library grounding matters, though the paper does not study it.

**Basis:** inferred · **Confidence:** medium · **Location:** Appendix C, problem 99 GPT-4 output, p.5

> Unfortunately, Lean4's standard library does not currently support category theory to the extent required to formalize this statement.

*Justification:* This is my interpretation of the example outputs; the paper does not discuss dependencies.

## Candidate keywords

- benchmark
- Lean 4
- Mathlib
- zero-shot prompting
- human evaluation
- correction effort
- topic-wise analysis
- closed LLMs

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 1, p.1

> we split the statements into math topics, which lets our evaluation extend beyond an accuracy metric

*Justification:* Keywords chosen to describe the approach.

## Reviewer flags

1. WRONG FILE METADATA: the file name says 'Klein et al. - 2018', but the authors are Gulati et al. and the paper is from 2024 (ICLR 2024 Tiny Paper, arXiv:2406.06555). *(p.1)*
2. No syntactic validation: outputs were never compiled. Appendix C outputs that got a score of 1 (e.g., problem 8: 'import data.list.basic', 'begin ... end', 'import data.nat.basic') look like Lean 3 / mathlib3 style, not Lean 4. This interpretation of the code is mine, not the paper's. If correct, 'near perfect' human scores may overstate Lean 4 validity. *(Appendix C, p.4)*
3. Internal inconsistency: the text says GPT-4 and Gemini Pro 'surpass GPT-3.5', but the reported averages are identical for GPT-3.5 and GPT-4 (2.238), Gemini Pro is slightly worse (2.248), and GPT-4/Gemini have more score-4 failures. The architecture-based explanations (MoE, multimodality, 'monolithic architecture') are speculative and not tested. *(Sec. 2, p.2)*
4. Abstract claims a 'comprehensive analysis' and that LLMs struggle 'particularly in more complex areas'. Per-topic results rest on 3–9 items (e.g., Rep. Theory n=3), one grading pass, no statistics, and no difficulty control (which the authors acknowledge). *(Abstract p.1; Appendix B Table 1 p.3; Fig. 1 p.2)*
5. Grading procedure not described: number of graders, whether they were blinded to the model, agreement, and whether proofs and auxiliary definitions in outputs were scored. Grading looks lenient in places, e.g., the problem 8 GPT-3.5 output formalizes Hamming distance on singleton lists [x] [x] and still got a score of 1. *(Sec. 2 p.2; Appendix C p.4)*
6. High contamination risk: ground truths are public mathlib4 theorems. The paper itself says Gemini had 'recent training incorporating Lean4 data'. *(Sec. 2, pp.1-2)*
7. Origin of the natural-language informalizations is not reported (hand-written? Mathlib docstrings? LLM-generated?). This matters for judging input quality and leakage. *(Sec. 2, p.2)*
8. The ambiguous phrase 'similar among GPT-3.5 and GPT-4, averaging 2.238' could mean each or combined. My approximate reading of the Appendix D histograms gives about 2.24 for each separately; please verify. *(Sec. 2 p.2; Appendix D p.6)*
9. The benchmark URL is only a hyperlink ('HuggingFace' / 'here'); please extract it from the PDF link annotation. *(p.1; Appendix A p.3)*
10. Categorization difficulty: research_type (validation vs evaluation research) for a paper that benchmarks existing models; paper_type resource vs evaluation-only. *(—)*
