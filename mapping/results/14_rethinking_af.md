# Rethinking and Improving Autoformalization: Towards a Faithful Metric and a Dependency Retrieval-Based Approach

*Qi Liu, Xinhao Zheng, Xudong Lu, Qinxiang Cao, Junchi Yan* — 2025 — ICLR 2025 (International Conference on Learning Representations)

## Bibliographic data

| Field | Value | Basis | Confidence | Location |
|---|---|---|---|---|
| Title | Rethinking and Improving Autoformalization: Towards a Faithful Metric and a Dependency Retrieval-Based Approach | stated | high | Title, p.1 |
| Authors | Qi Liu; Xinhao Zheng; Xudong Lu; Qinxiang Cao; Junchi Yan | stated | high | Author block, p.1 |
| Year first version | 2025 | stated | medium | Page header, all pages |
| Venue | ICLR 2025 | stated | high | Page header ("Published as a conference paper at ICLR 2025") |
| Venue type | conference | stated | high | Page header |
| Peer review status | peer-reviewed | inferred | high | Page header |
| arXiv ID | not reported | stated | high | — |
| DOI | not reported | stated | high | — |

Notes:

- **Authors:** Shanghai Jiao Tong University (Yan also Shanghai AI Laboratory). Cao and Yan are corresponding authors. File name is rethinking_improving_af.pdf.
- **Year first version:** The PDF shows only the ICLR 2025 version. Another paper in this batch (`reliable_eval_bench.pdf`) cites this work as "Liu et al., 2024", so a 2024 preprint probably exists. Either year is inside the range.

## Eligibility

**Decision:** include  
**Exclusion codes:** none

**Reason:** Proposes and evaluates RAutoformalizer, a retrieval-augmented, fine-tuned LLM for NL → Lean 4 statement autoformalization. It also proposes BEq, an automatic equivalence metric for autoformalization output, and introduces the Con-NF benchmark. English, 2025, inside the protocol range.

**Basis:** stated · **Confidence:** high · **Location:** Abstract, p.1

> we propose RAutoformalizer (Retrieval-augmented Autoformalizer), augmenting statement autoformalization by Dependency Retrieval, retrieving potentially dependent objects from formal libraries.

## Paper type

method+resource

**Basis:** stated · **Confidence:** high · **Location:** Sec. 1 Contributions, pp.2–3

> To evaluate research-level autoformalization and out-of-distribution (OOD) performance, we create a new benchmark, Con-NF, which consists of 961 informal-formal statement pairs

*Justification:*
- **Methods:** BEq (evaluation metric) and RAutoformalizer (generator), including a new "dependency retrieval" task.
- **Resources:** the Con-NF benchmark, a topologically informalized Mathlib 4 dataset (243,797 objects), a 200-pair human-labelled equivalence benchmark, and dependency-retrieval labels on ProofNet.

## AI strategy

- fine-tuning
- retrieval-augmented
- neuro-symbolic (in the evaluation metric BEq, not in generation)
- prompting (data synthesis, BEq's transformation function, and ICL baselines)
- Other: topological informalization (LLM back-translation of library objects in dependency order, to create training data)

**Basis:** stated · **Confidence:** high · **Location:** Sec. 3.2 p.5; Sec. 4.1 pp.7–8; App. A.8 p.28

> For each theorem object, top-5 retrievals of ψθ are collected to fine-tune the autoformalizer pϕ from InternLM2-Math-Base-7B

*Justification:*
- **Fine-tuning:** the autoformalizer (InternLM2-Math-Base-7B, 1 epoch SFT) and the dense retriever (BGE-M3, contrastive fine-tuning with hard negatives).
- **Retrieval-augmented:** the top-5 library objects retrieved for the informal statement are put in the autoformalizer's input.
- **Neuro-symbolic:** BEq combines LLM-sampled Lean tactic sequences with symbolic checks (`exact?`, a restricted tactic set, definitional equality in the Lean kernel). It is used only to score outputs.
- **Prompting:**
  - 10-shot InternLM2-Math-Plus-20B as the informalizer.
  - 5-shot prompting for BEq's transformation function.
  - 3-shot ICL baselines with GPT-4o and DeepSeek-V2.5.
- **Not included:** there is no compile-repair loop and no agent. Generation is beam search (n = 8, b = 8, T = 0).

## Models used

| Name | Weights | Size | Role |
|---|---|---|---|
| InternLM2-Math-Base-7B | open | 7B | Base for RAutoformalizer and all fine-tuned baselines |
| BGE-M3 | open (inferred) | not reported | Dense retriever (pretrained baseline and fine-tuned) |
| InternLM2-Math-Plus-20B (called InternLM-Math-Plus-20B in Sec. 3.2) | open (inferred) | 20B | Informalizer for training data and Con-NF; BEq transformation function; LLM-grader baseline |
| DeepSeek-V2.5 | not reported (accessed via API) | not reported | 3-shot ICL baseline; LLM-grader baseline |
| GPT-4o (gpt-4o-2024-08-06) | closed | not reported | 3-shot ICL baseline |
| OpenAI o1-preview | closed | not reported | Generated half of the 200 statements in the human equivalence benchmark |
| DeepSeek-Math-Base-7B | open (inferred) | 7B | Alternative base model (Appendix A.3) |

**Basis:** stated · **Confidence:** high · **Location:** Sec. 3.2 p.5; Sec. 3.3 p.6; Sec. 4.1–4.2 pp.7–9; App. A.3–A.4 p.19

> To implement the transformation function T, we perform 5-shot prompting InternLM-Math-Plus-20B (Ying et al., 2024b) served on vLLM

*Justification:* Open/closed status is inferred from local vLLM serving vs API use. The paper never labels weights.

## Feedback signals

- none (in generation)

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 4.2, p.9

> For reproducibility, all fine-tuning methods are evaluated using beam search with temperature T = 0.0, generation number n = 8, and beam size b = 8.

*Justification:* Type-check and BEq are only used to score outputs, and nothing is fed back to the generator. Coding BEq as a "semantic equivalence check" applies to evaluation, not to the method.

## Context handling

Dependency retrieval from the formal library. The library's dependency graph is parsed (Mathlib 4: 243,797 objects). A fine-tuned dense retriever selects the top-5 formal objects (definitions and theorems) the target statement probably depends on, and these go into the autoformalizer's input. Oracle ablation (RA +R): ground-truth dependencies.

**Basis:** stated · **Confidence:** high · **Location:** Sec. 4.1, pp.7–8; Fig. 2 p.7

> During inference, given an informal statement lP and a formal library D, the retriever ψθ selects top-5 candidates from the library, then the autoformalizer pϕ generates formal statements based on the informal statement and retrievals.

*Justification:* This is library-level context for each separate statement. Items are not chained together.

## Formalized object

- theorem/lemma statement

**Basis:** stated · **Confidence:** high · **Location:** Sec. 1, p.1

> Statement autoformalization aims at translating mathematical statements from natural language to formal verifiable statement.

*Justification:* Definitions and other library objects are *informalized* to make training data, but only statements are autoformalized and evaluated.

## Scope

set of independent problems

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 4.1, p.8

> During inference, given an informal statement lP and a formal library D, the retriever ψθ selects top-5 candidates from the library

*Justification:* Each benchmark statement is formalized independently against a fixed library.

## Input domain

mixed (undergraduate: ProofNet; research-level: Con-NF)

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 4.1, p.8

> To evaluate the out-of-distribution generalization capabilities and research-level mathematics, we build a novel benchmark, Con-NF, based on Lean 4 Con(NF) (Holmes & Wilshaw, 2024) library.

*Justification:* "Research-level" describes the *formal* content (the consistency proof of Quine's New Foundations). The informal side of Con-NF was generated by the authors' LLM informalizer (see flag 1).

## Input format

natural language (with inline LaTeX math)

**Basis:** inferred · **Confidence:** medium · **Location:** Fig. 2, p.7

> Prove that if $|G|=2907$ then $G$ is not simple.

*Justification:* This is the example informal statement in Fig. 2. Con-NF inputs are LLM-generated natural-language informalizations.

## Target formal system

- Lean 4

**Basis:** stated · **Confidence:** high · **Location:** Sec. 3.1 p.4; Table 9 p.29

> In formal systems built upon dependent type theory (Univalent Foundations Program, 2013), such as Lean 4

*Justification:* Lean 4.7.0-rc2 (Table 9).

## Libraries used

Mathlib 4 (commit 59fdb6b…); Con(NF) Lean 4 library (commit 16041ae…)

**Basis:** stated · **Confidence:** high · **Location:** Sec. 4.1 p.7–8; Table 9 p.29

> We build the dependency graphs for Mathlib 4, illustrated in Figure 2 (Bottom Left), by parsing the declarations of all formal objects

## Datasets / benchmarks

| Name | Status |
|---|---|
| Con-NF (961 theorems + 1,348 formal objects, from the Con(NF) library) | introduced by this paper |
| Topologically informalized Mathlib 4 (243,797 objects, 139,933 theorems) | introduced by this paper (training data) |
| Human Equivalence Benchmark (200 formal statement pairs, expert labels) | introduced by this paper |
| ProofNet with dependency annotations (Lean 4 port "ProofNet-lean4") | existing, extended by this paper |
| MMA, PDA, Lean-Workbook | existing (training data for baselines) |
| miniF2F, PutnamBench, FIMO, LeanEuclid | existing (discussed only) |

**Basis:** stated · **Confidence:** high · **Location:** Sec. 1 p.2; Sec. 3.3 p.6; Sec. 4.1–4.2 pp.7–9; Sec. 5 p.10; Table 9 p.29

> For more comprehensive evaluation, we extend ProofNet benchmark for dependency retrieval and construct a novel research-level OOD benchmark, Con-NF.

*Justification:* The ProofNet split and size are not stated (see flag 6).

## Evaluation types

- syntactic
- semantic-automatic
- semantic-human

**Basis:** stated · **Confidence:** high · **Location:** Sec. 3.3 p.6; Sec. 4.2 p.9; App. A.2.1–A.2.2 pp.15–17

> To more reliably evaluate BEq and RAutoformalizer, for each experiment on each benchmark, about 100 model predictions that pass the typecheck are sampled for human evaluation.

*Justification:*
- **Syntactic:** Typecheck@k.
- **Semantic-automatic:** BEq@k against ground-truth statements. BLEU, identity match, definitional equality and LLM majority voting are compared as alternative metrics.
- **Semantic-human:** 200 expert-labelled pairs to validate BEq, plus about 100 typechecked predictions per experiment to estimate Human@1.
- **Retrieval:** Recall@k and Precision@k.
- **Not included:** no downstream provability evaluation.

## Metrics

- Typecheck@1, Typecheck@8 (%)
- BEq@1, BEq@8 (% equivalent to ground truth in at least one of k attempts)
- Human@1 (estimated = Typecheck@1 × human accuracy among sampled typechecked predictions)
- Precision, recall, accuracy of evaluation metrics vs expert labels
- Retrieval Recall@5/10/100 and Precision@5/10/100
- Counts of typecheck errors (hallucination vs other)

**Basis:** stated · **Confidence:** high · **Location:** Eqs. 7–9 pp.9, 15; Tables 1–7

> We report BEq@1, BEq@8, Typecheck@1, and Typecheck@8 for a more thorough evaluation.

## Headline results

- **BEq on 200 expert-labelled pairs:** precision 100%, recall 72.86%, accuracy 90.50%. Best baseline (DeepSeek-V2.5 majority voting): 70.59 / 85.71 / 82.50.
- **RAutoformalizer, BEq@8:** 18.18% on ProofNet (best baseline 12.83%, GPT-4o ICL) and 16.86% on Con-NF (best baseline 4.58%).
- **Oracle dependencies (RA +R):** 31.28% (ProofNet) and 55.36% (Con-NF).
- **Dependency retrieval Recall@5:** 35.52% (ProofNet) and 24.32% (Con-NF).

**Basis:** stated · **Confidence:** high · **Location:** Abstract p.1; Table 1 p.6; Table 2 p.9; Table 3 p.10

> Our RAutoformalizer substantially outperforms SOTA baselines in both in-distribution ProofNet benchmark (12.83% ↦ 18.18%, BEq@8) and OOD Con-NF scenario (4.58% ↦ 16.86%, BEq@8).

## Human in the loop

human only in evaluation

**Basis:** stated · **Confidence:** high · **Location:** Sec. 3.3 p.6; App. A.4 p.19

> They first separately evaluate the equivalence between formal statements, and discuss in roundtable to reach an agreement for each sample.

## Research type

validation research

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 4.2, p.9

> Table 3 shows the great superiority of RAutoformalizer over baselines.

## Research method

controlled experiment/benchmark evaluation

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 4.2, pp.8–10

> We evaluate a wide range of baselines, including in-context learning (Wu et al., 2022) using GPT-4o (OpenAI et al., 2024) and DeepSeek-V2.5

*Justification:* Includes ablations (RA -R, RA +R, retriever variants, alternative base model, ICL + retrieval).

## Quality checklist

| Question | Answer | Basis | Confidence | Location | Justification |
|---|---|---|---|---|---|
| Q1 method clearly described | yes | stated | high | Sec. 3–4; App. A.7–A.9 | Prompts, hyperparameters, library commits and tactic sets are all given. Small gaps: ProofNet split/size, and what "additional objects … retrieved in priority" means. |
| Q2 empirical evidence | yes | stated | high | Tables 1–10 | Extensive experiments and ablations, plus human validation. |
| Q3 peer review status identifiable | yes | stated | high | Page header | ICLR 2025. |

## Artifacts released

| Item | Value |
|---|---|
| Code | https://github.com/Purewhite2019/rethinking_autoformalization |
| Data | same repository; evaluation results also in the supplementary material |
| Models | model checkpoints in the same repository |

**Basis:** stated · **Confidence:** high · **Location:** Sec. 7, p.11

> Code, data, and model checkpoints are released at https://github.com/Purewhite2019/rethinking_autoformalization.

## Stated limitations

- BEq's accuracy depends on the quality of ground-truth formal statements. It is unsuitable for benchmarks with low-quality or missing references.
- Human opinions on equivalence vary, so the choice of tactic set R and transformation LLM T is critical.
- The retriever leaves a lot of room for improvement (gap to the oracle RA +R).
- BEq's LLM transformation function (5-shot 20B) fails on harder cases (10 of 19 false negatives).

**Basis:** stated · **Confidence:** high · **Location:** Sec. 6 p.10; App. A.4 p.19

> Therefore, BEq is not suitable for benchmarks with low-quality ground-truths or those lacking formal ground-truths.

## Stated future work

- Community refinement of BEq toward a domain standard
- Retriever upgrades: multi-vector embeddings, re-ranking, query augmentation
- Investigate why adding informalizations to embeddings hurts in-distribution but helps OOD retrieval
- Extend RAutoformalizer to specifications, proofs and whole theories; apply the BEq idea to other symbolic generation tasks

**Basis:** stated · **Confidence:** high · **Location:** Sec. 4.2 p.8; Sec. 6 p.10

> researchers can also extend RAutoformalizer to broader neural-symbolic tasks such as the autoformalization of specifications, proof, and even theories.

## Document-level relevance

direct (library-level dependencies)

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 1 p.2; Sec. 2 p.3; Sec. 4.1 pp.7–8

> the current paradigm directly generates formal statements, ignoring the context of previously formalized statements and definitions.

*Justification:*
- **Dependencies as the core problem:** the paper identifies missing knowledge of previously formalized definitions ("agnosia of context") as a main failure cause, and addresses it with dependency-graph parsing, informalization in topological order, and retrieval of dependencies.
- **Research-level library:** it tests on research-level material (Con(NF)).
- **Theory autoformalization:** it names "theory autoformalization" (definitions + theorems + proofs) as under-explored.
- **Limit:** the model does not build up a document itself. It formalizes single statements against an existing, human-written library.

## Candidate keywords

- dependency retrieval
- retrieval-augmented autoformalization
- topological informalization (dependency-ordered back-translation)
- equivalence metric (BEq) / neuro-symbolic evaluation
- definitional equality
- out-of-distribution / research-level benchmark (Con-NF)
- Lean 4 / Mathlib 4
- identifier hallucination

**Basis:** inferred · **Confidence:** high · **Location:** Abstract, p.1

> we propose BEq (Bidirectional Extended Definitional Equivalence), an automated neuro-symbolic method to determine the equivalence between two formal statements

*Justification:* Keywords chosen to describe the approach.

## Reviewer flags

1. CON-NF'S INFORMAL SIDE IS SYNTHETIC: all 85,762 Con(NF) objects were informalized by the authors' own LLM pipeline (the same "topological informalization" used for training data). So the "research-level OOD" benchmark tests on LLM-written statements in the style RAutoformalizer was trained on, not on mathematician-written text. This may favour RA over baselines trained on other data (e.g. MMA's GPT-4 informalizations). The companion paper `reliable_eval_bench.pdf` calls Con-NF "semi-synthetic". *(Sec. 4.1, p.8)*
2. BEq WAS TUNED ON ITS OWN TEST SET: the tactic set and attempt count were chosen by experiments on the same 200 human-labelled pairs used to report BEq's accuracy (Table 4, with the chosen setting highlighted). The text default (n = 8) also contradicts the setting reported in Table 1 ("BEq also samples 16", K = 16 → 90.50%; K = 8 gives 90.00%). *(Sec. 3.2 p.5; Sec. 3.3 p.6; Table 4 p.16)*
3. THE HUMAN BENCHMARK IS NARROW: 200 pairs, all from ProofNet, generated by an early RA +R and o1-preview, typechecked only, with 70 positives. Sec. 3.3 says "Experts in math and formal verification", while App. A.4 says the four annotators were one formal-verification expert and three computer scientists, i.e. no mathematician is listed. Labels are by consensus, and no inter-rater agreement is reported. *(Sec. 3.3 p.6; App. A.4 p.19)*
4. POSSIBLE LEAKAGE IN RETRIEVAL, UNCLEAR: for Con-NF it is not stated whether the retrievable library excludes the 961 target theorems themselves ("961 theorems … along with a total of 1,348 formal objects"). For ProofNet, "additional objects defined beyond Mathlib 4 are retrieved in priority" is unexplained and may inject reference-derived information. Check the code before trusting the RA vs RA -R gap. *(Sec. 4.1 p.8; Sec. 4.2 p.9)*
5. NO CONTAMINATION ANALYSIS: InternLM2-Math, GPT-4o and DeepSeek-V2.5 may have seen ProofNet or Con(NF) (a 2024 library), and this is not discussed. The paper does note that Lean-Workbook's synthesis used ProofNet. *(Sec. 4.2, p.9)*
6. PROOFNET SIZE AND SPLIT NOT STATED: Table 3 percentages fit a denominator of 374 (e.g. 18.18% = 68/374, 72.99% = 273/374, 9.89% = 37/374). This is my arithmetic. Check it against the official ProofNet size. *(Table 3, p.10)*
7. THE BASELINE COMPARISON IS NOT LIKE-FOR-LIKE: ICL baselines (GPT-4o, DeepSeek) use T = 0.7 sampling with retries, while fine-tuned models use beam search. With retrieval added to ICL, DeepSeek-V2.5 gets *worse* (Table 10), so the retrieval benefit depends on the model. *(Sec. 4.2 p.8–9; Table 10 p.29)*
8. MINOR INCONSISTENCIES: the model is called "InternLM-Math-Plus-20B" in Sec. 3.2 and "InternLM2-Math-Plus-20B" elsewhere. Captions cite "Eq. 9" for Typecheck@k, but Eq. 8 is Typecheck@k and Eq. 9 is Human@1. The Sec. 5 conclusion says "Retriever-augmented", elsewhere it is "Retrieval-augmented". *(p.5, p.6, p.10)*
9. CODING DIFFICULTY: neuro-symbolic applies to the evaluation metric, not to the generator. If your scheme codes only generation, drop it and keep fine-tuning + retrieval-augmented. *(—)*
10. RELATIONSHIP TO THIS BATCH: the companion paper `reliable_eval_bench.pdf` (Poiroux et al.) builds BEq+ directly on BEq and argues it gets better recall. It also calls Con-NF "semi-synthetic". *(cross-paper)*
