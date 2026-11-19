# SITA: A Framework for Structure-to-Instance Theorem Autoformalization

*Chenyi Li, Wanli Ma, Zichen Wang, Zaiwen Wen* — 2026 — The Fortieth AAAI Conference on Artificial Intelligence (AAAI-26)

## Bibliographic data

| Field | Value | Basis | Confidence | Location |
|---|---|---|---|---|
| Title | SITA: A Framework for Structure-to-Instance Theorem Autoformalization | stated | high | Title, p.1 (proc. p.19224) |
| Authors | Chenyi Li; Wanli Ma; Zichen Wang; Zaiwen Wen | stated | high | Author block, p.1 |
| Year first version | 2026 (proceedings); earlier version not reported | inferred | low | Page header and copyright footnote, p.1 |
| Venue | AAAI-26 (Fortieth AAAI Conference on Artificial Intelligence), pp. 19224–19232 | stated | high | Page header and footer, p.1 |
| Venue type | conference | stated | high | Page header, p.1 |
| Peer review status | peer-reviewed | inferred | high | Page header, p.1 |
| arXiv ID | not reported | stated | high | — |
| DOI | not reported | stated | high | — |

Notes:

- **Authors:** School of Mathematical Sciences and Beijing International Center for Mathematical Research, Peking University. Zaiwen Wen is the corresponding author. File name is sita.pdf.
- **Year first version:** The PDF only shows "Copyright © 2026" and the AAAI-26 header. The paper cites work from May 2025 (APOLLO, arXiv:2505.05758), so it was written in 2025 or later. Whether a 2025 preprint exists cannot be checked from the PDF. It is inside the protocol range (Jan 2022 – 2026) either way.
- **Peer review status:** Inferred from publication in the AAAI main proceedings.

## Eligibility

**Decision:** include  
**Exclusion codes:** none

**Reason:** Presents an LLM-based pipeline that turns a natural-language description of a concrete problem into a Lean file with definitions, typeclass instances, theorem statements and proofs, guided by an already formalized abstract structure. It is evaluated on a 42-problem benchmark. English, 2025/2026, inside the protocol range.

**Basis:** stated · **Confidence:** high · **Location:** Sec. 3, p.4

> It transforms a natural language description of a concrete problem into a verifed Lean fle by aligning the underlying concepts with a formalized abstract structure.

## Paper type

method+resource

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 1 contributions, p.2; Sec. 4.2 p.7

> We construct a benchmark of optimization problems grounded in real-world applications to evaluate the proposed framework.

*Justification:* The main contribution is the SITA framework (method). The paper also builds a 42-problem evaluation benchmark and an output set called "Opt-bench" (88 compiled files, 449 theorems). Neither dataset has a release link (see Artifacts). If unreleased resources should not count, code "method".

## AI strategy

- prompting
- retrieval-augmented
- fixed-pipeline-with-feedback
- neuro-symbolic

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 3.1–3.3, pp.4–5; Fig. 1 p.2

> This hybrid mechanism, combining symbolic rewriting, retrieval-augmented generation, and dynamic knowledge adaptation, yields a robust correction system

*Justification:*
- **Prompting:** DeepSeek-R1 / DeepSeek-V3 are used with one-shot prompting ("Using one-shot prompting, the system generates the core formal components", Sec. 3.1). No weight updates are described.
- **Retrieval-augmented:** An error message is used to query an evolving "error knowledge base K" of correction strategies, fix examples and theorem references. Similar lemmas "from Lean's libraries" are retrieved into the prompt (Sec. 3.2).
- **Fixed-pipeline-with-feedback:** The authors fix the control flow: skeleton → rule-based fixer → LLM fixer loop (recompile until it type-checks or hits the retry limit) → proof refinement for each `sorry` → postprocessing (Fig. 1). The model does not choose its next action.
- **Not agentic:** The knowledge base updates itself, but the loop order and stopping rule are set by the authors.
- **Neuro-symbolic:** A rule-based fixer applies "symbolic rewriting and pattern matching" (formatting, notation normalisation, removing unused hypotheses) before any LLM repair. Rule-based snippets (imports, sections, `open`) come from the template. This is symbolic processing beyond just running the checker.
- **Borderline multi-agent:** Several LLM roles exist (Autoformalizer, Fix Generator, Fix Analyzer, Automatic Prover, Backtranslator, fallback rewriter). They are pipeline stages, not interacting agents. The Fix Analyzer only writes to the knowledge base that the Fix Generator reads. I did not code multi-agent.

## Models used

| Name | Weights | Size | Role |
|---|---|---|---|
| DeepSeek-R1 | not reported (open — inferred) | not reported | Base model of the pipeline (SITA-R1); direct-generation baseline (Direct-R1) |
| DeepSeek-V3 | not reported (open — inferred) | not reported | Base model of the pipeline (SITA-V3); direct-generation baseline (Direct-V3); majority-voting judge for semantic scoring (T = 0.7, 16 rounds) |
| Unnamed "secondary model" | not reported | not reported | Turns resolved-error logs into new fix suggestions for the knowledge base |

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 4.1 "Base Model", p.6; Sec. 4.2 p.6; Sec. 3.2 p.5

> We use DeepSeek-R1 (DeepSeek-AI et al. 2025a) and DeepSeek-V3 (DeepSeek-AI et al. 2025b) as base models in our autoformalization pipeline.

*Justification:* Weights and sizes are not given in the paper. Hyperparameters are in Appendix D.3, which is not in this PDF. I can't tell whether the "secondary model" is a different model.

## Feedback signals

- compiler/type-checker errors

**Basis:** stated · **Confidence:** high · **Location:** Sec. 3.2, pp.4–5

> After each correction attempt, the updated code is recompiled and rechecked by Lean. If new errors are encountered, the feedback loop continues.

*Justification:*
- **Lean diagnostics** drive the fixer loop and the proof-refinement retries. They are also the key for retrieving from the error knowledge base.
- **Back-translation is not feedback:** The Backtranslator (Sec. 3.3) maps Lean back to natural language for "human verification", documentation and data augmentation. Nothing says its output goes back into generation.
- **LLM judge is not feedback:** The DeepSeek-V3 majority-voting judge is used only for evaluation.

## Context handling

Library/template context + retrieval + within-file dependencies. Generation is conditioned on a formalized abstract structure (a "formal template" of definitions, operations, conditions and theorems from Optlib/Mathlib) plus rule-based header snippets. Errors trigger retrieval of library lemmas and usage patterns. Each proof `sorry` gets its extracted local environment. Definitions, instances and theorems for one problem are generated together as one interdependent Lean file.

**Basis:** stated · **Confidence:** high · **Location:** Sec. 3.1–3.2, pp.4–5

> For each sorry, the system extracts the corresponding local environment, including hypotheses, defnitions, and contextual information, and feeds it into the language model.

*Justification:* The ablation "w/o example" (Table 3) replaces a same-category exemplar with generic examples, and file success falls from 57.14% to 9.5%. In-context exemplars are therefore a major form of context. The abstract structure must already be formalized; it is never autoformalized.

## Formalized object

- definition
- theorem/lemma statement
- proof
- Other: Lean typeclass `instance` declarations that link concrete problem classes to abstract structures; algorithm/operation classes

**Basis:** stated · **Confidence:** high · **Location:** Sec. 3.1 p.4; Sec. 4.2 p.6

> the system generates the core formal components of the instance, including problemspecifc defnitions, operation classes, and target theorem statements.

## Scope

section/chapter (items depending on each other): each problem becomes one Lean file of interdependent definitions, instances and theorems (≈6 definitions, ≈10 theorems, ≈130 lines on average). The evaluation covers a set of 42 independent problems.

**Basis:** inferred · **Confidence:** medium · **Location:** Table 2, p.7; Sec. 4.2 p.6

> With no former autoformalization work related to whole fle generation, we propose the following four aspects to evaluate the output

*Justification:* "Whole document" does not fit, because the input is a short problem description, not a paper or book. "Single item" is too narrow, because the output is a multi-declaration file whose parts depend on each other.

## Input domain

textbook/undergraduate (numerical-optimization textbook problems); the authors call the setting "research-level"

**Basis:** inferred · **Confidence:** low · **Location:** Sec. 4.1 "Dataset", p.5

> We construct a benchmark dataset comprising 42 representative optimization problems collected from widely used textbooks in numerical optimization.

*Justification:* The authors repeatedly describe the problems as "research-level" (Abstract; Sec. 4.1), but the stated source is textbooks. The problems are applied optimization instances (GD, PGM, Nesterov, BCD, ADMM), e.g. Lasso and total-variation denoising. These are arguably graduate-level. "Other: applied optimization" is also defensible. See flag 8.

## Input format

natural language (informal problem description with formulas) plus a formal Lean template of the abstract structure as an additional input

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 2.2, p.3

> Given a formally defned abstract structure S and a natural language description of a concrete instance where S applies

*Justification:* Whether the problem descriptions are LaTeX or plain text is not reported. The dataset details are in Appendix F, which is not in this PDF.

## Target formal system

- Lean 4 (inferred; the paper only says "Lean")

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. 2.2, p.3; Sec. 2.3 code, p.4

> We use Lean as the theorem prover in this paper.

*Justification:* The main text never gives the Lean version. The Mathlib/Optlib dependencies and the code syntax (`class … :=`, `theorem … := by sorry`, `instance`) are consistent with Lean 4. Appendix A ("basic introduction to formalization using Lean") is not in this PDF.

## Libraries used

Mathlib; Optlib (formalized optimization library, cited as Li et al. 2024a, 2025, by the same research group)

**Basis:** stated · **Confidence:** high · **Location:** Sec. 2.3, p.4; Sec. 4.1, p.6

> The code builds on Mathlib (mathlib Community 2020) and Optlib (Li et al. 2024a, 2025).

*Justification:* Versions are not given. The abstract structures (GD, PGM, Nesterov, BCD, ADMM) "have been formally verifed in the Lean library Optlib" (p.6).

## Datasets / benchmarks

| Name | Status |
|---|---|
| 42-problem optimization benchmark (unnamed; GD, PGM, Nesterov, BCD, ADMM classes) | introduced by this paper |
| Opt-bench (reorganized from the outputs: 88 compiled files, 449 theorems, 222 with correct proofs) | introduced by this paper |
| Structured archive of intermediate artifacts (incomplete proofs, error traces, back-translations) | introduced by this paper (described, not quantified) |

**Basis:** stated · **Confidence:** high · **Location:** Sec. 4.1 p.5; Sec. 4.2 p.7; Sec. 3.3 p.5

> We reorganize the fle and obtain a benchmark Opt-bench consisting of formalized problems focus on analysis and optimization.

*Justification:* No existing autoformalization benchmark is used. The authors say none fits the task.

## Evaluation types

- syntactic
- semantic-automatic
- downstream (proof completion of the generated statements)

**Basis:** stated · **Confidence:** high · **Location:** Sec. 4.2, p.6; Table 2 p.7

> Besides evaluation through type check, majority voting is also used to examine the semantic correctness.

*Justification:*
- **Syntactic:** Type-check success of definitions, theorem statements, instances and whole files.
- **Semantic-automatic:** DeepSeek-V3 rates the output 0–100 on "problem formalization, algorithm correctness, update scheme explicitness, theoretical analysis and proof completion rate". The score is aggregated by majority voting over 16 rounds.
- **Downstream:** Proof success rate (PS) on syntactically correct files.
- **No human evaluation:** There is no human judgment of faithfulness. Apart from one LLM-judge score, the evaluation is syntactic.

## Metrics

- Definition success ratio (% syntactically correct definitions without `sorry`)
- Theorem success ratio (% syntactically correct theorem statements, `sorry` allowed)
- Instance success ratio (% syntactically correct instance declarations, `sorry` allowed)
- File success / FS (% fully correct files)
- MV: LLM majority-voting semantic score (0–100)
- SC: syntactic correctness rate of statements in failed files (%)
- PS: proof completion rate in syntactically successful files (%)
- DM / TM / FL: number of definitions, number of lemmas and theorems, average file length in lines
- Share of runtime per pipeline stage (%)
- FS / PS / SC per generation pass (Fig. 3)

**Basis:** stated · **Confidence:** high · **Location:** Sec. 4.2 p.6; Tables 1–3 pp.6–7; Fig. 3 p.7

> The success ratio is defned as the proportion of syntactically correct defnitions, theorem statements, and instance declarations relative to their respective totals.

## Headline results

- **SITA-R1:** Def 93.8%, Thm 95.6%, Instance 95.4%, File 57.14%, MV 76.9.
- **SITA-V3:** File 27.2%, MV 66.1.
- **Direct generation (V3 / R1):** File 0.0% for both; MV 50.2 / 46.0.
- **SITA-R1 overall:** SC 90.72% (statements in failed files); PS 51.23% (proofs in successful files).
- **Outputs:** 88 compiled files, 449 theorems, 222 with correct proofs.
- **Setting:** All results use 3 generation attempts and 3 fix iterations on the 42-problem benchmark.

**Basis:** stated · **Confidence:** high · **Location:** Table 1 p.6; Table 2 p.7; Sec. 4.2 p.7

> Notably, SITA-R1 achieves an overall fle-level success rate of 57.14%.

## Human in the loop

fully automatic (a human may optionally pick the abstract structure)

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 3.1, p.4

> the process begins by identifying a suitable abstract structure, either automatically or via user input, that aligns with the concrete setting.

*Justification:* The paper does not say which option the experiments used. No human evaluation is reported. The back-translator is meant to "facilitate human verification", but no such verification is reported.

## Research type

validation research

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 4, pp.5–7

> To assess the effectiveness of the proposed SITA paradigm, we conduct experiments on a collection of researchlevel mathematical problems

*Justification:* A new technique evaluated on a lab benchmark, not in real-world use.

## Research method

controlled experiment/benchmark evaluation (with ablations)

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 4.2–4.3, pp.6–7

> We conduct ablation studies to understand each component's contribution in the SITA framework.

## Quality checklist

| Question | Answer | Basis | Confidence | Location | Justification |
|---|---|---|---|---|---|
| Q1 method clearly described | partial | inferred | medium | Sec. 3, pp.4–5 | The architecture is clear (Fig. 1). Prompts (App. D.2), hyperparameters (D.3), dataset details (F), the full Lasso example (C) and detailed results (H) are all in appendices that are not in this PDF. Knowledge-base contents, the retry limit and the "secondary model" are not specified. |
| Q2 empirical evidence | yes | stated | high | Tables 1–3, Fig. 3 | Benchmark evaluation with ablations, but small (42 problems), with no variance reported and no human semantic check. |
| Q3 peer review status identifiable | yes | stated | high | p.1 header | AAAI-26 proceedings. |

## Artifacts released

| Item | Value |
|---|---|
| Code | https://github.com/chenyili0818/SITA |
| Data | not reported (Opt-bench and the 42-problem benchmark are described, but no release statement or URL is given) |
| Models | not applicable (no trained models) |

**Basis:** stated · **Confidence:** high · **Location:** Abstract block, p.1

> Code — https://github.com/chenyili0818/SITA

*Justification:* Whether the repository contains the datasets cannot be checked from the PDF.

## Stated limitations

There is no dedicated limitations section. Limitations stated in the text:

- The remaining proof failures involve "intricate reasoning steps or subtle dependencies", hard to resolve "without fne-grained guidance"
- The experiments cover optimization only (the framework is claimed to be domain-independent)
- Some condition checks, e.g. the Kurdyka–Łojasiewicz property, "can be challenging"
- Proof success is much lower for some classes (ADMM PS 20.0%)

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 4.2 p.7; Sec. 4.1 p.5; Sec. 2.1 p.3

> The remaining failures are mostly associated with intricate reasoning steps or subtle dependencies, which are inherently harder for current models to resolve without fne-grained guidance.

*Justification:* These are pieced together from results discussion, because the paper does not list limitations explicitly.

## Stated future work

- Extend to other areas of mathematics with reusable operational structure (signal processing and algebraic computation are named)
- Build reusable verified libraries and structured datasets
- Use the stored artifacts as training data for proof generation, error correction and formal–informal alignment, including bi-directional models

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 4.1 p.5; Sec. 3.3 p.5; Sec. 5 p.7

> It can be extended to other areas of mathematics where formal abstraction and reusable operational structure play a central role.

## Document-level relevance

direct (partial)

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 1 p.1; Sec. 4.2 p.6

> in some cases, it occupies entire sections of theoretical papers (Duan et al. 2020).

*Justification:*
- **Interdependent output:** SITA generates whole Lean files of interdependent definitions, instances, theorems and proofs (≈130 lines). The authors report that direct generation fails at file level (0%) because models struggle "integrating these defnitions into semantically coherent lemmas or instances".
- **Library reuse:** Linking to an existing formal library through typeclass instances is how real formalization projects reuse theory. Structure-to-instance reasoning is said to fill "entire sections of theoretical papers".
- **Partial fault localization:** Errors concentrate in a few declarations, which is relevant to human-assisted, document-scale workflows.
- **Limits:** The input is a short problem description, not a document. The abstract structure must already be formalized. Cross-file or cross-section consistency is not addressed.

## Candidate keywords

- structure-to-instance autoformalization
- typeclass instance generation
- whole-file Lean generation
- compile–repair loop
- error knowledge base (retrieval-augmented repair)
- rule-based symbolic fixing
- proof refinement of `sorry` placeholders
- optimization algorithms (Optlib)
- LLM majority-voting evaluation
- Lean

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 3, pp.4–5

> The pipeline comprises three main stages: (1) skeleton construction, (2) feedback-driven error fx and proof refnement, and (3) output postprocessing.

*Justification:* Keywords chosen to describe the approach.

## Reviewer flags

1. APPENDICES MISSING FROM THE PDF: the main text points to Appendices A–H (Lean intro, more structures, full Lasso code, prompts D.2, hyperparameters D.3, dataset F, case studies G.1, detailed results H). None are in this 9-page proceedings PDF. Prompts, retry limits, dataset contents and the judge rubric cannot be verified. *(pp.3–7, footnotes 1–2)*
2. EVALUATION IS MOSTLY SYNTACTIC AND SMALL:
   - Def/Thm/Instance rates are type-check rates, and "Thm" and "Instance" allow `sorry`. The ~95% figures therefore do not mean the theorems are proved or faithful.
   - The only semantic check is a DeepSeek-V3 LLM judge scoring outputs from DeepSeek-V3/R1 (same model family, possible self-preference). There is no human check.
   - n = 42 problems, with no variance or seeds.
   - *(Sec. 4.2, p.6; Table 1)*
3. METRIC DENOMINATORS DO NOT ADD UP: 57.14% = 24/42 and 9.5% ≈ 4/42 fit 42 problems, but SITA-V3's 27.2% and the ablation's 45.8% are not k/42. The text also says SITA produced "88 correctly complied fles" from a 42-problem dataset. Whether results are averaged over the "3 attempts", pooled across models, or counted per attempt is not stated. *(Table 1 p.6; Table 3 p.7; Sec. 4.2 p.7)*
4. "FULL FILE (CONSIDERING ALL FOUR ASPECTS ABOVE)": the File criterion is defined over "all four aspects above", but only three aspects precede it (Def, Thm, Instance). It is unclear whether File success requires the proofs to be free of `sorry`. *(Sec. 4.2, p.6)*
5. POSTPROCESSING COULD INFLATE COMPILE RATES: Stage 3 inserts `sorry` and has an LLM fallback that "rewrites the fle into a harmless, error-free version". The paper does not say whether the type-check metrics are computed before or after this rewrite. *(Sec. 3.3, p.5)*
6. WEAK BASELINE: the only baseline is "direct generation" with the same models. It is not stated whether the baseline also received the abstract-structure template, exemplars and snippets. No other autoformalization system is compared; the authors argue none applies. *(Sec. 4.2, p.6)*
7. DEPENDENCE ON THE AUTHORS' OWN LIBRARY: every abstract structure comes from Optlib, which this group developed (Li et al. 2024a, 2025). The method needs the abstract theory to be formalized in advance; only the instantiation is automated. *(Sec. 2.3 p.4; Sec. 4.1 p.6)*
8. "RESEARCH-LEVEL" CLAIM VS DATA SOURCE: the abstract and Sec. 4.1 say "research-level", but the 42 problems are "collected from widely used textbooks in numerical optimization". Coding the input domain was difficult. *(Abstract; Sec. 4.1 p.5)*
9. POSSIBLE CONTAMINATION: the problems are standard textbook optimization instances (Lasso, TV denoising), and Optlib is public, so they may appear in DeepSeek training data. This is not discussed. *(Sec. 4.1, p.6)*
10. ABLATION DETAILS: "w/o proof refine" has the same FS (57.14%) and SC (90.7%) as the full pipeline. This is expected, since proof refinement comes after statements, but it means the "full pipeline" FS does not depend on proof refinement. Fig. 3 gives per-pass values only as bars (roughly FS 38→57, PS 27→51, SC 66→90); no numbers are given. *(Table 3, Fig. 3, p.7)*
11. CODING CHOICES: "neuro-symbolic" rests on the rule-based symbolic rewriting fixer, and "not multi-agent" rests on the LLM roles being pipeline stages. Both are judgment calls. *(Sec. 3.2, pp.4–5)*
