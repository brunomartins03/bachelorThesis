# AI-Assisted Autoformalization of Combinatorics Problems in Proof Assistants

*Long Doan, ThanhVu Nguyen* — 2025 — ICSE-NIER 2025 (2025 IEEE/ACM 47th International Conference on Software Engineering: New Ideas and Emerging Results)

## Bibliographic data

| Field | Value | Basis | Confidence | Location |
|---|---|---|---|---|
| Study ID | 1 | stated | high | Results file prefix (`1_combinatorics.md`) |
| Title | AI-Assisted Autoformalization of Combinatorics Problems in Proof Assistants | stated | high | Title, p.1 |
| Authors | Long Doan; ThanhVu Nguyen | stated | high | Author block, p.1 |
| Year first version | 2025 | inferred | medium | Header/footer, p.1 |
| Venue | ICSE-NIER 2025 (2025 IEEE/ACM 47th International Conference on Software Engineering: New Ideas and Emerging Results) | stated | high | Header/footer, p.1 |
| Venue type | conference | inferred | high | Sec. I, p.1 |
| Peer review status | peer-reviewed | inferred | high | Acknowledgment, p.4 |
| arXiv ID | not reported | stated | high | — |
| DOI | 10.1109/ICSE-NIER66352.2025.00006 | stated | high | Footer, p.1 |

Notes:

- **Year first version:** Only the 2025 proceedings version is visible in the PDF. Any earlier preprint is not reported, so first-version year = proceedings year.
- **Venue type:** NIER is a track of the ICSE conference for short new-ideas papers (new-ideas / short-paper track; qualifier moved here from the value).
- **Peer review status:** Published in IEEE ICSE-NIER proceedings, and the authors thank anonymous reviewers.
- **arXiv ID:** No arXiv identifier appears in the PDF.

## Eligibility

**Decision:** include  
**Exclusion codes:** none

**Reason:** Presents an LLM-based system that translates informal (English) combinatorics problems into Lean statements, with a small evaluation. English; full text accessible. E5: the protocol date range is Jan 2022 – search date (2026); the paper (2025, ICSE-NIER proceedings) is in range.

**Basis:** stated · **Confidence:** high · **Location:** Abstract, p.1

> We introduce AutoForm4Lean, a system designed to leverage LLMs to aid in formalizing combinatorics problems for LEAN.

## Paper type

method+resource

**Basis:** inferred · **Confidence:** medium · **Location:** Abstract p.1; Sec. IV p.4

> this project seeks to provide a comprehensive collection of formalized combinatorics problems ... in the end, we obtain a dataset of 100 combinatorics problems.

*Justification:* Main contribution is a method (AutoForm4Lean). Per the protocol §7.3 resource flag (a new dataset presented as a stated contribution, whether or not released), '+resource' is kept: the abstract and Sec. I present the dataset as a project contribution ('aims to provide a new dataset of combinatorics problems in LEAN'), and Sec. IV reports a 100-problem dataset. The dataset is unnamed, not released (see artifacts_released) and described as preliminary; plain 'method' would also be defensible if '+resource' is restricted to named datasets.

## AI strategy

- prompting
- fixed-pipeline-with-feedback

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. III-C(a), pp.3-4

> AutoForm4Lean uses LLM to analyze the error message from LEAN and synthesize a repaired candidate ... The loop terminates when either the queue is empty or AutoForm4Lean reaches a maximum number of iterations.

*Justification:* The authors fix the control flow: a queue of candidates goes compile → LLM repair → re-queue until the queue is empty or a maximum iteration count is reached. That makes it fixed-pipeline-with-feedback, not agentic: the LLM never chooses actions or tools. The best variant adds few-shot in-context examples ('iterative + ICL'), i.e. prompting. Fine-tuning is NOT listed: Sec. IV says the dataset 'is then used to train the underlying LLMs', but the experiments compare only oversampling, iterative and ICL, and the authors say training a specialized LLM is something for the future (see reviewer_flags). Several LLM roles exist (generator, falsifier, formalizer, verifier), but they run as sequential pipeline stages rather than interacting agents, so multi-agent is not listed. The LLM-critic filter is recorded under feedback_signals. The dataset-side components (LLM-generated synthetic problems filtered by an LLM-synthesized Python counterexample falsifier, Sec. III-A/B) are not part of the informal→formal translation, so they are recorded here rather than as an ai_strategy value (previously 'Other: …').

## Models used

| Name | Weights | Size | Role |
|---|---|---|---|
| GPT-4o | not reported | not reported | Baseline in the motivating example only (64 candidates, 3 compile) |
| LLM used inside AutoForm4Lean (formalizer, repairer, verifier, problem generator, falsifier) | not reported | not reported | Model name not stated; Fig. 2 uses an OpenAI-style logo for each LLM component |

**Basis:** stated · **Confidence:** low · **Location:** Sec. II-A, p.2; Fig. 2, p.3

> we apply the latest LLM GPT-4o [26] from OpenAI (the maker of ChatGPT) to our counting example and ask it to candidate statements in LEAN.

*Justification:* The only model named is GPT-4o ('from OpenAI'), and only for the motivating baseline. The paper does not state its weight openness, so it is 'not reported' per protocol §7.3. The paper never says which LLM AutoForm4Lean uses in Table I. Treating the Fig. 2 logos as OpenAI models would be an inference, so it is not recorded as a value.

## Feedback signals

- compiler/type-checker errors
- LLM critic/judge

**Basis:** stated · **Confidence:** high · **Location:** Sec. II-A and II-B, p.2

> If errors exist, AutoForm4Lean uses LEAN feedback to help LLM improve its synthesis process. ... AutoForm4Lean includes an LLM-based checker to determine and filter incorrect candidates.

*Justification:* Lean error messages drive the repair loop. An LLM checker filters candidates on type correctness, completeness, faithfulness and logical correctness (Sec. III-C(b), p.4). The Python counterexample falsifier checks the generated informal problems, not the formalizations, so it is not a feedback signal for translation.

## Context handling

none

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. III-C(b), p.4; Fig. 1, p.3

> Completeness: Are helper definitions (e.g., functions, abbreviations, constructions) properly formalized (with proofs where applicable)?

*Justification:* Each problem is formalized in isolation; helper definitions are generated inline within each formalization. No mechanism for retrieving Mathlib premises or managing cross-problem dependencies is described. Auxiliary definitions such as valid_subset_general are produced inside the candidate formalization.

## Formalized object

- theorem/lemma statement
- definition

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. II, p.2

> translate the combinatorial statement on the number of subsets fitting a criterion (left-hand side) to a proper LEAN statement.

*Justification:* The target is the theorem statement. 'definition' is included because candidates also define helper functions (e.g., valid_subset_general) that the verifier checks. Proofs are future work.

## Scope

set of independent problems

**Basis:** inferred · **Confidence:** high · **Location:** Sec. IV, p.4

> we collect 10 combinatorics problems from math textbooks and contest forum

*Justification:* Each problem is formalized separately, with no dependency between items.

## Granularity level (derived)

- Statement
- Definition

**Basis:** inferred · **Confidence:** medium · **Location:** —

*Justification:* derived per protocol §7.2 from formalized_object=theorem/lemma statement, definition and scope=set of independent problems.

## Input domain

mixed

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. IV and footnote 1 (artofproblemsolving.com), p.4

> we collect 10 combinatorics problems from math textbooks and contest forum

*Justification:* Seeds come from textbooks and a competition forum (AoPS). Everything is combinatorics, and seeds are rewritten into abstract 'prove that there are f(n,m,k) ways...' problems (Sec. III-A).

## Input format

natural language

**Basis:** stated · **Confidence:** high · **Location:** Sec. III, p.2

> we give the LLM existing combinatoric problems (the informal "English" problems) as seeds

## Target formal system

- Lean 4

**Basis:** inferred · **Confidence:** medium · **Location:** Fig. 1, p.3; Ref. [21], p.5

> Fig. 1 candidates use Finset.range, Nat.choose, Finset.sum; ref [21] cites https://leanprover-community.github.io/mathlib4_docs/

*Justification:* The paper says only 'LEAN' and never gives a version. Lean 4 is inferred from the Mathlib-4 naming in Fig. 1 and the mathlib4 documentation reference.

## Libraries used

Mathlib

**Basis:** inferred · **Confidence:** low · **Location:** Sec. I-II, pp.1-2; Fig. 1, p.3

> We will contribute our results to the LEAN community, e.g., to enrich its mathlib library with formalized combinatorics concepts and theorems.

*Justification:* Implicit: Mathlib is discussed and Fig. 1 uses Mathlib identifiers, but the paper never says which imports or library version the pipeline compiles against.

## Datasets / benchmarks

| Name | Status |
|---|---|
| Unnamed AutoForm4Lean combinatorics dataset (100 problems generated from 10 seeds) | introduced by this paper |
| Unnamed set of 10 seed combinatorics problems (textbooks and AoPS forum) | introduced by this paper |

**Basis:** stated · **Confidence:** medium · **Location:** Sec. III p.2; Sec. IV p.4

> About 40% of the generated problems were falsified, and in the end, we obtain a dataset of 100 combinatorics problems.

*Justification:* The 10 seed problems were collected (not created) by the authors; they apparently form the evaluation set, but the paper does not say clearly which 10 problems make up the Table I test set (see reviewer_flags). MMA and Lean Workbook are discussed in Sec. III only as motivation and are not used in any experiment, so they are not listed as datasets used.

## Evaluation types

- syntactic
- semantic-automatic
- semantic-human

**Basis:** stated · **Confidence:** high · **Location:** Sec. IV and Table I, p.4

> # succ. comp meaning successfully compiled by LEAN (i.e., syntactically correct) and correct (LLM) and correct (human) indicating the number of correct formalizations

*Justification:* Not syntactic-only. The semantic-automatic check is an LLM judge. The human judges are the authors themselves ('a human evaluator (us)').

## Metrics

- number successfully compiled (out of 10)
- number correct as judged by LLM verifier (out of 10)
- number correct as judged by human (out of 10)

**Basis:** stated · **Confidence:** high · **Location:** Table I, p.4

> # suc. comp. | # correct (LLM) | # correct (human)

## Headline results

On 10 combinatorics problems: Iterative+ICL 10/10 compile, 7/10 correct (LLM), 8/10 correct (human); Iterative 9/10, 6/10, 6/10; Oversampling (64 candidates, no repair) 7/10, 6/10, 6/10. Motivating example: GPT-4o produced 3/64 compiling candidates.

**Basis:** stated · **Confidence:** high · **Location:** Table I and Sec. IV, p.4; Sec. II-A, p.2

> the iterative + ICL approach outperforms the other two, with 10/10 formalizations successfully compiled and 8/10 formalizations considered correct.

## Human in the loop

human only in evaluation

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. IV, p.4

> the number of correct formalizations as judged by the LLM-based verifier and a human evaluator (us).

*Justification:* Generation is automatic and the authors act as human judges. The ICL examples are added 'to manually guide the LLM's behaviors' (Sec. IV), i.e. a fixed set of demonstrations from the authors' dataset placed in the prompt. Under protocol §7.3 a human choosing context *during generation* would set 'human assists during generation'; here the paper describes no per-problem human choice or interaction while the system runs, only prompt design beforehand, so the value stays 'human only in evaluation' (confidence medium; recode if the demonstrations turn out to be picked per problem).

## Research type

solution proposal

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. I, p.1

> In this NIER paper, we propose a new system, AutoForm4Lean ... preliminary results show that AutoForm4Lean can generate correct formalizations

*Justification:* A new-ideas paper with a prototype and a preliminary evaluation on 10 problems, which is short of a full validation. 'Validation research' is also defensible because there is a lab comparison of three variants.

## Research method

controlled experiment/benchmark evaluation

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. IV, p.4

> In this preliminary study, we compare three approaches: (i) oversampling ... (ii) iterative ... (iii) iterative + in-context learning (ICL)

*Justification:* A small controlled comparison of three configurations on one 10-item set, alongside prototyping. Given the scale, 'prototyping' would also be a reasonable label.

## Quality checklist

| Question | Answer | Basis | Confidence | Location | Justification |
|---|---|---|---|---|---|
| Q1 method clearly described | partial | inferred | medium | Sec. III-C, p.3 | The pipeline is described at a high level. Missing: the LLM used, prompts, maximum iteration count, number of ICL examples, how a single output per problem is chosen from many candidates, and whether any training happened. |
| Q2 empirical evidence | yes | stated | high | Table I, p.4 | Yes, but very small: 10 problems and no statistics. |
| Q3 peer review status identifiable | yes | stated | high | p.1 | — |

## Artifacts released

| Item | Value |
|---|---|
| Code | not released |
| Data | not released |
| Models | not released |

**Basis:** stated · **Confidence:** high · **Location:** Sec. I-II, pp.1-2

> We will contribute our results to the LEAN community, e.g., to enrich its mathlib library

*Justification:* No URLs to code, data or models. The release is only stated as an intention.

## Stated limitations

- No dedicated limitations section
- The dataset is 'tiny' (100 problems)
- Lean error messages can be ambiguous and cryptic (e.g., meta-variables like ?m.4640)
- LLM hallucination can produce meaningless or incorrect generated problems, which is why the falsifier exists
- Benefits of ICL may diminish as the dataset grows

**Basis:** stated · **Confidence:** medium · **Location:** Sec. III-B p.3; Sec. III-C p.4; Sec. IV p.4

> We note that error messages from LEAN can be ambiguous and difficult to debug.

*Justification:* Collected from scattered remarks, since there is no limitations section.

## Stated future work

- Generate a larger, more diverse combinatorics dataset
- Train a specialized LLM for combinatorics autoformalization
- Synthesize full Lean proofs for combinatorics problems
- Contribute formalized combinatorics to Mathlib

**Basis:** stated · **Confidence:** high · **Location:** Sec. V, p.4

> we next plan to use the generated dataset and ideas here to synthesize the full proof steps in LEAN for combinatorics problems

## Document-level relevance

Minimal. Problems are formalized independently. The only related point is the observation that Mathlib lacks core combinatorics concepts (generating functions, recurrence relations), so formalizations must invent helper definitions inline. This is a library-coverage issue that matters when formalizing longer combinatorics texts.

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. I, p.1

> its collection of theorems and lemmas in combinatorics is underdeveloped and misses major combinatorics concepts including generating functions and recurrence relations.

*Justification:* The paper does not address document-level formalization itself; this relevance is my interpretation.

## Candidate keywords

- combinatorics
- Lean
- compiler-feedback repair loop
- iterative bug-fixing
- LLM-as-judge verification
- in-context learning
- synthetic data generation
- counterexample-based falsification
- software-engineering techniques for autoformalization

**Basis:** inferred · **Confidence:** high · **Location:** Abstract, p.1

> By combining LLMs with techniques from software engineering and formal methods such as validation and synthesis

*Justification:* Keywords chosen to describe the approach.

## Reviewer flags

1. CONTRADICTION about training: Sec. IV says the generated dataset 'is then used to train the underlying LLMs for autoformalization and correctness checking', yet the compared methods are only oversampling, iterative and iterative+ICL, and the authors later say 'training a specialized LLM is likely to become a more effective strategy' (future tense). Sec. III-C also says 'we use it to train LLMs'. It is unclear whether any weight update happened. I did not code fine-tuning. *(Sec. III-C p.3; Sec. IV p.4)*
2. Abstract/conclusion claim that the system works 'more effectively than the current state-of-the-art LLMs' / 'compared to the state-of-the-art'. Evidence: one motivating example with GPT-4o (3/64 compile) and an internal oversampling baseline. No existing autoformalization system or public benchmark is compared. *(Abstract p.1; Sec. II-A p.2; Sec. V p.4)*
3. Very small evaluation: 10 problems, one run, no variance. Differences between variants are 1–3 problems. *(Table I, p.4)*
4. Possible test/demonstration leakage: the ICL examples come from 'our dataset', which was generated from the same 10 seed problems that apparently form the test set. The test set's identity and its separation from the ICL pool are not described. *(Sec. IV, p.4)*
5. The human evaluators are the authors ('a human evaluator (us)'). No blinding, no inter-rater agreement, no evaluation criteria beyond the LLM checker's four criteria. *(Sec. IV, p.4)*
6. Unequal compute budgets: oversampling draws 64 candidates and the iterative variant starts from 5 plus repairs. The paper does not say how one per-problem outcome is derived from many candidates (any-compiles? first?) or how the candidate judged for correctness is selected. *(Sec. IV, p.4)*
7. The LLM behind AutoForm4Lean is never named, and prompts, maximum iterations and decoding settings are not reported. Reproducibility is low. *(Whole paper)*
8. Loose use of 'correct': Sec. II-A says the prototype produced '2 correct LEAN statements', but Sec. II-B then says only one of the two is semantically correct. Sec. IV also uses 'generate formalizations (problem generation)' for generating informal problems. *(Sec. II-A/II-B p.2; Sec. IV p.4)*
9. Lean version not stated; 'Lean 4' is inferred from Fig. 1 identifiers and the mathlib4 docs reference. *(Fig. 1 p.3; Ref [21] p.5)*
10. Categorization difficulty: paper_type (method vs method+resource) and research_type (solution proposal vs validation research) are both borderline for a NIER paper with preliminary results. *(—)*

## Revision log (protocol v1.1, 2026-11-24)

All changes re-checked against the attached PDF (Zotero 7XF236C9). The eligibility decision (include) is unchanged.

1. **Study ID:** (absent) → 1. Reason: protocol §7.1 (numeric file prefix).
2. **Venue type:** "conference (new-ideas / short-paper track)" → "conference". Reason: cell rule §7.1; the qualifier was moved to the Notes.
3. **Eligibility reason (E5):** "E5 cannot be checked … placeholder" → "in range (2025 ∈ Jan 2022 – 2026)", with full-text accessibility recorded. Reason: §5 / §7.3 date range.
4. **Paper type justification:** method+resource kept and justified by the §7.3 resource flag (dataset presented as a contribution in the Abstract and Sec. I, release status in artifacts_released). Reason: §7.3. The value is unchanged.
5. **AI strategy:** removed "Other: LLM-generated synthetic problems filtered by an LLM-synthesized Python counterexample falsifier". It is now described in the justification. Reason: it is dataset-side, not part of the informal→formal translation; §7.1 says to use "Other" only when nothing fits. Final values: prompting; fixed-pipeline-with-feedback.
6. **Models used, GPT-4o weights:** closed → not reported. Reason: §7.3 model openness (the PDF only says "from OpenAI", Sec. II-A).
7. **Context handling:** "none (each problem … described)" → "none". Reason: cell rule; the explanation was moved to the justification.
8. **Granularity level (derived):** new field = Statement; Definition. Reason: §7.2, from formalized_object = theorem/lemma statement, definition and scope = set of independent problems.
9. **Libraries used:** "Mathlib (implicit)" → "Mathlib". Reason: cell rule; "implicit" was moved to the justification.
10. **Datasets / benchmarks:** the two introduced sets were renamed to "Unnamed …" names without qualifiers ("evaluation set, apparently", "collected, unnamed" were moved to the justification). The MMA and Lean Workbook rows ("existing (discussed only, not used)") were removed from the table and recorded in the justification. Reason: cell rule; canonical names (§7.3); these datasets are only mentioned in the PDF (Sec. III) and not used.
11. **Human in the loop:** value unchanged ("human only in evaluation"). The justification was expanded with the §7.3 rule: the ICL demonstrations are fixed prompt design (Sec. IV) and there is no per-instance human choice during generation.
12. **Not changed (could not be verified against the PDF):** the Models-used note that Fig. 2 shows an OpenAI-style logo per LLM component. Fig. 2 is image-only and page rendering is unavailable.
13. **Not changed (decision left to the researcher):** research_type stays "solution proposal". The protocol has no rule for preliminary NIER evaluations, and the alternative (validation research) is flagged in reviewer flag 10.
