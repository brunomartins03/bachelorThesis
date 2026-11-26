# Autoformalizing Euclidean Geometry

*Logan Murphy, Kaiyu Yang, Jialiang Sun, Zhaoyu Li, Anima Anandkumar, Xujie Si* — 2024 — ICML 2024 (Proceedings of the 41st International Conference on Machine Learning, PMLR 235)

## Bibliographic data

| Field | Value | Basis | Confidence | Location |
|---|---|---|---|---|
| Study ID | 5 | stated | high | Results file prefix (5_autoform_euclidian.md) |
| Title | Autoformalizing Euclidean Geometry | stated | high | Title, p.1 |
| Authors | Logan Murphy; Kaiyu Yang; Jialiang Sun; Zhaoyu Li; Anima Anandkumar; Xujie Si | stated | high | Author block, p.1 |
| Year first version | 2024 | stated | high | arXiv stamp, p.1 |
| Venue | ICML 2024 (Proceedings of the 41st International Conference on Machine Learning, PMLR 235) | stated | high | Footnote, p.1 |
| Venue type | conference | stated | high | Footnote, p.1 |
| Peer review status | peer-reviewed | inferred | high | Footnote, p.1 |
| arXiv ID | 2405.17216v1 | stated | high | p.1 |
| DOI | not reported | stated | high | — |

Notes:

- **Authors:** University of Toronto and Caltech. The file name 'Murphy et al.' has no year.
- **Year first version:** The ICML 2024 proceedings and arXiv v1 are both 2024.
- **Peer review status:** The PDF is an arXiv copy carrying the ICML proceedings footer; ICML is peer-reviewed.

## Eligibility

**Decision:** include  
**Exclusion codes:** none

**Reason:** Introduces a benchmark (LeanEuclid), an automatic semantic evaluator (E3) and a neuro-symbolic setup for autoformalizing geometry theorems and proofs into Lean, and evaluates LLMs on it. English. E5: in range (first version 2024, within Jan 2022 – search date 2026).

**Basis:** stated · **Confidence:** high · **Location:** Abstract, p.1

> we introduce a neuro-symbolic framework for autoformalizing Euclidean geometry, which combines domain knowledge, SMT solvers, and large language models (LLMs).

## Paper type

method+resource

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. 7, p.9; Contributions, p.3

> Our work focuses on constructing a benchmark for autoformalization rather than introducing a novel model.

*Justification:* Resource flag (protocol §7.3): yes, LeanEuclid is a named benchmark contribution. Resource: LeanEuclid (173 formalized theorems and proofs). Method: an SMT-based symbolic engine that (a) checks semantic equivalence of autoformalized statements (E3) and (b) fills diagrammatic gaps so LLMs formalize only explicit proof steps. The authors stress that it is a benchmark and not a new model, so 'resource' alone is also defensible.

## AI strategy

- prompting
- neuro-symbolic

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 4.1 p.6; Sec. 5.2 p.8; Sec. 3.3 p.5

> we attempted to formalize entire proofs from single queries, rather than using an iterative or search-based autoformalization procedure.

*Justification:* Prompting: 0/1/5-shot in-context learning with GPT-4 and GPT-4V. Neuro-symbolic: an SMT-based engine fills diagrammatic reasoning gaps inside the proofs the LLM writes (via the euclid_apply / euclid_finish tactics), and the same engine checks equivalence. There is no feedback loop (single queries), so neither fixed-pipeline nor agentic applies. Giving preceding theorems in the prompt is fixed context, not automatic retrieval, so retrieval-augmented is not coded (protocol §7.3). Neuro-symbolic is coded because the SMT engine is part of the generation method (it completes the proofs the LLM writes); E3 used as an evaluation metric is coded under evaluation types, not here. Multimodal input (diagram images to GPT-4V) is an input property and is recorded under input format, not as a strategy.

## Models used

| Name | Weights | Size |
|---|---|---|
| GPT-4 (gpt-4-1106-preview) | not reported | not reported |
| GPT-4V (gpt-4-1106-vision-preview) | not reported | not reported |

**Basis:** stated · **Confidence:** high · **Location:** Table 1 and Table 2 captions, pp.7–8

> Experiments were conducted in January 2024 using gpt-4-1106-preview and gpt-4-1106-vision-preview.

*Justification:* Z3 and CVC5 are the SMT solvers (symbolic, not AI models). The paper does not state whether the GPT models are open or closed, so weights are 'not reported' per protocol §7.3.

## Feedback signals

- none

**Basis:** stated · **Confidence:** high · **Location:** Sec. 5.2, p.8

> we attempted to formalize entire proofs from single queries, rather than using an iterative or search-based autoformalization procedure.

*Justification:* No feedback during generation. Lean/SMT checking and E3 equivalence are used only for evaluation and for filling gaps after generation. Using Lean feedback is named as future work.

## Context handling

(1) Statement prompts contain a description of the LeanEuclid language (sorts, relations, syntax guidelines) plus k in-context pairs. (2) Proof prompts for Elements contain all inference rules used in the manual formalization plus all variants of the PRECEDING propositions (for Proposition n, Propositions 1..n−1), i.e. the dependency order of Book I is respected. UniGeo proof prompts contain 'the relevant theorems from Elements' (App. D.3, p.31; how they are chosen is not described). (3) Implicit diagrammatic facts are not formalized by the model; the SMT engine derives them using E's non-construction rules. The preceding propositions are supplied as ground-truth formal statements, not as the model's own earlier outputs.

**Basis:** stated · **Confidence:** high · **Location:** Sec. 4.2, pp.6–7; Appendix D.2–D.3, pp.25–34

> if we are formalizing the proof of Proposition 10 in Elements, then the set of available helper theorems will include all versions of Propositions 1–9.

## Formalized object

- theorem/lemma statement
- proof

**Basis:** stated · **Confidence:** high · **Location:** Sec. 1, p.2

> LeanEuclid serves as a benchmark for autoformalizing not only theorems but also proofs.

*Justification:* Statements and proofs are evaluated in separate experiments (Tables 1 and 2). For proofs, the ground-truth formal statement is given.

## Scope

set of independent problems

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. 1 p.2; Sec. 4.2 pp.6–7

> Our system enables formalizing all 48 theorems and proofs from Elements (Book I), following Euclid's original proofs as closely as possible

*Justification:* Scope is single-valued (protocol §7.1). Every item, including each Elements proposition, is formalized in a separate query, with the dependencies supplied as ground-truth formal statements, and 100 of the 143 evaluated items (UniGeo) are independent problems. The Elements part does cover one book (Book I), where Proposition n may use Propositions 1..n−1; 'section/chapter' is the defensible alternative (see reviewer flag 10).

## Granularity level (derived)

- Statement
- Proof

**Basis:** inferred · **Confidence:** high · **Location:** —

*Justification:* derived per protocol §7.2 from formalized_object=theorem/lemma statement, proof and scope=set of independent problems (rule 3: theorem/lemma statement → Statement, proof → Proof). Coding scope as section/chapter instead would give Section.

## Input domain

textbook/undergraduate

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. 3.4, p.6

> 48 examples are from Euclid's Elements (Book I), and 125 are adapted from UniGeo

*Justification:* Classical textbook geometry (Elements Book I) plus school-level geometry problems (UniGeo, 'generally easier'). Could also be coded 'Other: Euclidean plane geometry'.

## Input format

- natural language
- LaTeX
- Other: diagram image

**Basis:** stated · **Confidence:** high · **Location:** Sec. 1, p.2; Sec. 5.1, p.7

> each example in LeanEuclid has an informal theorem, proof, and diagram in LATEX, as well as a formal theorem and proof in Lean.

*Justification:* Diagram images are given to GPT-4V only. Inputs were manually curated: Elements statement texts were shortened, and UniGeo texts had missing diagram details added by hand (see reviewer_flags).

## Target formal system

- Lean 4

**Basis:** stated · **Confidence:** high · **Location:** Appendix D.1, p.23

> Your task is to take an English statement of a theorem from Euclidean Geometry and formalize it using Lean 4 programming language

*Justification:* The target is a custom implementation of Avigad et al.'s formal system E in Lean 4, with its own axioms and tactic DSL, not Mathlib geometry.

## Libraries used

- Other: LeanEuclid (custom Lean 4 implementation of system E)

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. 2–3, pp.3–4; Fig. 1, p.2

> it opens up opportunities to interoperate with other branches of mathematics formalized in Lean's mathematical library (The mathlib Community, 2020).

*Justification:* Mathlib is not used; it is mentioned only as a future interoperability option. SMT solvers Z3 and CVC5 power the symbolic engine (tools, not libraries).

## Datasets / benchmarks

| Name | Status |
|---|---|
| LeanEuclid (173: 48 Euclid's Elements Book I + 125 UniGeo; evaluation on 43 + 100 after removing few-shot examples) | introduced by this paper |
| UniGeo (125 sampled, 25 per category) | existing |
| Euclid's Elements (open-source Heiberg edition) | existing |

**Basis:** stated · **Confidence:** high · **Location:** Sec. 3.4, p.6; Sec. 5, pp.7–8

> In constructing LeanEuclid, we manually formalized 173 theorems/proofs in Lean.

*Justification:* UniGeo and Euclid's Elements are the sources from which LeanEuclid was built. The evaluation set sizes (43 Elements + 100 UniGeo = 143) are stated for proofs and are consistent with the Table 1 percentages.

## Evaluation types

- semantic-automatic
- semantic-human
- syntactic

**Basis:** stated · **Confidence:** high · **Location:** Sec. 5.1–5.2, pp.7–8

> Table 1 shows the accuracies of autoformalizing theorem statements, where correctness is measured by using E3 to check logical equivalence.

*Justification:* Statements: SMT-based logical equivalence with the ground truth (E3), checked against manual inspection of 86 outputs. Proofs: Lean acceptance as-is, with the symbolic engine filling diagrammatic gaps. Failed Elements proofs were repaired by hand and the edit similarity (Levenshtein ratio) measured; this human repair-based judgment is coded as semantic-human, and the ratio is listed under metrics. Lean acceptance of proofs is syntactic (protocol §7.3). This is not syntactic-only.

## Metrics

- % of statements proved logically equivalent to ground truth (E3)
- one-directional implication counts (Tgt ⇒ Tpred, Tpred ⇒ Tgt)
- approximate equivalence: ratio of pre/postcondition clauses proved
- E3 false-negative rate vs. human judgment
- % proofs accepted by Lean
- Levenshtein ratio between autoformalized and repaired proofs (median, 75th percentile)

**Basis:** stated · **Confidence:** high · **Location:** Sec. 5.1–5.2, pp.7–8; Fig. 3 p.7; Appendix F.1, p.39

> This gives us an estimated false negative rate of 15.8%.

## Headline results

Statements (E3-proved equivalence, 5-shot): GPT-4 18.9%, GPT-4V 21.0% overall (Elements 16.3% / 20.9%; UniGeo 20.0% / 21.0%); 0-shot 2.8% / 4.2%. Proofs (5-shot): UniGeo 25% (GPT-4) / 31% (GPT-4V); Elements 2/43 for both; overall 18.8% / 23.1%. Levenshtein ratio of failed Elements proofs to their repaired versions: median 61.7% (GPT-4) / 64.0% (GPT-4V); 75th percentile at least 75.2% / 72.9%. E3 false-negative rate about 15.8% (3 of 19 truly correct).

**Basis:** stated · **Confidence:** high · **Location:** Sec. 1 p.3; Table 1 p.7; Table 2 p.8; Sec. 5.2 p.8

> With 5-shot prompting, GPT-4 can autoformalize only 18.9% of the theorems correctly ... GPT-4V can autoformalize 23.1% of LeanEuclid proofs correctly

## Human in the loop

human only in evaluation

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. 5.2, p.8; Sec. 5.1 p.7

> We manually repaired each incorrectly autoformalized proof from Elements, attempting to make as few alterations as required.

*Justification:* Generation is automatic. Humans validate E3 on a sample and repair failed proofs. Inputs were also manually curated beforehand (shortened Elements text, added UniGeo diagram details), and the prompt context is fixed by the prompt design (preceding propositions; 'relevant' Elements theorems for UniGeo). This is dataset/prompt preparation, not a human choosing context during generation, so 'human assists during generation' is not coded (protocol §7.3).

## Research type

validation research

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 1, p.3

> Using LeanEuclid, we experimentally investigate the capability of GPT-4 (OpenAI, 2023) and GPT-4V (with vision)

*Justification:* New benchmark and evaluation technique validated in a lab setting.

## Research method

controlled experiment/benchmark evaluation

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 5.1, p.7

> To see how well E3 correlates with human evaluation, we manually evaluate a sample of formalized theorems from Elements

*Justification:* Benchmark evaluation plus prototyping of the Lean/SMT system and a small validation of the evaluator.

## Quality checklist

| Question | Answer | Basis | Confidence | Location | Justification |
|---|---|---|---|---|---|
| Q1 method clearly described | partial | inferred | medium | Sec. 4.1 p.6; Sec. 5.1 p.7; Appendices A, D | Full axiom list, prompts, model versions and dates are given. Gaps: the number of runs ('two rounds of autoformalization', Sec. 5.1 p.7, is not defined) and no decoding settings (no temperature anywhere in the PDF). |
| Q2 empirical evidence | yes | stated | high | Tables 1–2, pp.7–8 | — |
| Q3 peer review status identifiable | yes | stated | high | p.1 | — |

## Artifacts released

| Item | Value |
|---|---|
| Code | https://github.com/loganrjmurphy/LeanEuclid |
| Data | https://github.com/loganrjmurphy/LeanEuclid (LeanEuclid, including the shortened Elements texts) |
| Models | not applicable |

**Basis:** stated · **Confidence:** high · **Location:** Abstract, p.1

> The data and code are available at https://github.com/loganrjmurphy/LeanEuclid.

## Stated limitations

- LeanEuclid (173 examples) is too small for fine-tuning-based approaches
- E3 is incomplete: false negatives of about 15%, and it cannot apply some construction rules
- Approximate equivalence only works when the bound variables match in number and type
- SMT results cannot be fully certified by Lean
- System E is a proof system, not a specification language, so statements are verbose and error-prone
- The ground truth cannot anticipate every valid formalization
- No new model is proposed

**Basis:** stated · **Confidence:** high · **Location:** Sec. 7 p.9; footnotes 1, 5 pp.4, 6; Sec. 5.1 p.8; Appendix E.2 p.37

> Nevertheless, more data examples are necessary for finetuning-based approaches.

## Stated future work

- Automatically translate existing geometry datasets (e.g., AlphaGeometry's synthetic data) into LeanEuclid
- Have LLMs use Lean feedback to improve autoformalization
- Neural theorem provers / proof repair tools on LeanEuclid
- Build similar equivalence tools for other domains with a suitable formal theory
- Domain-agnostic ideas: visual modality, retrieval, learning from feedback

**Basis:** stated · **Confidence:** high · **Location:** Sec. 7, p.9; Sec. 5.1–5.2, pp.8–9

> the LeanEuclid benchmark paves the way for future modeling efforts, such as having LLMs incorporate feedback from Lean to improve autoformalization.

## Document-level relevance

High. (1) Elements Book I is formalized as an ordered chain of 48 interdependent propositions; each proof may use all earlier propositions, which the prompt provides. (2) It handles a characteristic gap in informal texts: steps left implicit (here diagrammatic) are delegated to an SMT engine so the LLM only formalizes explicit steps. This is an analogue of 'obvious' steps in research papers. (3) Faithful formalization of a whole book surfaced a real logical gap in Euclid (Prop. 24). (4) Automatic semantic equivalence checking (E3) addresses evaluation at scale. Caveat: dependencies are ground-truth statements, not the model's own earlier outputs.

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. 1, p.2; Sec. 3.4, p.6; Appendix B, pp.18–20

> The language model now only needs to autoformalize the explicit textual proof steps, leaving the "obvious" implicit reasoning to the symbolic engine.

*Justification:* Mapping these points to document-level formalization is my interpretation.

## Candidate keywords

- Euclidean geometry
- Lean 4
- formal system E
- SMT solvers
- diagrammatic reasoning gaps
- automatic semantic equivalence checking
- proof autoformalization
- multimodal (vision) LLMs
- benchmark

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 1 Contributions, p.3

> we introduce an SMT-based symbolic engine for automatically evaluating the semantics of theorem statements in Euclidean geometry.

*Justification:* Keywords chosen to describe the approach.

## Reviewer flags

1. INTERNAL INCONSISTENCY: the main text says 'The remaining 41 proofs from Elements required some degree of repair' (43 − 2 = 41), but Appendix F.1 says 'For the remaining 43 proofs'. *(Sec. 5.2 p.8 vs Appendix F.1 p.39)*
2. The benchmark has 173 items, but the evaluation uses 143 (43 Elements + 100 UniGeo), because 5 Elements propositions and 25 UniGeo problems serve as few-shot examples. The abstract and intro cite 173. The Table 1 percentages match n=43 and n=100 (e.g., 7/43 = 16.3%). *(Sec. 3.4 p.6; Sec. 5.1–5.2 pp.7–8)*
3. The claim that E3 'correlates well with human evaluation' rests on 86 Elements statements (GPT-4 + GPT-4V 5-shot). The '15.8% false-negative rate' is 3 of 19 truly correct cases. No correlation statistic, no UniGeo check, and the graders (presumably the authors) are not identified. *(Sec. 1 p.2; Sec. 5.1 p.7)*
4. Strong novelty claim: 'we are the first to evaluate the semantics of autoformalized statements reliably and automatically'. The method is domain-specific to system E. Cross-reference: Study 6 (Symbolic equivalence / semantic consistency). *(Sec. 2, p.3)*
5. Inputs were manually curated. The Elements statement text was shortened ('we manually removed the majority of the "proof" portion'), and UniGeo texts had missing diagram details added by hand. Results therefore reflect curated inputs, not raw text. *(Appendix D.1 p.23; Sec. 3.4 p.6)*
6. Proof results on Elements are tiny (2/43 for both models). The overall 18.8% / 23.1% proof rates are driven by UniGeo, which the authors call 'generally easier'. Proof formalization receives the ground-truth statement, so it is not end-to-end. *(Sec. 5.2, p.8)*
7. Unclear experimental protocol: 'two rounds of autoformalization with GPT-4 (1-shot) yielded 67 rejected predictions'. The number of runs per setting is not defined and decoding settings are not given. *(Sec. 5.1, p.7)*
8. Contamination: the authors argue it is unlikely because LeanEuclid was not public during the experiments. The informal sources (Elements, UniGeo) are public. *(Sec. 7, p.9)*
9. Important details are only in the appendices: the full E axiom set (and the authors' added or strengthened rules), the E3 false negatives/positives, the unsatisfiable-statement examples, and the prompts. *(Appendices A, D, E)*
10. Categorization: paper_type (method+resource vs resource; the authors say 'benchmark ... rather than ... a novel model') and scope (coded 'set of independent problems' because each item is formalized separately; Book I is chapter-like, and 'section/chapter' would change granularity_level to Section). Researcher decision. *(Sec. 7, p.9)*
11. Cross-reference: Zhaoyu Li (author of this paper) also appears in the author list of Study 6 (Symbolic equivalence / semantic consistency). *(Author block, p.1)*

## Revision log (protocol v1.1, 2026-11-24)

Each change below was re-confirmed against the attached Zotero PDF (QDUB4F27, attachment "Murphy et al. - Autoformalizing Euclidean Geometry.pdf").

| # | Field | Old → New | Reason |
|---|---|---|---|
| 1 | Study ID | (absent) → 5 | Protocol §7.1: Study ID = numeric file prefix |
| 2 | Eligibility reason | "E5 cannot be checked because of the placeholder date range" → "E5: in range (first version 2024, within Jan 2022 – search date 2026)" | Protocol §5/§7.3 date range; decision unchanged (include) |
| 3 | Paper type justification | added explicit resource flag (yes, LeanEuclid) | Protocol §7.3 resource flag; value method+resource unchanged |
| 4 | AI strategy | prompting; neuro-symbolic; Other: multimodal input → prompting; neuro-symbolic | Cell rule §7.1: multimodality is an input property (kept in input format); neuro-symbolic kept because the SMT engine is inside the generation method (§7.3) |
| 5 | Models used, weights | closed (GPT-4, GPT-4V) → not reported | §7.3 model openness: the PDF does not state open/closed |
| 6 | Context handling | added App. D.3 p.31 wording ("the relevant theorems from Elements"; selection not described) | Verification report item (UniGeo prompt context) confirmed against PDF |
| 7 | Scope | section/chapter + set of independent problems → set of independent problems | Scope is single-valued (§7.1); each item is a separate query with ground-truth dependencies; alternative noted in reviewer flag 10 |
| 8 | Granularity level (new) | (absent) → Statement; Proof | Derived per §7.2 from formalized_object=theorem/lemma statement, proof and scope=set of independent problems |
| 9 | Input format | Other: diagram images (GPT-4V only) → Other: diagram image | Cell rule: qualifier "(GPT-4V only)" moved to justification |
| 10 | Libraries used | "none (custom LeanEuclid implementation …)" → Other: LeanEuclid (custom Lean 4 implementation of system E) | Cell rule: no parenthetical qualifiers in value; explanation moved to justification |
| 11 | Evaluation types | semantic-automatic; semantic-human; syntactic; Other: manual proof-repair effort → semantic-automatic; semantic-human; syntactic | Cell rule: human repair judgment fits semantic-human; Levenshtein ratio stays in metrics; Lean acceptance = syntactic (§7.3) |
| 12 | Headline results | median Levenshtein only → added 75th percentile (≥75.2% GPT-4, ≥72.9% GPT-4V) | Verification report omission; confirmed Sec. 5.2 p.8 |
| 13 | Human in the loop justification | added note that prompt context is fixed by prompt design, not chosen during generation | §7.3 retrieval/HITL rule; value "human only in evaluation" unchanged (valid §7.1 value) |
| 14 | Quality checklist Q1 | yes (high) → partial (medium) | Justification listed gaps; confirmed: "two rounds" undefined (Sec. 5.1 p.7), no decoding settings in PDF |
| 15 | Reviewer flag 4 | removed claim about Paper 6's method → cross-reference "Study 6 (Symbolic equivalence / semantic consistency)" | §7.3: no claims about other papers; cross-refs by Study ID + short name |
| 16 | Reviewer flag 10 | updated to the single-valued scope decision and its effect on granularity | Follows change 7 |
| 17 | Reviewer flag 11 | "Paper 6" → Study 6 (short name) | §7.3 cross-reference rule |
| 18 | Datasets: UniGeo, Euclid's Elements status (2026-11-26) | "existing (source)" → "existing"; source role moved to justification | cell rule §7.1 |
