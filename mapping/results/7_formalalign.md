# FormalAlign: Automated Alignment Evaluation for Autoformalization

*Jianqiao Lu, Yingjia Wan, Yinya Huang, Jing Xiong, Zhengying Liu, Zhijiang Guo* — 2024 — arXiv preprint (marked 'Work in progress')

## Bibliographic data

| Field | Value | Basis | Confidence | Location |
|---|---|---|---|---|
| Study ID | 7 | stated | high | Results file prefix (7_formalalign.md) |
| Title | FormalAlign: Automated Alignment Evaluation for Autoformalization | stated | high | Title, p.1 |
| Authors | Jianqiao Lu; Yingjia Wan; Yinya Huang; Jing Xiong; Zhengying Liu; Zhijiang Guo | stated | high | Author block, p.1 |
| Year first version | 2024 | stated | high | p.1 margin |
| Venue | ICLR 2025 (International Conference on Learning Representations) | stated | high | Page header of the ICLR 2025 version: "Published as a conference paper at ICLR 2025" |
| Venue type | conference | stated | high | Page header of the ICLR 2025 version |
| Peer review status | peer-reviewed | stated | high | Page header of the ICLR 2025 version (the extraction was made on arXiv v1; models, datasets, target system and evaluation were checked against the ICLR version) |
| arXiv ID | 2410.10135v1 | stated | high | p.1 |
| DOI | not reported | stated | high | — |

Notes:

- **Authors:** University of Hong Kong, University of Cambridge, Huawei Noah's Ark Lab, City University of Hong Kong. Zotero attachment: 'Lu et al. - 2024 - FormalAlign Automated Alignment Evaluation for Autoformalization.pdf' (item KU79A6GA).
- **Year first version:** This is arXiv v1.
- **Venue:** No conference or journal is named.
- **Peer review status:** The PDF is arXiv 2410.10135v1 with the header 'Work in progress' on every page and no venue named, so it is coded as preprint-only. Whether a later peer-reviewed version exists cannot be checked from this file; per protocol §5 (version rule) this is a researcher step (see reviewer flag 12).

## Eligibility

**Decision:** include  
**Exclusion codes:** none

**Reason:** Proposes and evaluates an AI method for judging whether an autoformalized Lean 4 statement is semantically aligned with its natural-language source; the same model is trained on and evaluated for NL → Lean 4 autoformalization (Appendix F). English. E5: in range (first version 14 Oct 2024, within Jan 2022 – search date 2026).

**Basis:** stated · **Confidence:** medium · **Location:** Abstract, p.1

> we introduce FORMALALIGN, the first automated framework designed for evaluating the alignment between natural and formal languages in autoformalization.

*Justification:* The main contribution is an evaluator of autoformalization output rather than a generator. I read the inclusion criterion ('method ... of an AI-based approach to autoformalizing mathematics') as covering this; if your scheme restricts to generation methods, treat as borderline.

## Paper type

method

**Basis:** inferred · **Confidence:** medium · **Location:** Abstract, p.1

> Evaluated across four benchmarks augmented by our proposed misalignment strategies ... Both the dataset and code can be accessed via https://github.com/rookie-joe/FormalAlign.

*Justification:* Resource flag (protocol §7.3): no. The misalignment-augmented test sets are released ('Both the dataset and code can be accessed'), but they are not named and are not listed among the contributions (Sec. 1, p.2: first automated alignment-evaluation method; combined loss; experiments). They are still recorded under datasets as introduced by this paper. 'method+resource' is defensible if unnamed released test sets are counted.

## AI strategy

- fine-tuning

**Basis:** stated · **Confidence:** high · **Location:** Abstract p.1; Sec. 3.2 p.4; Appendix C.1 p.18

> FORMALALIGN trains on both the autoformalization sequence generation task and the representational alignment between input and output, employing a dual loss

*Justification:* Full-parameter fine-tuning of Mistral-7B (and other 2.7B–7B models) with cross-entropy + contrastive loss (an InfoNCE-style loss on hidden states, trained jointly with SFT, producing a learned alignment scorer). The contrastive loss is a fine-tuning objective, so it is not coded as 'Other'. At inference the score is the average of token-level certainty and cosine similarity. GPT-4/GPT-3.5/GPT-4o are only prompted baselines (LLM-as-judge). There is no generate–check–repair loop, so neither fixed-pipeline-with-feedback nor agentic applies.

## Models used

| Name | Weights | Size |
|---|---|---|
| Mistral-7B (main FormalAlign model, fine-tuned) | not reported | 7B |
| Phi-2 (fine-tuned baseline) | not reported | 2.7B |
| LLaMA2-7B (fine-tuned baseline) | not reported | 7B |
| DeepSeekMath-Base 7B (fine-tuned baseline) | not reported | 7B |
| GPT-4 (gpt-4-1106-preview), prompted baseline | not reported | not reported |
| GPT-3.5 (gpt-3.5-turbo-0125), prompted baseline | not reported | not reported |
| GPT-4o, LLM-as-judge baseline in the human comparison | not reported | not reported |

**Basis:** stated · **Confidence:** high · **Location:** Sec. 4.3 p.6; Sec. 5.1 p.9; Appendix C.2 p.18; Appendix G p.22

> We fine-tune a Mistral-7B model (Jiang et al., 2023b) as the FORMALALIGN model

*Justification:* The paper does not label any model as open or closed and links no weights, so weights are 'not reported' per protocol §7.3.

## Feedback signals

- none

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. 3.3, p.5

> During the inference phase, the FORMALALIGN model generates an alignment evaluation score Valign for each pair of informal input NLi and formal output FLi.

*Justification:* The score is used to evaluate or select outputs, not fed back to a generator. The method is itself a learned semantic-alignment check; if you code evaluator papers by the signal they provide, it would be 'Other: learned alignment score'.

## Context handling

none

**Basis:** inferred · **Confidence:** high · **Location:** Appendix C.2, p.19

> Statement in natural language: {Informal_Input} Translate the statement in natural language to Lean: {formal_output}

*Justification:* Each informal–formal pair is scored in isolation; no library premises or retrieval.

## Formalized object

- theorem/lemma statement

**Basis:** inferred · **Confidence:** high · **Location:** Abstract p.1; Table 1 p.6

> ensuring semantic alignment between the informal and formalized statements remains challenging.

*Justification:* Alignment is evaluated on statements. The FormL4 training data also contains proofs (Appendix E), but proofs are not evaluated.

## Scope

set of independent problems

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 4.3, p.7

> Each data example consists of an aligned informal-formal pair, which is considered a positive example.

## Granularity level (derived)

- Statement

**Basis:** inferred · **Confidence:** high · **Location:** —

*Justification:* derived per protocol §7.2 from formalized_object=theorem/lemma statement and scope=set of independent problems (rule 3: theorem/lemma statement → Statement).

## Input domain

mixed

**Basis:** stated · **Confidence:** high · **Location:** Sec. 4.1, p.5

> FormL4 ... sourced from Mathlib ... MiniF2F is a benchmark containing 488 manually formalized mathematical competition statements

*Justification:* Mathlib-derived statements (FormL4, MMA) plus competition problems (miniF2F, used as out-of-domain tests).

## Input format

- natural language
- LaTeX

**Basis:** inferred · **Confidence:** medium · **Location:** Table 1 p.6; Table 13 p.23

> Prove that if x ̸= 0 , 2x = 5y , and 7y = 10z , then z/x = 7/25 .

*Justification:* Natural-language statements with inline math; the raw encoding (LaTeX vs. plain text) is not described.

## Target formal system

- Lean 4

**Basis:** stated · **Confidence:** high · **Location:** Sec. 4.1 p.5; Appendix A p.17

> FormL4, designed to assess the autoformalization capabilities of LLMs in Lean 4

## Libraries used

- Mathlib

**Basis:** stated · **Confidence:** high · **Location:** Sec. 4.1, p.5

> we conduct fine-tuning on the FormL4 (Lu et al., 2024b) and MMA (Jiang et al., 2023a) training sets, both of which are derived from Mathlib

*Justification:* Mathlib is the source of the FormL4 and MMA training data. No library premises are used at inference.

## Datasets / benchmarks

| Name | Status |
|---|---|
| FormL4 (train; Basic and Random test sets) | existing |
| MMA (train) | existing |
| miniF2F (valid and test) | existing |
| Misalignment-augmented versions of FormL4-Basic, FormL4-Random, miniF2F-Valid, miniF2F-Test (each positive pair + 21 synthetic negatives from 6 strategies) | introduced by this paper |
| 80-item human-evaluation sample from miniF2F-Test | introduced by this paper |

**Basis:** stated · **Confidence:** high · **Location:** Sec. 4.1 p.5; Sec. 4.3 p.8; Appendix G p.21

> we augment each positive example with 21 negative examples generated through carefully designed misalignment strategies outlined in Table 2.

*Justification:* FormL4 is cited as Lu et al. 2024b (same first author). Test-set sizes after augmentation are not reported. Appendix D says 20 negatives, not 21 (see reviewer_flags).

## Evaluation types

- semantic-automatic
- semantic-human

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. 4.2 p.6; Appendix G pp.21–22; Appendix F p.21

> To assess the performance of models in evaluating the alignment of informal and formal language pairs, we introduce three automated metrics

*Justification:* The object being evaluated is an evaluator. It is scored automatically against synthetic aligned/misaligned labels, and compared with 3–4 human Lean experts and GPT-4o on 80 items. Appendix F reports autoformalization performance, but its metric is not defined. No syntactic (compile) rate is reported.

## Metrics

- Alignment-Selection score (AS: picks the aligned candidate among positives + negatives)
- precision and recall of alignment detection at threshold θ = 0.7
- correctness ratio vs. ground-truth labels (human comparison)
- Fleiss' kappa
- undefined autoformalization percentage (Appendix F)
- pretrained-model loss for contamination analysis
- BLEU and BERTScore (case study only)

**Basis:** stated · **Confidence:** high · **Location:** Sec. 4.2 p.6; Appendix D p.19; Appendix G p.22; Appendix H p.23

> Alignment Selection (AS): This metric quantifies how well a model selects the aligned formal output from multiple candidates when given an informal input.

## Headline results

AS (FormalAlign vs GPT-4): FormL4-Basic 99.21 vs 88.91; FormL4-Random 85.85 vs 90.52; miniF2F-Valid 66.39 vs 64.34; miniF2F-Test 64.61 vs 68.31. Precision is much higher than GPT-4 (e.g., 93.65 vs 26.33 on Basic). Human comparison (80 miniF2F items): FormalAlign 65.00% correct, GPT-4o 47.50%, human experts 79.58% average.

**Basis:** stated · **Confidence:** high · **Location:** Abstract p.1; Table 3 p.7; Table 11 p.22

> FORMALALIGN outperforms GPT-4, achieving an Alignment-Selection Score 11.58% higher on FormL4-Basic (99.21% vs. 88.91%) and 3.19% higher on MiniF2F-Valid (66.39% vs. 64.34%).

*Justification:* The abstract's 11.58% and 3.19% are relative gains (absolute: +10.30 and +2.05 points). GPT-4 has the higher AS on FormL4-Random and miniF2F-Test.

## Human in the loop

human only in evaluation

**Basis:** stated · **Confidence:** high · **Location:** Appendix G, p.21

> provided to four human experts in Lean 4, who are tasked to independently evaluate autoformalization alignment

## Research type

validation research

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 1 contributions, p.2

> Extensive experiments on established autoformalization benchmarks demonstrate the effectiveness and robustness of FORMALALIGN.

## Research method

controlled experiment/benchmark evaluation

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 4–5, pp.5–10; Appendices D–H

> we conducted seven additional experiments

*Justification:* Baseline comparison, ablations (loss terms, score terms, base models, training data) and a small human comparison.

## Quality checklist

| Question | Answer | Basis | Confidence | Location | Justification |
|---|---|---|---|---|---|
| Q1 method clearly described | partial | inferred | medium | Appendix C.1, p.18 | Loss and score are clearly defined. But hyperparameters contradict Table 7 (batch 128, LR 5×10−6); the number of negatives is 21 vs 20; how GPT baseline 1–5 scores become AS/precision/recall is not specified; the Appendix F metric is undefined. |
| Q2 empirical evidence | yes | stated | high | Tables 3–11 | Single runs, no variance. |
| Q3 peer review status identifiable | yes | stated | high | p.1 | Identifiable as a non-peer-reviewed preprint. |

## Artifacts released

| Item | Value |
|---|---|
| Code | https://github.com/rookie-joe/FormalAlign |
| Data | https://github.com/rookie-joe/FormalAlign (same repository) |
| Models | not reported |

**Basis:** stated · **Confidence:** high · **Location:** Abstract, p.1

> Both the dataset and code can be accessed via https://github.com/rookie-joe/FormalAlign.

## Stated limitations

not reported

**Basis:** inferred · **Confidence:** medium · **Location:** whole paper

*Justification:* There is no limitations section. The only related statement is that FormalAlign (65.00%) trails human experts (79.58%) in Appendix G, which is presented as a result, not a limitation.

## Stated future work

- Scaling FormalAlign towards human-expert-level evaluation
- Further research on improving automated evaluation methods
- Investigating authentic misalignment representations through detailed misalignment-type analysis
- Using contrastive learning to develop more effective autoformalization techniques

**Basis:** stated · **Confidence:** medium · **Location:** Appendix G p.22; Appendix F p.21

> The experiment also highlights the potential for further research in improving automated evaluation methods, as well as investigating the authentic representations of potential misalignments

*Justification:* Stated only loosely in appendices; the conclusion lists none.

## Document-level relevance

none

**Basis:** inferred · **Confidence:** high

*Justification:* Independent statement pairs only.

## Candidate keywords

- automated alignment evaluation
- semantic faithfulness checking
- contrastive learning
- fine-tuned LLM evaluator
- synthetic misalignment / negative sampling
- LLM-as-judge comparison
- Lean 4
- Mathlib / FormL4
- miniF2F

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 1, p.2

> We develop a combined loss framework that simultaneously enhances a model for both autoformalization and semantic alignment.

*Justification:* Keywords chosen to describe the approach.

## Reviewer flags

1. Abstract selects favourable comparisons. The quoted gains (11.58%, 3.19%) are relative, not absolute (+10.30 and +2.05 points). The abstract omits that GPT-4 has a higher AS on FormL4-Random (90.52 vs 85.85) and miniF2F-Test (68.31 vs 64.61), and much higher recall on miniF2F. *(Abstract p.1; Table 3 p.7)*
2. Inconsistent numbers for the same model: the miniF2F-Test AS is 64.61 in Table 3 but 66.70 in Tables 4, 5 and 6 (66.70 is Table 3's miniF2F-Test precision). Table 9 swaps them again (Test 66.39, Valid 64.61). Decide which value to record; I used Table 3. *(Table 3 p.7; Tables 4–6 pp.9–10; Table 9 p.20)*
3. Contradictions in setup: 21 negatives per positive (Sec. 4.3) vs 20 (Appendix D); text hyperparameters (batch 512, LR 2e×10−6) vs Table 7 (batch 128, LR 5×10−6); 'four human experts' but Table 11 lists three (their mean is 79.58); the same results sentence names 'GPT-4' while Table 11 lists GPT-4o; Appendix F labels the cross-entropy-only baseline as 'L_CL'. *(p.8; p.19; p.18; pp.21–22)*
4. Ground-truth labels are synthetic and may be wrong (my interpretation). Some perturbations do not obviously change meaning, e.g. 'variable_new' adds an unused variable, and changing ℝ to ℚ may not change some statements. Human experts agree with the 'ground truth' only 79.58% of the time (Fleiss' κ = 0.49), which may reflect label noise as much as human error. *(Table 2 p.7; Table 11 p.22)*
5. Small and loosely specified human comparison: 80 items. GPT-4o's threshold was tuned on the same 80 items. How FormalAlign's 'alignment selection results' become binary labels is not explained. *(Appendix G, pp.21–22)*
6. In-domain advantage: FormalAlign is fine-tuned on FormL4 train, and FormL4-Basic is described as 'similar to the training data', so the 99.21% is in-domain. The certainty score alone already gives 98.98 there (Table 6); the contrastive component mainly matters on miniF2F. *(Sec. 4.1 p.5; Table 6 p.10)*
7. Weak contamination analysis: it rests on pretrained-model losses of 1.3–2.5 on miniF2F compared with a GSM8K heuristic, with no reference set of fresh problems. *(Appendix D, p.19)*
8. Undefined metric: Appendix F reports autoformalization 'performance (%)' (40.92 → 43.14) without saying what is measured (compile rate, exact match, ...). *(Appendix F, Table 10, p.21)*
9. Minor arithmetic: Fig. 1 gives (0.2474 + 0.9414)/2 = 0.5938; the correct value is 0.5944. *(Fig. 1, p.2)*
10. The benchmark FormL4 is by the same first author (Lu et al., 2024b), so the in-domain test sets are self-built. *(Sec. 4.1, p.5; references p.13)*
11. Categorization: this is an evaluator, not a generator. paper_type recoded to method under the protocol §7.3 resource rule (unnamed augmented test sets); 'method+resource' remains defensible. I coded evaluation_types as semantic-automatic + semantic-human and feedback_signals as none; you may want a separate code for 'autoformalization evaluation methods'. *(—)*
12. VERSION CHECK REQUIRED (protocol §5 version rule): the attached PDF is arXiv 2410.10135v1 ('Work in progress'), so venue = arXiv preprint and peer_review_status = preprint-only are coded from it. The researcher must check DBLP / OpenReview / publisher pages for a later peer-reviewed version; if one exists, attach that PDF, correct the Zotero record, recode venue, venue_type and peer_review_status, keep 2024 as year_first_version, and re-verify the numbers. *(p.1 header and arXiv stamp)*

## Revision log (protocol v1.1, 2026-11-24)

Each change below was re-confirmed against the attached Zotero PDF (KU79A6GA, attachment U5TZGAEL "Lu et al. - 2024 - FormalAlign Automated Alignment Evaluation for Autoformalization.pdf", arXiv 2410.10135v1, "Work in progress").

| # | Field | Old → New | Reason |
|---|---|---|---|
| 1 | Study ID | (absent) → 7 | Protocol §7.1: Study ID = numeric file prefix |
| 2 | Peer review status | not peer-reviewed (preprint) → preprint-only | §7.1 controlled value; venue kept as arXiv preprint (the attached PDF) |
| 3 | Bibliographic notes, file name | "formal_align.pdf" → actual Zotero attachment name | Grounding check #10 (contradicted metadata claim) |
| 4 | Bibliographic notes, peer review | added version-rule pointer | Protocol §5 version rule (researcher step) |
| 5 | Eligibility reason | "E5 cannot be checked because of the placeholder date range" → "E5: in range (first version 14 Oct 2024, …)" | Protocol §5/§7.3 date range; decision unchanged (include) |
| 6 | Paper type | method+resource → method | §7.3 resource flag: augmented test sets are not a named contribution (Sec. 1 p.2 contributions list); still listed under datasets |
| 7 | AI strategy | fine-tuning; Other: contrastive representation learning → fine-tuning | Cell rule: the contrastive loss is a fine-tuning objective; description moved to justification |
| 8 | Models used, weights | open (Mistral-7B, Phi-2, LLaMA2-7B, DeepSeekMath-Base 7B); closed (GPT-4, GPT-3.5, GPT-4o) → all not reported | §7.3 model openness: the PDF does not state open/closed or link weights |
| 9 | Granularity level (new) | (absent) → Statement | Derived per §7.2 from formalized_object=theorem/lemma statement and scope=set of independent problems |
| 10 | Libraries used | "Mathlib (as the source of …)" → Mathlib | Cell rule: qualifier moved to justification |
| 11 | Dataset names (all non-quote text) | MiniF2F → miniF2F | §7.3 canonical dataset names; verbatim quotes unchanged |
| 12 | Reviewer flag 3 | added "GPT-4" (text) vs GPT-4o (Table 11) inconsistency | Verification report; confirmed App. G p.22 |
| 13 | Reviewer flag 11 | added note on paper_type recoding | Follows change 6 |
| 14 | Reviewer flag 12 (new) | version-rule check | Protocol §5: researcher must check whether a peer-reviewed version exists |
| 15 | Datasets: FormL4 status (2026-11-26) | "existing (Lu et al. 2024b, same first author)" → "existing"; citation moved to justification | cell rule §7.1 |
