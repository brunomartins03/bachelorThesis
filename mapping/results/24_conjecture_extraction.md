# Conjecture extraction for proof autoformalization

*Simon Sorg, Wenda Li, Soumya Banerjee* — 2025 — SIMBIG 2025 (12th International Conference on Information Management and Big Data), Communications in Computer and Information Science, vol. 2895

## Bibliographic data

| Field | Value | Basis | Confidence | Location |
|---|---|---|---|---|
| Study ID | 24 | stated | high | Results file prefix (`24_conjecture_extraction.md`) |
| Title | Conjecture extraction for proof autoformalization | stated | high | Title, p.1 |
| Authors | Simon Sorg; Wenda Li; Soumya Banerjee | stated | high | Author block, p.1 |
| Year first version | 2025 | inferred | low | Scopus/WoS records (conference held Oct 29–31, 2025; proceedings published 2026) |
| Venue | SIMBIG 2025 (12th International Conference on Information Management and Big Data, Lima, Peru), Communications in Computer and Information Science vol. 2895, pp. 510–521 | stated | high | Scopus and Web of Science records in `mapping/temp/search_results.xlsx`; not printed in the PDF |
| Venue type | conference | stated | high | Scopus "Document Type: Conference paper"; WoS conference fields |
| Peer review status | peer-reviewed | inferred | medium | Scopus/WoS records (conference proceedings, publication stage "Final") |
| arXiv ID | not reported | stated | high | — |
| DOI | 10.1007/978-3-032-20322-9_35 | stated | high | Scopus and WoS records; not printed in the PDF |

Notes:

- **Version:** the PDF (from ResearchGate) is an author version in Springer LNCS/CCIS layout with no venue, date or DOI. Its PDF metadata date is 2 Sep 2025. Venue, pages and DOI come from the database records of the search (same paper, same title and authors), as allowed by the version-resolution step.
- **Year first version:** 2025 if the conference presentation (Oct 2025) counts as the first version; the databases give 2026, the year of the proceedings. Kept as an open version-resolution item (TODO.md).
- **Missing text in the PDF:** several words typeset in code font are blank in this PDF, both in the text layer and when rendered (e.g., the hammer tactics "as [1]: , , and ," on p.7, and "run ___ to guarantee" on p.6). Table 1 names one of them, Aesop.

## Eligibility

**Decision:** exclude  
**Exclusion codes:** E7

**Reason:** The published version (SIMBIG 2025, CCIS vol. 2895) could not be accessed. The only available full text is an incomplete author version: it has no venue, the models used are not named, words typeset in code font are blank, and the appendix it refers to is missing. Excluded by the researcher on 2026-12-03 under E7, since the full text needed to chart the study reliably is unavailable. The extraction below is kept for the record and is not used in the map. Topic, language and date range would otherwise qualify.

**Basis:** stated · **Confidence:** high · **Location:** Abstract, p.1

> We introduce conjecture extraction, a novel proof autoformalization pipeline tailored to Lean 4 that decomposes an informal proof into individual lemmas (conjectures), formalizes and proves each in isolation, and then reassembles them

## Paper type

method

**Basis:** stated · **Confidence:** high · **Location:** Sec. 1 (contributions), p.2

> We present conjecture extraction, a proof autoformalization method designed for Lean 4, compatible with whole-proof generation models.

*Justification:* The second contribution is an open-source implementation, not a dataset. The 424 web-scraped informal Putnam proofs are not presented as a named contribution, so the resource flag does not apply.

## AI strategy

- prompting
- fixed-pipeline-with-feedback
- retrieval-augmented

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 3 pp.4–6; Fig. 2 p.12; Fig. 3 p.12

> we query the LLM to generate a formalization, pass it to the Lean REPL [9], and retry if the formalization is erroneous, as shown in Figure 2.

*Justification:*
- **Prompting:** an LLM extracts conjectures from the informal proof given a short prompt, and conjectures are formalized with one-shot in-context learning (Sec. 3, p.4; Fig. 2).
- **Fixed pipeline with feedback:** formalize → type-check in the Lean REPL → retry up to 10 times; unproven conjectures are re-enqueued; extraction is repeated for five rounds. The control flow is fixed by the authors, so it is not agentic.
- **Retrieval-augmented:** proven conjectures are embedded with the ReProver retrieval encoder and the k = 10 nearest are injected as hypotheses when proving a conjecture (Sec. 3 "Premise selection", pp.5–6).
- **Not coded reinforcement-learning:** the implementation supports online RL for autoformalization and ATP (abstract, Sec. 3 "Technical details"), but no experiment reports RL training.
- **Not coded neuro-symbolic:** hypothesis rejection (proving False from a conjecture's assumptions) and hammer tactics filter or prove conjectures; they are part of proving, not of translation. Defensible alternative.

## Models used

| Name | Weights | Size | Role |
|---|---|---|---|
| GPT-4o | closed | not reported | Conjecture extraction from informal proofs (inferred, see justification) |
| Unnamed general-purpose LLM | not reported | not reported | Autoformalization of conjectures (one-shot in-context) |
| Unnamed specialized autoformalization model for competition problems (cites ref. [17]) | not reported | not reported | Autoformalization of conjectures |
| ReProver (tactic generator and retrieval encoder) | open | 300M | Proof-step prover; premise embedding |
| Self-Play Theorem Prover (STP) | open | not reported | Whole-proof prover |

**Basis:** inferred · **Confidence:** low · **Location:** Sec. 3 pp.4–5; Sec. 4 p.7

> For DSP, [1] similarly use GPT-4o [6] to generate one proof sketch per problem.

*Justification:* The paper never names the conjecture-extraction LLM; "similarly" suggests GPT-4o, which is the only LLM named. The two autoformalizers are described but not named. InternLM2-StepProver and InternLM2.5-StepProver appear only as published comparison points (Sec. 4, Fig. 4) and are not run, so they are not listed. Openness of ReProver and STP follows their public release (instructions.md).

## Feedback signals

- compiler/type-checker errors
- proof search/prover result

**Basis:** stated · **Confidence:** high · **Location:** Sec. 3, pp.4–6

> If a conjecture could not be proven, it is re-enqueued for proof search.

*Justification:* Type-check failure triggers a new formalization attempt (Fig. 2). Prover results decide re-enqueuing, hypothesis rejection (a proof of False discards the conjecture) and which proven conjectures become premises. Whether the error message itself is passed back to the LLM is not stated.

## Context handling

Proven conjectures become a growing library: the 10 most similar ones are retrieved and injected as hypotheses into the next conjecture ("hypothesis injection"); conjectures extracted from one informal proof are proved separately and recomposed into the proof of the original theorem.

**Basis:** stated · **Confidence:** high · **Location:** Sec. 3 "Premise selection", pp.5–6; Sec. 3 "Proof checking", p.6

> Transforming proven premises into hypotheses by extracting their types and appending the types directly to the theorem statement as hypotheses, which we term hypothesis injection.

*Justification:* The conjecture-extraction prompt also contains the informal statement, the informal proof and the formal statement of the problem (Sec. 3, p.4). Each conjecture lives in its own namespace to avoid name collisions (p.5). Mathlib premises are not mentioned.

## Formalized object

- theorem/lemma statement
- proof

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 3, p.4; Sec. 1, p.1

> Few works focus on proof autoformalization, translating existing informal proofs into their formalized counterparts [7].

*Justification:* Conjectures (lemma statements) are autoformalized from the informal proof; the end product is a formal proof of a given formal problem statement. The proof itself is found by ATP, not translated line by line.

## Scope

set of independent problems

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 4, pp.7–8

> We test proof-step generation using ReProver [24] on PutnamBench [16].

*Justification:* Problems are independent benchmark items; the dependencies handled are between conjectures of one proof, and the shared store of proven conjectures.

## Granularity level (derived)

- Statement
- Proof

**Basis:** inferred · **Confidence:** medium · **Location:** —

*Justification:* derived per protocol §7.2 from formalized_object = theorem/lemma statement, proof and scope = set of independent problems.

## Input domain

competition math

**Basis:** stated · **Confidence:** high · **Location:** Sec. 2 "Benchmarks", p.3

> Therefore, our evaluations focus on MiniF2F and PutnamBench.

## Input format

- natural language
- Other: formal Lean 4 problem statement

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 3, p.4

> the informal problem statement, an informal proof of the problem, and a formalized problem statement.

*Justification:* The formal Lean 4 problem statement is part of the input, alongside the informal statement and proof.

## Target formal system

- Lean 4

**Basis:** stated · **Confidence:** high · **Location:** Abstract, p.1

> a novel proof autoformalization pipeline tailored to Lean 4

## Libraries used

not reported

**Basis:** inferred · **Confidence:** medium · **Location:** —

*Justification:* Mathlib is never mentioned; proven conjectures are stored in a Lean project (Sec. 3, p.6).

## Datasets / benchmarks

| Name | Status |
|---|---|
| miniF2F | existing |
| PutnamBench | existing |
| Lean Workbook | existing (discussed only, not used) |
| ProofNet | existing (discussed only, not used) |

**Basis:** stated · **Confidence:** high · **Location:** Sec. 2 "Benchmarks", p.3; Sec. 4, pp.7–8

> For our experiments, we web-scrape informal Putnam proofs of the Internet, leading to 424 samples with informal proofs.

*Justification:* PutnamBench is used with web-scraped informal proofs (424 samples); this augmentation is not named or released as a dataset.

## Evaluation types

- syntactic

**Basis:** stated · **Confidence:** high · **Location:** Sec. 3 "Proof checking", p.6; Table 1, p.7

> If unsolved goals remain or an error is encountered, the proof candidate is considered a failure.

*Justification:* ONLY syntactic, per §7.3: the output is a proof of a given formal statement, checked by Lean. Since the target statement is the benchmark's own, a checked proof is correct for it; the faithfulness of the intermediate conjectures to the informal proof steps is not evaluated.

## Metrics

- proof rate on miniF2F valid and test (pass@1; pass@5×32 with STP)
- number of PutnamBench problems solved
- conjecture counts per pipeline stage (extracted, formalized, not rejected, proven)

**Basis:** stated · **Confidence:** high · **Location:** Table 1 p.7; Sec. 4 pp.7–8; Fig. 5 p.13

> conjecture extraction achieves an absolute improvement of 11.2 percentage points in pass@1 over the Draft, Sketch, and Prove port (DSP) for Lean 4

## Headline results

miniF2F test proof rate 25.9% vs 14.7% for DSP (Pantograph) and 12.7% for Aesop alone (valid: 21.3% / 12.7% / 11.5%). PutnamBench with ReProver: 2 problems solved vs 0. With STP: 144 miniF2F problems after five extraction rounds (pass@5×32) vs 135 without conjecture extraction (pass@32); 1,192 conjectures formalized, 200 proven, 12 rejected.

**Basis:** stated · **Confidence:** high · **Location:** Table 1 p.7; Sec. 4 pp.7–8; Fig. 5 p.13

> After five rounds of conjecture extraction, we cumulatively prove 144 MiniF2F problems.

## Human in the loop

fully automatic

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 3–4, pp.4–8

> We open-source an implementation merging conjecture generation, autoformalization, and ATP via message queueing.

*Justification:* No human step in generation or evaluation.

## Research type

validation research

**Basis:** stated · **Confidence:** high · **Location:** Sec. 3 "Technical details", p.6

> Our evaluations show promising results, but should mostly be considered preliminary.

*Justification:* A new technique evaluated on benchmarks; the authors call the results preliminary.

## Research method

controlled experiment/benchmark evaluation

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 4, pp.7–8

> As conjecture extraction can be used with any ATP tool, we test it with hammers, proof-step, and whole-proof generation models.

## Quality checklist

| Question | Answer | Basis | Confidence | Location | Justification |
|---|---|---|---|---|---|
| Q1 method clearly described | partial | inferred | medium | Sec. 3, pp.4–7 | Pipeline steps and parameters (F = 10, T = 32, k = 10) are given. Not reported: which LLMs extract and formalize conjectures, the prompts, the hammer tactics (blank in the PDF), and the appendix the text refers to (absent from this PDF). |
| Q2 empirical evidence | yes | stated | high | Table 1 p.7; Sec. 4 p.8; Fig. 5 p.13 | Small and preliminary: single runs, no statistics. |
| Q3 peer review status identifiable | no | stated | high | — | The PDF has no venue; it was identified from the database records. |

## Artifacts released

| Item | Value |
|---|---|
| Code | stated as released (open source); no URL in the PDF |
| Data | not reported |
| Models | stated as released; no URL in the PDF |

**Basis:** stated · **Confidence:** medium · **Location:** Abstract, p.1

> We release our code and models to foster further research in large-scale formalized mathematics.

## Stated limitations

- The evaluation is preliminary
- STP was not trained to use additional premises, so premises are injected as hypotheses
- Hypothesis injection fails on one pretty-printing edge case (definite integrals)
- Conjectures that cannot be formalized in 10 attempts are dropped

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 3, pp.5–6

> Our evaluations show promising results, but should mostly be considered preliminary.

*Justification:* Collected from the method section; there is no limitations section.

## Stated future work

- Explore further uses of the open-source pipeline (online training of ATP models, large-scale training)
- Scale formalization across diverse proof assistants

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 3 p.6–7; Abstract p.1; Sec. 5 p.8

> We encourage researchers to explore more possibilities of the new pipeline, hoping our contribution will facilitate open-source AI for formalization.

## Document-level relevance

Direct but partial. The method decomposes one informal proof into interdependent lemmas, keeps a growing store of proven lemmas reused as premises across problems, and recomposes them; the authors aim it at "large-scale proof autoformalization" for formalization projects. It still works on independent competition problems.

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 5, p.8

> conjecture extraction represents a promising new direction for tackling the challenges of large-scale proof autoformalization, aimed at aiding mathematicians working on formalization projects.

*Justification:* Lemma decomposition and a reusable store of proven results are the mechanisms a document-level pipeline needs.

## Candidate keywords

- proof autoformalization
- conjecture extraction / proof decomposition
- Lean 4
- type-check-and-retry loop
- premise retrieval
- hypothesis injection
- whole-proof generation
- comparison with Draft, Sketch, and Prove

**Basis:** inferred · **Confidence:** high · **Location:** Abstract, p.1

> Unlike prior sketch-based methods, our approach is compatible with end-to-end proof generation models

*Justification:* Keywords chosen to describe the approach.

## Reviewer flags

1. UNVERIFIED: extracted on 2026-12-03 from the ResearchGate author version; check against the PDF before use. *(—)*
2. VERSION: venue, pages and DOI come from the Scopus/WoS records, not from the PDF; compare with the published CCIS version if accessible. *(—)*
3. MISSING TEXT: code-font words are blank in the PDF (hammer tactics, p.7; build command, p.6; tactics in "Premise selection" strategy 1, p.5). *(pp.5–7)*
4. MISSING APPENDIX: "Specific details for individual parts of the implementation can be found in the appendix", but the PDF has no appendix. *(Sec. 3, p.6)*
5. UNNAMED MODELS: the conjecture-extraction LLM (GPT-4o inferred from "similarly") and both autoformalizers are not named. *(Sec. 3 p.4; Sec. 4 p.7)*
6. ABSTRACT vs. EVIDENCE: the abstract presents an "online reinforcement-learning loop to optimize both conjecture generation and proof search", but no RL result is reported. *(Abstract p.1; Sec. 4)*
7. COMPARISON: DSP numbers are taken from [1] (Pantograph), not rerun; "pass@1" for conjecture extraction still allows up to 10 formalization retries per conjecture. The STP comparison is pass@5×32 vs pass@32, i.e., more compute. *(Sec. 4, pp.7–8)*
8. INCONSISTENCY: Fig. 5 shows 1,221 extracted and 1,192 formalized conjectures; the text says "1192 conjectures are extracted and formalized". *(Sec. 4 p.8; Fig. 5 p.13)*
9. CONTAMINATION: miniF2F and PutnamBench are public; the provers may have seen them in training. Not discussed. *(—)*
10. ONLY SYNTACTIC evaluation; the conjectures' faithfulness to the informal proof steps is never checked. *(Sec. 4)*
