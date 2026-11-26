# Multi-language Diversity Benefits Autoformalization

*Albert Q. Jiang, Wenda Li, Mateja Jamnik* — 2024 — 38th Conference on Neural Information Processing Systems (NeurIPS 2024)

## Bibliographic data

| Field | Value | Basis | Confidence | Location |
|---|---|---|---|---|
| Study ID | 11 | stated | high | File prefix (`11_multilanguage_af.md`) |
| Title | Multi-language Diversity Benefits Autoformalization | stated | high | Title, p.1 |
| Authors | Albert Q. Jiang; Wenda Li; Mateja Jamnik | stated | high | Author block, p.1 |
| Year first version | 2024 | stated | medium | Footer, p.1 |
| Venue | NeurIPS 2024 (38th Conference on Neural Information Processing Systems) | stated | high | Footer, p.1 |
| Venue type | conference | stated | high | Footer, p.1 |
| Peer review status | peer-reviewed | inferred | high | Footer p.1; NeurIPS checklist pp.22–27 |
| arXiv ID | not reported | stated | high | — |
| DOI | not reported | stated | high | — |

Notes:

- **Authors:** University of Cambridge (Jiang, Jamnik), University of Edinburgh (Li). File name is multilanguage_af.pdf.
- **Year first version:** The PDF is the NeurIPS 2024 camera-ready version. The authors say Llemma and DeepSeekMath "were published after our experiments", and both are cited as 2024, which suggests the experiments, and possibly a preprint, came earlier. The PDF does not give a preprint date. E5 does not apply either way, because the range is Jan 2022 – search date (2026).
- **arXiv ID / DOI:** neither is in the PDF, and the Zotero record (DK2SR7QZ) has neither.
- **Peer review status:** NeurIPS main-conference paper. The included NeurIPS Paper Checklist confirms the conference submission format.

## Eligibility

**Decision:** include  
**Exclusion codes:** none

**Reason:** Builds a parallel informal–formal dataset (MMA) by informalizing Isabelle AFP and Lean 4 mathlib4 statements with GPT-4, then fine-tunes LLMs on it for NL → Isabelle / Lean 4 autoformalization and evaluates them on miniF2F and ProofNet. English. E5: published 2024 (NeurIPS 2024), inside the protocol range Jan 2022 – search date (2026), so E5 does not apply.

**Basis:** stated · **Confidence:** high · **Location:** Abstract, p.1

> we create MMA, a large, flexible, multi-language, and multi-domain dataset of informal-formal pairs, by using a language model to translate in the reverse direction

*Justification:* Informalization (formal → informal) is only the way the training data is made. The paper trains and evaluates autoformalization models, so E2 does not apply.

## Paper type

method+resource

**Basis:** stated · **Confidence:** high · **Location:** Sec. 1 Contributions, p.2

> We informalise all formal statements from the Archive of Formal Proofs and mathlib4, creating MMA, a dataset of informal-formal pairs.

*Justification:* The main contribution is the MMA dataset (resource). The paper also contributes fine-tuned autoformalization models, a data-construction method (GPT-4 back-translation over whole libraries), and an empirical finding: multi-language training beats single-language training.

## AI strategy

- fine-tuning
- Other: LLM back-translation (informalization) for training-data synthesis

**Basis:** stated · **Confidence:** high · **Location:** Sec. 1 p.2; Sec. 2 p.3; Sec. 3 p.4; Sec. 4 p.6

> For fine-tuning, we use the cross-entropy loss with the loss on the input masked out.

*Justification:*
- **Fine-tuning:** supervised fine-tuning of LLaMA-33B and Mistral 7B on MMA. Full-parameter vs LoRA is not stated explicitly; the hyperparameters suggest full fine-tuning, but that is my inference.
- **Other (back-translation):** GPT-4 informalizes formal statements to build the parallel corpus ("distilled back-translation"). It is kept as `Other` because no codebook value covers LLM data synthesis in the formal → informal direction.
- **Prompting (not coded):** used only to create data (GPT-4 informalization, greedy decoding) and for the not-fine-tuned baselines. The baselines get the same zero-shot instruction, not few-shot.
- **Not included:** no RL, no retrieval, no repair loop, no agents, no symbolic component. Fine-tuned models generate once, zero-shot.

## Models used

| Name | Weights | Size | Role |
|---|---|---|---|
| GPT-4 | closed | not reported | Informalizes the 332K formal statements to build MMA |
| LLaMA | open | 33B | Base model fine-tuned for autoformalization (and baseline) |
| Mistral | open | 7B | Base model fine-tuned for autoformalization (and baseline) |

**Basis:** stated · **Confidence:** high · **Location:** Sec. 3 p.4; Sec. 4 p.6

> We take LLaMA [Touvron et al., 2023] 33B (under the LLaMA license) and Mistral [Jiang et al., 2023a] 7B (under an Apache 2 license) as the base models

*Justification:* The authors call LLaMA and Mistral "open-weights". GPT-4 is "closed" because the paper states it "is proprietary" (Sec. 7, p.10). Codex is mentioned only as prior work.

## Feedback signals

- none

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 4, p.6

> we used a prompt format identical to the one in Section 3 but with reversed input/output languages

*Justification:* Generation is a single pass with no checker or critic in the loop. Back-translation here is a data-generation technique, not the "back-translation consistency" feedback signal in your scheme. Do not code it as feedback.

## Context handling

none

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 3 "Analysis", p.4

> Since formal statements are precise and rooted in exact underlying definitions and complex contexts, the LLM informalisation process may sometimes fail to capture this precision.

*Justification:* Each statement is informalized and autoformalized in isolation. Statements are extracted from AFP and mathlib4 with Portal to Isabelle and LeanDojo and informalized without their surrounding theory. The authors put the most common informalization error, "Misunderstanding concept" (29/200), down partly to context that "is not enough to determine it". Prompts contain only the single statement.

## Formalized object

- theorem/lemma statement

**Basis:** stated · **Confidence:** high · **Location:** Sec. 3 "Curation Process", p.4

> We use Portal to Isabelle [Jiang et al., 2021] to extract 244K theorem statements, and the LeanDojo [Yang et al., 2023] library to extract 88K theorem statements.

*Justification:* Only statements, not proofs or definitions. All evaluation examples (Figs. 3–8) are statements.

## Scope

set of independent problems

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 5, p.7

> In our evaluations, we randomly selected 50 problems from miniF2F and 50 from ProofNet.

## Granularity level (derived)

- Statement

**Basis:** inferred · **Confidence:** high · **Location:** —

*Justification:* derived per protocol §7.2 from formalized_object = theorem/lemma statement and scope = set of independent problems (rule 3: theorem/lemma statement → Statement).

## Input domain

mixed

**Basis:** stated · **Confidence:** high · **Location:** Sec. 4 p.6; Sec. 3 p.4

> consisting of high-school mathematical competition and undergraduate-level mathematical exercise problems respectively.

*Justification:* Evaluation is competition + undergraduate; training data is library statements up to advanced mathematics and verification. Training data covers "a wide range of topics, from advanced mathematics to software, hardware, and cryptography verification" (p.4). Evaluation is only on miniF2F (competition) and ProofNet (undergraduate).

## Input format

natural language

**Basis:** stated · **Confidence:** high · **Location:** Sec. 3, p.4

> Statement in natural language: {$natural_language_statement} Translate the statement in natural language to {Isabelle|Lean}:

*Justification:* Benchmark inputs contain inline LaTeX-style math (Figs. 3–8). The paper does not discuss input encoding.

## Target formal system

- Isabelle/HOL
- Lean 4

**Basis:** stated · **Confidence:** high · **Location:** Sec. 3, p.4

> we only use the languages of Lean4 and Isabelle as target languages in this paper

*Justification:* The paper says "Isabelle" without specifying the logic. Isabelle/HOL is inferred from the AFP source and the HOL syntax in the examples (e.g. `fixes a :: real`, `continuous_map`).

## Libraries used

- Archive of Formal Proofs
- Mathlib

**Basis:** stated · **Confidence:** high · **Location:** Sec. 1 p.1; Sec. 3 p.4

> we used it to translate the two largest formal corpora, Archive of Formal Proofs in the language of Isabelle, and mathlib4 in the language of Lean4, into natural language.

*Justification:* Both are used as data sources for MMA (AFP for Isabelle; Mathlib in its Lean 4 version, which the paper calls "mathlib4"). Library versions are not given, only "as of May 2024" for the line count. The paper does not say which imports or library versions were used for the compilation check.

## Datasets / benchmarks

| Name | Status |
|---|---|
| MMA | introduced by this paper |
| miniF2F | existing |
| ProofNet | existing |

**Basis:** stated · **Confidence:** high · **Location:** Sec. 1 p.2; Table 2 p.5; Sec. 5 pp.6–7

> created a parallel dataset of 332K informal-formal pairs, which we refer to as the MMA (Multi-language Mathematical Autoformalization) dataset.

*Justification:* MMA has 332K pairs (244,238 AFP/Isabelle + 88,536 mathlib4/Lean 4), with Isabelle and Lean 4 validation sets (split sizes not reported). miniF2F and ProofNet: 50 random problems each. The source corpora (Archive of Formal Proofs, mathlib4) are recorded under libraries. MATH is only discussed via prior work's results and is not used, so it is not listed.

## Evaluation types

- syntactic
- semantic-human

**Basis:** stated · **Confidence:** high · **Location:** Sec. 5, pp.6–9

> Two experts in Isabelle and Lean4 formal languages evaluated the formalisations, blind to which model generated them.

*Justification:*
- **Syntactic:** compilation rate on the sampled benchmark problems.
- **Semantic-human:** two blinded experts rate correction effort on a 0–4 Likert scale.
- **Not included:** no downstream (provability) evaluation. Not semantic-automatic: validation loss and teacher-forced token accuracy are training-time likelihood proxies on MMA's own validation sets (Sec. 5 p.6; Fig. 1 p.7), not equivalence checks, BLEU-type scores or LLM judges on generated formalizations; the authors call them "proxy metrics" and note "the unreliability of the proxy metrics". They are kept under metrics only.
- **Dataset quality:** a separate human study checks the informalizations themselves (200 pairs), not the autoformalizations.

## Metrics

- Validation loss; token accuracy with teacher forcing (MMA validation sets)
- Compilation rate (% of 50 problems per benchmark)
- Correction effort, 0–4 Likert scale (0 = none, 4 = at least as much effort as formalizing from scratch)
- % "acceptable with minimal corrections" (effort 0 or 1), over 100 formalizations per model × language × regime
- Mean effort level with 95% confidence interval (pooled over LLaMA + Mistral, 200 samples)
- Dataset quality: % of informalizations fully correct, and counts per error type (200 sampled pairs)

**Basis:** stated · **Confidence:** high · **Location:** Sec. 5 pp.6–9; Fig. 2 p.8; Table 3 p.9; Table 2 p.5

> We define formalisations that have correction effort levels 0 (none) or 1 (trivial) as “acceptable with minimal corrections”.

## Headline results

- **Acceptable with minimal corrections (Isabelle / Lean 4):** base models 0%. Mistral jointly fine-tuned 29% / 31% vs single-language 20% / 26%. LLaMA jointly fine-tuned 18% / 16% vs single-language 6% / 10%.
- **Mean effort (Table 3), Isabelle:** joint 2.415 [2.251–2.579] vs Isabelle-only 2.785 [2.622–2.948]; the intervals do not overlap.
- **Mean effort (Table 3), Lean 4:** joint 2.495 [2.318–2.672] vs Lean 4-only 2.67 [2.501–2.839]; the intervals overlap.
- **Dataset quality:** MMA informalizations are 74% correct (Isabelle 81/100, Lean 4 67/100).

**Basis:** stated · **Confidence:** high · **Location:** Sec. 5 p.9; Table 3 p.9; Sec. 3 p.5

> For Mistral, the numbers are 29% and 31%, respectively.

## Human in the loop

human only in evaluation

**Basis:** stated · **Confidence:** high · **Location:** Sec. 5, p.8

> The manual inspections were performed by two expert-level formal proof assistant users, who had no information about which model produced the formalisations.

*Justification:* Humans also manually checked 200 MMA pairs to estimate dataset quality. No human takes part in generation.

## Research type

validation research

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 4, p.6

> To validate that MMA is a useful dataset for models to gain autoformalization abilities, we train two models from the LLaMA family and the Mistral family

*Justification:* New data/training approach evaluated on lab benchmarks.

## Research method

controlled experiment/benchmark evaluation

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 4, p.6

> We trained the models for the same number of training steps to generate formal statements given their informal counterparts, on different partitions of MMA

*Justification:* The training regime (joint vs single-language vs none) is varied with the step budget held fixed, across two model families, and scored by blinded human raters.

## Quality checklist

| Question | Answer | Basis | Confidence | Location | Justification |
|---|---|---|---|---|---|
| Q1 method clearly described | yes | inferred | medium | Sec. 3–4 | Prompt, decoding, extraction tools, optimizer, LR schedule, steps and epochs are all given. Minor gaps: the printed prompt points the wrong way (flag 3), global batch size and validation-split sizes are not given, and it is unclear which model the compilation rates refer to. |
| Q2 empirical evidence | yes | stated | high | Sec. 5; Fig. 2; Table 3 | Human-rated results with confidence intervals; small samples (flag 4). |
| Q3 peer review status identifiable | yes | stated | high | p.1 footer | NeurIPS 2024. |

## Artifacts released

| Item | Value |
|---|---|
| Code | not released by the authors; training used the public EasyLM framework (https://github.com/young-geng/EasyLM) |
| Data | MMA dataset released ("official repository: MMA"; the URL is a hyperlink and is not printed in the PDF text); human evaluations "in the Supplementary Material" |
| Models | fine-tuned models released (same repository) |

**Basis:** stated · **Confidence:** medium · **Location:** Footnote 1, p.2; Sec. 4 p.6; Sec. 5 p.8; Checklist Q5 p.24

> The MMA dataset and the fine-tuned models are available from the official repository: MMA.

*Justification:* The repository URL is not visible in the extracted text. Get it from the PDF hyperlink.

## Stated limitations

- Informalizations can lose precision or hallucinate. About 74% are correct, so MMA should be treated as "noisy approximations" of ground truth, and an automatic filter seems "highly non-trivial".
- Budget prevented a sweep over the Isabelle:Lean 4 data ratio (fine-tuning LLaMA cost $2885).
- Manual evaluation covers only 100 samples per model–language pair, giving sampling variance.
- Automatic autoformalization evaluation is hard: syntactic correctness ≠ meaning, and prover-based evaluation is expensive.
- Isabelle compilation accepts statements with untyped variables, which inflates compile rates.
- Math-continually-pretrained base models (Llemma, DeepSeekMath) were not tested.
- Only one informalization was sampled per statement, and only two formal languages were used.
- Iterated back-translation was not possible because GPT-4 is proprietary.

**Basis:** stated · **Confidence:** high · **Location:** Sec. 3 p.4–5; Sec. 4 p.6; Sec. 5 p.7; Sec. 6 pp.9–10; Sec. 7 p.10

> rather than the ground truth, informalisations in MMA should be treated as noisy approximations of it.

## Stated future work

- Improve the informalizing model so it produces more accurate translations
- Sample several informalizations per statement for more diversity
- Extend to more libraries (Isabelle standard library) and languages (HOL Light, Coq)
- Unify informalization and autoformalization in one open model and iterate back-translation
- (Community) enrich MMA with more domains and languages

**Basis:** stated · **Confidence:** high · **Location:** Sec. 3 p.5; Sec. 7 p.10; Sec. 1 p.2

> we leave the work of unifying and iterating language models for informalisation and autoformalization for the future with great hope.

## Document-level relevance

minimal (indirect)

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. 3, pp.4–5

> Our informalisation targets all available formalised content, going beyond high-school and undergraduate-level mathematical exercises.

*Justification:* MMA covers whole libraries, including research-level AFP material, so it is a possible training resource for advanced mathematics. Every item is still treated in isolation, and the authors' error analysis shows that missing context leads to concept misunderstandings. The paper does not handle dependencies, consistency across items, or long inputs.

## Candidate keywords

- back-translation / informalization for data synthesis
- synthetic parallel corpus
- multi-language (multi-formal-system) fine-tuning
- cross-language transfer
- supervised fine-tuning of open LLMs
- human correction-effort evaluation
- Isabelle and Lean 4
- AFP / mathlib4
- MMA dataset

**Basis:** inferred · **Confidence:** high · **Location:** Abstract, p.1

> We demonstrate that fine-tuning on multi-language formal data results in more capable autoformalization models even on single-language tasks.

*Justification:* Keywords chosen to describe the approach.

## Reviewer flags

1. NUMBERS I COULD NOT RECONCILE: the "Comparison with Few-Shot Prompting" paragraph says the best models formalize "22% on miniF2F and 12% on ProofNet" with none/trivial corrections. With 50 + 50 problems, these average 17%. That does not match the 29% / 31% headline for Mistral jointly fine-tuned (Fig. 2), and the paper does not say which model or language the 22% / 12% refer to. *(Sec. 5, p.9; Fig. 2, p.8)*
2. THE ABSTRACT CLAIM IS STRONGER THAN THE STATISTICS: "fine-tuning on multi-language formal data results in more capable autoformalization models even on single-language tasks". The confidence intervals separate joint from single-language training only for Isabelle; for Lean 4 they overlap (2.318–2.672 vs 2.501–2.839). Compilation rates go the other way for Isabelle: Isabelle-only 36% / 30% vs joint 24% / 18% (the authors attribute this to untyped variables). The abstract's "29–31%" pools miniF2F and ProofNet and splits by formal language, not by benchmark as the wording suggests. It also counts "trivial correction" as acceptable; fully correct outputs (effort 0) are far fewer (my reading of Fig. 2: about 7–11 of 100 for Mistral joint). *(Abstract p.1; Table 3 p.9; Sec. 5 p.7; Fig. 2 p.8)*
3. THE PROMPT CONTRADICTS THE TEXT: Sec. 3 says the box shows "the instruction prompt below for informalisations", but the box reads "Statement in natural language: … Translate the statement in natural language to {Isabelle|Lean}", which is the autoformalization direction. Sec. 4 then says fine-tuning used the Sec. 3 format "with reversed input/output languages". One of the two descriptions must be wrong. *(Sec. 3 p.4; Sec. 4 p.6)*
4. SMALL, POOLED HUMAN EVALUATION: 50 problems per benchmark, 100 outputs per model × language × regime, two raters. No inter-rater agreement is reported, and it is not clear whether each item was rated by one or both experts. The 95% CIs pool LLaMA and Mistral, and the CI method is not described; the base-model CI [3.985–4.005] goes beyond the scale maximum of 4, which suggests a normal approximation on ordinal data. *(Sec. 5 pp.8–9; Table 3 p.9)*
5. POSSIBLE CONFOUND IN "MULTI-LANGUAGE TRANSFER": at a fixed step budget the single-language models repeat their smaller data much more (Lean 4-only: 13.2 epochs; Isabelle-only: 4.4; joint: 3.3). Single-language validation loss rises after about 20K steps (Fig. 1, LLaMA only), which looks like overfitting, yet final checkpoints were used ("the final checkpoints of models are the strongest ones"). The joint model's advantage may partly reflect less overfitting rather than cross-language transfer. The authors do not test this. *(Sec. 4 p.6; Sec. 5 p.6; Fig. 1 p.7)*
6. WEAK BASELINE: the base models are given the zero-shot instruction only, with no few-shot exemplars, and output LaTeX/Python or repeat the prompt, so "up from 0%" is a low bar. The comparison with few-shot Codex uses numbers from other papers and other settings, not a controlled run. *(Sec. 5 p.9; Appendix A–B pp.15–21)*
7. LIMITED CONTAMINATION CHECK: the check covers only base-LLaMA outputs, by manual inspection. There is no explicit check that miniF2F/ProofNet statements are absent from MMA's AFP/mathlib4 sources. The authors argue it is unlikely: "it is rare that exercise problems get formalised and accepted by major formal libraries". *(Sec. 5 p.7; Sec. 6 pp.9–10)*
8. APPLES-TO-ORANGES QUALITY CLAIM: "MMA … is 3x more accurate" compares MMA's informalization accuracy (74%) with the autoformalization accuracy (25.3%) of Wu et al.'s data. *(Sec. 3 p.5; Sec. 7 p.10)*
9. AMBIGUOUS COMPILATION RESULTS: the rates (36/30, 24/18, 14/6, 20/4) do not say whether they are for LLaMA, Mistral, or both. *(Sec. 5, p.7)*
10. CHECKLIST INCONSISTENCY: NeurIPS checklist Q13 says new assets are only "derivatives of the LLaMA and Mistral models", but the paper releases the new MMA dataset. *(Checklist Q13, p.27; Sec. 1 p.2)*
11. CLUSTERING CROSS-REFERENCES: Study 9 (Don't Trust) and Study 10 (MASA) are related (author overlap / citation); the relation is recorded in those files, since only this PDF is a source here. *(—)*

## Revision log (protocol v1.1, 2026-11-24)

1. Study ID: (none) → 11. Reason: protocol §7.1 explicit Study ID = file prefix.
2. Year-first-version note: "E5 is satisfied either way, because the range starts in 2022" → "E5 does not apply either way … Jan 2022 – search date (2026)"; added arXiv/DOI note (absent from PDF and Zotero record DK2SR7QZ). Reason: §5/§7.3 date range; §7.1 Zotero check.
3. Eligibility reason: "Published 2024, which is inside the protocol range (Jan 2022–2026)" → "E5: published 2024 … inside Jan 2022 – search date (2026), E5 does not apply"; removed the sentence about `instructions.md` placeholders (no longer true). Decision unchanged (include).
4. ai_strategy: "Other: LLM-based back-translation (informalization) to synthesize parallel training data ("distilled back-translation")" → "Other: LLM back-translation (informalization) for training-data synthesis"; quote and reason for using Other moved to justification. Final values: fine-tuning, Other: LLM back-translation (informalization) for training-data synthesis. Reason: §7.1 cell rule.
5. Models used: GPT-4 stays "closed", justification now cites the paper's own statement "GPT-4 … is proprietary" (Sec. 7 p.10) instead of API use. Reason: §7.3 model openness only when stated.
6. Context handling: "none (each statement … in isolation)" → "none"; qualifier moved to justification. Reason: §7.1 cell rule.
7. granularity_level (new derived field): Statement. Reason: §7.2 rule 3 from formalized_object = theorem/lemma statement and scope = set of independent problems.
8. Input domain: "mixed (evaluation: …; training data: …)" → "mixed"; qualifier moved to justification. Reason: §7.1 cell rule.
9. Libraries used: "Archive of Formal Proofs (Isabelle) and mathlib4 (Lean 4), both as data sources for MMA" → two values "Archive of Formal Proofs", "Mathlib"; roles and the paper's spelling "mathlib4" moved to justification. Reason: §7.1 cell rule; §7.3 canonical names.
10. Datasets: "MMA (332K pairs: …)" → "MMA"; merged the "MMA … validation sets" row into MMA; "miniF2F (50 random problems)" → "miniF2F"; "ProofNet (50 random problems)" → "ProofNet"; removed the "Archive of Formal Proofs; mathlib4" row (libraries, recorded under libraries_used) and the "MATH (discussed only)" row (not used by this paper); details moved to justification. Reason: §7.1 cell rule; §7.3 canonical names.
11. Evaluation types: removed "semantic-automatic (proxy only: validation loss and teacher-forced token accuracy …)"; values now syntactic, semantic-human; validation loss / token accuracy kept under metrics. Reason: verification report; re-confirmed in PDF (Sec. 5 p.6: loss and token accuracy with teacher forcing on MMA validation sets, "proxy metrics"; Fig. 1 p.7) — training-time likelihood proxies, not semantic checks of generated formalizations.
12. Reviewer flag 5: added "(Fig. 1, LLaMA only)". Reason: verification report; confirmed in PDF Sec. 5 p.6 ("for the LLaMA model").
13. Reviewer flag 11: "Wenda Li also co-authored the earlier extraction 'Don't Trust: Verify'. MASA (this batch) cites this paper …" → cross-reference to Study 9 (Don't Trust) and Study 10 (MASA) without claims taken from other papers. Reason: §7.3 cross-references by Study ID + short name; only this PDF is a source.
