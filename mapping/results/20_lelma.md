# Towards Logically Sound Natural Language Reasoning with Logic-Enhanced Language Model Agents

*Agnieszka Mensfelt, Kostas Stathis, Vince Trencsenyi* — 2025 — 2025 IEEE 37th International Conference on Tools with Artificial Intelligence (ICTAI)

## Bibliographic data

| Field | Value | Basis | Confidence | Location |
|---|---|---|---|---|
| Study ID | 20 | stated | high | File prefix of `results/20_lelma.md` (Zotero T63KPF37) |
| Title | Towards Logically Sound Natural Language Reasoning with Logic-Enhanced Language Model Agents | stated | high | Title, p.1 (proc. p.838) |
| Authors | Agnieszka Mensfelt; Kostas Stathis; Vince Trencsenyi | stated | high | Author block, p.1 |
| Year first version | 2025 | stated | low | Page header and footer, p.1 |
| Venue | 2025 IEEE 37th International Conference on Tools with Artificial Intelligence (ICTAI), pp. 838–842 | stated | high | Page header and footer, p.1 |
| Venue type | conference | stated | high | Page header, p.1 |
| Peer review status | peer-reviewed | inferred | medium | Page footer, p.1 (IEEE proceedings) |
| arXiv ID | not reported | stated | high | — |
| DOI | 10.1109/ICTAI66417.2025.00122 | stated | high | Page footer, p.1 |

Notes:

- **Authors:** Department of Computer Science, Royal Holloway, University of London. File name is towards_logically_sound_nlr.pdf.
- **Year first version:** Confidence is low because only the ICTAI 2025 version is visible. An earlier preprint of LELMA may exist, which cannot be checked from the PDF. It is inside the range either way.
- **Peer review status:** Inferred from IEEE conference proceedings. The paper is 5 pages, so it is probably a short paper, but the track is not stated.
- **Researcher note (cross-ref):** #21 (common framework) is by the same group. This PDF cites it as [7] ("Towards a common framework for autoformalization", arXiv:2509.09810, 2025; References, p.5) for the term "autoformalization" (Sec. I, p.1).

## Eligibility

**Decision:** include  
**Exclusion codes:** none

**Reason:**
- **Status of the decision:** Borderline at extraction, with E1 as the candidate code and the extraction leaning towards exclude. Included after discussion with the advisor (December 2026), under the relaxed inclusion criteria.
- **Revised E1 wording (protocol v1.1, §5):** E1 now explicitly covers "translation of non-mathematical reasoning into logic programs". LELMA translates LLM strategic reasoning into Prolog queries, so it is a clear candidate for E1 under the revised wording. The decision is nevertheless kept as borderline until the researcher decides.
- **What the paper does:** An LLM "Translator" autoformalizes statements from another LLM's natural-language strategic reasoning into Prolog queries over a hand-written game-theory logic program. The solver's verdicts are turned into feedback that refines the *reasoning*.
- **Why it might be included:** The paper calls this step autoformalization, and the content is about payoff comparisons in game theory, which is mathematical. The step is described (predicate set, Table I) and evaluated indirectly (error-detection accuracy), so E3 does not apply.
- **Why it might be excluded (E1 — not about translating informal → formal mathematics):**
  - The input is LLM reasoning about social-dilemma games, not mathematical statements, definitions or proofs.
  - The target is a domain-specific Prolog query language, not a mathematical formal system.
  - The paper frames itself as validating natural-language reasoning, not as formalizing mathematics.
- **E5 (date range):** First version visible in the PDF is ICTAI 2025 (p.1). This is inside the range Jan 2022 – search date (2026), so E5 does not apply.
- **E6 / E7:** Written in English; full text available (Zotero PDF). Neither applies.
- **E2 / E3 / E4:** Not informalization (E2); the translation step is described and indirectly evaluated (not E3); primary study (not E4).

**Basis:** inferred · **Confidence:** medium · **Location:** Abstract, p.1; Sec. II.C, p.2

> LELMA comprises three components: an LLM-Reasoner, an LLM-Translator, and a Solver, and employs autoformalization to translate reasoning into logic representations, which are then used to assess logical validity.

*Justification:* I filled in every field, as `instructions.md` asks for borderline papers. If your protocol reads "mathematics" as mathematical content written for mathematicians, this is E1. If it includes any formalization of quantitative reasoning, it is an include in the "autoformalization as verifier" group. Researcher note (cross-ref): decide together with #9 (Don't Trust) and #18 (prover judge).

## Paper type

method

**Basis:** stated · **Confidence:** high · **Location:** Abstract, p.1

> we propose Logic-Enhanced Language Model Agents (LELMA), a framework that integrates LLMs with formal logic to enable validation and refinement of natural language reasoning.

*Justification:* This is a framework/method. No dataset or benchmark is introduced; the evaluation protocol and scoring sheet are in the repository.

## AI strategy

- prompting
- fixed-pipeline-with-feedback

**Basis:** stated · **Confidence:** high · **Location:** Sec. II.C–D and Algorithm 1, p.2

> The feedback loop logic is shown in Algorithm 1. The max attempts parameter limits the number of reasoning iterations.

*Justification:*
- **Prompting:** The Translator uses one-shot prompting with a list of predicate templates (Table I). The Reasoners are prompted with temperature 1. No weights are updated.
- **Fixed-pipeline-with-feedback:** Algorithm 1 is a fixed loop: Reasoner → Translator → Solver. If any query fails, templated natural-language feedback goes back to the Reasoner, for up to 5 attempts.
- **Not agentic:** The authors call the components "agents", but no model chooses its next action or tool. The control flow is set by the authors.
- **Multi-agent: arguable.** Two LLM roles (Reasoner, Translator) interact only through the fixed pipeline, so I did not code multi-agent.
- **Neuro-symbolic: arguable.** Fig. 1 labels a "neural" and a "symbolic" component, but the Prolog solver is the checker here. The extra symbolic steps (discarding malformed queries, replacing out-of-set constants with variables, templated back-translation of failed queries) are light post-processing. Code neuro-symbolic if your scheme counts a hand-written domain logic program as more than a checker.

## Models used

| Name | Weights | Size | Role |
|---|---|---|---|
| GPT-4o (gpt-4o-2024-05-13) | not reported | not reported | LLM-Reasoner (setup 1) and LLM-Translator (both setups) |
| Gemini 1.0 Pro | not reported | not reported | LLM-Reasoner (setup 2) |

**Basis:** stated · **Confidence:** high · **Location:** Sec. III.C and Table II, p.3

> In both setups, GPT-4o was used as the LLM-Translator, for consistency of the translation.

*Justification:* Per protocol §7.3 (model openness), weights are coded "not reported": the paper does not state openness and links no weights. Both models are commercial API models, which would suggest closed weights, but this is not stated.

## Feedback signals

- proof search/prover result

**Basis:** stated · **Confidence:** high · **Location:** Sec. II.C–D, p.2

> For failed predicates, the Solver identifies correct variable values; the queries are then translated back into natural language and incorporated into feedback for the Reasoner.

*Justification:*
- **Which signal:** The "prover result" is the Prolog solver's evaluation of each query (true / failed), Sec. II.B–D.
- **What the feedback refines:** The feedback goes to the Reasoner and refines the informal reasoning, not the formalization. The Translator's output is never repaired.
- **Malformed queries:** Syntactically invalid queries are silently discarded rather than fed back, so compiler/type-checker errors are not used.
- **Back-translation of failed queries:** Failed queries are turned into natural language with templates (e.g. "payoff 3 is lower than payoff 5"). This is feedback wording, not a back-translation consistency check.

## Context handling

Fixed, hand-designed predicate vocabulary given to the Translator in a one-shot prompt; game rules and the payoff matrix live in the solver; each reasoning sample is translated in isolation.

**Basis:** stated · **Confidence:** high · **Location:** Sec. II.B–C, p.2; Table I, p.2

> Our solver consists of three main components: a game-independent part representing the rules of any game in normal form, a game-dependent part defining the rules of a specific game

*Justification:* There is no library retrieval and no cross-item dependency handling.

## Formalized object

- Other: individual claims extracted from natural-language strategic reasoning (payoff comparisons, best/guaranteed-payoff choices), formalized as Prolog queries

**Basis:** stated · **Confidence:** high · **Location:** Sec. II.C, p.2; Sec. V.b, p.5

> Although translating atomic statements into formal representations is generally simpler than generating coherent reasoning, it remains a nontrivial challenge

*Justification:* No definitions, theorem statements or proofs are produced. The units are atomic claims such as `higher(3, 5)` (Sec. II.D, Table I). "expression/formula" would be a defensible alternative (see Granularity level).

## Scope

set of independent problems

**Basis:** inferred · **Confidence:** high · **Location:** Table II, p.3

> Repetitions 30

*Justification:* There are 3 games × 30 repetitions × 2 Reasoner models, and each sample is checked independently.

## Granularity level (derived)

- Other

**Basis:** inferred · **Confidence:** medium · **Location:** —

*Evidence:* derived per protocol §7.2 from formalized_object=Other and scope=set of independent problems (rule 3: Other → Other).

*Justification:* Not coded by hand. If the researcher recodes `formalized_object` to expression/formula (atomic payoff comparisons), the derived level becomes Expression.

## Input domain

Other: LLM-generated game-theoretic reasoning

**Basis:** stated · **Confidence:** high · **Location:** Sec. III.A–B, p.3

> the standard game-theoretic action labels were replaced with abstract symbols 'B' and 'R', and the order in which the entries in the payoff matrix are typically presented in experimental instructions was inverted.

*Justification:* The input is chain-of-thought reasoning generated by an LLM about one-shot 2-player normal-form games (Prisoner's Dilemma, Stag Hunt, Hawk-Dove), with obfuscated action labels.

## Input format

natural language

**Basis:** stated · **Confidence:** high · **Location:** Sec. III.B, p.3

> The expected output was an action choice accompanied by natural language reasoning, consistent with the Chain-of-Thought [9] approach.

*Justification:* The text is LLM-generated reasoning, not human-written mathematics.

## Target formal system

- Other: Prolog (SWI-Prolog)

**Basis:** stated · **Confidence:** high · **Location:** Sec. II.A–B, pp.1–2

> We specify the solver module as a logic program implemented in Prolog [8]

*Justification:* The outputs are Prolog queries over a custom game-theory logic program; [8] is SWI-Prolog.

## Libraries used

none

**Basis:** stated · **Confidence:** medium · **Location:** Sec. II.B, p.2 (footnote 2)

> The solver implementation is detailed in the technical appendix

*Justification:* The solver is a custom logic program, documented in an external technical appendix. SWI-Prolog is the runtime. No mathematical library is involved.

## Datasets / benchmarks

| Name | Status |
|---|---|
| Other: obfuscated Hawk-Dove / Prisoner's Dilemma / Stag Hunt reasoning samples (unnamed) | introduced by this paper |

**Basis:** stated · **Confidence:** medium · **Location:** Sec. III, p.3; Table II, p.3

> To ensure objectivity and reproducibility, we developed an evaluation protocol and accompanying scoring sheet (available in the repository).

*Justification:* No existing benchmark is used. The samples are 30 repetitions per game per model, about 90 human-labelled reasoning samples per model. They are experimental samples, not a named contribution, so `paper_type` stays method (protocol §7.3, resource flag). Release of the samples is not stated; the scoring sheet is in the repository. Payoff matrices are in the external technical appendix (Sec. B).

## Evaluation types

- downstream

**Basis:** stated · **Confidence:** medium · **Location:** Sec. III.D, p.3; Sec. IV.B, p.4

> Confusion matrices were computed by comparing manual evaluations (representing ground-truth correctness) with the presence or absence of failed predicates (representing predicted correctness).

*Justification:*
- **Why downstream only:** The formalization is used for another task (detecting and correcting reasoning errors), which is downstream under protocol §7.3. Three annotators label each reasoning sample correct/incorrect, and LELMA's verdict and the final reasoning are compared with these labels. The humans judge the *reasoning*, not the faithfulness of the formalization, so semantic-human (human judgment of faithfulness) is not coded.
- **What is never measured:** The accuracy of the NL → Prolog translation itself is never measured. There is no check that each query faithfully represents the statement it came from, and no syntactic-validity rate (malformed queries are discarded and not counted).
- **What is measured:** Only end-to-end error-detection accuracy and reasoning improvement. The authors themselves name translation accuracy as the bottleneck.

## Metrics

- Share of correct reasoning samples (%), initial vs final attempt, per game and model (human-judged)
- Error-detection accuracy (%) and confusion matrices (initial attempts) vs human labels
- Fleiss' κ between the three human evaluators
- Distribution of attempts (1–5) and of action choices (initial vs final)
- Computational cost: tokens per attempt, seconds per attempt, total runtime

**Basis:** stated · **Confidence:** high · **Location:** Sec. IV, pp.3–4; Tables III–VII

> To assess inter-rater agreement on correctness among the three human evaluators, Fleiss' Kappa was computed.

## Headline results

- **Reasoning correctness (averaged over 3 games):** GPT-4o 22.22% → 77.78%; Gemini 1.0 Pro 18.79% → 36.65%.
- **Detection accuracy vs human labels (initial attempts):** GPT-4o 84%; Gemini 1.0 Pro 86% (lowest on Hawk-Dove: 73% / 81%).
- **Inter-rater agreement:** κ = 0.31 (GPT-4o samples), 0.59 (Gemini samples).

**Basis:** stated · **Confidence:** high · **Location:** Sec. IV.A.3 and IV.B.1–2, p.4; Tables V–VII

> After receiving corrective feedback, GPT-4o demonstrated significant improvement, reaching an average correctness of 77.78%, whereas Gemini 1.0 Pro showed lower gain, reaching 36.65%.

## Human in the loop

human only in evaluation

**Basis:** stated · **Confidence:** high · **Location:** Sec. III.D, p.3

> Three independent evaluators reviewed each sample to reduce the impact of individual oversight.

*Justification:* Humans designed the predicate set and solver in advance, but the loop runs without human input (Algorithm 1). Humans only label samples for evaluation (Sec. III.D).

## Research type

validation research

**Basis:** inferred · **Confidence:** high · **Location:** Sec. III–IV, pp.3–4

> To evaluate the effectiveness of the LELMA framework in detecting and correcting natural language reasoning errors, we conducted experiments using the above games.

## Research method

controlled experiment/benchmark evaluation

**Basis:** inferred · **Confidence:** high · **Location:** Table II, p.3

> Repetitions 30

*Justification:* This is a small controlled experiment (3 games × 30 runs × 2 models) with human labelling. There is no ablation or control condition (flag 5).

## Quality checklist

| Question | Answer | Basis | Confidence | Location | Justification |
|---|---|---|---|---|---|
| Q1 method clearly described | partial | inferred | medium | Sec. II, pp.1–2; Table I; Algorithm 1 | The loop and predicate set are clear. The translator prompt, the solver code and the payoff matrices are only in an external appendix and repository, which I did not inspect. |
| Q2 empirical evidence | yes | stated | high | Tables III–VII, pp.3–4 | About 90 samples per model, human-labelled. Small. |
| Q3 peer review status identifiable | yes | stated | high | p.1 header/footer | IEEE ICTAI 2025 proceedings, with DOI. |

## Artifacts released

| Item | Value |
|---|---|
| Code | https://github.com/dicelab-rhul/LELMA (technical appendix: https://github.com/dicelab-rhul/LELMA/blob/main/assets/Appendix.pdf) |
| Data | https://github.com/dicelab-rhul/LELMA (evaluation protocol and scoring sheet); reasoning samples: not reported |
| Models | not released |

**Basis:** stated · **Confidence:** high · **Location:** Footnotes 1–2, pp.1–2; Sec. III.D, p.3

> The Logic-Enhanced Language Model Agents framework is implemented in Python and Prolog [8]

*Justification:* The scoring sheet is "available in the repository" (Sec. III.D). No models are trained; the paper uses API models.

## Stated limitations

- Manual assessment of reasoning correctness limited the sample size
- Translation accuracy (NL → formal) directly limits error detection. Imperfect translation causes false negatives (which undermine trust) and false positives (which add cost and may bias choices)
- The predicate set did not cover some model-specific errors (e.g. Gemini's expected-payoff miscalculations)
- Feedback suggesting a particular choice may bias the agent toward it
- Human evaluation is hard (κ fair to moderate) and does not scale

**Basis:** stated · **Confidence:** high · **Location:** Sec. V.a, V.c, V.d, p.5; Sec. II.D, p.2

> the need for manual assessment of reasoning correctness constrained the size of the evaluation sample. Second, the accuracy of translating natural language into formal representations directly impacts the effectiveness of reasoning error detection.

## Stated future work

- Improve NL → query translation accuracy, possibly by fine-tuning the Translator
- Validate across a wider range of language models
- Extend to more complex game-theoretic models and to domains beyond game theory
- Systematic error sampling before predicate design
- Automated or semi-automated evaluation (LLM-derived metrics, prompting LLMs, human–LLM collaborative evaluation, fine-tuning)

**Basis:** stated · **Confidence:** high · **Location:** Sec. VI, p.5; Sec. V.a, V.c, p.5

> Future work will focus on enhancing the accuracy of natural language to query translation, potentially through fine-tuning.

## Document-level relevance

none

**Basis:** inferred · **Confidence:** high · **Location:** Sec. II.C, p.2

> Translation employs one-shot learning, using a prompt that lists predicate templates with sample arguments and their natural language descriptions

*Justification:* Short, independent reasoning texts, no dependencies, no mathematical library.

## Candidate keywords

- autoformalization as a verifier of LLM reasoning
- natural language → Prolog
- logic-program solver feedback
- generate–translate–check–refine loop
- self-refinement of reasoning
- game-theoretic reasoning
- error detection in chain-of-thought
- neural/symbolic split (authors' framing)

**Basis:** inferred · **Confidence:** high · **Location:** Fig. 1, p.2

> Overview of the LELMA framework.

*Justification:* Keywords chosen to describe the approach.

## Reviewer flags

1. ELIGIBILITY IS BORDERLINE (E1): the "mathematics" is payoff comparison inside game-theoretic chain-of-thought, and the formal target is a hand-built Prolog query vocabulary. The revised E1 wording (protocol v1.1, "translation of non-mathematical reasoning into logic programs") makes this a candidate for E1. Researcher note (cross-ref): decide together with #9 (Don't Trust) and #18 (prover judge), which also use autoformalization as a verifier. *(Abstract; Sec. II.C)*
2. THE AUTOFORMALIZATION STEP IS NEVER EVALUATED DIRECTLY: there is no translation-faithfulness check and no count of discarded or malformed queries. The feedback loop repairs the *reasoning*, not the formalization. Even if you include the paper, its evidence about autoformalization quality is indirect. *(Sec. II.C–D, p.2; Sec. IV.B, p.4)*
3. CONFUSION MATRICES ARE INTERNALLY INCONSISTENT:
   - **Totals are transposed:** In Tables VI and VII, adding up the per-game matrices gives the *transpose* of the printed "Total" matrix. For GPT-4o the per-game cells sum to [[15, 9], [5, 61]], but Total is [[15, 5], [9, 61]]; Gemini shows the same pattern.
   - **Which matrix matches which table:** The Total matrices (rows = actual) match Table III (attempt-1 counts 24 / 26). The per-game matrices match Table V only if *columns* are actual. So the caption is wrong for one of the two.
   - **What is unaffected:** Accuracy (the diagonal) is unaffected.
   - *(Tables III, V–VII, pp.3–4)*
4. FALSE-POSITIVE / FALSE-NEGATIVE CONSEQUENCES APPEAR SWAPPED:
   - **The definitions:** The text defines a false negative as "correct reasoning being incorrectly flagged as erroneous". Taking positive = "correct", a false positive is then incorrect reasoning that passes as correct.
   - **The stated consequences:** The text says false negatives "undermine trustworthiness" and false positives "increase computational cost". Under those definitions it should be the other way round, because a missed error is what undermines trust.
   - **Which error is more common:** The more common error (GPT-4o 9 vs 5; Gemini 11 vs 2) is missed errors, which is the worse kind. The text presents it as the harmless kind.
   - **Opposite convention elsewhere:** Sec. III.D uses the other convention for the human evaluators: "false negatives (missed errors) are more likely than false positives" (p.3). Sec. II.D calls incorrectly translated queries "false positives" (p.2). The paper is therefore internally inconsistent on FN/FP.
   - *(Sec. II.D, p.2; Sec. III.D, p.3; Sec. IV.B.1, p.4; Sec. V.d, p.5)*
5. DETECTION ACCURACY IS INFLATED BY CLASS IMBALANCE, AND THERE IS NO CONTROL CONDITION:
   - **Trivial baseline:** About 78–81% of initial samples are incorrect (70/90 GPT-4o, 73/90 Gemini). A trivial "always incorrect" detector would score 78% / 81%, against LELMA's 84% / 86%.
   - **No control for the feedback:** There is no condition with generic "re-check your reasoning" feedback, so the solver's contribution to the 22 → 78% gain is not isolated.
   - *(Tables VI–VII, p.4)*
6. SAMPLE COUNTS DO NOT MATCH "30 REPETITIONS": Gemini's per-game matrices and Table V percentages imply 31 Hawk-Dove samples (25.81% = 8/31) and 29 Prisoner's Dilemma samples (17.24% = 5/29). The total is still 90. *(Tables II, V, VI)*
7. WEAK GROUND TRUTH: Fleiss' κ = 0.31 (fair) for GPT-4o samples. Labels use a "correct only if all three agree" rule, which biases labels toward "incorrect" and feeds the imbalance in flag 5. *(Sec. III.D, p.3; Sec. IV.B.2, p.4)*
8. "AGENTS" ≠ AGENTIC: the authors call the components agents, but the control flow is fixed (Algorithm 1). I coded fixed-pipeline-with-feedback. *(Sec. II.A, p.2)*
9. RESEARCHER NOTE (CROSS-REF): #21 (common framework), by the same group, lists two earlier NL → Prolog works by these authors (see #21, reviewer flag 6). Neither is in this PDF's reference list [1]–[14]. If either is screened, it will raise the same E1 question. *(References, p.5)*

## Revision log (protocol v1.1, 2026-11-24)

1. Bibliographic data — Study ID: (missing) → 20. Reason: protocol §7.1 Study ID field.
2. Bibliographic notes — "Related work by the same group: Paper 21 …" → researcher note with cross-ref "#21 (common framework)" and the confirmed reference [7] (References, p.5). Reason: §7.3 cross-reference rule.
3. Eligibility decision — "borderline (leaning exclude, E1)" → "borderline"; the leaning moved into the reason. Reason: §7 cell rule. Decision unchanged.
4. Exclusion codes — "E1 (candidate)" → "E1"; "candidate" moved into the reason. Reason: §7 cell rule.
5. Eligibility reason — added a note that E1 under the revised v1.1 wording ("translation of non-mathematical reasoning into logic programs") makes this a candidate for E1, decision kept borderline; added the E1 label. Reason: protocol §5 (revised E1).
6. Eligibility reason — "English, 2025, inside the range" → explicit E5 check against Jan 2022 – search date (2026): in range; E2/E3/E4/E6/E7 checked explicitly. Reason: protocol §5 / §7.3 date range.
7. Eligibility justification — "together with #9 and #18" → researcher note "#9 (Don't Trust) and #18 (prover judge)". Reason: §7.3 cross-reference rule.
8. Models used — weights "closed (inferred)" → "not reported" for GPT-4o and Gemini 1.0 Pro; justification added. Reason: §7.3 model openness rule.
9. Feedback signals — "proof search/prover result (Prolog solver query evaluation)" → "proof search/prover result"; qualifier moved to justification. Reason: §7 cell rule.
10. Context handling — removed the "Other:" prefix (free-text field). Reason: §7.1 (`context_handling` is free text).
11. Formalized object — value unchanged (Other); justification notes expression/formula as an alternative. Reason: transparency for the derived field.
12. Granularity level (derived) — (missing) → Other, derived per §7.2 from formalized_object=Other and scope=set of independent problems. Reason: protocol §7.2. (The verification report suggested Expression; that would require recoding formalized_object, which is the researcher's call.)
13. Input domain — long "Other: …" description → "Other: LLM-generated game-theoretic reasoning"; details moved to justification. Reason: §7 cell rule.
14. Input format — "natural language (LLM-generated reasoning text)" → "natural language". Reason: §7 cell rule.
15. Target formal system — "Other: Prolog (SWI-Prolog) queries over a custom game-theory logic program" → "Other: Prolog (SWI-Prolog)"; details moved to justification. Reason: §7 cell rule.
16. Libraries used — "none (custom logic program; …)" → "none"; qualifier moved to justification. Reason: §7 cell rule.
17. Datasets / benchmarks — long name + qualified status → "Other: obfuscated … reasoning samples (unnamed)" | "introduced by this paper"; details moved to justification; paper_type stays method under the §7.3 resource flag. Reason: §7 cell rule, §7.3.
18. Evaluation types — "semantic-human (indirect …)" + "downstream (…)" → "downstream". Reason: humans judge reasoning correctness, not formalization faithfulness (Sec. III.D); §7.3 syntactic-vs-downstream rule; verification report item.
19. Human in the loop — value unchanged ("human only in evaluation", valid v1.1 value); justification adds Algorithm 1 / Sec. III.D. Reason: protocol §7.1.
20. AI strategy — unchanged (prompting; fixed-pipeline-with-feedback, both valid v1.1 values; §7.3 fixed-pipeline-vs-agentic rule already applied).
21. Artifacts released — Data → repository URL + "reasoning samples: not reported"; Models "not applicable (closed API models)" → "not released". Reason: §7.1 controlled form, §7.3 model openness.
22. Reviewer flag 1 — added revised E1 wording and Study ID + short-name cross-refs. Reason: §5, §7.3.
23. Reviewer flag 4 — added the opposite FN/FP convention in Sec. III.D (p.3) and Sec. II.D (p.2), confirmed against the PDF. Reason: verification report.
24. Reviewer flag 9 — removed claims about the content of #21 (titles/venues of the earlier works) → researcher note pointing to #21 flag 6. Reason: §7.3 cross-reference rule.
