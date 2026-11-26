# Don't Trust: Verify – Grounding LLM Quantitative Reasoning with Autoformalization

*Jin Peng Zhou, Charles Staats, Wenda Li, Christian Szegedy, Kilian Q. Weinberger, Yuhuai Wu* — 2024 — ICLR 2024 (International Conference on Learning Representations)

## Bibliographic data

| Field | Value | Basis | Confidence | Location |
|---|---|---|---|---|
| Study ID | 9 | stated | high | File prefix (`9_dont_trust.md`) |
| Title | Don't Trust: Verify – Grounding LLM Quantitative Reasoning with Autoformalization | stated | high | Title, p.1 |
| Authors | Jin Peng Zhou; Charles Staats; Wenda Li; Christian Szegedy; Kilian Q. Weinberger; Yuhuai Wu | stated | high | Author block, p.1 |
| Year first version | 2024 | stated | medium | p.1 |
| Venue | ICLR 2024 (International Conference on Learning Representations) | stated | high | Page header |
| Venue type | conference | stated | high | Page header |
| Peer review status | peer-reviewed | inferred | high | Page header |
| arXiv ID | 2403.18120v1 | stated | high | p.1 margin |
| DOI | 10.48550/arXiv.2403.18120 | stated | high | Zotero record 7RUV54FF (not printed in the PDF) |

Notes:

- **Authors:** Cornell University, University of Edinburgh, xAI; work partly done at Google Research. File name is dont_trust_verify.pdf.
- **Year first version:** The PDF shows the ICLR 2024 header and arXiv v1 dated 26 Mar 2024 (p.1 margin). Any version of an ICLR 2024 paper falls inside the protocol date range (Jan 2022 – search date 2026), so E5 does not depend on an earlier version.
- **DOI:** The PDF prints no DOI. The DOI given is the arXiv DOI from the Zotero record (protocol §7.1: "check Zotero record too").
- **Venue:** kept as shown in the attached PDF ("Published as a conference paper at ICLR 2024", every page header). The Zotero item type is `preprint`; that mismatch is a Zotero fix, not an extraction change.
- **Peer review status:** ICLR main-conference publication.

## Eligibility

**Decision:** include  
**Exclusion codes:** none

**Reason:** Uses few-shot LLM autoformalization of problem statements and solutions into Isabelle, verified with ATPs, to select correct answers; the formalization step is described in detail and its components are ablated. English. E5: first version 2024 (arXiv v1 26 Mar 2024; ICLR 2024), inside the protocol range Jan 2022 – search date (2026), so E5 does not apply.

**Basis:** stated · **Confidence:** medium · **Location:** Abstract, p.1

> they can be prompted to translate i.e. autoformalize informal mathematical statements into formal Isabelle code — which can be verified automatically for internal consistency.

*Justification:* Autoformalization is a means (answer verification), not the end, and its accuracy is never measured directly, only through downstream solve rate. I did not apply E3 because the step is central, detailed and ablated. You may still judge it borderline.

## Paper type

method

**Basis:** stated · **Confidence:** high · **Location:** Sec. 1, p.2

> We call our method Don't Trust: Verify (DTV)

*Justification:* Uses existing datasets only.

## AI strategy

- prompting
- neuro-symbolic

**Basis:** stated · **Confidence:** high · **Location:** Sec. 3.1 p.3; Sec. 3.2–3.3 p.4; Sec. 4.3 p.6

> we leverage the few-shot learning capability of large language models to generate formal representation of the informal statements.

*Justification:* Prompting: few-shot, no training ('DTV is lightweight with no training or finetuning required'). Neuro-symbolic (protocol §7.3: symbolic component inside the generation method): Sledgehammer plus 11 tactics fill the low-level gaps of the LLM-generated proof sketches, and the prover result (plus the symbolic vacuity check that proves 'False' from the hypotheses) is used for candidate selection — only verified solutions enter the final majority vote over 64 informal solutions (sample-then-filter; previously coded as a separate "Other" value, now covered by neuro-symbolic). An LLM self-critique filter is also used. The pipeline is fixed and uses checker results only to keep or discard candidates (10 formalization attempts, no repair loop), so neither fixed-pipeline-with-feedback nor agentic applies.

## Models used

| Name | Weights | Size |
|---|---|---|
| Minerva 8B | not reported | 8B |
| Minerva 62B | not reported | 62B |
| Minerva 540B | not reported | 540B |
| GPT-3.5 | not reported | not reported |

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 4.3–4.4, p.6; Appendix C, p.19

> We experiment with the 8B, 62B and 540B Minerva models (Lewkowycz et al., 2022).

*Justification:* Roles: Minerva 8B / 540B generate informal solutions only; Minerva 62B generates informal solutions, statement and solution formalizations and the self-critique judgment; GPT-3.5 formalizes statements (and in Appendix C also solutions). The paper does not state Minerva's availability. GPT-3.5 is accessed via 'OpenAI APIs' and its exact version is not given; the paper does not state its weight openness, so it is "not reported" per protocol §7.3 (model openness only when stated or linked).

## Feedback signals

- proof search/prover result
- LLM critic/judge

**Basis:** stated · **Confidence:** high · **Location:** Sec. 4.3, p.6; Sec. 3.3, p.4

> Sledgehammer ... along with 11 common tactics ... are used to close low-level open conjectures in the formal solution sketch.

*Justification:* Both signals are used to filter or select candidates, not to regenerate them. Prover results come from verifying the sketch and from the vacuous-statement filter; the self-critique filter compares the LLM's yes/no likelihood on faithfulness.

## Context handling

none

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 4.3, p.6

> When prompting the model to formalize an informal statement, we randomly draw and permute 10 examples to form the few-shot prompt.

*Justification:* Each problem is formalized independently with random few-shot examples; no library retrieval.

## Formalized object

- theorem/lemma statement
- proof

**Basis:** stated · **Confidence:** high · **Location:** Sec. 1 p.2; Sec. 3.1–3.2, pp.3–4

> we instead generate a formal solution sketch following Wiedijk (2004); Jiang et al. (2023) and employ an automated theorem prover (ATP) to fill in the low-level gaps.

*Justification:* Statements are formalized together with a candidate answer ('Show that it is [answer]'); proofs are formalized as sketches from the informal solution. Although the inputs are word problems/quantitative reasoning problems, the output is an Isabelle `theorem ... assumes ... shows "x = answer"` statement (Fig. 2, p.5), plus a proof sketch — not a bare equation or expression — so theorem/lemma statement (not expression/formula) is the fitting value.

## Scope

set of independent problems

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 4.1, p.4

> We evaluate DTV on three quantitative reasoning datasets: GSM8K (Cobbe et al., 2021), MATH (Hendrycks et al., 2021) and MultiArith (Roy & Roth, 2016).

## Granularity level (derived)

- Statement
- Proof

**Basis:** inferred · **Confidence:** high · **Location:** —

*Justification:* derived per protocol §7.2 from formalized_object = theorem/lemma statement, proof and scope = set of independent problems (rule 3: theorem/lemma statement → Statement; proof → Proof). Word problems are coded Statement rather than Expression because DTV produces full Isabelle theorem statements with hypotheses and goal (Fig. 2, p.5), and verifies them with formal proof sketches.

## Input domain

mixed

**Basis:** stated · **Confidence:** high · **Location:** Sec. 4.1, pp.4–5

> GSM8K and MultiArith datasets contain grade-school arithmetic word problems. MATH dataset consists of high school mathematical competition problems

*Justification:* Only the Prealgebra, Algebra and Number Theory subsets of MATH are used.

## Input format

- natural language
- LaTeX

**Basis:** inferred · **Confidence:** medium · **Location:** Fig. 2 p.5; Appendix A pp.13–18

> Informal Statement: Simplify √192. Show that it is 8√3.

*Justification:* Word problems in plain text; MATH problems contain inline LaTeX math (rendered in the PDF).

## Target formal system

- Isabelle/HOL

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 4.1, p.5; reference list p.11

> we use Isabelle (Nipkow et al., 2002) as the formal theorem proving environment

*Justification:* The text says 'Isabelle'. The cited reference is 'Isabelle/hol: A proof assistant for higher-order logic', and the examples use HOL types (nat, real). Lean and Mizar are named as future work.

## Libraries used

not reported

**Basis:** inferred · **Confidence:** low · **Location:** Sec. 4.1, p.5

> since it has one of the largest formal corpora that enables formalization of challenging problems

*Justification:* No imports or AFP use are described; the Isabelle/HOL standard library is implied but never named. Portal-to-ISAbelle is used as the interface.

## Datasets / benchmarks

| Name | Status |
|---|---|
| GSM8K | existing |
| MATH | existing |
| MultiArith | existing |
| Few-shot demonstration sets (unnamed) | introduced by this paper |

**Basis:** stated · **Confidence:** high · **Location:** Sec. 4.1 p.4; Sec. 4.3 p.6; Appendix B p.19

> We prepare 25 paired (informal statement, Isabelle formal statement) examples for each of the three categories from MATH dataset, GSM8K and MultiAirth datasets

*Justification:* Only the Prealgebra, Algebra and Number Theory subsets of MATH are used. The few-shot demonstration sets (25 statement pairs per category; 10 manually written full statement+solution formalizations per dataset) are prompt material in the supplementary material, not a named dataset/benchmark contribution, so `paper_type` stays method (protocol §7.3 resource flag). Evaluation-set sizes and splits are not reported for any dataset.

## Evaluation types

- downstream

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 4.2, p.6

> we consider a problem being solved correctly if the most common answer matches the ground truth answer.

*Justification:* Downstream per protocol §7.3: the formalized statements are used (via prover verification of the proof sketch) for another task, answer selection. Formalization quality is never measured directly (no compile rate, no human faithfulness rate, no equivalence check). Only problem solve rate, the correct-answer rate among verified solutions (Table 5), and qualitative case studies are reported.

## Metrics

- problem solve rate (%)
- correct answer rate among verified informal solutions (%)
- solve rate vs. number of samples (Fig. 6)

**Basis:** stated · **Confidence:** high · **Location:** Sec. 4.4 p.6; Appendix C Table 5 p.20; Fig. 6 p.20

> Table 1 shows the percentage of problems solved for baselines and DTV.

## Headline results

Minerva 62B informal solutions, 64 samples: average solve rate is 61.5% with majority voting, 65.0% with DTV (Minerva 62B formalization) and 68.2% with DTV (GPT-3.5 statement formalization). GSM8K: 67.2 → 71.4 → 79.4. Number Theory: 23.7 → 31.9 → 36.1. With Minerva 8B informal solutions, DTV (Minerva 62B formalization) raises GSM8K from 27.7 (majority voting) to 48.4 (Table 2; no GPT-3.5 row for GSM8K/MultiArith).

**Basis:** stated · **Confidence:** high · **Location:** Abstract p.1; Table 1 p.7; Table 2 p.7

> our approach provides a consistently better heuristic than vanilla majority voting ... by more than 12% on GSM8K.

*Justification:* The '>12%' is 79.4 − 67.2 = 12.2 percentage points and needs GPT-3.5 statement formalization; with Minerva 62B formalization the gain is +4.2.

## Human in the loop

fully automatic

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 4.3, p.6

> manually write complete formalization examples including both statements and solutions ... as examples for solution formalization.

*Justification:* Humans only write few-shot demonstrations; generation, verification and evaluation are automatic.

## Research type

validation research

**Basis:** inferred · **Confidence:** high · **Location:** Abstract, p.1

> We evaluate our method on GSM8K, MATH and MultiArith datasets

## Research method

controlled experiment/benchmark evaluation

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 4.2, p.6

> We compare DTV with two baselines: single sample and multiple samples with majority voting

*Justification:* Plus ablations on model size, sketch and filters, and sample count.

## Quality checklist

| Question | Answer | Basis | Confidence | Location | Justification |
|---|---|---|---|---|---|
| Q1 method clearly described | yes | inferred | medium | Sec. 3 pp.3–4; Sec. 4.3 p.6 | The procedure, sampling settings, tactics and filters are described. Gaps: evaluation-set sizes/splits, GPT-3.5 version, and where the self-critique demonstrations came from. |
| Q2 empirical evidence | yes | stated | high | Tables 1–5, Fig. 6 | Single runs, no variance. |
| Q3 peer review status identifiable | yes | stated | high | Page header | — |

## Artifacts released

| Item | Value |
|---|---|
| Code | https://github.com/jinpz/dtv |
| Data | few-shot prompts in the supplementary material zip (no URL given in the PDF) |
| Models | not released |

**Basis:** stated · **Confidence:** high · **Location:** Abstract p.1; Appendix B p.19

> The code can be found at https://github.com/jinpz/dtv.

## Stated limitations

- Requires the theorem-proving environment to support the domain (Isabelle has limited support for geometry and probability), so those MATH subsets were excluded
- Limited by the LLM's ability to translate statements; mistakes can be subtle (e.g., natural-number subtraction)
- The self-critique filter can reject faithful statements and miss unfaithful ones
- Answer extraction relies on a fixed format and could be harder in other settings

**Basis:** stated · **Confidence:** high · **Location:** Sec. 4.7 p.8; Sec. 3.3 p.4; Appendix C p.19

> One limitation of our approach is that it requires the theorem proving environment to support the problem domain in question.

## Stated future work

- Apply DTV to other formal languages (Lean, Mizar)
- More effective filters (e.g., trivial-statement filters)
- RLHF to fine-tune LLMs on aligned formalizations
- A classifier to predict whether a problem suits DTV
- Evaluate geometry/probability once prover support exists
- Combine DTV with informal prompting methods

**Basis:** stated · **Confidence:** high · **Location:** Sec. 4.1 p.6; Sec. 4.7 pp.8–9; Sec. 5 p.9; Appendix C p.19

> Future directions could explore employing more effective filters and leveraging reinforcement learning from human feedback (RLHF)

## Document-level relevance

Low. Problems are independent. Marginally relevant: (1) formalizing informal solution steps as proof sketches checked by ATPs; (2) the vacuous-hypothesis filter as a cheap faithfulness check that could transfer to longer documents.

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. 3.3, p.4

> we replace the formal statement goal with a simple statement of False and apply the automated theorem prover.

*Justification:* This relevance is my interpretation.

## Candidate keywords

- autoformalization as verifier
- answer verification
- self-consistency / majority voting
- formal proof sketches
- ATP / Sledgehammer
- vacuous-statement filter
- LLM self-critique
- Isabelle
- quantitative reasoning
- few-shot prompting

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 1, p.2

> we only aggregate solutions that can be verified with autoformalization.

*Justification:* Keywords chosen to describe the approach.

## Reviewer flags

1. Many verified solutions are wrong. Table 5 (MATH Number Theory/Algebra/Prealgebra only; not GSM8K or MultiArith) shows that among solutions whose formalization was proved, only 45.2–62.3% have the correct answer. So 38–55% of 'verified' solutions have a wrong answer, which implies frequent unfaithful (or too weak) statement formalizations that still pass the prover. This is the closest thing to a formalization-quality measure in the paper; the abstract does not mention it. *(Appendix C, Table 5, p.20)*
2. Formalization quality is never measured directly (no faithfulness rate, no compile rate, no human check). The success examples in Figs. 2–5 are selected cases. *(Sec. 4.6, pp.8–9; Appendix A)*
3. The abstract's 'more than 12% on GSM8K' (12.2 points) needs GPT-3.5 for statement formalization; with Minerva 62B formalization it is +4.2. 'Consistently across ... LLM model sizes' varies only the solution generator; the formalizer stays fixed. *(Abstract p.1; Tables 1–2 p.7)*
4. Evaluation-set sizes and splits are not reported for GSM8K, the MATH subsets or MultiArith. The share of problems decided by the fallback (plain majority voting when nothing is verified) is also not reported. *(Sec. 3.2 p.4; Sec. 4.1 p.4)*
5. Overstated claim: the conclusion says 'state-of-the-art performance', but the only comparisons are single sample and majority voting. It also says '8B, 64B and 540B' (62B elsewhere). *(Sec. 5, p.9)*
6. Possible leakage: the self-critique filter uses 5 faithful and 5 unfaithful examples 'generated by the model in the preliminary experiments'. The paper does not say whether these problems are excluded from the evaluation sets. *(Sec. 4.3, p.6)*
7. Contamination is not discussed, although GSM8K, MATH and MultiArith are public and Minerva was trained on mathematical web text. *(Sec. 4.1, p.4)*
8. Statements are formalized conditioned on a candidate answer ('Show that it is [answer]'), so the formalization task differs from plain statement autoformalization. *(Sec. 3.1 p.3; Fig. 2 caption p.5)*
9. Small ablation effects (Table 3: −0.4 to −2.7 points) from single runs without variance. *(Table 3, p.8)*
10. Eligibility/categorization: autoformalization serves answer selection. I included it (not E3) because the step is detailed and ablated. ai_strategy is coded prompting + neuro-symbolic (prover-based candidate selection, no repair loop). *(—)*
11. Snowballing: the paper cites Wang, Brown, Kaliszyk & Urban (CPP 2020) among prior neural autoformalization work. That record has no Study ID in this mapping. *(Sec. 1 p.2; Sec. 2 p.3; References p.12)*

## Revision log (protocol v1.1, 2026-11-24)

1. Study ID: (none) → 9. Reason: protocol §7.1 explicit Study ID = file prefix.
2. DOI: "not reported" → 10.48550/arXiv.2403.18120 (source: Zotero record, not the PDF). Reason: §7.1 "check Zotero record too"; verification report.
3. Year first version note: "please check whether an earlier public version exists before applying E5" → states that any version is inside Jan 2022 – 2026. Reason: E5 range now fixed (§5, §7.3).
4. Bibliographic notes: added DOI-source note and venue note (venue kept as the PDF shows, ICLR 2024; Zotero item type `preprint` is a Zotero-side fix). Reason: §5 version rule; instruction to keep the PDF's venue.
5. Eligibility reason: "E5 cannot be checked because of the placeholder date range" → "E5: first version 2024 … inside Jan 2022 – search date (2026), E5 does not apply". Reason: §5/§7.3 date range. Decision unchanged (include).
6. ai_strategy: removed "Other: sample-then-filter (verification-filtered majority voting …)"; description moved into the justification under neuro-symbolic. Reason: §7.1 cell rule (Other only if nothing fits; prover-based candidate selection is neuro-symbolic per §7.3). Removed "This matches the coding for Paper 6". Reason: §7.3 no claims about other papers in extraction fields.
7. Models used: role qualifiers moved from the Name cell into the justification; GPT-3.5 weights "closed" → "not reported". Reason: §7.1 cell rule; §7.3 model openness only when stated or linked (the PDF only says "OpenAI APIs").
8. Formalized object: added justification for theorem/lemma statement vs expression/formula for word problems (Isabelle `theorem … assumes … shows`, Fig. 2 p.5). Reason: task instruction / §7.2.
9. granularity_level (new derived field): Statement, Proof. Reason: §7.2 rule 3 from formalized_object = theorem/lemma statement, proof and scope = set of independent problems.
10. Libraries used: "not reported (Isabelle/HOL standard library implied)" → "not reported"; qualifier moved to justification. Reason: §7.1 cell rule.
11. Datasets: "MATH (Prealgebra, Algebra, Number Theory subsets)" → "MATH"; "Few-shot demonstration sets (25 … per dataset)" / "introduced by this paper (supplementary material)" → "Few-shot demonstration sets (unnamed)" / "introduced by this paper"; details moved to justification, with note that they are not a named resource so paper_type stays method. Reason: §7.1 cell rule; §7.3 canonical names and resource flag.
12. Evaluation types: added §7.3 justification for downstream (statements used for answer selection). Value unchanged.
13. Headline results: "With Minerva 8B, DTV raises GSM8K from 27.7 to 48.4" → names the formalizer (Minerva 62B) and the baseline (majority voting). Reason: verification report; confirmed in PDF Table 2 p.7 (27.7% → 48.4%, row "DTV Formalization with Minerva 62B").
14. Reviewer flag 1: added scope "(MATH Number Theory/Algebra/Prealgebra only; not GSM8K or MultiArith)". Reason: verification report; confirmed in PDF Table 5 p.20.
15. Reviewer flag 10: removed "coded like Paper 6 (…)" → states this paper's own coding. Reason: §7.3 no claims about other papers.
16. Reviewer flag 11: "Cites Paper 7 (Wang et al., CPP 2020)" → snowballing note citing Wang, Brown, Kaliszyk & Urban (CPP 2020), which has no Study ID in this mapping. Reason: stale cross-reference (Study 7 is now FormalAlign); citation confirmed in PDF (Sec. 1 p.2, Sec. 2 p.3, references).
