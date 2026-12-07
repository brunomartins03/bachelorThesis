# Theorem Prover as a Judge for Synthetic Data Generation

*Joshua Ong Jun Leang, Giwon Hong, Wenda Li, Shay B. Cohen* — 2025 — Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (ACL 2025, Volume 1: Long Papers)

## Bibliographic data

| Field | Value | Basis | Confidence | Location |
|---|---|---|---|---|
| Study ID | 18 | stated | high | File prefix (protocol §7.1) |
| Title | Theorem Prover as a Judge for Synthetic Data Generation | stated | high | Title, p.1 (proc. p.29941) |
| Authors | Joshua Ong Jun Leang; Giwon Hong; Wenda Li; Shay B. Cohen | stated | high | Author block, p.1 |
| Year first version | 2025 | stated | low | Page header and footer, p.1 |
| Venue | ACL 2025 (63rd Annual Meeting of the ACL, Vol. 1: Long Papers), pp. 29941–29977 | stated | high | Page header and footer, p.1 |
| Venue type | conference | stated | high | Page header, p.1 |
| Peer review status | peer-reviewed | inferred | high | Page header p.1; Acknowledgements p.9 ("We thank the reviewers") |
| arXiv ID | not reported | stated | high | — |
| DOI | not reported | stated | high | — |

Notes:

- **Authors:** School of Informatics, University of Edinburgh. File name is theorem_prover_judge.pdf.
- **Year first version:** Confidence is low because the PDF shows only the July 2025 proceedings. An earlier preprint may exist, which cannot be checked from the PDF. It is inside the range either way.
- **Related work:** The question-formalisation step builds on CoMAT (Leang et al., 2024), which the paper cites and which shares this paper's first author. *Researcher note (not extracted from this PDF):* check for author overlap with #9 (Don't Trust) when the two are synthesised.

## Eligibility

**Decision:** include  
**Exclusion codes:** none

**Reason:** The end goal is synthetic training data for mathematical reasoning, not formalization itself. However, "iterative autoformalisation" (NL questions and step-by-step NL solutions → Lean) is a named contribution. It is described in detail (Algorithm 1, a four-phase question-formalisation pipeline with back-translation) and evaluated directly: Lean execution rate 60% → 87%, iteration counts, per-component error rates, and verification F1 against manual labels. So E3 (unevaluated pipeline step) does not apply. English. E5: first version 2025 (ACL 2025 proceedings), which is inside the protocol range Jan 2022 – search date (2026), so E5 does not apply.

**Basis:** stated · **Confidence:** medium · **Location:** Abstract, p.1

> We introduce iterative autoformalisation, an approach that iteratively refines theorem prover formalisation to mitigate errors, thereby increasing the execution rate on the Lean prover from 60% to 87%.

*Justification:*
- **Caveats about the autoformalization component:**
  - The formalized objects are mostly grade-school word problems and their arithmetic solution chains. The Lean code is largely `def` constants, `norm_num` computations and `#eval` checks (App. K), not faithful theorem statements.
  - The headline results are downstream reasoning accuracy of fine-tuned solver models, not autoformalization quality.
- **Why include:** The paper itself presents and evaluates an AI-based informal → formal translation step, which meets the §5 inclusion criterion. gpt-4o translates questions and NL solution steps into Lean (Sec. 2.2.1–2.2.3, Algorithm 1). The step is evaluated on its own: Lean execution rate 60% → 87% (Abstract), iteration counts (Sec. 4.3, Fig. 6), per-component formalisation error rates (Table 11), and verification F1/recall against manual labels (Table 4). This rules out both E1 (a translation component exists) and E3 (the step is evaluated).
- **Note:** The formal artifacts are verification scripts rather than faithful statements or proofs; this is recorded for synthesis together with #9 (Don't Trust).

## Paper type

method+resource

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. 1, p.2; Sec. 3 "SIMQA", p.5; App. A, pp.14–15

> Our initial training dataset, Synthetic Induced Mathematical Question Answering (SIMQA) comprises 3,508 samples

*Justification:* There are three method contributions: iterative autoformalisation, TP-as-a-Judge and RLTPF. The paper also presents a new named dataset, SIMQA (3,508 synthetic samples), with its own creation and cost appendix (App. A, A.1, A.4; Table 8). Under the resource rule of protocol §7.3 (named dataset as contribution, released or not), this makes the paper method+resource. SIMQA is a training dataset, not an autoformalization benchmark, and its release is not stated (see Artifacts released).

## AI strategy

- prompting
- fixed-pipeline-with-feedback
- data-synthesis

**Basis:** stated · **Confidence:** high · **Location:** Sec. 2.2.3 + Algorithm 1, p.4; App. A.3, p.14; Sec. 2.3, p.4

> we propose iterative autoformalisation, an approach in which the model learns from its errors during the autoformalisation process (Algorithm 1).

*Justification:*
- **Prompting:** gpt-4o formalizes with 10-shot (GSM8K), 8-shot (MATH Algebra) and 6-shot (MATH Counting & Probability) prompts, with no weight updates.
- **Fixed-pipeline-with-feedback:** Algorithm 1 is a predefined loop: formalize → run Lean → on error, send error + proof back for refinement, up to R = 5 retries. The question formalisation is a fixed four-phase pipeline (CoMAT → autoformalise → auto-informalise → alignment check). The model does not choose tools or actions, so it is not agentic.
- **Data synthesis (solver training; coded `Other` until the codebook gained `data-synthesis`, December 2026):** the pipeline generates synthetic problems, verifies them with the theorem prover and uses them for training. The training steps are fine-tuning (SFT with LoRA) and preference optimisation (DPO, framed by the authors as RL from theorem-prover feedback). These are applied to the downstream *solver* models, not to the autoformalizer. The authors call DPO "RL" ("we adopt a DPO-based RL approach", App. B). DPO is offline preference optimisation with no reward model. Either way, weights are updated only in the solver LLMs (Llama, Mistral, OLMo), never in the formalizer (gpt-4o). I put these under "Other" so they are not miscoded as autoformalization training. If your scheme codes the whole paper, add fine-tuning and reinforcement-learning.
- **Not neuro-symbolic:** CoMAT's "symbolic representation" is produced by LLM prompting, not by a symbolic component.

## Models used

| Name | Weights | Size | Role |
|---|---|---|---|
| gpt-4o (gpt-4o-2024-08-06, gpt-4o-2024-11-20) | not reported | not reported | Question generation, answer generation, autoformalisation, auto-informalisation, alignment check |
| chatgpt-4o-latest | not reported | not reported | Answer generation, used "alternatively" with gpt-4o |
| gpt-4o-mini | not reported | not reported | Evaluation judge for answers (benchmarks inconsistent: §3 vs App. D, flag 13) |
| o1-mini | not reported | not reported | LLM-as-a-judge baseline (vs TP-as-a-Judge) |
| o1, o3-mini | not reported | not reported | Solve synthetic questions (Table 5) |
| Llama-2-7b-chat-hf | not reported | 7B | Solver trained with RLTPF |
| Llama-3.2-3B-Instruct | not reported | 3B | Solver trained with RLTPF |
| Llama-3.1-8B-Instruct | not reported | 8B | Solver trained with RLTPF |
| OLMo-2-1124-7B-Instruct | not reported | 7B | Solver trained with RLTPF |
| Mistral-7B-Instruct-v0.3 | not reported | 7B | Solver trained with RLTPF |
| Mathstral-7B | open | 7B | Comparison numbers only (Table 3) |
| DeepSeekMath-Instruct, NuminaMath, OpenMath2 | not reported | not reported | Comparison numbers only (Table 3) |

**Basis:** stated · **Confidence:** high · **Location:** Sec. 2.2 p.3; Sec. 3 p.5; App. A.1 p.14; Table 4–5 p.7

> Subsequently, gpt-4o is used for autoformalisation, after which the outputs are passed to the theorem prover for validation.

*Justification:*
- **Openness:** Per protocol §7.3, openness is recorded only when the paper states it or links weights. Only Mathstral-7B has a Hugging Face weights link (reference list, "huggingface.co/mistralai/Mathstral-7B-v0.1"). All other openness values were inferred guesses and are now "not reported".
- **Answer-generation roles:** The paper does not name an "LLM A / LLM B" split. Sec. 2.2 says gpt-4o and chatgpt-4o-latest are the two primary answer-generation models, and App. A.1 says they are used "alternatively". The earlier A/B role labels were an inference and have been removed.

## Feedback signals

- compiler/type-checker errors
- back-translation consistency
- LLM critic/judge
- proof search/prover result

**Basis:** stated · **Confidence:** high · **Location:** Sec. 2.2.1–2.2.3, pp.3–4; Table 1, p.4

> we introduce the third phase (s3), AutoInformalisation, where the formalised statement is translated back into natural language via gpt-4o.

*Justification:*
- **Compiler/type-checker errors:** Lean errors are fed back in the iterative-autoformalisation loop (Algorithm 1, line 16).
- **Back-translation consistency:** Informalization: auto-informalisation (s3) plus a gpt-4o alignment check (s4) filters badly formalized questions. This filter also counts as the LLM critic/judge signal.
- **Prover result:** The verified/false verdict decides whether a sample goes to SFT, DPO or disposal (Table 1). It is used as a training-data signal, not to regenerate the formalization.

## Context handling

none

**Basis:** inferred · **Confidence:** high · **Location:** App. A.3, p.14; App. K, p.33

> Theorem Prover Formalisation: A 10-shot setting is applied for GSM8K, while an 8-shot setting is used for MATH (Algebra)

*Justification:* Each question and answer is formalized in isolation, with fixed few-shot examples, and the code starts with `import Mathlib`. There is no premise retrieval and no cross-item dependencies. The answer formalisation of a question reuses that question's own formalisation (App. K).

## Formalized object

- definition
- theorem/lemma statement
- proof
- Other: solution reasoning steps with `#eval` checks

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 2.2.2, p.3; Fig. 3, p.3; App. K, pp.33–36

> It then verifies each step of the reasoning a′(q) using a theorem prover, confirming the validity of each step.

*Justification:*
- **Definition:** Lean `def` constants for the problem quantities.
- **Theorem/lemma statement:** intermediate step claims, e.g. `theorem compute_total_expenses`.
- **Proof:** tactic proofs, e.g. `norm_num`, `field_simp`, `ring`, `calc`.
- **Other:** step-by-step reasoning chains of NL solutions, including `#eval` result checks.

The "question formalisation" in App. K consists of `def`s that already encode the solution formula (flag 4). It is not a theorem statement of the problem in the usual autoformalization sense.

## Scope

set of independent problems

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 3 "SIMQA", p.5

> Our initial training dataset, Synthetic Induced Mathematical Question Answering (SIMQA) comprises 3,508 samples

## Granularity level (derived)

- Definition
- Statement
- Proof
- Other

**Basis:** inferred · **Confidence:** high · **Location:** —

*Justification:* Derived per protocol §7.2 from formalized_object=definition, theorem/lemma statement, proof, Other and scope=set of independent problems.

## Input domain

Other: synthetic grade-school and competition-style word problems

**Basis:** stated · **Confidence:** high · **Location:** Sec. 2.1, p.3

> In our setup, we primarily focus on three core areas: problem solving, algebra, and counting and probability.

*Justification:* The problems are LLM-generated: grade-school math word problems (GSM8K-style) and competition-style MATH problems (algebra, counting & probability). GSM8K is grade-school level, below "competition"; MATH is competition-style. "competition math" or "mixed" are possible alternatives. The inputs are synthetic (reverse question-answering), not human-written problems.

## Input format

natural language

**Basis:** stated · **Confidence:** high · **Location:** Sec. 2.2.1, p.3

> In the first phase (s1), we apply the CoMAT method (Leang et al., 2024) to convert s0 into a symbolic representation.

*Justification:* The inputs are synthetic questions and LLM-generated step-by-step NL solutions. An intermediate CoMAT symbolic representation is produced before formalisation.

## Target formal system

- Lean 4

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. 1, p.2; App. K, pp.33–37

> Specifically, we use the Lean prover as our autoformalisation verifier.

*Justification:* Inferred: the paper says only "Lean prover", and the version is never named. The App. K code (`import Mathlib`, `field_simp`, `#eval`) and the "mathlib-demo.lean" error logs are consistent with Lean 4 and Mathlib 4.

## Libraries used

Mathlib

**Basis:** stated · **Confidence:** medium · **Location:** App. K, p.33

> import Mathlib

*Justification:* The Mathlib version is not reported. Mathlib appears only in code listings, not in the text. Verification was run "on a local machine" (App. A.4).

## Datasets / benchmarks

| Name | Status |
|---|---|
| SIMQA | introduced by this paper |
| GSM8K-Synthetic | introduced by this paper |
| GSM8K | existing |
| MATH | existing |
| SVAMP | existing |
| MultiArith | existing |
| GSM-Symbolic | existing |
| MATH-500 | existing |
| AQUA | existing |
| AIME 2024 | existing |
| OlympiadBench | existing |

**Basis:** stated · **Confidence:** high · **Location:** Sec. 3, p.5; App. A, Table 8, pp.14–15; App. F, pp.15–16

> 1,876 are synthetically generated from GSM8K and 1,632 from MATH.

*Justification:*
- **SIMQA:** 3,508 samples (1,876 GSM8K-derived and 1,632 MATH-derived), split into 2,562 SFT samples and 473 DPO pairs. Its release is not stated.
- **GSM8K-Synthetic:** a 54-sample manually annotated subset (Table 5; also called "GSM8K-SIMQA" in its caption).
- **Seeds:** GSM8K and MATH are the few-shot seeds for reverse-QA generation.
- **Downstream evaluation of solver models:** SVAMP, GSM8K, MultiArith, GSM-Symbolic (the p1 variant, first 500 items), MATH-500, AQUA, AIME 2024 and OlympiadBench.
- None of these is an autoformalization benchmark, and no item has a ground-truth formalization.

## Evaluation types

- syntactic
- semantic-human
- downstream

**Basis:** stated · **Confidence:** medium · **Location:** Abstract p.1; Sec. 4.2–4.3, p.7; App. G Table 11, p.17

> TP-as-a-Judge achieves an F1 score of 0.87 and a Recall of 0.91 in correctly verifying reasoning steps.

*Justification:*
- **Syntactic:** Lean execution rate (60% → 87%), number of iterations needed, and per-component error rates.
- **Semantic-human (indirect):** One annotator labelled 54 cases. The labels are compared with TP-as-a-Judge's verified/false verdicts, so this measures the *verdict* against the true answer, not whether the Lean code is faithful to the question. Ten failure cases were also inspected by hand.
- **Downstream:** Pass@1 accuracy of solver models trained on SIMQA, on eight benchmarks. This counts as using the formalization for another task (protocol §7.3).
- **Not counted as an evaluation:** The back-translation alignment check is a filter, not a faithfulness evaluation.
- **Overall:** Formalization faithfulness itself is never measured directly.

## Metrics

- Lean execution rate (%) before and after iterative refinement
- Distribution of iterations needed (count per iteration, Fig. 6); share needing more than one iteration
- Error rates (%): question autoformalisation error, alignment-check error, answer formalisation error
- Confusion matrix, F1 and recall of TP-as-a-Judge vs manual labels; same for an o1-mini LLM judge
- Average sequence length per iteration (tokens)
- Pass@1 accuracy (exact match / numeric parsing; a gpt-4o-mini judge for some benchmarks, which ones is inconsistent: see flag 13)
- Mean ± std over 3 seeds (App. C)
- Dataset creation cost (stated as "approximately $50 for generating 300 samples, averaging $0.60 per sample", which is internally inconsistent: see flag 12)

**Basis:** stated · **Confidence:** high · **Location:** Sec. 3 "Evaluation Metrics" p.5; Tables 4, 6 pp.7–8; Table 11 p.17; App. A.4 p.14

> We report Pass@1 accuracy as the primary evaluation metric for all baselines.

## Headline results

- **Iterative autoformalisation:** Lean execution rate rises from 60% to 87% within ≤5 iterations.
- **Verification vs manual labels (54 samples):** TP-as-a-Judge F1 0.87, recall 0.91, vs o1-mini judge F1 0.72, recall 0.78.
- **Error rates:** question autoformalisation 13.1%, alignment check 10.0%, answer formalisation 5.4%.
- **Downstream (RLTPF vs CoT):** Mistral-7B MultiArith +5.56 (62.22 → 67.78); Llama-2-7B SVAMP +6.00 (38.00 → 44.00); Llama-3.1-8B AQUA +3.55 (53.54 → 57.09).

**Basis:** stated · **Confidence:** high · **Location:** Abstract p.1; Table 4 p.7; Table 11 p.17; Table 2 p.6

> achieving 5.56% accuracy gain on Mistral-7B for MultiArith, 6.00% on Llama-2-7B for SVAMP, and 3.55% on Llama-3.1-8B for AQUA.

## Human in the loop

human only in evaluation

**Basis:** stated · **Confidence:** high · **Location:** App. I, p.17

> Manual annotation is performed by a mathematics and statistics bachelor's graduate, who is specifically instructed to solve the mathematical problems.

*Justification:* Generation (question formalisation, iterative autoformalisation, verification) is automatic. The human annotator appears only in the evaluation (54 cases).

## Research type

validation research

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 3–4, pp.5–8

> Table 2 compares the performance of TP-as-aJudge, CoT prompting, and the standard baseline across various mathematical benchmarks.

## Research method

controlled experiment/benchmark evaluation

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 4, pp.5–8

> We conduct a more detailed analysis to determine which components of the proposed framework contribute to performance improvement

*Justification:* Benchmark evaluation with component ablations.

## Quality checklist

| Question | Answer | Basis | Confidence | Location | Justification |
|---|---|---|---|---|---|
| Q1 method clearly described | partial | inferred | medium | Sec. 2 pp.2–4; App. A–K | Pipeline, few-shot settings, hyperparameters and a worked example are given. Algorithm 1 contradicts the text (flag 3), the formalisation and alignment-check prompts are not shown, and CoMAT is only cited. |
| Q2 empirical evidence | yes | stated | high | Tables 2–7, 9–11 | Experiments on five solver models and eight benchmarks. The autoformalization-specific evidence is small (54 annotated cases, 356 for iterations, sample size for 60 → 87% not stated). |
| Q3 peer review status identifiable | yes | stated | high | p.1 header | ACL 2025 Long Papers. |

## Artifacts released

| Item | Value |
|---|---|
| Code | https://github.com/joshuaongg21/RLTPF |
| Data | not reported |
| Models | not reported |

*Note:* The release of SIMQA is not stated. No model release is mentioned.

**Basis:** stated · **Confidence:** high · **Location:** Footnote 1, p.1

> Code is available at https://github.com/joshuaongg21/RLTPF.

## Stated limitations

- Theorem-prover verification is hard to extend beyond mathematics
- Formalisation is "not flawless" and needs further refinement
- Coverage is limited to algebra, counting & probability, and problem solving
- Dataset complexity is capped by what the LLM can reliably solve; harder generated problems often fail
- Compute limits scaling beyond 8B parameters
- Iterative formalisation is computationally expensive

**Basis:** stated · **Confidence:** high · **Location:** Limitations, p.9

> While formalisation enhances verification compared to standard methods, it is not flawless, requiring further refinement for broader applicability.

## Stated future work

- Extend to more mathematical areas and to domains beyond mathematics
- Generate more complex problems
- Make verification and training more efficient and scalable
- Increase the dataset size
- Evaluate CoMAT with the alignment check

**Basis:** stated · **Confidence:** medium · **Location:** Limitations p.9; Sec. 4.1 p.6; App. G p.17

> Addressing these challenges would enable more efficient and scalable synthetic data generation.

## Document-level relevance

none

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 2.2, p.3

> The Theorem Prover Verification process is divided into two stages: Question and Answer formalisation.

*Justification:* Short, independent word problems. The step-level verification of multi-step solution chains is the only loosely related element; there are no cross-item dependencies or library-level context.

## Candidate keywords

- iterative autoformalisation (compile–repair loop)
- theorem prover as a judge
- step-level verification of reasoning chains
- back-translation alignment check
- synthetic data generation (reverse question answering)
- preference optimisation from prover feedback (RLTPF / DPO)
- math word problems
- Lean

**Basis:** inferred · **Confidence:** high · **Location:** Fig. 2, p.2

> Overview of TP-as-a-Judge, comprising LLM data generation, theorem prover verification, and RLTPF.

*Justification:* Keywords chosen to describe the approach.

## Reviewer flags

1. AUTOFORMALIZATION AS A MEANS: autoformalization serves to verify reasoning for synthetic training data. The formal artifacts are mostly arithmetic `def`/`norm_num`/`#eval` scripts for word problems, and the headline results measure downstream solver accuracy. The include decision rests on this paper's own direct evaluation of the Lean autoformalisation step: execution rate 60% → 87%, iteration counts, error rates and verification F1. *(Abstract; Sec. 4.2–4.3; Table 11; App. K)*
2. INCONSISTENT NUMBERS ABOUT THE AUTOFORMALIZATION STEP:
   - **Question-formalisation failures:** Sec. 4.2 says "30% of these samples failed during the question formalisation stage", while Fig. 4 and Table 11 give 23.1% (13.10 + 10.00).
   - **Share needing several iterations:** Sec. 4.3 says "approximately 40%", while App. E says "50%". My reading of the Fig. 6 bars gives roughly 55%.
   - **Maximum iterations:** Sec. 4.3 says failures persist "even after seven attempts", but Algorithm 1 caps retries at R = 5 and the abstract says "up to five iterations".
   - **60% → 87% sample:** neither the sample nor the denominator is given.
   - *(Sec. 4.2–4.3, p.7; App. E, G; Algorithm 1)*
3. ALGORITHM 1 DOES NOT MATCH THE TEXT: as written, the loop sets `result ← verified` and `break`s at the *first* verified step, so later steps are never checked. The text says "Verified" requires *all* steps to be validated. The three cases of A(q) are also not mutually exclusive (a "false" step and an "error" step can co-occur). *(Algorithm 1 and A(q) definition, p.4)*
4. VERIFICATION IN THE WORKED EXAMPLE IS PARTLY CIRCULAR:
   - **Question formalisation encodes the solution:** In App. K, the "question formalisation" already defines `selling_price := (profit + initial_investment + renovation_cost)/(1 - commission_rate)`.
   - **Trivial final check:** The final check compares `selling_price` with the very expression it was defined as, so it is true by definition.
   - **Error not caught:** In iteration 1, `#eval result` prints "verified" even though several theorems have unsolved goals.
   - **Ambiguous question:** Manual examples 6.1 and 6.2 answer the same ambiguous question differently ($414,000 vs $324,468), and Lean marks one False and one Verified. The verdict depends on how the question was interpreted when formalized.
   - **Implication:** "Verified" may mean "consistent with the formalizer's interpretation" rather than "correct".
   - *(App. J–K, pp.31–37)*
5. CONFUSION-MATRIX ARITHMETIC: the TP-as-a-Judge matrix (TP = 32, FN = 3, FP = 5, TN = 14) gives F1 = 64/72 ≈ 0.89, not the reported 0.87. Recall 0.91 does match. The two matrices also disagree on the ground truth for the same 54 samples: 35 actual positives for TP-as-a-Judge vs 32 for o1-mini. One annotator, n = 54. *(Table 4, p.7; App. I)*
6. TABLE 5 DENOMINATORS: on the 54-sample synthetic set, gpt-4o's 51.85% = 28/54 fits, but o3-mini 64.00% and o1 67.00% are not k/54. *(Table 5, p.7)*
7. SUSPICIOUS DUPLICATE VALUES IN TABLE 2:
   - The Llama-3.2-3B and Llama-2-7B "standard" rows are identical on four benchmarks (30.00 / 54.67 / 8.58 / 1.60).
   - Within Llama-3.2-3B: standard MATH-500 = OlympiadBench = 11.04; CoT AQUA = MATH-500 = 42.60; RLTPF AQUA = MATH-500 = 45.00.
   - The Table 10 "Original CoT" values for Llama-3.2-3B differ from its Table 2 CoT row (e.g. 98.89 vs 97.78 MultiArith).
   - *(Table 2 p.6; Table 10 p.16)*
8. ABSTRACT GAINS ARE CHERRY-PICKED AND SOMETIMES BELOW THE NO-CoT BASELINE: the "6.00% on Llama-2-7B for SVAMP" is over CoT (38.00), but standard prompting without CoT scores 54.67, higher than RLTPF's 44.00. Several AIME "gains" are 1 problem of 30 (3.33 pp). The seed study (App. C, Tables 9–10) shows ±4.4–5.8 pp std on GSM-Symbolic/AIME for Llama-3.1-8B (±4.37 / ±5.77), but only ±2.1 / ±1.9 for Llama-3.2-3B. The larger range holds for one of the two models only. Mistral decreases on GSM8K and MATH. *(Abstract; Table 2 p.6; Table 9 p.16)*
9. NO ABLATION ISOLATES THE THEOREM PROVER'S CONTRIBUTION TO DOWNSTREAM GAINS: Table 7 shows SFT on TP-verified data (81.55) is *below* CoT (82.38). Only SFT(verified) + DPO beats CoT, by +1.37 on GSM8K. There is no comparison against the same pipeline with an LLM-as-judge or no filtering. The claim of being "competitive" with large-scale fine-tuned models compares already instruction-tuned Llama-3.x models against differently trained systems. *(Table 3 p.6; Table 7 p.8)*
10. SINGLE ANNOTATOR, AND THE FAITHFULNESS OF THE LEAN CODE IS NEVER CHECKED: the annotator was "instructed to solve the mathematical problems", i.e. to check answers, not to judge whether the Lean code is faithful to the question. *(App. I, p.17)*
11. CODING CHOICES:
    - The authors call DPO RL. SFT/DPO are coded as "Other", because they train the solver, not the autoformalizer.
    - Lean 4 is inferred, not stated.
    - The paper is coded method+resource because of SIMQA, a named dataset whose release is not stated.
    - *(App. B, p.14; Sec. 3, p.5)*
12. COST ARITHMETIC INCONSISTENT: App. A.4 states "approximately $50 for generating 300 samples, averaging $0.60 per sample". But $50 / 300 ≈ $0.17 per sample, and $0.60 × 300 = $180. One of the two figures is wrong. *(App. A.4, p.14)*
13. gpt-4o-mini JUDGE DESCRIBED INCONSISTENTLY: Sec. 3 says it is used for MATH-500, AIME and OlympiadBench, comparing the "last two output sentences". App. D says it is used only for OlympiadBench, with "the final three sentences". *(Sec. 3, p.5; App. D, p.15)*

## Revision log (protocol v1.1, 2026-11-24)

| # | Field | Old → New | Reason |
|---|---|---|---|
| 1 | Study ID | (absent) → 18 | §7.1 requires Study ID = file prefix |
| 2 | Eligibility decision | "include (borderline)" → include | §7.1 controlled values (include \| exclude \| borderline); borderline qualifier moved to the justification and flag 1 |
| 3 | Eligibility justification | "followed #9 (Don't Trust)" → justification from this paper (execution rate 60→87%, iteration counts, Table 11 error rates, Table 4 F1) | §7.3 no claims about other papers; re-confirmed in Abstract, Sec. 4.2–4.3, Tables 4/11 |
| 4 | Eligibility reason (E5) | "2025, inside the range" → explicit check against Jan 2022 – search date (2026): in range | §5/§7.3 date range |
| 5 | Notes: related work | "Wenda Li is also an author of #9" → researcher note to check author overlap, without asserting it | §7.3 cross-reference rule |
| 6 | paper_type | method → method+resource | §7.3 resource flag: SIMQA is a named new dataset (Sec. 3; App. A), release not stated; re-checked in PDF |
| 7 | ai_strategy | long "Other: fine-tuning … not to the autoformalizer" → "Other: SFT + DPO training of the downstream solver models (RLTPF)" | cell rule; qualifiers moved to justification |
| 8 | Models used: weights | "closed (inferred)" / "open (inferred)" → not reported; Mathstral-7B → open (HF link in references) | §7.3 model openness |
| 9 | Models used: roles | "LLM A" / "LLM B" → removed; gpt-4o and chatgpt-4o-latest used "alternatively" | verification report; confirmed: no A/B labels in PDF (Sec. 2.2, App. A.1) |
| 10 | Models used: gpt-4o-mini role | "judge for MATH-500, AIME, OlympiadBench" → judge with pointer to inconsistency flag 13 | verification report; confirmed Sec. 3 p.5 vs App. D |
| 11 | context_handling | "none (… )" → none | qualifier moved to justification |
| 12 | formalized_object | parenthetical examples in values → definition; theorem/lemma statement; proof; "Other: solution reasoning steps with `#eval` checks" | cell rule; examples moved to justification |
| 13 | Granularity level (derived) | (absent) → Definition; Statement; Proof; Other | §7.2, from formalized_object and scope=set of independent problems |
| 14 | input_domain | long Other text → "Other: synthetic grade-school and competition-style word problems" | cell rule; detail moved to justification |
| 15 | input_format | "natural language (…); CoMAT …" → natural language | cell rule |
| 16 | target_formal_system | "Lean 4 (inferred; …)" → Lean 4 | cell rule; inference stays in Basis and justification |
| 17 | libraries_used | "Mathlib (version not reported)" → Mathlib | cell rule |
| 18 | datasets_benchmarks | combined/qualified rows → one dataset per row (SIMQA, GSM8K-Synthetic, GSM8K, MATH, SVAMP, MultiArith, GSM-Symbolic, MATH-500, AQUA, AIME 2024, OlympiadBench), status existing / introduced by this paper | cell rule; §7.3 canonical names; sizes and roles moved to justification |
| 19 | evaluation_types | "semantic-human (indirect, small)" → semantic-human | cell rule |
| 20 | Metrics | cost "~$0.60 per sample" → quoted with an inconsistency note; gpt-4o-mini judge note | verification report; confirmed App. A.4 ($50/300 ≈ $0.17) |
| 21 | Research method | "… (with ablations)" → controlled experiment/benchmark evaluation | cell rule |
| 22 | Artifacts released | "not reported (SIMQA …)" / "not released (not reported)" → not reported / not reported | cell rule; note added |
| 23 | HITL | added justification | — |
| 24 | Reviewer flag 1 | reliance on #9 → this paper's own evaluation evidence | §7.3 cross-reference rule |
| 25 | Reviewer flag 8 | "±4–6 pp std" → "±4.4–5.8 for Llama-3.1-8B, ±1.9–2.1 for Llama-3.2-3B" | verification report; confirmed App. C, Tables 9–10 |
| 26 | Reviewer flag 11 | added method+resource coding note | consequence of change 6 |
| 27 | Reviewer flags 12–13 | (new) cost arithmetic inconsistency; gpt-4o-mini judge inconsistency | verification report; both confirmed in PDF |
| 28 | Feedback signals (2026-11-26) | "back-translation (informalization) consistency" → "back-translation consistency"; qualifier moved to justification | cell rule §7.1 |
| 29 | Eligibility justification (2026-11-26) | "Why it is borderline" / "Borderline note … reconsider E1" → "Caveats about the autoformalization component" / note; decision include unchanged | §7.3 consistency (text matched to decision include) |
| 30 | Reviewer flag 1 (2026-11-26) | "ELIGIBILITY IS BORDERLINE … Include vs E1 remains a judgment call" → "AUTOFORMALIZATION AS A MEANS", reasoning kept | §7.3 consistency (text matched to decision include) |
