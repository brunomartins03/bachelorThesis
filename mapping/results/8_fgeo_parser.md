# FGeo-Parser: Autoformalization and Solution of Plane Geometric Problems

*Na Zhu, Xiaokai Zhang, Qike Huang, Fangzhen Zhu, Zhenbing Zeng, Tuo Leng* — 2024 — Symmetry (MDPI), 2025, vol. 17, article 8

## Bibliographic data

| Field | Value | Basis | Confidence | Location |
|---|---|---|---|---|
| Title | FGeo-Parser: Autoformalization and Solution of Plane Geometric Problems | stated | high | Title, p.1 |
| Authors | Na Zhu; Xiaokai Zhang; Qike Huang; Fangzhen Zhu; Zhenbing Zeng; Tuo Leng | stated | high | Author block, p.1 |
| Year first version | 2024 | stated | medium | p.1 sidebar |
| Venue | Symmetry (MDPI), 2025, vol. 17, article 8 | stated | high | p.1 |
| Venue type | journal | stated | high | p.1 |
| Peer review status | peer-reviewed | inferred | high | p.1 sidebar; Acknowledgments p.14 |
| arXiv ID | not reported | stated | high | — |
| DOI | 10.3390/sym17010008 | stated | high | p.1 |

Notes:

- **Authors:** All at Shanghai University. File name is fgeo-parser.pdf.
- **Year first version:** Published online in December 2024 but cited as 'Symmetry 2025, 17, 8'. Which year counts depends on your E5 rule (online vs. issue date). No preprint is mentioned.
- **Peer review status:** Received/revised/accepted dates and reviewer acknowledgment.

## Eligibility

**Decision:** include  
**Exclusion codes:** none

**Reason:** Proposes and evaluates neural parsers that convert plane-geometry problem text and diagrams into the formal language (CDL) of the FormalGeo system, plus a re-annotated dataset. English. E5 cannot be checked because of the placeholder date range.

**Basis:** stated · **Confidence:** medium · **Location:** Abstract, p.1

> we propose an enhanced geometric problem parsing method called FGeo-Parser, which converts problem diagrams and text into the formal language of the FormalGeo.

*Justification:* The target is a domain-specific geometry formal language, not a general proof assistant, and the input includes diagrams. It still fits 'informal → formal' (the authors call it autoformalization), but check that your scope accepts domain-specific formal systems.

## Paper type

method+resource

**Basis:** stated · **Confidence:** high · **Location:** Sec. 1 contributions, p.3

> We enhanced the FormalGeo7K dataset to create FormalGeo7K-v2 ... We built FGeo-Parser, an automatic parser for geometric problems

## AI strategy

- fine-tuning
- Other: multimodal vision-language parsing (diagram image → formal language with BLIP)

**Basis:** stated · **Confidence:** high · **Location:** Abstract p.1; Sec. 4.1–4.2, pp.8–9

> diagram parser leverages the BLIP to generate the construction CDL and image CDL, while text parser employs the T5 to produce the text CDL and goal CDL

*Justification:* Pretrained BLIP and T5 are fine-tuned with cross-entropy loss. An unnamed LLM rewrites problem text for training-data augmentation only. The downstream solver (FGPS + HyperGNet theorem predictor) is neuro-symbolic, but it solves problems after formalization, so I did not code neuro-symbolic for the autoformalization method. No feedback loop and no agentic behaviour.

## Models used

| Name | Weights | Size |
|---|---|---|
| BLIP with ViT-B, pretrained on 14M images (diagram parser) | open (inferred) | not reported (ViT-B: 12 Transformer blocks) |
| BLIP with ViT-B, pretrained on 129M images (diagram parser) | open (inferred) | not reported (ViT-B: 12 blocks) |
| BLIP with ViT-L, pretrained on 129M images (best diagram parser) | open (inferred) | not reported (ViT-L: 24 blocks) |
| T5-base (text parser) | open (inferred) | 220M |
| T5-large (mentioned only; no results reported) | open (inferred) | 770M |
| ResNet-LSTM (baseline diagram parser) | not reported | not reported |
| Unnamed LLM used to rewrite problem text for augmentation | not reported | not reported |
| HyperGNet (downstream theorem predictor, same group) | not reported | not reported |

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 5.2, pp.10–11; Sec. 4.2 p.9; Sec. 5.3 p.11

> The T5-base model has 220 million parameters, while the T5-large model has 770 million parameters.

*Justification:* Open/closed is not labeled in the paper. Baselines NGS and DFE-GPS ('a 9B-parameter LLM') come from other papers.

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

- Other: geometry problem specification (construction, image, text and goal CDL: premises plus goal) derived from text and diagram

**Basis:** stated · **Confidence:** high · **Location:** Sec. 1 p.3; Sec. 3.1 p.6

> Together, these components form a geometric problem represented in formal language.

*Justification:* Closest standard category would be 'theorem/lemma statement', but most problems ask for a value. Solutions (theorem sequences) are produced by the downstream solver, not by the parser.

## Scope

set of independent problems

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 5.1, p.10

> The FormalGeo7K dataset was divided into 4700 training samples, 1050 validation samples, and 1050 test samples.

## Input domain

textbook/undergraduate

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 3.1, p.5

> These problems are exercises drawn from popular textbooks from grades 6 to 12

*Justification:* School-level (grades 6–12) textbook plane geometry; there is no exact category for secondary-school material, so 'Other: school-level' would also be defensible.

## Input format

- natural language
- Other: diagram image (PNG, redrawn in GeoGebra)

**Basis:** stated · **Confidence:** high · **Location:** Sec. 1 p.2; Sec. 5.1 p.10

> We also used GeoGebra to recreate the geometric problem diagrams, exporting them in both PNG and GGB formats.

*Justification:* The dataset has English and Chinese texts; which language(s) the experiments use is not stated.

## Target formal system

- Other: FormalGeo CDL (conditional declaration language of the FormalGeo Plane Geometry System, FGPS)

**Basis:** stated · **Confidence:** high · **Location:** Abstract p.1; Sec. 3.1 p.6

> converts problem diagrams and text into the formal language of the FormalGeo.

## Libraries used

Other: FormalGeo formal system definitions (88 predicates, 196 geometric theorems)

**Basis:** stated · **Confidence:** high · **Location:** Sec. 3.1, p.6

> FormalGeo [45], which includes 88 predicates and 196 geometric theorems, all in machine-readable form.

*Justification:* No general proof-assistant library.

## Datasets / benchmarks

| Name | Status |
|---|---|
| FormalGeo7K-v2 (7,000 problems; re-annotated text, GeoGebra diagrams, CDL, theorem sequences) | introduced by this paper |
| FormalGeo7K | existing (prior work by the same group) |
| Geometry3K (2,848 problems) and GeoQA+ (4,152 problems), as sources | existing |

**Basis:** stated · **Confidence:** high · **Location:** Abstract p.1; Sec. 3.1–3.2, pp.5–7

> we re-annotated problem diagrams and text based on the FormalGeo7K dataset.

*Justification:* The experiments section calls the dataset 'FormalGeo7K' throughout; I assume this means v2.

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
| Data | not stated separately (possibly in the same project repository) |
| Models | not reported |

**Basis:** stated · **Confidence:** medium · **Location:** Data Availability Statement, p.14

> The project is available at https://github.com/RuRuo0/GeoParser (accessed on 18 December 2024).

*Justification:* The statement says 'project', without saying whether data and trained models are included.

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
9. E5: online publication is 24 Dec 2024, but the citation says 2025. Decide which date your rule uses. *(p.1)*
10. Scope fit: the target is a domain-specific geometry language and the input is multimodal (diagram + text). Paper 5 (LeanEuclid) is the closest comparison and is cited here as ref. 42. *(Sec. 2.2, p.5)*
