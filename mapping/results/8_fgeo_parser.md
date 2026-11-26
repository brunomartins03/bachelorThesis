# FGeo-Parser: Autoformalization and Solution of Plane Geometric Problems

*Na Zhu, Xiaokai Zhang, Qike Huang, Fangzhen Zhu, Zhenbing Zeng, Tuo Leng* — 2024 — Symmetry (MDPI), 2025, vol. 17, article 8

## Bibliographic data

| Field | Value | Basis | Confidence | Location |
|---|---|---|---|---|
| Study ID | 8 | stated | high | Results file prefix (8_fgeo_parser.md) |
| Title | FGeo-Parser: Autoformalization and Solution of Plane Geometric Problems | stated | high | Title, p.1 |
| Authors | Na Zhu; Xiaokai Zhang; Qike Huang; Fangzhen Zhu; Zhenbing Zeng; Tuo Leng | stated | high | Author block, p.1 |
| Year first version | 2024 | stated | medium | p.1 sidebar |
| Venue | Symmetry (MDPI), 2025, vol. 17, article 8 | stated | high | p.1 |
| Venue type | journal | stated | high | p.1 |
| Peer review status | peer-reviewed | inferred | high | p.1 sidebar; Acknowledgments p.14 |
| arXiv ID | not reported | stated | high | — |
| DOI | 10.3390/sym17010008 | stated | high | p.1 |

Notes:

- **Authors:** All at Shanghai University. Zotero attachment: 'Zhu et al. - 2024 - FGeo-Parser Autoformalization and Solution of Plane Geometric Problems.pdf' (item BJNSHIPS).
- **Year first version:** Published online 24 December 2024 but cited as 'Symmetry 2025, 17, 8'; 2024 (first public version) is recorded. Both dates are inside the protocol range, so E5 is unaffected. No preprint is mentioned.
- **Peer review status:** Received/revised/accepted dates and reviewer acknowledgment.

## Eligibility

**Decision:** include  
**Exclusion codes:** none

**Reason:** Proposes and evaluates neural parsers that convert plane-geometry problem text and diagrams into the formal language (CDL) of the FormalGeo system, plus a re-annotated dataset. English. E5: in range (published 24 Dec 2024, issue 2025; both within Jan 2022 – search date 2026).

**Basis:** stated · **Confidence:** medium · **Location:** Abstract, p.1

> we propose an enhanced geometric problem parsing method called FGeo-Parser, which converts problem diagrams and text into the formal language of the FormalGeo.

*Justification:* The target is a domain-specific geometry formal language, not a general proof assistant, and the input includes diagrams. It still fits 'informal → formal' (the authors call it autoformalization), but check that your scope accepts domain-specific formal systems.

## Paper type

method+resource

**Basis:** stated · **Confidence:** high · **Location:** Sec. 1 contributions, p.3

> We enhanced the FormalGeo7K dataset to create FormalGeo7K-v2 ... We built FGeo-Parser, an automatic parser for geometric problems

*Justification:* Resource flag (protocol §7.3): yes, FormalGeo7K-v2 is a named dataset contribution. Method: the BLIP/T5 parsers. The pipeline also contains a rule-based solution generator (Sec. 4.3), which is not AI-based (see formalized object).

## AI strategy

- fine-tuning

**Basis:** stated · **Confidence:** high · **Location:** Abstract p.1; Sec. 4.1–4.2, pp.8–9

> diagram parser leverages the BLIP to generate the construction CDL and image CDL, while text parser employs the T5 to produce the text CDL and goal CDL

*Justification:* Pretrained BLIP and T5 are fine-tuned with cross-entropy loss; they are pretrained models, not trained from scratch, so pre-LLM neural is not coded. Multimodal vision-language parsing (diagram image → formal language with BLIP) is an input property, recorded under input format, not as a strategy. An unnamed LLM rewrites problem text for training-data augmentation only. The downstream solver (FGPS + HyperGNet theorem predictor) is neuro-symbolic, but it solves problems after formalization, so I did not code neuro-symbolic for the autoformalization method. No feedback loop and no agentic behaviour.

## Models used

| Name | Weights | Size |
|---|---|---|
| BLIP-14M with ViT-B (diagram parser) | not reported | not reported |
| BLIP-129M with ViT-B (diagram parser) | not reported | not reported |
| BLIP-129M with ViT-L (best diagram parser) | not reported | not reported |
| T5-base (text parser) | not reported | 220M |
| T5-large (mentioned only; no results reported) | not reported | 770M |
| ResNet-LSTM (baseline diagram parser) | not reported | not reported |
| Unnamed LLM used to rewrite problem text for augmentation | not reported | not reported |
| HyperGNet (downstream theorem predictor, same group) | not reported | not reported |

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 5.2, pp.10–11; Sec. 4.2 p.9; Sec. 5.3 p.11

> The T5-base model has 220 million parameters, while the T5-large model has 770 million parameters.

*Justification:* Open/closed is not labeled in the paper and no weights are linked, so weights are 'not reported' per protocol §7.3. Parameter counts are not given for BLIP; ViT-B has 12 Transformer blocks and ViT-L 24 (Sec. 5.2, p.11). BLIP-14M/129M are described as 'pre-trained on 14 million diagrams' / '129 million diagrams' (p.10) but as pre-trained on 'images' on p.11 (inconsistent in the paper). Baselines NGS and DFE-GPS ('a 9B-parameter LLM') come from other papers.

## Feedback signals

- none

**Basis:** inferred · **Confidence:** medium · **Location:** Algorithm 1, p.10

> Conduct a syntax check on all cdl and add it into parsed_cdl.

*Justification:* A final syntax check filters the parsed CDL, but nothing is regenerated or repaired. FGPS solving is used for evaluation, not as feedback to the parser.

## Context handling

none

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 1, p.3

> Starting with problem diagrams and text as input, the diagram parser outputs the construction CDL and image CDL, while the text parser outputs the text CDL and goal CDL.

*Justification:* Each problem is parsed independently; the formal system's fixed predicate set is the only shared context.

## Formalized object

- expression/formula
- Other: geometry problem specification

**Basis:** stated · **Confidence:** high · **Location:** Sec. 1 p.3; Sec. 3.1 p.6

> Together, these components form a geometric problem represented in formal language.

*Justification:* The parser outputs a geometry problem specification (construction, image, text and goal CDL: premises plus goal) derived from text and diagram. Each CDL sub-statement is an atomic predicate formula (e.g. 'Equal(MeasureOfAngle(CFD),48)', 'Collinear(AFE)', Fig. 2 p.6), and match accuracy is scored per sub-statement, so expression/formula is coded. The specification as a whole fits no category ('theorem/lemma statement' is the closest, but most problems ask for a value), so it stays 'Other'. Solutions (theorem sequences) are produced by the downstream solver, not by the parser. The pipeline also includes a rule-based solution generator ('deformalizer', Sec. 4.3 p.9) that turns the FGPS solution hypertree into a human-like natural-language solution (reverse formalization, formal → informal); it is not AI-based and is not part of the autoformalization.

## Scope

set of independent problems

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 5.1, p.10

> The FormalGeo7K dataset was divided into 4700 training samples, 1050 validation samples, and 1050 test samples.

## Granularity level (derived)

- Expression
- Other

**Basis:** inferred · **Confidence:** medium · **Location:** —

*Justification:* derived per protocol §7.2 from formalized_object=expression/formula, Other: geometry problem specification and scope=set of independent problems (rule 3: expression/formula → Expression, Other → Other).

## Input domain

textbook/undergraduate

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 3.1, p.5

> These problems are exercises drawn from popular textbooks from grades 6 to 12

*Justification:* School-level (grades 6–12) textbook plane geometry; there is no exact category for secondary-school material, so 'Other: school-level' would also be defensible.

## Input format

- natural language
- Other: diagram image

**Basis:** stated · **Confidence:** high · **Location:** Sec. 1 p.2; Sec. 5.1 p.10

> We also used GeoGebra to recreate the geometric problem diagrams, exporting them in both PNG and GGB formats.

*Justification:* Diagrams are PNG images redrawn in GeoGebra. The dataset has English and Chinese texts; which language(s) the experiments use is not stated.

## Target formal system

- Other: FormalGeo CDL

**Basis:** stated · **Confidence:** high · **Location:** Abstract p.1; Sec. 3.1 p.6

> converts problem diagrams and text into the formal language of the FormalGeo.

*Justification:* CDL is the conditional declaration language of the FormalGeo Plane Geometry System (FGPS), a domain-specific formal system, not a general proof assistant.

## Libraries used

- Other: FormalGeo formal system definitions

**Basis:** stated · **Confidence:** high · **Location:** Sec. 3.1, p.6

> FormalGeo [45], which includes 88 predicates and 196 geometric theorems, all in machine-readable form.

*Justification:* FormalGeo contains 88 predicates and 196 geometric theorems. No general proof-assistant library.

## Datasets / benchmarks

| Name | Status |
|---|---|
| FormalGeo7K-v2 (7,000 problems; re-annotated text, GeoGebra diagrams, CDL, theorem sequences) | introduced by this paper |
| FormalGeo7K | existing |
| Geometry3K (2,848 problems) and GeoQA+ (4,152 problems), as sources | existing |

**Basis:** stated · **Confidence:** high · **Location:** Abstract p.1; Sec. 3.1–3.2, pp.5–7

> we re-annotated problem diagrams and text based on the FormalGeo7K dataset.

*Justification:* FormalGeo7K is prior work by the same group. The experiments section calls the dataset 'FormalGeo7K' throughout; I assume this means v2.

## Evaluation types

- semantic-automatic
- downstream

**Basis:** stated · **Confidence:** high · **Location:** Sec. 5.1 Evaluation Metrics, p.10

> The first level uses three metrics to assess the quality of the generated formal geometry language: BLEU-4 [58], match accuracy, and perfect accuracy. At the second level, the parsed CDL is input into the FGPS

*Justification:* BLEU-4 and match/perfect accuracy are reference-based. A sub-statement counts as correct if it conforms to the FGPS principles, i.e. matching modulo equivalent representations. Downstream metric: problem-solving accuracy with FGPS + HyperGNet. No human evaluation and no separate syntactic-validity rate.

## Metrics

- BLEU-4
- match accuracy (share of correct CDL sub-statements)
- perfect accuracy (share of problems with all sub-statements correct)
- problem-solving accuracy

**Basis:** stated · **Confidence:** high · **Location:** Sec. 5.2, p.11

> Match accuracy represents the ratio of correct sub-statements to the total number of sub-statements

## Headline results

Best parser (BLIP ViT-L-129M + T5-base) on the 1,050-problem test set: BLEU-4 90.40, match 91.51%, perfect 56.47%. End-to-end solving with FGPS + HyperGNet: 63.45%, versus 85.53% with ground-truth CDL; baselines NGS 30.49% and DFE-GPS 64.76%.

**Basis:** stated · **Confidence:** high · **Location:** Abstract p.1; Tables 1–2, pp.11–12

> The formalization experiments on the new dataset achieved a match accuracy of 91.51% and a perfect accuracy of 56.47%, while the combination with the theorem predictor achieved a problem-solving accuracy of 63.45%.

*Justification:* DFE-GPS is slightly better than FGeo-Parser end-to-end, but was evaluated with GPT-4o-mini (stated).

## Human in the loop

fully automatic

**Basis:** stated · **Confidence:** high · **Location:** Sec. 5.1, p.10

> combined with HyperGNet [59] to solve the problems in a fully automated process without human intervention.

*Justification:* Humans only annotate the dataset.

## Research type

validation research

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 1 contributions, p.4

> We conducted comparative and ablation experiments on the FormalGeo7K-v2 dataset for two tasks

## Research method

controlled experiment/benchmark evaluation

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 5.1, p.10

> we performed two types of comparative experiments: Geometry Formal Language Parsing and FormalGeo System Problem-Solving.

*Justification:* Plus four ablations (per-CDL type, difficulty level, augmentation, image size).

## Quality checklist

| Question | Answer | Basis | Confidence | Location | Justification |
|---|---|---|---|---|---|
| Q1 method clearly described | partial | inferred | medium | Sec. 4.1, p.9 | Architecture and training settings are given. Not specified: the rewriting LLM; input language; how diagram and text results are 'merged' before scoring; the role of the validation set in fine-tuning; the train-set size (4,700 vs 4,900). |
| Q2 empirical evidence | yes | stated | high | Tables 1–5, Fig. 5 | Single runs, no variance. |
| Q3 peer review status identifiable | yes | stated | high | p.1 | — |

## Artifacts released

| Item | Value |
|---|---|
| Code | https://github.com/RuRuo0/GeoParser |
| Data | not reported |
| Models | not reported |

**Basis:** stated · **Confidence:** medium · **Location:** Data Availability Statement, p.14

> The project is available at https://github.com/RuRuo0/GeoParser (accessed on 18 December 2024).

*Justification:* The statement says 'project', without saying whether data and trained models are included; the data may be in the same repository, but the paper does not say so.

## Stated limitations

- Constrained to generating the FGPS-specific formal language
- Solving requires all premise conditions to be generated accurately
- Parses medium- and lower-difficulty problems; much room for improvement on challenging ones
- Diagram parsing (cross-modal) is much harder than text parsing
- Few challenging problems in the dataset; small samples at high difficulty cause oscillating accuracy

**Basis:** stated · **Confidence:** high · **Location:** Sec. 5.4, pp.12–14; Sec. 5.2, p.11

> FGeo-Parser effectively supports FGPS in achieving fully automated problem-solving, yet it is constrained by the requirement to generate formal language specific to FGPS.

## Stated future work

- Improve formalization precision, especially for complex geometric problems
- Develop new formal systems for higher-difficulty geometry problems

**Basis:** stated · **Confidence:** high · **Location:** Sec. 5.4 p.14; Sec. 6 p.14

> we plan to develop new formal systems to respond more flexibly to geometric problems of higher difficulty.

## Document-level relevance

none

**Basis:** inferred · **Confidence:** high

*Justification:* Independent school-level problems.

## Candidate keywords

- geometry autoformalization
- multimodal diagram parsing
- vision-language model (BLIP)
- T5 seq2seq
- fine-tuning
- FormalGeo / CDL
- data augmentation (rule-based + LLM rewriting)
- downstream neuro-symbolic solving
- FormalGeo7K

**Basis:** inferred · **Confidence:** high · **Location:** Keywords, p.1

> Keywords: geometric problem autoformalization; geometry problem-solving; FormalGeo7K dataset; cross-modal

*Justification:* Keywords chosen to describe the approach.

## Reviewer flags

1. The text inputs are partly derived from the gold formalization: problem text was regenerated by 'a rule-based method to deformalize the text CDL and goal CDL back into problem text' and then reviewed. The text parser (96–97% match) may therefore be learning to invert templates rather than handle free-form text. Diagrams were also redrawn in GeoGebra from annotations. Whether test texts are template-generated is not stated. *(Sec. 3.2, pp.6–7)*
2. Apparent inconsistency: the overall perfect accuracy (56.47%) exceeds the diagram parser's own Cons+Image perfect accuracy (40.10%). Requiring all sub-statements to be correct should make the overall figure ≤ 40.10%. The paper says diagram and text results were 'merged' because image CDL and text CDL overlap, but does not explain how. Ask how a problem counts as 'perfect'. *(Sec. 5.2 p.11; Table 1 p.11; Table 3 p.12)*
3. Split and augmentation counts conflict: a 0.7/0.15/0.15 split of 7,000 gives 4,900/1,050/1,050, but Sec. 5.1 says 4,700 training samples. The training set is said to 'double' (two variations per problem), yet it reaches 14,700 (= 3 × 4,900) and Table 4 calls the data 'augmented threefold'. *(Sec. 1 p.2; Sec. 3.3 p.7; Sec. 5.1 p.10; Sec. 5.4 p.13)*
4. Possible use of the validation set for training: 'We fine-tuned the pre-trained models using the online augmented dataset and the validation set' and 'fine-tuned them with the validation set'. The role of validation data is unclear. *(Sec. 4.1 p.9; Sec. 5.2 p.11)*
5. Evaluation is reference-matching plus downstream solving only. There is no human check of formalization faithfulness and no syntactic-validity rate (Algorithm 1's syntax check is not reported). *(Sec. 5.1–5.2, pp.10–11)*
6. Ablation gains in the text do not match the tables: Table 4 gives +3.03 match / +7.43 perfect, while the text says '2.9%' and 'about 7.2%'. Table 5 gives +15.33 perfect vs 'approximately 15.1%'. Minor, but it suggests the text was written against different numbers. *(Sec. 5.4, Tables 4–5, p.13)*
7. Self-contained ecosystem: dataset (FormalGeo7K), formal system (FormalGeo/FGPS), solver (HyperGNet) and the strongest baseline (DFE-GPS, ref. 57) all come from the same group. No external benchmark is used, and the DFE-GPS comparison uses a different (GPT-4o-mini) evaluation. *(Sec. 5.3, pp.11–12; refs 16, 17, 57, 59)*
8. T5-large is introduced but not reported in Table 1. All reported configurations use T5-base. *(Sec. 5.2, p.11; Table 1)*
9. Dates: online publication is 24 Dec 2024, but the citation says 2025. Both are inside the protocol E5 range (Jan 2022 – 2026), so eligibility is unaffected; only the RQ3 year (2024 recorded) depends on the choice. *(p.1)*
10. Scope fit: the target is a domain-specific geometry language and the input is multimodal (diagram + text). Cross-reference: Study 5 (LeanEuclid) is cited here as ref. 42. *(Sec. 2.2, p.5)*
11. Pipeline component not covered by the coded fields: a rule-based solution generator ('deformalizer') converts the FGPS solution hypertree into a human-like natural-language solution, which the abstract presents as 'reverse formalization'. It is informalization, not AI-based, and is not evaluated separately. *(Abstract p.1; Sec. 4.3, p.9)*

## Revision log (protocol v1.1, 2026-11-24)

Each change below was re-confirmed against the attached Zotero PDF (BJNSHIPS, attachment "Zhu et al. - 2024 - FGeo-Parser Autoformalization and Solution of Plane Geometric Problems.pdf").

| # | Field | Old → New | Reason |
|---|---|---|---|
| 1 | Study ID | (absent) → 8 | Protocol §7.1: Study ID = numeric file prefix |
| 2 | Bibliographic notes, file name | "fgeo-parser.pdf" → actual Zotero attachment name | Metadata accuracy (same issue as Study 7) |
| 3 | Bibliographic notes, year | "depends on your E5 rule" → both dates in range; 2024 recorded | Protocol §5 date range |
| 4 | Eligibility reason | "E5 cannot be checked because of the placeholder date range" → "E5: in range (published 24 Dec 2024, issue 2025 …)" | Protocol §5/§7.3; decision unchanged (include) |
| 5 | Paper type justification | added resource flag = yes (FormalGeo7K-v2) and note on the rule-based solution generator | §7.3 resource flag; value method+resource unchanged |
| 6 | AI strategy | fine-tuning; Other: multimodal vision-language parsing → fine-tuning | Cell rule: multimodality is an input property (kept in input format) |
| 7 | Models used, weights | open (inferred) for BLIP ×3, T5-base, T5-large → not reported | §7.3 model openness: not stated, no weights linked |
| 8 | Models used, names/sizes | "pretrained on 14M/129M images", "not reported (ViT-B: 12 blocks)" → BLIP-14M/129M names, size "not reported"; block counts and the diagrams/images inconsistency (p.10 vs p.11) moved to justification | Cell rule; verification report item confirmed |
| 9 | Formalized object | Other: geometry problem specification (…) → expression/formula; Other: geometry problem specification | CDL sub-statements are predicate formulas scored individually (Fig. 2 p.6; Sec. 5.2); qualifiers moved to justification |
| 10 | Formalized object justification | added the rule-based solution generator / deformalizer (Sec. 4.3 p.9) | Verification report: missing item, confirmed in PDF |
| 11 | Granularity level (new) | (absent) → Expression; Other | Derived per §7.2 from formalized_object=expression/formula, Other and scope=set of independent problems |
| 12 | Input format | Other: diagram image (PNG, redrawn in GeoGebra) → Other: diagram image | Cell rule: qualifier moved to justification |
| 13 | Target formal system | Other: FormalGeo CDL (conditional declaration language …) → Other: FormalGeo CDL | Cell rule: expansion moved to justification |
| 14 | Libraries used | Other: FormalGeo formal system definitions (88 predicates, 196 theorems) → Other: FormalGeo formal system definitions | Cell rule: counts moved to justification |
| 15 | Artifacts released, data | "not stated separately (possibly in the same project repository)" → not reported | Cell rule; speculation moved to justification |
| 16 | Reviewer flag 9 | E5 date-rule question → softened (both dates in range; affects only RQ3 year) | Protocol §5 range makes the E5 question moot |
| 17 | Reviewer flag 10 | "Paper 5 … closest comparison" → "Cross-reference: Study 5 (LeanEuclid) is cited here as ref. 42" | §7.3 cross-reference rule; no claims about other papers |
| 18 | Reviewer flag 11 (new) | rule-based solution generator (informalization component) | Verification report missing item |
| 19 | Datasets: FormalGeo7K status (2026-11-26) | "existing (prior work by the same group)" → "existing"; qualifier moved to justification | cell rule §7.1 |
