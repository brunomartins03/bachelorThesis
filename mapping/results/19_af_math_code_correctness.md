# Towards Autoformalization of Mathematics and Code Correctness: Experiments with Elementary Proofs

*Garett Cunningham, Razvan C. Bunescu, David Juedes* — 2022 — Proceedings of the 1st Workshop on Mathematical Natural Language Processing (MathNLP 2022), ACL

## Bibliographic data

| Field | Value | Basis | Confidence | Location |
|---|---|---|---|---|
| Study ID | 19 | stated | high | File prefix (protocol §7.1) |
| Title | Towards Autoformalization of Mathematics and Code Correctness: Experiments with Elementary Proofs | stated | high | Title, p.1 (proc. p.25) |
| Authors | Garett Cunningham; Razvan C. Bunescu; David Juedes | stated | high | Author block, p.1 |
| Year first version | 2022 | stated | medium | Page footer, p.1 ("December 8, 2022") |
| Venue | Proceedings of the 1st Workshop on Mathematical Natural Language Processing (MathNLP), pp. 25–32 | stated | high | Page footer, p.1 |
| Venue type | workshop | stated | high | Page footer, p.1 |
| Peer review status | peer-reviewed | inferred | medium | Page footer, p.1 |
| arXiv ID | not reported | stated | high | — |
| DOI | 10.18653/v1/2022.mathnlp-1.4 | stated | medium | Zotero record RQ8ALJNK (not printed in the PDF) |

Notes:

- **Authors:** Ohio University (Cunningham, Juedes) and UNC Charlotte (Bunescu). File name is towards_af_math_code_correctness.pdf.
- **Year first version:** Only the workshop version is visible. An earlier preprint may exist, which cannot be checked from the PDF. December 2022 is inside the protocol range (Jan 2022–2026) either way, but it is close to the lower bound.
- **DOI:** The DOI is not printed in the PDF. It is taken from the Zotero record, which protocol §7.1 says to check. That record (conferencePaper, MathNLP 2022, ACL) is consistent with the PDF footer and venue.
- **Peer review status:** Inferred from publication in ACL workshop proceedings. The PDF does not mention reviewers.

## Eligibility

**Decision:** include  
**Exclusion codes:** none

**Reason:** The paper presents and evaluates a neural method that translates LaTeX theorem–proof pairs (elementary arithmetic and Hoare-logic program-correctness proofs) into Coq. This is informal → formal translation of mathematics, at the level of statements, definitions and proofs. English. E5: first version December 2022, which is inside the protocol range Jan 2022 – search date (2026), so E5 does not apply.

**Basis:** stated · **Confidence:** high · **Location:** Abstract, p.1

> we introduce a semantic parsing approach, based on the Universal Transformer architecture, that translates elementary mathematical proofs into an equivalent formalization in the language of the Coq interactive theorem prover.

*Justification:* Autoformalization is the paper's central task. The code-correctness half (Hoare triples over Imp programs) is closer to program verification, but it is still natural-language proofs translated into Coq proofs, so it does not trigger E1.

## Paper type

method+resource

**Basis:** stated · **Confidence:** high · **Location:** Sec. 1, p.2; Sec. 2, p.2

> We use a number of manually written mathematical statements to abstract a complex grammar that is then used to generate a dataset of substantially longer and more diverse mathematical theorems and proofs.

*Justification:* There are two contributions: (1) a modified Universal Transformer with a copying mechanism, and (2) grammar-generated LaTeX–Coq datasets (EVEN-ODD, COMPOSITES, POWERS, POLY) plus 45 hand-written test pairs. Code and data are released.

## AI strategy

- pre-LLM neural

**Basis:** stated · **Confidence:** high · **Location:** Sec. 3, pp.4–6; Sec. 4.1, p.6

> To formalize LaTeX statements into Coq, we developed an encoder-decoder architecture based on the Universal Transformer

*Justification:*
- **Pre-LLM neural:** A small encoder–decoder (embedding size 32) is trained from scratch on the synthetic pairs. It uses recurrent passes, relative positional encodings and a CopyNet-style copying mechanism.
- **Not neuro-symbolic:** Numbers, variables and definition names are replaced by generic tokens (`<natN>`, `<varN>`, `<def>`) and copied back. This is preprocessing plus a learned copy mechanism, not a symbolic reasoning component.
- **No feedback loop and no prompting:** Coq is used only for evaluation.

## Models used

| Name | Weights | Size | Role |
|---|---|---|---|
| Universal-Transformer-style encoder–decoder with copying (arithmetic model) | not reported | parameter count not reported; embedding/state 32, FF 256, 4 blocks × 4 recurrent passes, 4 heads | Translates EVEN-ODD + COMPOSITES + POWERS |
| Same architecture (POLY model) | not reported | parameter count not reported; embedding/state 32, FF 256, 8 blocks × 8 recurrent passes, 8 heads | Translates Hoare-logic code-correctness proofs |

**Basis:** stated · **Confidence:** high · **Location:** Sec. 4.1, p.6; Sec. 4.2, p.7

> We tune a model with embedding and state sizes of 32, a feed forward width of 256, 4 encoder and decoder blocks with 4 recurrent passes, 4 attention heads

*Justification:* No pretrained model is used. Both models are trained from scratch; code is released, but no weights are linked. Weights are therefore "not reported" (protocol §7.3). All runs used one NVIDIA RTX-A6000 (48 GB).

## Feedback signals

- none

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 4, p.6

> the Coq engine verifies that the generated Coq proof truly proves the generated Coq theorm

*Justification:* Coq checks the output only at evaluation time. Nothing is fed back to the model during generation or training.

## Context handling

none

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 2, p.2; Figs. 1–5, pp.3–5

> POWERS and COMPOSITES examples may define useful terminology to make the theorems shorter, e.g. proving that 4 is a square

*Justification:*
- **Each item in isolation:** Each LaTeX theorem–proof pair, including any definition it introduces, is translated in isolation. Coq imports are part of the target sequence.
- **Within-item dependencies only:** Definitions and sublemmas (e.g. assertion H3 in Fig. 2) are used inside a single item, never across items.
- **No library retrieval:** Library use is limited to fixed imports (`Arith`, `Lia`, `Imp`, `Hoare`) that the model generates as tokens.

## Formalized object

- definition
- theorem/lemma statement
- proof
- Other: Hoare-logic correctness proofs of Imp programs

**Basis:** stated · **Confidence:** high · **Location:** Sec. 1, p.2; Figs. 3–5, pp.4–5

> In contrast to prior work, we address the autoformalization of both theorems and their proofs, and extend the scope to proofs of code correctness.

*Justification:*
- **Definition:** e.g. `Definition composite`, `Definition square`.
- **Proof:** full Coq tactic proofs, including in-proof sublemmas.
- **Other:** Hoare-logic correctness proofs of short Imp programs.

## Scope

set of independent problems

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 2.1, p.3

> For both training and testing, we generate 5,000 even-odd, 5,000 composites, and 2,000 powers examples.

*Justification:* Each example is a self-contained (definition +) theorem + proof.

## Granularity level (derived)

- Definition
- Statement
- Proof
- Other

**Basis:** inferred · **Confidence:** high · **Location:** —

*Justification:* Derived per protocol §7.2 from formalized_object=definition, theorem/lemma statement, proof, Other and scope=set of independent problems.

## Input domain

Other: synthetic elementary arithmetic and program-correctness proofs

**Basis:** stated · **Confidence:** high · **Location:** Sec. 2.1–2.2, pp.3–4

> The programs represent various algorithms for evaluating a polynomial, and their proofs of correctness verify that the programs correctly model the polynomial as a mathematical function.

*Justification:* The arithmetic covers parity, compositeness and integer powers. The program-correctness proofs concern short imperative programs (polynomial evaluation in Imp). The level is below textbook/undergraduate: the inputs come from a grammar. The 45 hand-written examples use the same vocabulary with unseen grammatical structures.

## Input format

LaTeX

**Basis:** stated · **Confidence:** high · **Location:** Sec. 2, p.2

> In each example, the input theorem-proof pair is given in LaTeX, whereas the formalized output is represented in Coq.

*Justification:* The input is natural-language theorem and proof text typeset in LaTeX.

## Target formal system

- Coq/Rocq

**Basis:** stated · **Confidence:** high · **Location:** Abstract, p.1; Sec. 2, p.2

> This work focuses on the proof assistant Coq (Bertot and Castéran, 2013)

## Libraries used

- Coq standard library
- Software Foundations: Programming Language Foundations (PLF)

**Basis:** stated · **Confidence:** medium · **Location:** Figs. 1–5, pp.3–5; Sec. 2.2, p.4

> From PLF Require Import Imp.
> From PLF Require Import Hoare.

*Justification:* The Coq standard library modules used are `Arith`, `Lia` and `String`. From PLF, the modules `Imp` and `Hoare` are used. Versions are not reported. These libraries appear only in the code listings. The text cites Imp from Pierce et al. (2018).

## Datasets / benchmarks

| Name | Status |
|---|---|
| EVEN-ODD | introduced by this paper |
| COMPOSITES | introduced by this paper |
| POWERS | introduced by this paper |
| POLY | introduced by this paper |
| Other: 45 hand-written LaTeX theorem–proof pairs (unnamed) | introduced by this paper |

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 2.1–2.2, pp.3–4

> We also created a small collection of 45 humanwritten LaTeX theorem-proof pairs to evaluate performance on examples outside of our manually generated grammar.

*Justification:* EVEN-ODD (5,000), COMPOSITES (5,000) and POWERS (2,000) are grammar-generated arithmetic LaTeX–Coq pairs. POLY is 5,000 grammar-generated Imp programs with Hoare-logic proofs. The hand-written set has 15 pairs per arithmetic class. Confidence is medium because "For both training and testing, we generate 5,000 …" does not say how the examples are split between training and test (flag 4). No existing benchmark is used.

## Evaluation types

- syntactic
- semantic-automatic
- semantic-human

**Basis:** stated · **Confidence:** high · **Location:** Sec. 4, p.6; Sec. 4.3, p.7

> This is done by manually verifying that the generated Coq theorem corresponds to the LaTeX version and that the subsequent proof is correct according to the Coq interpreter.

*Justification:*
- **Syntactic:** Coq checks that the generated proof proves the generated theorem. Under protocol §7.3, checking that a produced proof type-checks is syntactic. It is reported only inside the semantic-level accuracy, not as a separate rate.
- **Semantic-automatic:** exact token match against the reference Coq theorem (and proof).
- **Semantic-human:** manual check of the 45 hand-written examples.
- **Sequence-level accuracy:** exact match of both theorem and proof with the ground truth.
- **Semantic-level accuracy:** the theorem must match exactly, and the proof only needs to pass Coq. It combines a reference match with a checker.
- **Hand-written set:** The 45 hand-written examples were checked by hand. Who did the check, and how many people, is not reported.
- **Not syntactic-only.**

## Metrics

- Sequence-level accuracy (%): exact match of theorem + proof, by expression length / number of factors / program lines
- Semantic-level accuracy (%): exact theorem match + Coq accepts the proof
- Semantic-level accuracy on the 45 hand-written pairs (%, per class, n = 15 each)

**Basis:** stated · **Confidence:** high · **Location:** Sec. 4, p.6; Table 1, p.6

> All models are evaluated in terms of sequence-level accuracy, where an example is considered correctly processed only if the generated Coq sequence for both the theorem and its proof perfectly matches token by token the ground truth sequence.

## Headline results

- **Arithmetic (synthetic test set):**
  - EVEN-ODD: Seq/Sem ≥ 93.8% for n ≤ 9, including the unseen lengths 4, 6 and 8. It drops to 7.0% at n = 10 and 0% at n ≥ 11.
  - COMPOSITES: Seq 53.5–76.7% and Sem 88.3–97.6% for n ≤ 9; 1.2/1.6% at n = 10.
  - POWERS: 100% Seq and Sem.
- **POLY (code correctness):** Seq = Sem. 100% at 2–3 lines, 82.1% at 4, 45.1% at 6, 15.7% at 8, 35.6% at 10, 93.5% at 11 (a training length), 0% at ≥ 12.
- **Hand-written examples:** Sem 53.3% for EVEN-ODD and COMPOSITES, 73.3% for POWERS.

**Basis:** stated · **Confidence:** high · **Location:** Table 1, p.6; Sec. 4.3, p.7

> The fully trained model achieved 53.3% for both EVEN-ODD and COMPOSITES, and 73.3% for POWERS.

## Human in the loop

human only in evaluation

**Basis:** stated · **Confidence:** high · **Location:** Sec. 4.3, p.7

> This is done by manually verifying that the generated Coq theorem corresponds to the LaTeX version

*Justification:* Humans also wrote the seed examples, the grammars and the 45 hand-written test pairs (data creation), but they play no part in generation.

## Research type

validation research

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 4, pp.6–7

> To evaluate the performance of trained models, we ran two primary experiments

*Justification:* A new technique is evaluated on lab-built synthetic test sets. It is not evaluated in real use.

## Research method

controlled experiment/benchmark evaluation

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 4, pp.6–7; Table 1, p.6

> We train on values of n ∈ {2, 3, 5, 7, 9} and test on values n ∈ {2, 3, . . . , 12}

*Justification:* The design is a length-generalization split, with one small out-of-grammar test set. There is no baseline system.

## Quality checklist

| Question | Answer | Basis | Confidence | Location | Justification |
|---|---|---|---|---|---|
| Q1 method clearly described | partial | inferred | medium | Sec. 2.1–2.2 pp.3–4; Sec. 3 pp.4–6; Sec. 4.1–4.2 pp.6–7 | Architecture changes, copy-probability formula, hyperparameters, optimizer and early-stopping patience are given, and code and data are released. The train/test split sizes and per-length test denominators are ambiguous (flag 4), and the number of epochs actually run is not stated. |
| Q2 empirical evidence | yes | stated | high | Table 1, p.6; Sec. 4.3, p.7 | Synthetic test sets plus 45 hand-written pairs. |
| Q3 peer review status identifiable | yes | stated | high | p.1 footer | ACL workshop proceedings (MathNLP 2022). |

## Artifacts released

| Item | Value |
|---|---|
| Code | https://github.com/gc974517/autoformalization |
| Data | https://github.com/gc974517/autoformalization (same repository) |
| Models | not reported |

**Basis:** stated · **Confidence:** high · **Location:** Sec. 1, p.2

> Code and data are made available at https://github.com/gc974517/autoformalization.

## Stated limitations

- Only very restricted domains of math and code-correctness proofs
- Fails on lengths longer than those seen in training (Transformer systematic-generalization limits)
- Lower accuracy on hand-written examples; errors come from mishandled out-of-vocabulary tokens and from inputs that deviate from the training grammar
- Aligned natural/formal data is scarce
- Deeper models generalize better but cost much more compute

**Basis:** stated · **Confidence:** high · **Location:** Sec. 4.1–4.3, pp.6–7; Sec. 5, p.7

> it is feasible to train machine learning models to perform autoformalization over very restricted domains of math and code correctness proofs.

## Stated future work

- Apply the approach to a larger segment of mathematics and code verification
- Use pre-trained language models, or pre-train on mathematical corpora such as MATH, to address data scarcity
- Increase model depth to improve generalization to intermediate lengths
- Integrate autoformalization into proof assistants for introductory math and software-verification courses, to detect missing steps in students' proofs

**Basis:** stated · **Confidence:** high · **Location:** Sec. 4.2–4.3, p.7; Sec. 5, p.7

> We are hopeful that this approach can be applied to autoformalization of a larger segment of mathematics and code verification.

## Document-level relevance

minimal: the method formalizes whole proofs (not just statements), including in-item definitions and sublemmas, and it studies length generalization. Inputs are short, synthetic and independent.

**Basis:** inferred · **Confidence:** high · **Location:** Fig. 2, p.3; Table 1, p.6

> Instance of sublemma use in the EVEN-ODD dataset. The proof that the sum of non-constant terms is even (assertion H3) is given before proving the theorem.

*Justification:* There is no cross-item dependency handling and no library context. The length-generalization results (collapse beyond training lengths) are a relevant data point on scaling to longer inputs.

## Candidate keywords

- pre-LLM neural autoformalization
- Universal Transformer / seq2seq trained from scratch
- copying mechanism for numbers and variables
- proof autoformalization (theorem + proof)
- Coq
- Hoare logic / program-correctness proofs
- grammar-generated synthetic parallel data
- length generalization
- LaTeX input

**Basis:** inferred · **Confidence:** high · **Location:** Abstract, p.1

> The same architecture is also trained to translate simple imperative code decorated with Hoare triples into formally verifiable proofs of correctness in Coq.

*Justification:* Keywords chosen to describe the approach.

## Reviewer flags

1. ABSTRACT CLAIM ABOUT NATURAL-LANGUAGE VARIATION IS ONLY WEAKLY SUPPORTED: the abstract says the models "generalize well to … variations in natural language". The only test of this is 45 hand-written pairs (15 per class), with 53.3% / 53.3% / 73.3% accuracy. No code-correctness hand-written set is tested. *(Abstract p.1; Sec. 4.3 p.7)*
2. "GENERALIZES TO UNSEEN LENGTHS" IS GENEROUS FOR POLY: the text says the POLY model generalizes to the unseen line counts {4, 6, 8, 10}, but Table 1 gives 82.1 / 45.1 / 15.7 / 35.6%. Note also that 11 lines was a *training* length (93.5%). For arithmetic, the claim holds for EVEN-ODD. For COMPOSITES, sequence-level accuracy is only 53–77% even at seen lengths. *(Sec. 4.2 p.7; Table 1 p.6)*
3. SYNTHETIC, IN-GRAMMAR EVALUATION AND NO BASELINE:
   - **Same distribution:** Training and test examples come from the same grammars, so the main numbers are in-distribution apart from length.
   - **No comparison:** The model is not compared with any other system (e.g. LLM few-shot, Carman 2021, LSTM).
   - **Reference-matched theorems:** Semantic accuracy still requires an exact match of the theorem with the reference, so equivalent but differently written theorems count as failures.
   - *(Sec. 2 p.2; Sec. 4 p.6)*
4. TRAIN/TEST SIZES ARE AMBIGUOUS: "For both training and testing, we generate 5,000 even-odd, 5,000 composites, and 2,000 powers examples" (and "5,000 examples" for POLY) does not say whether these counts are per split or in total, or how many examples fall at each length. Per-length denominators are not reported. *(Sec. 2.1 p.3; Sec. 2.2 p.4)*
5. HUMAN CHECK UNDER-SPECIFIED: who verified the 45 hand-written outputs, and how many people did so, is not stated. *(Sec. 4.3 p.7)*
6. DATE AT THE EDGE OF THE RANGE: December 2022, pre-LLM style. It is inside Jan 2022 – search date (2026), but check it against the RQ3 timeline. Wu et al. (2022), who evaluated Codex and PaLM, is cited as more recent prior work ("More recently, Wu et al. (2022) evaluated Codex and PaLM…"). *(p.1 footer; Sec. 1 p.2)*
7. RESEARCHER NOTE (cross-paper, not extracted from this PDF): an earlier version of this file contained claims about how #21 (common framework) and #22 (thinking machines) describe this study. They were removed under protocol §7.3, because only the attached paper is a source. During synthesis, check any secondary descriptions of this study against Table 1 of this PDF.

## Revision log (protocol v1.1, 2026-11-24)

| # | Field | Old → New | Reason |
|---|---|---|---|
| 1 | Study ID | (absent) → 19 | §7.1 requires Study ID = file prefix |
| 2 | DOI | not reported → 10.18653/v1/2022.mathnlp-1.4 (source: Zotero record RQ8ALJNK; not printed in the PDF) | §7.1 "check Zotero record too"; verification report; Zotero metadata (MathNLP 2022, ACL) is consistent with the PDF footer |
| 3 | Eligibility reason (E5) | "December 2022, inside the range" → explicit check against Jan 2022 – search date (2026): in range | §5/§7.3 date range |
| 4 | Models used: weights | "not reported (trained from scratch; code released)" → not reported | cell rule; qualifier moved to justification |
| 5 | context_handling | "none (…)" → none | qualifier moved to justification |
| 6 | formalized_object | parenthetical examples in values → definition; theorem/lemma statement; proof; "Other: Hoare-logic correctness proofs of Imp programs" | cell rule; examples moved to justification |
| 7 | Granularity level (derived) | (absent) → Definition; Statement; Proof; Other | §7.2, from formalized_object and scope=set of independent problems |
| 8 | input_domain | long Other text → "Other: synthetic elementary arithmetic and program-correctness proofs" | cell rule; detail moved to justification |
| 9 | input_format | "LaTeX (…)" → LaTeX | cell rule |
| 10 | libraries_used | one combined free-text cell → Coq standard library; Software Foundations: Programming Language Foundations (PLF) | multi-valued field, one value per item; modules and versions moved to justification |
| 11 | datasets_benchmarks | combined rows with sizes → EVEN-ODD; COMPOSITES; POWERS; POLY; "Other: 45 hand-written LaTeX theorem–proof pairs (unnamed)" | cell rule; sizes moved to justification |
| 12 | evaluation_types | parenthetical qualifiers → syntactic; semantic-automatic; semantic-human | cell rule; syntactic kept per §7.3 (Coq checking that a produced proof type-checks = syntactic), not recoded to semantic-automatic as the verification report suggested |
| 13 | Quality checklist Q1 | yes → partial | verification report; confirmed split sizes and per-length denominators are ambiguous (Sec. 2.1–2.2), consistent with flag 4 |
| 14 | Reviewer flag 6 | "cited as concurrent work" → "cited as more recent prior work" (quoted) | verification report; confirmed Sec. 1, p.2 |
| 15 | Reviewer flags 7–8 | claims about how #22 and #21 describe this paper → removed; replaced by a researcher note without asserting their content | §7.3: no claims about other papers in extraction fields |
