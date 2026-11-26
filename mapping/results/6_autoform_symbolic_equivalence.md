# Autoformalizing Mathematical Statements by Symbolic Equivalence and Semantic Consistency

*Zenan Li, Yifan Wu, Zhaoyu Li, Xinming Wei, Fan Yang, Xian Zhang, Xiaoxing Ma* — 2024 — NeurIPS 2024 (38th Conference on Neural Information Processing Systems)

## Bibliographic data

| Field | Value | Basis | Confidence | Location |
|---|---|---|---|---|
| Study ID | 6 | stated | high | Results file prefix (6_autoform_symbolic_equivalence.md) |
| Title | Autoformalizing Mathematical Statements by Symbolic Equivalence and Semantic Consistency | stated | high | Title, p.1 |
| Authors | Zenan Li; Yifan Wu; Zhaoyu Li; Xinming Wei; Fan Yang; Xian Zhang; Xiaoxing Ma | stated | high | Author block, p.1 |
| Year first version | 2024 | inferred | high | arXiv stamp, p.1 |
| Venue | NeurIPS 2024 (38th Conference on Neural Information Processing Systems) | stated | high | Footer, p.1 |
| Venue type | conference | stated | high | Footer, p.1 |
| Peer review status | peer-reviewed | inferred | high | Acknowledgment, p.10 |
| arXiv ID | 2410.20936v2 | stated | high | p.1 |
| DOI | not reported | stated | high | — |

Notes:

- **Authors:** Nanjing University, Peking University, University of Toronto, Microsoft Research Asia. The file name has no year.
- **Year first version:** This PDF is arXiv v2 ('arXiv:2410.20936v2 [cs.CL] 6 Dec 2024', p.1); the v1 date is not printed, so 2024 is inferred (v1 cannot be later than v2, and the arXiv ID prefix 2410 points to 2024).
- **Peer review status:** NeurIPS main conference, and the paper includes the NeurIPS checklist.

## Eligibility

**Decision:** include  
**Exclusion codes:** none

**Reason:** Proposes and evaluates a method for selecting the best LLM autoformalization (NL → Isabelle/HOL statement) among sampled candidates. English. E5: in range (first version 2024, within Jan 2022 – search date 2026).

**Basis:** stated · **Confidence:** high · **Location:** Abstract, p.1

> we introduce a novel framework that scores and selects the best result from k autoformalization candidates based on two complementary self-consistency methods: symbolic equivalence and semantic consistency.

## Paper type

method

**Basis:** stated · **Confidence:** high · **Location:** Sec. 1 contributions, p.3

> introducing two self-consistency methods, symbolic equivalence and semantic consistency, and three combination strategies to enhance LLM autoformalization performance

*Justification:* Existing datasets only, no new dataset, so the resource flag is no (protocol §7.3).

## AI strategy

- prompting
- neuro-symbolic

**Basis:** inferred · **Confidence:** high · **Location:** Abstract p.1; Sec. 3, pp.3–5; Sec. 4.1 p.6

> symbolic equivalence identifies the logical homogeneity among autoformalization candidates using automated theorem provers, and semantic consistency evaluates the preservation of the original meaning by informalizing the candidates

*Justification:* Prompting: 8-shot prompts at temperature 0.7, k=10 samples. Neuro-symbolic: ATPs (Isabelle tactics, Sledgehammer, Z3, CVC5) check logical equivalence between candidates, after statement standardization and bipartite variable matching. Semantic consistency back-translates each candidate with an LLM and compares BERT embeddings. Neuro-symbolic is coded because symbolic equivalence is used for candidate selection inside the generation method (protocol §7.3). The sample-then-rerank scheme (self-consistency selection over k=10 candidates) is a technique covered by these two codes, so it is not coded as 'Other'. There is no repair loop: candidates are scored and ranked once, so this is not fixed-pipeline-with-feedback (the checks select rather than regenerate) and not agentic.

## Models used

| Name | Weights | Size |
|---|---|---|
| Mistral-7B | not reported | 7B |
| Llemma-34B | not reported | 34B |
| DeepSeek-v2 | not reported | not reported |
| Codex (completion API) | not reported | not reported |
| GPT-4 (version 0710) | not reported | not reported |
| BERT (pretrained, for embeddings) | not reported | not reported |

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 4.1, p.6

> including Mistral-7B [69], Llemma-34B [45], DeepSeek-v2 [70], Codex (completion api) [22], and GPT-4 (version 0710) [71].

*Justification:* The paper only says the five models are 'proprietary and open-source' (Sec. 4.1, p.6) and does not label each one, so all weights are 'not reported' per protocol §7.3 (applied uniformly, incl. DeepSeek-v2 and BERT). Related hints, not used for coding: Codex and GPT-4 'do not provide access to log-probability' (Sec. 4.1 Baseline, p.7). Sizes 7B and 34B come from the model names. The model used for informalization is not explicitly named (presumably the same LLM).

## Feedback signals

- semantic equivalence check
- back-translation consistency

**Basis:** stated · **Confidence:** high · **Location:** Sec. 3.1–3.2, pp.4–5

> An autoformalization result is accurate if it can be re-informalized to a version consistent with the original statement in natural language.

*Justification:* The back-translation is an informalization of each candidate. Both signals are used to rank and select candidates, not to regenerate them. The equivalence check compares candidates with each other, not with a reference.

## Context handling

none

**Basis:** inferred · **Confidence:** high · **Location:** Appendix F, Prompt 1, p.17

> As a mathematician familiar with Isabelle, your task is to translate the natural language problem into an Isabelle language version.

*Justification:* Each problem is formalized in isolation with fixed 8-shot examples. The authors list the lack of library knowledge as a limitation and suggest retrieval as a remedy (Appendix B).

## Formalized object

- theorem/lemma statement

**Basis:** stated · **Confidence:** high · **Location:** Title; Sec. 2, p.3; Fig. 1, p.2

> A stream of research focuses on autoformalizing mathematical statements

*Justification:* Problem statements (including the stated answer) are turned into Isabelle theorem statements; proofs are not formalized.

## Scope

set of independent problems

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 4.1, p.6

> We randomly select a subset of 400 problems from the dataset to serve as our benchmark.

## Granularity level (derived)

- Statement

**Basis:** inferred · **Confidence:** high · **Location:** —

*Justification:* derived per protocol §7.2 from formalized_object=theorem/lemma statement and scope=set of independent problems (rule 3: theorem/lemma statement → Statement).

## Input domain

competition math

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 4.1, p.6

> It contains 488 Olympiad-level mathematical problems, each equipped with a formal statement as an oracle in Isabelle and Lean.

*Justification:* MATH (competition-style high-school problems across 7 categories, difficulty levels 1–5) and miniF2F (Olympiad-level).

## Input format

- natural language
- LaTeX

**Basis:** inferred · **Confidence:** high · **Location:** Fig. 1, p.2; Appendix E examples

> Natural language version: "Find the product of 0.\\overline{6} and 6. The answer is 4."

*Justification:* Problem text with inline LaTeX, and for MATH the final answer appended.

## Target formal system

- Isabelle/HOL

**Basis:** stated · **Confidence:** high · **Location:** Sec. 4.1 Implementation, p.7

> the equivalence checker integrates 12 tactics ... provided in Isabelle/HOL [74], as well as two SMT solvers Z3 [29] and CVC5 [30].

*Justification:* Lean 4 is named as future work.

## Libraries used

not reported

**Basis:** inferred · **Confidence:** low · **Location:** Appendix B, p.15

> LLMs lack the knowledge of formal library.

*Justification:* No imports or library setup are described; the examples use HOL constants (powr, dvd, real), which implies the Isabelle/HOL standard library.

## Datasets / benchmarks

| Name | Status |
|---|---|
| MATH (random subset of 400 problems) | existing |
| miniF2F (488 problems, Isabelle oracle statements) | existing |

**Basis:** stated · **Confidence:** high · **Location:** Sec. 4.1, p.6

> We evaluate the proposed methods on the MATH [23] and miniF2F [25] datasets

*Justification:* The paper does not say whether all 488 miniF2F problems (valid + test) were evaluated or only one split.

## Evaluation types

- semantic-human
- semantic-automatic

**Basis:** stated · **Confidence:** high · **Location:** Sec. 4.1 Metric, pp.6–7

> the MATH dataset does not contain aligned formal statements, we manually check each formalization result. For the miniF2F dataset, the correctness is automatically derived by checking the symbolic equivalence

*Justification:* MATH: manual correctness check by humans. miniF2F: ATP-proved equivalence with the oracle. Syntactic validity is not reported as a separate metric.

## Metrics

- n@k accuracy (n = 1, 2, 3; k = 10)
- pass@k curves (k up to ~10+)
- average labeling cost σ and relative labeling efficiency E = 1 − σ/σ̃

**Basis:** stated · **Confidence:** high · **Location:** Sec. 4.1 p.6; RQ3 p.8; Fig. 2 p.2

> We use the unbiased n@k accuracy (with k generations) for performance evaluation

## Headline results

1@k with k=10, GPT-4: MATH baseline 37.5 → SymEq 42.0 → log-comb 45.3; miniF2F 32.9 → 41.1 → 43.6. Best MATH 1@k: Codex SymEq 46.1, log-comb 49.4. Gains of +7.8 (MATH) and +10.7 (miniF2F) for GPT-4 over the baseline. Relative labeling efficiency of log-comb: 8.4–21.9%.

**Basis:** stated · **Confidence:** high · **Location:** Table 1 p.7; Fig. 5 p.8; Table 3 p.9; Sec. 1 p.2

> our combination strategy can achieve final improvements up to 7.8% and 10.7% using GPT-4 compared with the baseline approaches.

*Justification:* I checked +7.8 = 45.3 − 37.5 and +10.7 = 43.6 − 32.9.

## Human in the loop

human only in evaluation

**Basis:** stated · **Confidence:** high · **Location:** Sec. 4.1 Metric, p.7

> we manually check each formalization result.

*Justification:* The method is fully automatic; humans label correctness on MATH.

## Research type

validation research

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 4, p.6

> we conduct a series of experiments to answer the following four research questions

*Justification:* Novel technique evaluated on benchmarks.

## Research method

controlled experiment/benchmark evaluation

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 4, p.6

> RQ1: Efficacy – Compared with baselines and alternatives, do our proposed methods ... achieve better autoformalization performance?

*Justification:* Comparison against a baseline and two alternatives, plus ablations (combination strategies, α sweep, ATP strength).

## Quality checklist

| Question | Answer | Basis | Confidence | Location | Justification |
|---|---|---|---|---|---|
| Q1 method clearly described | yes | inferred | medium | Sec. 3 / Algorithm 1, pp.5–6; Appendix F | Algorithm, ATP configuration, prompts and sampling settings are given. Gaps: which model does informalization, which BERT variant, the 8 few-shot examples are referenced but not printed in this PDF, and the human labeling protocol for MATH. |
| Q2 empirical evidence | yes | stated | high | Tables 1–4, Figs. 4–6 | No statistical significance (the checklist answers 'No'). |
| Q3 peer review status identifiable | yes | stated | high | p.1 | — |

## Artifacts released

| Item | Value |
|---|---|
| Code | https://github.com/Miracle-Messi/Isa-AutoFormal |
| Data | https://github.com/Miracle-Messi/Isa-AutoFormal (same repository) |
| Models | not applicable |

**Basis:** stated · **Confidence:** medium · **Location:** Abstract, p.1

> The data and code are available at https://github.com/Miracle-Messi/Isa-AutoFormal

*Justification:* The NeurIPS checklist Q13 says 'The paper does not release new assets up to now', which conflicts with the abstract; checklist Q5 (p.25) answers '[Yes] We provide the code for our data generation framework, as well as a small part of the generated data, in the supplementary material', which partly reconciles the two (see reviewer_flags).

## Stated limitations

- LLMs lack knowledge of the formal library (non-existent or unknown definitions)
- Autoformalization is more than translation; it requires reasoning and modeling
- ATPs are too weak: they fail to prove some trivial equivalences (e.g., powr vs ^, log vs ln, type inference of numerals)
- Embeddings may miss small but crucial notational differences
- Evaluation still needs humans (formalizations can be equivalent yet oversimplified)
- No statistical significance because of evaluation cost

**Basis:** stated · **Confidence:** high · **Location:** Appendix B, p.15; Appendix E, pp.16–22; NeurIPS checklist Q7, p.25

> ATPs are not strong enough for automation.

## Stated future work

- Support other provers such as Lean 4
- Integrate stronger or fine-tuned LLMs (e.g., ProofGPT, MMA)
- Use the framework to synthesize higher-quality aligned informal–formal datasets
- Advanced retrieval mechanisms or more translation pairs with fine-tuning for library knowledge

**Basis:** stated · **Confidence:** high · **Location:** Sec. 5, p.9; Appendix B, p.15

> Extending the framework to support additional theorem provers, such as Lean 4

## Document-level relevance

Low. Problems are independent competition statements. Indirectly relevant: (1) ATP-based equivalence checking between candidate formalizations could support consistency checks across items. (2) The authors identify missing library knowledge as a key failure mode, which matters more for interdependent content.

**Basis:** inferred · **Confidence:** medium · **Location:** Appendix B, p.15

> the LLMs may still not generate one correct formalization for some problems due to not knowing the existing functions or definitions in formal library

*Justification:* The paper does not address document-level formalization; this relevance is my interpretation.

## Candidate keywords

- self-consistency
- candidate reranking
- symbolic equivalence (ATP/SMT)
- back-translation / informalization
- embedding similarity
- Isabelle/HOL
- competition math
- n@k / pass@k
- labeling efficiency

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 1, p.2

> we propose a novel framework that establishes the self-consistency of autoformalization from two innovative and complementary dimensions: symbolic equivalence and semantic consistency.

*Justification:* Keywords chosen to describe the approach.

## Reviewer flags

1. Evaluation may favour the method: on miniF2F, a candidate counts as correct only if ATPs prove it equivalent to the oracle, and SymEq selects candidates using the same ATP equivalence machinery. Candidates whose equivalences are ATP-provable are favoured by both selection and scoring. This is my interpretation, but it may explain why SymEq's gains are larger on miniF2F. *(Sec. 4.1 Metric, p.7)*
2. Hyperparameter chosen on test data: the paper says α 'can be tuned based on the validation set', but α=0.5 is fixed from the α-sweep on the MATH evaluation results (Fig. 4). No separate validation set is described. *(Sec. 3.3 p.5; Sec. 4.2 RQ2 p.8)*
3. The abstract's '0.22–1.35x relative improvements' could not be traced to specific table/figure pairs. For example, Mistral miniF2F log-comb vs baseline gives (18.0 − 7.5)/7.5 = 1.40, which exceeds the stated upper bound. Please check which comparisons the range refers to. *(Abstract p.1; Table 1 p.7; Fig. 5 p.8)*
4. Possible figure/table mismatch in Fig. 5. On miniF2F, where all 15 bar labels can be read, the 'SemCo' bars (7.5, 20.5, 27.6, 29.7, 34.8) do not match Table 1's SemCo 1@k (8.8, 27.2, 27.6, 33.2, 34.9); several match other columns (Cluster/Naïve). The 'SymEq' bar for Llemma (31.2) also differs from Table 1 (32.0). On MATH, Llemma 35.4 and Codex 42.6 match Table 1's Cluster rather than SemCo (36.5, 44.9). I could not reliably read the MATH Mistral log-comb label, so I cannot check the text's '22.6%' improvement. Readings come from text extraction; please verify them visually. *(Fig. 5 p.8 vs Table 1 p.7; Sec. 4.2 p.8)*
5. The claim that 'SymEq demonstrates superior performance on all cases' is slightly overstated: SemCo beats or ties SymEq for some n>1 (e.g., MATH Mistral 3@k 38.8 vs 37.9; GPT-4 3@k tie at 54.5; Llemma 2@k tie at 46.1). *(Sec. 4.2 RQ1 and Table 1, p.7)*
6. Human labeling on MATH is not described (who, how many annotators, agreement), and the authors themselves show an expert mislabeling (Example 6). Labels are 'incorrect' for some miniF2F oracles too (Examples 7–8). *(Sec. 4.1 p.7; Appendix E pp.17–20)*
7. Inconsistent baseline: log-probability ranking for open models, but prompting the model to rank for Codex and GPT-4. Baseline strength therefore differs by model. *(Sec. 4.1 Baseline, p.7)*
8. Contamination: MATH and miniF2F (including the Isabelle oracle statements) are public; this is not discussed. *(Sec. 4.1, p.6)*
9. Artifact inconsistency: the abstract gives a GitHub link, while the NeurIPS checklist says 'We will public the code' (Q4) and 'The paper does not release new assets up to now' (Q13). Checklist Q5 partly reconciles this: code and 'a small part of the generated data' are provided in the supplementary material. *(Abstract p.1; Checklist Q4, Q5, Q13, pp.24, 25, 28)*
10. Small single runs: k=10 at temperature 0.7, no repeated sampling or error bars (checklist Q7 'No'). MATH category and difficulty subsets have 32–111 problems. *(Tables 2, 4; Checklist Q7)*
11. Categorization: coded as prompting + neuro-symbolic (symbolic equivalence used for candidate selection; reranking is not coded separately). The ATP and back-translation checks select among candidates rather than feed back into regeneration, so I did not code fixed-pipeline-with-feedback. *(—)*

## Revision log (protocol v1.1, 2026-11-24)

Each change below was re-confirmed against the attached Zotero PDF (MAFKXCH6, attachment "Li et al. - Autoformalizing Mathematical Statements by Symbolic Equivalence and Semantic Consistency.pdf").

| # | Field | Old → New | Reason |
|---|---|---|---|
| 1 | Study ID | (absent) → 6 | Protocol §7.1: Study ID = numeric file prefix |
| 2 | Year first version, basis | stated → inferred | PDF is arXiv v2 (6 Dec 2024); v1 date not printed (verification report) |
| 3 | Eligibility reason | "E5 cannot be checked because of the placeholder date range" → "E5: in range (first version 2024, within Jan 2022 – search date 2026)" | Protocol §5/§7.3 date range; decision unchanged (include) |
| 4 | Paper type justification | added resource flag = no | Protocol §7.3 resource flag; value method unchanged |
| 5 | AI strategy | prompting; neuro-symbolic; Other: sample-then-rerank → prompting; neuro-symbolic | Cell rule §7.1: reranking is a technique covered by the existing codes; neuro-symbolic kept since symbolic equivalence selects candidates (§7.3) |
| 6 | Models used, weights | Mistral-7B, Llemma-34B, BERT open; Codex, GPT-4 closed; DeepSeek-v2 not reported → all not reported | §7.3 model openness: the PDF only says "proprietary and open-source" collectively (Sec. 4.1 p.6); fixes the inconsistent DeepSeek-v2 coding |
| 7 | Libraries used | "not reported (Isabelle/HOL standard library implied)" → not reported | Cell rule: qualifier moved to justification |
| 8 | Granularity level (new) | (absent) → Statement | Derived per §7.2 from formalized_object=theorem/lemma statement and scope=set of independent problems |
| 9 | Artifacts justification | added checklist Q5 (p.25) | Verification report: Q5 partly reconciles abstract URL vs Q4/Q13; confirmed in PDF |
| 10 | Reviewer flag 9 | added Q5 citation | Same as 9 |
| 11 | Reviewer flag 11 | updated to the recoded AI strategy | Follows change 5 |
| 12 | Feedback signals (2026-11-26) | "back-translation (informalization) consistency" → "back-translation consistency"; qualifier moved to justification | cell rule §7.1 |
