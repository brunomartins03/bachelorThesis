# StepFun-Formalizer: Unlocking the Autoformalization Potential of LLMs Through Knowledge-Reasoning Fusion

*Yutong Wu, Di Huang, Ruosi Wan, Yue Peng, Shijie Shang, Chenrui Cao, Lei Qi, Rui Zhang, Xishan Zhang, Zidong Du, Jie Yan, Xing Hu* — 2026 (proceedings; extended version on arXiv 2025) — The Fortieth AAAI Conference on Artificial Intelligence (AAAI-26)

## Bibliographic data

| Field | Value | Basis | Confidence | Location |
|---|---|---|---|---|
| Study ID | 17 | stated | high | File prefix (protocol §7.1) |
| Title | StepFun-Formalizer: Unlocking the Autoformalization Potential of LLMs Through Knowledge-Reasoning Fusion | stated | high | Title, p.1 (proc. p.33980) |
| Authors | Yutong Wu; Di Huang; Ruosi Wan; Yue Peng; Shijie Shang; Chenrui Cao; Lei Qi; Rui Zhang; Xishan Zhang; Zidong Du; Jie Yan; Xing Hu | stated | high | Author block, p.1 |
| Year first version | 2025 | inferred | medium | Abstract block, p.1 (arXiv extended version 2508.04440) |
| Venue | AAAI-26 (Fortieth AAAI Conference on Artificial Intelligence), pp. 33980–33988 | stated | high | Page header and footer, p.1 |
| Venue type | conference | stated | high | Page header, p.1 |
| Peer review status | peer-reviewed | inferred | high | Page header, p.1 |
| arXiv ID | 2508.04440 | stated | high | Abstract block, p.1 (extended version) |
| DOI | not reported | stated | high | — |

Notes:

- **Authors:** Institute of Computing Technology (CAS), University of Chinese Academy of Sciences, StepFun Inc., and USTC. Xing Hu is the corresponding author. File name is stepfun.pdf.
- **Year first version:** Taken from the arXiv extended version 2508.04440 (i.e. August 2025). Inferred from the arXiv ID format (YYMM = 2508). The PDF does not give the arXiv submission date. Inside the protocol range either way.
- **Extended version:** Many details are deferred to the arXiv extended version (see flag 5). The protocol keeps the peer-reviewed version, but you may want to read the extended one for the deferred ablations.

## Eligibility

**Decision:** include  
**Exclusion codes:** none

**Reason:** Proposes ThinkingF, a data-synthesis and training pipeline (SFT + RLVR) for NL → Lean 4 statement autoformalization. The resulting 7B/32B models are evaluated on three autoformalization benchmarks. English. E5: first version 2025 (arXiv 2508.04440; proceedings AAAI-26, 2026), which is inside the protocol range Jan 2022 – search date (2026), so E5 does not apply.

**Basis:** stated · **Confidence:** high · **Location:** Abstract, p.1

> Autoformalization aims to translate natural-language mathematical statements into a formal language. While LLMs have accelerated progress in this area, existing methods still suffer from low accuracy.

## Paper type

method+resource

**Basis:** inferred · **Confidence:** medium · **Location:** Abstract p.1; Sec. 1 p.2; Fig. 2 p.4; Table 4 p.7

> First, we construct two datasets: one by distilling and selecting large-scale examples rich in formal knowledge, and another by generating informal-to-formal reasoning trajectories

*Justification:* The main contribution is a training pipeline (ThinkingF) and the resulting models (method). The paper also presents two new datasets as named contributions: the "Knowledge Dataset" (≈183K informal–formal pairs) and the "Reasoning Dataset" (5.8K template-guided trajectories). They are labelled in Fig. 2, introduced in the abstract, and ablated as "the two training datasets" (Table 4). Under the resource rule of protocol §7.3 (named dataset as contribution, released or not), this makes the paper method+resource. Their release is not stated (see Artifacts released). No new evaluation benchmark is introduced. Confidence is medium because the dataset names are generic labels.

## AI strategy

- fine-tuning
- reinforcement-learning
- data-synthesis

**Basis:** stated · **Confidence:** high · **Location:** Sec. 4, p.3; Sec. 4.3–4.4, p.5

> Finally, we apply reinforcement learning to the fne-tuned model to further promote the fusion of the two capabilities, using the BEq equivalence verifcation (Liu et al. 2025b) as a verifable reward (RLVR).

*Justification:*
- **Fine-tuning:** Two-stage SFT on DeepSeek-R1-Distill-Qwen-7B/32B. Stage 1 uses knowledge pairs with an empty `<think></think>`; stage 2 uses template-guided reasoning trajectories.
- **Reinforcement learning:** GRPO with DAPO improvements and a binary BEq reward against the human ground truth.
- **Data synthesis (distillation; coded `Other` until the codebook gained `data-synthesis`, December 2026):** a specialised model (Kimina-Autoformalizer) and Claude 3.7 Sonnet are prompted to generate the training data (training only).
- **Not coded neuro-symbolic:** BEq is a symbolic equivalence check run in Lean (`exact?`). It clusters training candidates for majority voting during data construction and serves as the RL reward, which is already coded as reinforcement-learning. It is never part of the generation method at inference: the trained model generates once, with no symbolic selection, constrained decoding or solver. Protocol §7.3 requires the symbolic component inside the generation method, so neuro-symbolic is not coded. The BEq uses are recorded in Feedback signals and Evaluation types.
- **Prompting:** Used only to generate data (Kimina-Autoformalizer, Claude 3.7 Sonnet, DeepSeek-V3 as filter) and for baselines.
- **Not included:** At inference, the model generates once (reasoning + statement). There is no compile–repair loop, no retrieval and no agentic behaviour.

## Models used

| Name | Weights | Size | Role |
|---|---|---|---|
| StepFun-Formalizer-7B | not reported | 7B | Proposed model |
| StepFun-Formalizer-32B | open | 32B | Proposed model |
| DeepSeek-R1-Distill-Qwen-7B / 32B | not reported | 7B / 32B | Base models for SFT + RL; 7B also a baseline |
| Kimina-Autoformalizer-7B | not reported | 7B | Generates 16 candidates per NuminaMath problem for the knowledge dataset; baseline |
| DeepSeek-V3 | not reported | not reported | Problem-validity filter for distilled data |
| Claude 3.7 Sonnet | not reported | not reported | Writes template-guided reasoning trajectories (5.8K) |
| Claude4-thinking | not reported | not reported | Baseline; source of the "direct distillation" ablation data |
| GPT-4o | not reported | not reported | Classifies errors in ~10K outputs (Table 1) |
| Kimina-Prover-7B | not reported | 7B | Downstream prover (16 proofs per statement) |
| OpenAI o3-pro, Gemini-2.5-thinking | not reported | not reported | Baselines |
| DeepSeek-R1 | not reported | 671B | Baseline |
| LeanFormalizer-PPO-7B | open | 7B | Specialised baseline |
| LeanFormalizer-SFT/CoT-7B, Herald-Translator-7B | not reported | 7B | Specialised baselines |
| Goedel-Formalizer-SonnetAnnotated-32B, Goedel-Formalizer-LeanWorkbookAnnotated-32B | not reported | 32B | Specialised baselines |

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 4.1–4.2 p.4; Sec. 5.1 p.5; Sec. 5.2 p.6; Table 3 p.6; Sec. 5.5 p.7

> We start our training process with DeepSeek-R1-Distill-Qwen-7B / 32B.

*Justification:* Per protocol §7.3, openness is recorded only when the paper states it or links weights. Only two weight links are given: StepFun-Formalizer-32B (Hugging Face link, p.1) and LeanFormalizer-PPO (Hugging Face URL in the reference list, "SJTULean 2024"). The release of the 7B model is not stated. All other models are "not reported". Earlier openness guesses based on model naming were removed.

## Feedback signals

- semantic equivalence check
- compiler/type-checker errors
- LLM critic/judge

**Basis:** stated · **Confidence:** high · **Location:** Sec. 4.1 p.4; Sec. 4.4 p.5

> The rewards are calculated by performing BEq equivalence verifcation (∼) between model-generated statements and ground-truth.

*Justification:* All three signals are used only in training and data construction:
- **Semantic equivalence check:** BEq is the RL reward, and BEq clustering drives majority voting.
- **Compiler/type-checker errors:** the Lean 4 REPL syntax filter is applied to the distilled candidates.
- **LLM critic/judge:** DeepSeek-V3 removes oversimplified or contradictory statements.

None of them reaches the model at inference, where it generates once. If the synthesis counts only inference-time feedback, this study is "none".

## Context handling

none (statements formalized in isolation). One exception: for ProverBench and CombiBench items whose ground truth contains extra definitions, functions or lemmas, these are given in the prompt and the model writes only the main theorem.

**Basis:** stated · **Confidence:** high · **Location:** Sec. 5.2, p.6

> Some formal statements in these two datasets include additional defnitions, functions, and lemmas. We provide them as prompts and ask the model to generate main theorems

*Justification:* No retrieval or library-premise handling. For training problems with several subproblems or lemmas, "we retain only the last one" (Sec. 5.1), so interdependent items are dropped rather than handled.

## Formalized object

- theorem/lemma statement

**Basis:** stated · **Confidence:** high · **Location:** Definition 3.1, p.3

> its output M(x) is the corresponding formal statement y with an optional reasoning process.

*Justification:* Proofs are not generated (`:= by sorry`, Fig. 1). The downstream experiment uses a separate prover.

## Scope

set of independent problems

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 3, p.3; Sec. 5.1, p.5

> For problems containing multiple subproblems or lemmas, we retain only the last one.

## Granularity level (derived)

- Statement

**Basis:** inferred · **Confidence:** high · **Location:** —

*Justification:* Derived per protocol §7.2 from formalized_object=theorem/lemma statement and scope=set of independent problems.

## Input domain

mixed

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 5.2, p.6

> The benchmarks encompass various areas, including algebra, number theory, and calculus, with diffculty levels ranging from high school to undergraduate.

*Justification:* Mainly competition math, at high-school to undergraduate level. Training seeds include miniF2F, PutnamBench, Compfiles, FormalMATH and NuminaMath-1.5 (competition), plus ProofNet (undergraduate). CombiBench is combinatorics, partly real-world scenarios. If "mixed" is reserved for spans that include research-level material, code "competition math".

## Input format

natural language

**Basis:** inferred · **Confidence:** medium · **Location:** Fig. 2, p.4; Fig. 1, p.2

> Let $n$ be a integer. Prove that...

*Justification:* Natural language with inline LaTeX math, as in the Fig. 2 example.

## Target formal system

- Lean 4

**Basis:** stated · **Confidence:** high · **Location:** Sec. 4.1, p.4; Fig. 3, p.5

> We use the Lean4 REPL to perform syntax checking on the formal statements

## Libraries used

not reported

**Basis:** stated · **Confidence:** medium · **Location:** Fig. 1 p.2; Fig. 3 p.5

> In Lean, it is represented using the `Finset.Icc` notation

*Justification:* Mathlib is never named in this PDF. It is only implied by the generated code (e.g. `Finset.Icc`, `IsLeast`), and no Lean/Mathlib versions are given. The Kimina Lean Server is the verification infrastructure (Sec. 5.1).

## Datasets / benchmarks

| Name | Status |
|---|---|
| Knowledge Dataset | introduced by this paper |
| Reasoning Dataset | introduced by this paper |
| NuminaMath-1.5 | existing |
| miniF2F | existing |
| ProofNet | existing |
| PutnamBench | existing |
| Compfiles | existing |
| FormalMATH-Train | existing |
| FormalMATH-Lite | existing |
| ProverBench | existing |
| CombiBench | existing |

**Basis:** stated · **Confidence:** high · **Location:** Table 2, p.5; Sec. 4.1–4.2, p.4; Sec. 5.5, p.7

> We select a subset of the three most recent datasets for evaluation to ensure fairness, with the remaining datasets for training.

*Justification:*
- **Introduced by this paper:** the Knowledge Dataset (~183K informal–formal pairs distilled from NuminaMath-1.5) and the Reasoning Dataset (5.8K template-guided trajectories). Their release is not stated.
- **Source and training data:** NuminaMath-1.5 is the source data (filtered to ~256K informal problems; also 10K random problems for the downstream provability simulation). miniF2F (488), ProofNet (357), PutnamBench (659), Compfiles (115) and FormalMATH-Train (5,135) are used for training (reasoning synthesis and RL).
- **Evaluation:** FormalMATH-Lite (425) is in-domain; ProverBench (174) and CombiBench (100) are OOD.
- miniF2F, ProofNet and PutnamBench are used as *training* data, so they cannot serve as evaluation benchmarks for this model (flag 2).

## Evaluation types

- semantic-automatic
- semantic-human
- downstream

**Basis:** stated · **Confidence:** high · **Location:** Sec. 5.2 p.6; Table 1 p.2; Sec. 5.5 p.7

> We then assess correctness by checking if the model's formalization is equivalent to the human-annotated ground truth using the proof assistant

*Justification:*
- **Semantic-automatic:** BEq@1 and BEq@16 against human ground truth; GPT-4o error classification of ~10K outputs.
- **Semantic-human:** a small error analysis only. "Human experts" annotated a 100-example subset from two models, for error categories (Table 1).
- **Downstream:** share of 10K NuminaMath statements that Kimina-Prover-7B can prove (prover applied to produced statements, per protocol §7.3).
- **Syntactic:** Compilation is part of BEq, but no compile/type-check rate is reported separately.

## Metrics

- BEq@1, BEq@16 (%): share of problems where at least one of k attempts is BEq-equivalent to the ground truth
- Error-type shares (%): Correct / NLU / IFM / Other, judged by GPT-4o and by humans
- Proportion of provable statements by domain (%), and absolute count proved (of 10K)

**Basis:** stated · **Confidence:** high · **Location:** Sec. 5.2 p.6; Table 1 p.2; Table 6 p.7

> We use the BEq@k (Liu et al. 2025b) metric to evaluate the models, which is the portion of samples where predicted statements are BEq to ground-truths at least once in k attempts

## Headline results

- **StepFun-Formalizer-32B, BEq@1:** 40.5% FormalMATH-Lite, 26.7% ProverBench, 6.9% CombiBench.
- **StepFun-Formalizer-7B, BEq@1:** 38.3 / 25.1 / 5.2.
- **Best prior, BEq@1:** FormalMATH-Lite Kimina-Autoformalizer-7B 35.1; ProverBench o3-pro 24.7; CombiBench Claude4-thinking 9.7.
- **Downstream:** Kimina-Prover proves 4,940 of 10K statements from StepFun-7B vs 4,549 from Kimina-Autoformalizer-7B (49.4% vs 45.5%). StepFun is higher in every domain except inequalities (19.4% vs 20.3%; Table 6).
- **7B vs 32B:** 32B is ahead on all three BEq@1 columns and on two of three BEq@16 columns; 7B leads only on FormalMATH-Lite BEq@16 (61.2 vs 59.3).

**Basis:** stated · **Confidence:** high · **Location:** Abstract p.1; Table 3 p.6; Table 6 p.7

> StepFun-Formalizer-32B achieves SOTA BEq@1 scores of 40.5% on FormalMATH-Lite and 26.7% on ProverBench, surpassing all prior general-purpose and specialized models.

## Human in the loop

human only in evaluation

**Basis:** stated · **Confidence:** high · **Location:** Sec. 1 p.2; Sec. 4.2 p.4

> had human experts annotate a 100-example subset from two autoformalization models (Table 1).

*Justification:* Generation is fully automatic. Humans appear only in the evaluation and in existing human-annotated ground truth, which is reused as training seeds and as the BEq reference. No human acts during generation.

## Research type

validation research

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 5, pp.5–7

> We conduct a series of experiments (settings in Sec. 5.2) to show the performance comparison between StepFun-Formalizer and previous SOTA models

## Research method

controlled experiment/benchmark evaluation

**Basis:** stated · **Confidence:** high · **Location:** Sec. 5.3–5.5, pp.6–7

> We conduct a simulation experiment to show the performance of StepFun-Formalizer in end-toend theorem proving from natural language

*Justification:* This covers the benchmark evaluation and its ablations. The authors call the provability experiment a "simulation experiment", but it is a benchmark-style run on 10K problems, not a simulation in the research-method sense.

## Quality checklist

| Question | Answer | Basis | Confidence | Location | Justification |
|---|---|---|---|---|---|
| Q1 method clearly described | partial | inferred | medium | Sec. 4–5.1, pp.3–6 | The pipeline, template, data sizes and training hyperparameters are given. Many supporting details are deferred to the extended version: BEq configuration, evidence for majority voting, the ablation without LLM selection, RL curves, the alternative base model, and the failure analysis of direct distillation. Prompts for baselines and the Mathlib version are not given. |
| Q2 empirical evidence | yes | stated | high | Tables 3–6 | Three benchmarks, 12 baselines (Table 3: 5 general-purpose, 7 specialised), two ablations, and a downstream experiment. Single runs, no variance. |
| Q3 peer review status identifiable | yes | stated | high | p.1 header | AAAI-26 proceedings. |

## Artifacts released

| Item | Value |
|---|---|
| Code | https://github.com/stepfun-ai/StepFun-Formalizer |
| Data | not reported |
| Models | https://huggingface.co/stepfun-ai/StepFun-Formalizer-32B (only the 32B link is given) |

**Basis:** stated · **Confidence:** high · **Location:** Abstract block, p.1

> Models — https://huggingface.co/stepfun-ai/StepFunFormalizer-32B

*Justification:* The URL is line-broken in the PDF ("StepFun-" / "Formalizer-32B"); the reconstructed form is above. Release of the 183K and 5.8K training sets is not stated.

## Stated limitations

There is no dedicated limitations section. Limitations stated in the text:

- The authors state that the 7B model "performs comparably to or slightly better than" the 32B model, possibly because of limited data. Their own Table 3 contradicts this (flag 11).
- CombiBench (combinatorics, real-world scenarios, long contexts) remains very challenging; the model trails general-purpose models there
- There is too little high-quality human-annotated data, so the same 5.8K problems are reused for SFT and RL
- Automatic judgment of semantic equivalence against the informal problem is hard, so BEq against human formalizations is used as a proxy

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 5.3 p.6; Sec. 4.4 p.5; Sec. 3 p.3

> we observe that the 7B model performs comparably to or slightly better than the 32B model, which may be due to the limited size of the data.

## Stated future work

not reported (implied only: "The 32B model may require more data for further improvement")

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 5.3, p.6

> The 32B model may require more data for further improvement.

## Document-level relevance

minimal

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. 5.2 p.6; Sec. 5.1 p.5

> Since modelling combinatorial problems involves complex real-world scenarios and long contexts, it remains very challenging

*Justification:* Single competition-style statements. The only context-related elements are the gold auxiliary definitions given for some OOD items, and the remark that long-context combinatorics is hard. Multi-lemma problems are reduced to their last lemma.

## Candidate keywords

- statement autoformalization (Lean 4)
- knowledge distillation from a specialised autoformalizer
- template-guided reasoning trajectory synthesis
- two-stage supervised fine-tuning
- RL with verifiable reward (GRPO/DAPO)
- BEq equivalence as reward and as evaluation metric
- equivalence-based majority voting for data selection
- LLM-based data filtering
- informal-to-formal reasoning (chain of thought)

**Basis:** inferred · **Confidence:** high · **Location:** Fig. 2, p.4

> The illustration of ThinkingF method. Our method mainly consists of the construction process for knowledge and reasoning dataset

*Justification:* Keywords chosen to describe the approach.

## Reviewer flags

1. THE "SURPASSING ALL PRIOR MODELS" CLAIM IS NARROWER THAN THE ABSTRACT SUGGESTS: StepFun-Formalizer is best only at BEq@1 on FormalMATH-Lite and ProverBench. On CombiBench, all four large general-purpose models beat the 32B model. At BEq@1 (32B: 6.9), these are o3-pro (9.0), Claude4-thinking (9.7), Gemini (8.9) and DeepSeek-R1 (8.1). At BEq@16 (32B: 14.0), these are o3-pro (16.0), Claude4-thinking (18.0), Gemini (18.0) and DeepSeek-R1 (20.0). On FormalMATH-Lite BEq@16, Kimina-Autoformalizer (60.2) beats the 32B model (59.3). Mathesis is excluded because it is not public. *(Abstract; Table 3, p.6)*
2. CONTAMINATION AND IN-DOMAIN EVALUATION:
   - The main in-domain benchmark (FormalMATH-Lite) is a subset of the same dataset whose remainder (FormalMATH-Train) is used for training. The authors call it in-domain.
   - Decontamination is 13-gram plus problem-name matching only.
   - Kimina-Autoformalizer, the knowledge source, and the frontier baselines may have seen the benchmarks.
   - MiniF2F, ProofNet and PutnamBench are training data here, so this model cannot be compared on them.
   - *(Sec. 5.1, Table 2, p.5)*
3. THE EVALUATION METRIC IS ALSO THE TRAINING REWARD: BEq against the human ground truth is both the RL reward and the evaluation metric. Only the strictest BEq (`exact?`) is used, which under-counts correct formalizations (false negatives). Gains may partly reflect fitting the ground-truth formalization style rather than faithfulness. *(Sec. 3 p.3; Sec. 4.4 p.5)*
4. TABLE 1 HUMAN EVALUATION IS TINY AND INTERNALLY ODD: "100-example subset from two autoformalization models", but the percentages imply denominators of 70 for Kimina (35.7 = 25/70, 24.3 = 17/70, 4.3 = 3/70) and 56 for StepFun (50.0 = 28/56, 26.8 = 15/56, 16.1 = 9/56, 7.1 = 4/56), i.e. 126 ≠ 100. This is my arithmetic, so please verify. Possibly multi-label counting, but it is unexplained. The number and expertise of annotators, and which benchmark the samples come from, are not given. *(Table 1, p.2)*
5. KEY DETAILS ONLY IN THE EXTENDED VERSION (arXiv 2508.04440), not in this PDF: BEq details, evidence that majority voting helps, the ablation without LLM selection, RL training curves, the alternative base model, and the reasoning-model failure analysis. Sec. 5.5's claim that RL "consistently" improves performance has no numbers in this PDF. *(Sec. 3 p.3; Sec. 4.1 p.4; Sec. 5.4–5.5 p.7)*
6. RL DATA = SFT DATA: RL reuses the same 5.8K problems from second-stage SFT. No held-out validation set is described. *(Sec. 4.4, p.5)*
7. NO VARIANCE AND SMALL MARGINS: these are single runs at temperature 0.6. On ProverBench, StepFun-7B (25.1) vs o3-pro (24.7) is 0.4 pp on 174 items (<1 problem). The ablations (Tables 4–5) are evaluated only on the OOD sets, with differences of ~1 pp on CombiBench (100 items). *(Tables 3–5, pp.6–7)*
8. DOWNSTREAM PROVABILITY IS A PROXY: a higher proportion of provable statements does not show faithfulness. Weakened or trivial statements are easier to prove, and the DeepSeek-V3 filter targeted "oversimplified" statements only in training data. *(Sec. 5.5, Table 6, p.7)*
9. BASELINE PROTOCOL UNDERSPECIFIED: the prompts used for the general-purpose baselines and whether all models got the same auxiliary-definition context are not stated. *(Sec. 5.2, p.6)*
10. CODING CHOICES:
    - All feedback signals apply only to training and data construction, not to inference.
    - BEq is not coded as neuro-symbolic, because it is not inside the generation method (protocol §7.3).
    - The paper is coded method+resource because of its two named training datasets, which are not stated as released.
    - Mathlib is never named in the PDF. It is only implied.
    - *(Sec. 4, pp.3–5)*
11. INTERNAL CONTRADICTION ON 7B VS 32B: Sec. 5.3 says "the 7B model performs comparably to or slightly better than the 32B model". Table 3 shows the opposite:
    - BEq@1: the 32B model is higher on every benchmark (40.5 / 26.7 / 6.9 vs 38.3 / 25.1 / 5.2).
    - BEq@16: the 32B model is higher on ProverBench (38.5 vs 37.9) and CombiBench (14.0 vs 11.0). The 7B model leads only on FormalMATH-Lite (61.2 vs 59.3).
    - The text's claim is not supported by the paper's own table.
    - *(Sec. 5.3 and Table 3, p.6)*

## Revision log (protocol v1.1, 2026-11-24)

| # | Field | Old → New | Reason |
|---|---|---|---|
| 1 | Study ID | (absent) → 17 | §7.1 requires Study ID = file prefix |
| 2 | Eligibility reason (E5) | "2025/2026, inside the range" → explicit check against Jan 2022 – search date (2026): in range | §5/§7.3 date range |
| 3 | paper_type | method → method+resource | §7.3 resource flag: the Knowledge Dataset (~183K) and Reasoning Dataset (5.8K) are presented as contributions (Abstract, Fig. 2, Table 4), release not stated; re-checked in PDF |
| 4 | ai_strategy | removed "neuro-symbolic (training only…)" | §7.3: symbolic component must be inside the generation method; BEq is used only as RL reward / data selection, not at inference |
| 5 | ai_strategy | "Other: distillation-based data synthesis (…)" → "Other: distillation-based data synthesis" | cell rule, qualifier moved to justification |
| 6 | Models used: weights | "open (inferred)" / "closed (inferred)" → "not reported" for all models without stated openness or weight link; StepFun-7B "open (…)" → not reported; StepFun-32B "open (Hugging Face link)" → open; LeanFormalizer-PPO-7B → open (HF URL in references) | §7.3 model openness; verification report (7B release not stated, confirmed p.1) |
| 7 | feedback_signals | "none at inference" + nested training-only list → semantic equivalence check; compiler/type-checker errors; LLM critic/judge | cell rule (one value per cell); "training/data construction only" moved to justification |
| 8 | Granularity level (derived) | (absent) → Statement | §7.2, from formalized_object=theorem/lemma statement and scope=set of independent problems |
| 9 | input_domain | "mixed (mainly competition math…)" → mixed | cell rule, qualifier moved to justification |
| 10 | input_format | "natural language (with inline LaTeX…)" → natural language | cell rule |
| 11 | libraries_used | "not reported (Mathlib implied…)" → not reported | cell rule, Mathlib implication moved to justification |
| 12 | datasets_benchmarks | sizes/roles inside the name/status cells; "MiniF2F" → one dataset per row with canonical names (miniF2F, …), status existing / introduced by this paper; sizes and roles moved to justification | cell rule; §7.3 canonical names |
| 13 | evaluation_types | "semantic-human (small error analysis only)" → semantic-human | cell rule |
| 14 | human_in_the_loop | "human only in evaluation (plus …)" → human only in evaluation | cell rule |
| 15 | research_method | "controlled experiment/benchmark evaluation (with ablations); …" → controlled experiment/benchmark evaluation | cell rule |
| 16 | Quality checklist Q2 | "13 baselines" → "12 baselines (5 general-purpose, 7 specialised)" | verification report; re-confirmed against Table 3, p.6 |
| 17 | Stated limitations | 7B-vs-32B item reworded as the authors' claim, with a pointer to new flag 11; inequalities item (19.4 vs 20.3) moved to Headline results | verification report; confirmed Sec. 5.3, Table 3, Table 6 / Sec. 5.5 (reported as result, "except inequalities") |
| 18 | Headline results | added inequalities exception and 7B-vs-32B comparison | moved from limitations / Table 3 |
| 19 | Reviewer flag 1 | extended: DeepSeek-R1 also beats 32B at CombiBench BEq@1; o3-pro, Claude4, Gemini also beat it at BEq@16 | verification report; confirmed Table 3 |
| 20 | Reviewer flag 10 | updated coding-choice note (neuro-symbolic removed, method+resource) | consequence of changes 3–4 |
| 21 | Reviewer flag 11 | (new) internal contradiction 7B vs 32B | verification report; confirmed Sec. 5.3 vs Table 3, p.6 |
| 22 | Research method / HITL / input format / libraries / evaluation types | added justification text holding the moved qualifiers | cell rule |
| 23 | Year first version (2026-11-26) | "2025 (arXiv extended version 2508.04440, i.e. August 2025)" → "2025"; qualifier moved to location/notes | cell rule §7.1 |
| 24 | arXiv ID (2026-11-26) | "2508.04440 (extended version)" → "2508.04440"; qualifier moved to location | cell rule §7.1 (same fix as #21) |
