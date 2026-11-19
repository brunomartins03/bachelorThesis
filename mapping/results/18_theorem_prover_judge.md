# Theorem Prover as a Judge for Synthetic Data Generation

*Joshua Ong Jun Leang, Giwon Hong, Wenda Li, Shay B. Cohen* — 2025 — Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (ACL 2025, Volume 1: Long Papers)

## Bibliographic data

| Field | Value | Basis | Confidence | Location |
|---|---|---|---|---|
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
- **Related work by the same group:** Wenda Li is also an author of "Don't Trust: Verify" (#9 in this batch). The question-formalisation step builds on CoMAT (Leang et al., 2024), by the same first author.

## Eligibility

**Decision:** include (borderline)  
**Exclusion codes:** none

**Reason:** The end goal is synthetic training data for mathematical reasoning, not formalization itself. However, "iterative autoformalisation" (NL questions and step-by-step NL solutions → Lean) is a named contribution. It is described in detail (Algorithm 1, a four-phase question-formalisation pipeline with back-translation) and evaluated directly: Lean execution rate 60% → 87%, iteration counts, per-component error rates, and verification F1 against manual labels. So E3 (unevaluated pipeline step) does not apply. English, 2025, inside the range.

**Basis:** stated · **Confidence:** medium · **Location:** Abstract, p.1

> We introduce iterative autoformalisation, an approach that iteratively refines theorem prover formalisation to mitigate errors, thereby increasing the execution rate on the Lean prover from 60% to 87%.

*Justification:*
- **Why it is borderline:**
  - The formalized objects are mostly grade-school word problems and their arithmetic solution chains. The Lean code is largely `def` constants, `norm_num` computations and `#eval` checks (App. K), not faithful theorem statements.
  - The headline results are downstream reasoning accuracy of fine-tuned solver models, not autoformalization quality.
- **Why include:** I followed the "Don't Trust: Verify" decision (#9, include, medium). There the formalization step is central and ablated; here it is even evaluated directly. If your protocol requires the formal artifact to be a faithful statement/proof rather than a verification script, consider E1.

## Paper type

method

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 1, p.2; Sec. 3, p.5

> We then propose Reinforcement Learning from Theorem Prover Feedback (RLTPF), a novel approach in which the theorem prover replaces human annotators by providing formalised feedback.

*Justification:* Three method contributions: iterative autoformalisation, TP-as-a-Judge and RLTPF. The paper also introduces SIMQA (3,508 synthetic samples), but as training data, not as a benchmark, and its release is not stated. "method+resource" is defensible if SIMQA should count.

## AI strategy

- prompting
- fixed-pipeline-with-feedback
- Other: fine-tuning (SFT with LoRA) and preference optimisation (DPO, framed by the authors as RL from theorem-prover feedback), applied to the downstream *solver* models, not to the autoformalizer

**Basis:** stated · **Confidence:** high · **Location:** Sec. 2.2.3 + Algorithm 1, p.4; App. A.3, p.14; Sec. 2.3, p.4

> we propose iterative autoformalisation, an approach in which the model learns from its errors during the autoformalisation process (Algorithm 1).

*Justification:*
- **Prompting:** gpt-4o formalizes with 10-shot (GSM8K), 8-shot (MATH Algebra) and 6-shot (MATH Counting & Probability) prompts, with no weight updates.
- **Fixed-pipeline-with-feedback:** Algorithm 1 is a predefined loop: formalize → run Lean → on error, send error + proof back for refinement, up to R = 5 retries. The question formalisation is a fixed four-phase pipeline (CoMAT → autoformalise → auto-informalise → alignment check). The model does not choose tools or actions, so it is not agentic.
- **Fine-tuning / RL:** The authors call DPO "RL" ("we adopt a DPO-based RL approach", App. B). DPO is offline preference optimisation with no reward model. Either way, weights are updated only in the solver LLMs (Llama, Mistral, OLMo), never in the formalizer (gpt-4o). I put these under "Other" so they are not miscoded as autoformalization training. If your scheme codes the whole paper, add fine-tuning and reinforcement-learning.
- **Not neuro-symbolic:** CoMAT's "symbolic representation" is produced by LLM prompting, not by a symbolic component.

## Models used

| Name | Weights | Size | Role |
|---|---|---|---|
| gpt-4o (gpt-4o-2024-08-06, gpt-4o-2024-11-20) | closed (inferred) | not reported | Question generation, answer generation (LLM A), autoformalisation, auto-informalisation, alignment check |
| chatgpt-4o-latest | closed (inferred) | not reported | Answer generation (LLM B) |
| gpt-4o-mini | closed (inferred) | not reported | Evaluation judge for MATH-500, AIME, OlympiadBench answers |
| o1-mini | closed (inferred) | not reported | LLM-as-a-judge baseline (vs TP-as-a-Judge) |
| o1, o3-mini | closed (inferred) | not reported | Solve synthetic questions (Table 5) |
| Llama-2-7b-chat-hf | open (inferred) | 7B | Solver trained with RLTPF |
| Llama-3.2-3B-Instruct | open (inferred) | 3B | Solver trained with RLTPF |
| Llama-3.1-8B-Instruct | open (inferred) | 8B | Solver trained with RLTPF |
| OLMo-2-1124-7B-Instruct | open (inferred) | 7B | Solver trained with RLTPF |
| Mistral-7B-Instruct-v0.3 | open (inferred) | 7B | Solver trained with RLTPF |
| DeepSeekMath-Instruct, NuminaMath, OpenMath2, Mathstral-7B | open (inferred) | not reported (Mathstral 7B) | Comparison numbers only (Table 3) |

**Basis:** stated · **Confidence:** high · **Location:** Sec. 2.2 p.3; Sec. 3 p.5; App. A.1 p.14; Table 4–5 p.7

> Subsequently, gpt-4o is used for autoformalisation, after which the outputs are passed to the theorem prover for validation.

## Feedback signals

- compiler/type-checker errors
- back-translation (informalization) consistency
- LLM critic/judge
- proof search/prover result

**Basis:** stated · **Confidence:** high · **Location:** Sec. 2.2.1–2.2.3, pp.3–4; Table 1, p.4

> we introduce the third phase (s3), AutoInformalisation, where the formalised statement is translated back into natural language via gpt-4o.

*Justification:*
- **Compiler/type-checker errors:** Lean errors are fed back in the iterative-autoformalisation loop (Algorithm 1, line 16).
- **Back-translation consistency:** Auto-informalisation (s3) plus a gpt-4o alignment check (s4) filters badly formalized questions. This filter also counts as the LLM critic/judge signal.
- **Prover result:** The verified/false verdict decides whether a sample goes to SFT, DPO or disposal (Table 1). It is used as a training-data signal, not to regenerate the formalization.

## Context handling

none (each question and answer is formalized in isolation with fixed few-shot examples; the code starts with `import Mathlib`)

**Basis:** inferred · **Confidence:** high · **Location:** App. A.3, p.14; App. K, p.33

> Theorem Prover Formalisation: A 10-shot setting is applied for GSM8K, while an 8-shot setting is used for MATH (Algebra)

*Justification:* No premise retrieval and no cross-item dependencies. The answer formalisation of a question reuses that question's own formalisation (App. K).

## Formalized object

- definition (Lean `def` constants for the problem quantities)
- theorem/lemma statement (intermediate step claims, e.g. `theorem compute_total_expenses`)
- proof (tactic proofs, e.g. `norm_num`, `field_simp`, `ring`, `calc`)
- Other: step-by-step reasoning chains of NL solutions, including `#eval` result checks

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 2.2.2, p.3; Fig. 3, p.3; App. K, pp.33–36

> It then verifies each step of the reasoning a′(q) using a theorem prover, confirming the validity of each step.

*Justification:* The "question formalisation" in App. K consists of `def`s that already encode the solution formula (flag 4). It is not a theorem statement of the problem in the usual autoformalization sense.

## Scope

set of independent problems

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 3 "SIMQA", p.5

> Our initial training dataset, Synthetic Induced Mathematical Question Answering (SIMQA) comprises 3,508 samples

## Input domain

Other: LLM-generated grade-school math word problems (GSM8K-style) and competition-style MATH problems (algebra, counting & probability)

**Basis:** stated · **Confidence:** high · **Location:** Sec. 2.1, p.3

> In our setup, we primarily focus on three core areas: problem solving, algebra, and counting and probability.

*Justification:* GSM8K is grade-school level, below "competition"; MATH is competition-style. "competition math" or "mixed" are possible alternatives. The inputs are synthetic (reverse question-answering), not human-written problems.

## Input format

natural language (synthetic questions and LLM-generated step-by-step NL solutions); an intermediate CoMAT symbolic representation is produced before formalisation

**Basis:** stated · **Confidence:** high · **Location:** Sec. 2.2.1, p.3

> In the first phase (s1), we apply the CoMAT method (Leang et al., 2024) to convert s0 into a symbolic representation.

## Target formal system

- Lean 4 (inferred; the paper says "Lean prover")

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. 1, p.2; App. K, pp.33–37

> Specifically, we use the Lean prover as our autoformalisation verifier.

*Justification:* The version is never named. The App. K code (`import Mathlib`, `field_simp`, `#eval`) and the "mathlib-demo.lean" error logs are consistent with Lean 4 and Mathlib 4.

## Libraries used

Mathlib (version not reported)

**Basis:** stated · **Confidence:** medium · **Location:** App. K, p.33

> import Mathlib

*Justification:* Mathlib appears only in code listings, not in the text. Verification was run "on a local machine" (App. A.4).

## Datasets / benchmarks

| Name | Status |
|---|---|
| SIMQA (3,508 samples: 1,876 GSM8K-derived + 1,632 MATH-derived; 2,562 SFT + 473 DPO pairs) | introduced by this paper (release not stated) |
| GSM8K-Synthetic manual-annotation subset (54 samples) | introduced by this paper |
| GSM8K, MATH | existing (few-shot seeds for reverse QA generation) |
| SVAMP, GSM8K, MultiArith, GSM-Symbolic-p1 (first 500), MATH-500, AQUA, AIME 2024, OlympiadBench | existing (downstream evaluation of solver models) |

**Basis:** stated · **Confidence:** high · **Location:** Sec. 3, p.5; App. A, Table 8, pp.14–15; App. F, pp.15–16

> 1,876 are synthetically generated from GSM8K and 1,632 from MATH.

*Justification:* None of these is an autoformalization benchmark, and there is no ground-truth formalization for any item.

## Evaluation types

- syntactic
- semantic-human (indirect, small)
- downstream

**Basis:** stated · **Confidence:** medium · **Location:** Abstract p.1; Sec. 4.2–4.3, p.7; App. G Table 11, p.17

> TP-as-a-Judge achieves an F1 score of 0.87 and a Recall of 0.91 in correctly verifying reasoning steps.

*Justification:*
- **Syntactic:** Lean execution rate (60% → 87%), number of iterations needed, and per-component error rates.
- **Semantic-human (indirect):** One annotator labelled 54 cases. The labels are compared with TP-as-a-Judge's verified/false verdicts, so this measures the *verdict* against the true answer, not whether the Lean code is faithful to the question. Ten failure cases were also inspected by hand.
- **Downstream:** Pass@1 accuracy of solver models trained on SIMQA, on eight benchmarks.
- **Not counted as an evaluation:** The back-translation alignment check is a filter, not a faithfulness evaluation.
- **Overall:** Formalization faithfulness itself is never measured directly.

## Metrics

- Lean execution rate (%) before and after iterative refinement
- Distribution of iterations needed (count per iteration, Fig. 6); share needing more than one iteration
- Error rates (%): question autoformalisation error, alignment-check error, answer formalisation error
- Confusion matrix, F1 and recall of TP-as-a-Judge vs manual labels; same for an o1-mini LLM judge
- Average sequence length per iteration (tokens)
- Pass@1 accuracy (exact match / numeric parsing; gpt-4o-mini judge for MATH-500, AIME, OlympiadBench)
- Mean ± std over 3 seeds (App. C)
- Dataset creation cost (~$0.60 per sample)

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

## Research type

validation research

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 3–4, pp.5–8

> Table 2 compares the performance of TP-as-aJudge, CoT prompting, and the standard baseline across various mathematical benchmarks.

## Research method

controlled experiment/benchmark evaluation (with ablations)

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 4, pp.5–8

> We conduct a more detailed analysis to determine which components of the proposed framework contribute to performance improvement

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
| Data | not reported (SIMQA release not stated) |
| Models | not released (not reported) |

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

1. ELIGIBILITY IS BORDERLINE: autoformalization serves to verify reasoning for synthetic training data. The formal artifacts are mostly arithmetic `def`/`norm_num`/`#eval` scripts for word problems, and the headline results measure downstream solver accuracy. Include vs E1 is a judgment call; I followed #9 (Don't Trust: Verify). *(Abstract; App. K)*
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
8. ABSTRACT GAINS ARE CHERRY-PICKED AND SOMETIMES BELOW THE NO-CoT BASELINE: the "6.00% on Llama-2-7B for SVAMP" is over CoT (38.00), but standard prompting without CoT scores 54.67, higher than RLTPF's 44.00. Several AIME "gains" are 1 problem of 30 (3.33 pp). The seed study shows ±4–6 pp std on GSM-Symbolic/AIME. Mistral decreases on GSM8K and MATH. *(Abstract; Table 2 p.6; Table 9 p.16)*
9. NO ABLATION ISOLATES THE THEOREM PROVER'S CONTRIBUTION TO DOWNSTREAM GAINS: Table 7 shows SFT on TP-verified data (81.55) is *below* CoT (82.38). Only SFT(verified) + DPO beats CoT, by +1.37 on GSM8K. There is no comparison against the same pipeline with an LLM-as-judge or no filtering. The claim of being "competitive" with large-scale fine-tuned models compares already instruction-tuned Llama-3.x models against differently trained systems. *(Table 3 p.6; Table 7 p.8)*
10. SINGLE ANNOTATOR, AND THE FAITHFULNESS OF THE LEAN CODE IS NEVER CHECKED: the annotator was "instructed to solve the mathematical problems", i.e. to check answers, not to judge whether the Lean code is faithful to the question. *(App. I, p.17)*
11. CODING CHOICES: DPO is called RL by the authors; I put SFT/DPO under "Other" because they train the solver, not the autoformalizer. Lean 4 is inferred, not stated. *(App. B, p.14)*
