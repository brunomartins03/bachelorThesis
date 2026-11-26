# MASA: LLM-Driven Multi-Agent Systems for Autoformalization

*Lan Zhang, Marco Valentino, André Freitas* — 2025 — Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing: System Demonstrations (EMNLP 2025 Demo Track)

## Bibliographic data

| Field | Value | Basis | Confidence | Location |
|---|---|---|---|---|
| Study ID | 10 | stated | high | File prefix (`10_masa.md`) |
| Title | MASA: LLM-Driven Multi-Agent Systems for Autoformalization | stated | high | Title, p.1 (proc. p.615) |
| Authors | Lan Zhang; Marco Valentino; André Freitas | stated | high | Author block, p.1 |
| Year first version | 2025 | stated | medium | Page header, p.1 |
| Venue | EMNLP 2025: System Demonstrations, pp. 615–624 | stated | high | Page header and footer, p.1 |
| Venue type | conference | stated | high | Page header, p.1 |
| Peer review status | peer-reviewed | inferred | medium | Page header, p.1 |
| arXiv ID | not reported | stated | high | — |
| DOI | not reported | stated | high | — |

Notes:

- **Authors:** University of Manchester, University of Sheffield, Idiap Research Institute, CRUK Manchester Institute. File name is masa.pdf.
- **Year first version:** The PDF is the proceedings version. It does not show whether an earlier preprint exists. This does not affect E5, because any version from 2022 onwards is in range.
- **Venue type:** EMNLP 2025 System Demonstrations track (proceedings footer, p.1); the track qualifier is kept here, not in the value.
- **Peer review status:** Inferred from the ACL proceedings footer ("Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing: System Demonstrations, pages 615–624"). The PDF itself does not describe the review process.
- **arXiv ID / DOI:** neither is in the PDF, and the Zotero record (JV2MEGMH) has neither.

## Eligibility

**Decision:** include  
**Exclusion codes:** none

**Reason:** Presents and evaluates a framework of LLM agents that translate natural-language statements into Isabelle/HOL and Lean 4, with experiments on miniF2F and ProofNet. English. E5: published 2025 (EMNLP 2025 proceedings), inside the protocol range Jan 2022 – search date (2026), so E5 does not apply.

**Basis:** stated · **Confidence:** high · **Location:** Abstract, p.1

> MASA leverages collaborative agents to convert natural language statements into their formal representations.

## Paper type

method

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. 1, p.1

> In this demonstration paper, we aim to bridge this gap by proposing MASA, a framework that supports the construction of modular agents

*Justification:* The contribution is a software framework (a tool) plus three example systems built with it. No new dataset or benchmark is introduced; the Isabelle/HOL knowledge base is a framework component and is not presented as a resource. If your scheme has a separate "tool/framework" code, this paper fits it better than "method".

## AI strategy

- prompting
- multi-agent
- fixed-pipeline-with-feedback
- retrieval-augmented

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 2 p.616; Sec. 3.3 p.618; Algorithms 1–3 pp.619–620; Sec. 7 p.621

> First, the proposed multi-agent system lacks a central intelligence agent to distribute and control the different agents.

*Justification:*
- **Prompting:** all LLMs are used zero-shot or 3-shot with no weight updates ("Through prompting, LLMs can translate natural language into machine-verifiable languages, provide feedback on formalizations, refine formal codes").
- **Multi-agent:** the evaluated systems combine several LLM instances with distinct roles (autoformalization, soft critique, formal refinement, informal refinement) that pass outputs and critiques to each other, sometimes backed by different LLMs (Alg. 1–2 instantiate separate LLMs m1, m2, m3; e.g. Qwen2.5-7B generates, GPT-4.1-mini critiques). The "hard-critique agent" is the theorem prover, not an LLM. This matches the codebook definition ("several model instances with distinct roles interacting"), which does not require autonomous control.
- **Fixed-pipeline-with-feedback, not agentic:** Algorithms 1–3 hard-code the control flow (generate → prover check → refine if failed; Alg. 3 repeats this for n iterations with a fixed if/else between hard and soft critique). No model chooses its next action or tool call (protocol §7.3), and the authors say there is no controlling agent (quote above). So the "agents" interact only through an author-fixed loop: multi-agent + fixed-pipeline-with-feedback, not agentic.
- **Retrieval-augmented:** a BM25 ImportRetrievalAgent automatically retrieves imports from an Isabelle/HOL knowledge base (automatic retrieval, so §7.3 is met). It is used only in the softmax use case (Sec. 3.3); the benchmark systems in Sec. 4 do not use it. Drop this code if only evaluated components are counted.
- **Not neuro-symbolic:** the only symbolic component is the prover acting as a checker. The "denoising" tool agent uses "non-reasoning methods" but is shown only in Appendix C examples and is not evaluated.

## Models used

| Name | Weights | Size | Role |
|---|---|---|---|
| GPT-4o | not reported | not reported | Sole backend for all agents in the softmax use case (Sec. 3) |
| GPT-4.1-mini | not reported | not reported | Autoformalization, formal/informal refinement, soft critique, and the LLM judge for AF/FC evaluation (Sec. 4) |
| Deepseek-Math-7B | open | 7B | Autoformalization and formal/informal refinement (Tables 1–2) |
| Qwen2.5-7B | open | 7B | Autoformalization and refinement (Table 2, Fig. 2a) |
| Mistral | not reported | not reported | Only as the source of the denoising examples in Appendix C (variant not stated) |

**Basis:** stated · **Confidence:** high · **Location:** Sec. 3 p.617; Sec. 4 p.618; Table 1 caption p.619; Appendix C p.624

> As representative LLMs, we use GPT-4.1-mini, a model from the GPT-4 series (OpenAI, 2024), and open-sourced Deepseek-Math (Shao et al., 2024) and Qwen2.5-7B

*Justification:* Deepseek-Math and Qwen2.5-7B are called "open-sourced" in the paper (stated). The paper does not state weight openness for GPT-4o, GPT-4.1-mini or Mistral (GPT models are reached through an OpenAI model wrapper, p.617), so they are "not reported" per protocol §7.3. Whether Deepseek-Math-7B is the base, instruct or RL variant is not reported. Mistral appears only in the heading of Appendix C.

## Feedback signals

- compiler/type-checker errors
- LLM critic/judge

**Basis:** stated · **Confidence:** high · **Location:** Sec. 3.2, p.617

> (1) Hard: critiques are produced by the relevant theorem prover to assess the syntactic aspects of the formalization; (2) Soft: soft-critique agents follow the concept of LLM-as-a-Judge

*Justification:* Hard critique = Isabelle server or Lean 4 REPL error messages passed to the formal refinement agent. Soft critique = an LLM's binary judgment plus explanation on a user-described "aspect" (e.g. alignment faithfulness), passed to the informal refinement agent.

## Context handling

Library knowledge base with import retrieval (use case only); otherwise none. In the evaluated systems each statement is formalized in isolation, optionally with 3 informal–formal exemplars in the prompt.

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 2 p.616; Sec. 3.3 p.618; Appendix A p.623

> The knowledge base stores information from those libraries so that relevant knowledge can be retrieved to aid an autoformalization process.

*Justification:* The knowledge base holds Isabelle/HOL library items (statement, imports, source theory; Appendix A). The ImportRetrievalAgent uses BM25 to add missing imports. The hard-critique agent also adds "the required formatting and the default importing statement" (footnote 11). How the 3 few-shot exemplars are chosen (fixed or retrieved) is not reported. There is no handling of dependencies between items.

## Formalized object

- theorem/lemma statement
- definition

**Basis:** stated · **Confidence:** high · **Location:** Sec. 3 p.617; Sec. 4 p.618; Fig. 1 p.616

> we explicitly investigate a use case that focuses on formalizing the definition of softmax using multiple agents from MASA.

*Justification:* The benchmark experiments formalize miniF2F and ProofNet statements (Fig. 1 shows a Lean 4 theorem ending in `:= sorry`). Definitions appear only in the single softmax use case. Proofs are not targeted; Appendix C shows the denoising agent removing generated proofs and replacing them with `sorry`.

## Scope

set of independent problems

**Basis:** inferred · **Confidence:** high · **Location:** Algorithm 1, p.619

> Input: informal statements S, (Optional) informal-formal pairs {s, φ}

*Justification:* Every algorithm loops over statements one at a time (`for si ∈ S do`). The use case is a single item.

## Granularity level (derived)

- Statement
- Definition

**Basis:** inferred · **Confidence:** high · **Location:** —

*Justification:* derived per protocol §7.2 from formalized_object = theorem/lemma statement, definition and scope = set of independent problems (rule 3: theorem/lemma statement → Statement; definition → Definition). Definition comes only from the single softmax use case.

## Input domain

mixed

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. 4, p.618

> For benchmarking, we use miniF2F (Zheng et al., 2022), which provides ground-truth formalizations in both Isabelle/HOL and Lean4, and ProofNet

*Justification:* Competition math (miniF2F) + undergraduate math (ProofNet) + one applied definition (softmax). The paper does not describe the level of miniF2F or ProofNet. "Competition" and "undergraduate" come from the benchmarks' titles in the reference list ("formal olympiad-level mathematics"; "undergraduate-level mathematics"), not from the main text. The use case is the softmax function from machine learning, which the abstract calls a "real-world mathematical definition".

## Input format

natural language

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 3.1, p.617

> The autoformalization agent supports the generation of formalization code via an LLM, given a natural language mathematical statement

*Justification:* The input is a string, natural language with inline mathematical notation. The softmax definition contains LaTeX-style formulas, but the paper does not state the encoding.

## Target formal system

- Isabelle/HOL
- Lean 4

**Basis:** stated · **Confidence:** high · **Location:** Sec. 2, p.617; Table 1 p.619

> The current implementation supports Isabelle via its dedicated server and Lean4 through REPL.

*Justification:* Isabelle/HOL is used for the use case and miniF2F (Table 1). Lean 4 is used for ProofNet (Table 1) and for all miniF2F experiments in Table 2 and Fig. 2.

## Libraries used

- Isabelle/HOL library
- Mathlib

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. 2 p.616; Sec. 3.3 p.618; Fig. 1 p.616; Appendix A p.623

> an instance of knowledge base of formal statements and proofs from Isabelle/HOL.

*Justification:* The Isabelle/HOL library feeds the knowledge base and imports such as `Main`, `HOL.Complex`, `HOL.Real`. Mathlib is implicit: it is never named in the text. It appears only as `import Mathlib` in the Lean 4 example in Fig. 1. The Mathlib version and the Isabelle version (footnote 5 links Isabelle2025 docs) are not stated as experimental settings.

## Datasets / benchmarks

| Name | Status |
|---|---|
| miniF2F | existing |
| ProofNet | existing |

**Basis:** stated · **Confidence:** high · **Location:** Sec. 4 p.618; Tables 1–2 pp.619–620

> For benchmarking, we use miniF2F (Zheng et al., 2022) ... and ProofNet(Azerbayev et al., 2023), which provides ground-truth Lean4 code.

*Justification:* miniF2F test split in Isabelle/HOL and Lean 4; ProofNet test split in Lean 4. The Isabelle/HOL knowledge base is a framework component (provenance not stated, not evaluated) and not a dataset/benchmark, so it is recorded under context handling and libraries, not here. Test-set sizes are not stated. The reported percentages fit denominators of 244 (miniF2F; e.g. 65.57% = 160/244) and 182 (ProofNet; e.g. 3.30% = 6/182). This is my arithmetic, not a statement in the paper.

## Evaluation types

- syntactic
- semantic-automatic

**Basis:** stated · **Confidence:** high · **Location:** Sec. 4, pp.618–619

> For syntactic correctness, we use pass rate as the evaluation metric.

*Justification:*
- **Syntactic:** pass rate in the theorem prover.
- **Semantic-automatic:** BLEU-4, ChrF and RUBY against ground-truth formalizations ("proxy metrics"), and GPT-4.1-mini as judge for Alignment Faithfulness (AF) and Formalization Correctness (FC).
- **Not included:** no human semantic evaluation and no downstream provability check.

## Metrics

- Pass rate (% of formalizations accepted by Isabelle / Lean 4)
- BLEU-4, ChrF, RUBY (% similarity to ground truth)
- AF: % of formalizations that GPT-4.1-mini judges aligned with the informal statement
- FC: % that GPT-4.1-mini judges valid and well-formed
- "Both": % that pass and are AF-aligned (Fig. 2 only)

**Basis:** stated · **Confidence:** high · **Location:** Sec. 4 p.619; Tables 1–2; Fig. 2 p.620

> We employ GPT-4.1-mini as the backend LLM in soft-critique agents to assess the percentage of formalizations that satisfy the relevant evaluation aspect.

## Headline results

- **Iterative self-refinement (Alg. 3), miniF2F-test, Lean 4:** 35.25% (Qwen2.5-7B) and 61.89% (GPT-4.1-mini) of formalizations both pass and are AF-aligned.
- **Hard critique + formal refinement (Table 1), GPT-4.1-mini 3-shot:** pass rate rises from 76.23% to 86.48% (miniF2F, Isabelle/HOL) and from 12.09% to 14.84% (ProofNet, Lean 4). When GPT-4.1-mini refines its own output, BLEU-4 drops clearly (e.g. miniF2F 3-shot 32.46 → 25.64; zero-shot 26.13 → 21.78; ProofNet 3-shot 21.35 → 18.98) and ChrF/RUBY mostly drop, except ChrF in the miniF2F zero-shot setting (33.83 → 34.35). When GPT-4.1-mini refines Deepseek-Math outputs, all three similarity scores rise (e.g. ProofNet BLEU-4 6.81 → 10.08); when Deepseek-Math refines its own outputs, they drop.
- **Soft critique + informal refinement (Table 2), miniF2F, Lean 4:** Qwen2.5-7B 3-shot AF/FC is 54.51/62.70. After refinement targeting AF it is 73.77/66.39 when Qwen refines and 93.44/85.25 when GPT-4.1-mini refines.

**Basis:** stated · **Confidence:** high · **Location:** Sec. 1 p.616; Table 1 p.619; Table 2 p.620; Fig. 2 p.620

> Our final iterative self-refinement system achieves 35.25% and 61.89% formalizations that are both syntactically correct and semantically aligned

## Human in the loop

fully automatic

**Basis:** inferred · **Confidence:** medium · **Location:** Fig. 1 caption p.616; Sec. 3 pp.617–618

> The example framework depicts a fully automated pipeline demonstrating how these components interact to formalize a mathematical statement from miniF2F into Lean4.

*Justification:* The value refers to the evaluated systems. Algorithms 1–3 run without human input, and evaluation is fully automatic (prover + LLM judge). In the use case the user writes Python calls and decides which agent to call next after reading each error. That is closer to "human assists during generation", but it is a demonstration, not an evaluated setting.

## Research type

validation research

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. 1 p.615; Sec. 4 p.618

> Experiments using MASA to build and orchestrate multiple agents demonstrate that the framework is flexible, extensible, and capable of providing valuable insights

*Justification:* A new framework evaluated on lab benchmarks. "Solution proposal" is also defensible: it is a demo paper, the use case is one example, and the benchmark evaluation is short (no ablations, no variance, no human evaluation).

## Research method

controlled experiment/benchmark evaluation

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 4, pp.618–620

> To evaluate our implementation, we construct three practical multi-agent systems that utilize these agents in conjunction with LLMs and theorem provers.

*Justification:* Plus prototyping and a single illustrative use case (Sec. 3). Three systems are evaluated on fixed benchmark test splits with automatic metrics.

## Quality checklist

| Question | Answer | Basis | Confidence | Location | Justification |
|---|---|---|---|---|---|
| Q1 method clearly described | partial | inferred | medium | Sec. 2–4; Alg. 1–3 | Architecture and control flow are clear. Missing: prompts, exemplar selection, decoding settings, number of iterations n (0–4 can only be read off Fig. 2), which LLM is the soft critic m2 in Alg. 3, and test-set sizes. |
| Q2 empirical evidence | yes | stated | high | Tables 1–2; Fig. 2 | Quantitative results on two benchmarks with four LLMs. |
| Q3 peer review status identifiable | yes | stated | high | p.1 header | EMNLP 2025 System Demonstrations proceedings. |

## Artifacts released

| Item | Value |
|---|---|
| Code | https://github.com/lanzhang128/multi_agent_autoformalization (runnable notebook: `example_paper.ipynb` in the same repo) |
| Data | same repository ("Code and data are available"); contents not described |
| Models | not applicable (no trained models) |

**Basis:** stated · **Confidence:** high · **Location:** Footnotes 1 and 9, pp.615, 617

> Code and data are available at: https://github.com/lanzhang128/multi_agent_autoformalization

## Stated limitations

- There is no central controlling agent to distribute work among and coordinate the agents.
- Semantic evaluation relies only on high-level LLM judges.

**Basis:** stated · **Confidence:** high · **Location:** Sec. 7, p.621

> Additionally, the semantic evaluation of formalizations is limited to high-level judges.

*Justification:* Inside the results the authors also note that Deepseek-Math has "limited capability in performing formal refinement" and that Qwen2.5-7B stops improving after one iteration. They present these as findings, not limitations.

## Stated future work

- More advanced multi-agent systems (with central control) built on MASA
- Judges with more fine-grained criteria for semantic evaluation

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 7, p.621

> More advanced multi-agent systems still need to be developed, and our implementation can serve as a foundation for such efforts.

## Document-level relevance

minimal

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. 2 p.616; Sec. 3.3 p.618

> Formalizations need to align with existing libraries of the formal language.

*Justification:* The framework includes a library knowledge base and an import-retrieval agent, which are the building blocks you would need for library-aware or multi-item formalization. Nothing here handles dependencies between items, consistency across items, or long inputs, and the only "real-world definition" is softmax. The references include library-construction work by the same first author (Zhang et al., 2024, "Consistent autoformalization for constructing mathematical libraries", EMNLP 2024), so the framework may be intended for that line of work.

## Candidate keywords

- multi-agent autoformalization
- modular framework / toolkit
- critique-and-refine loop
- theorem-prover feedback (hard critique)
- LLM-as-a-judge (soft critique)
- iterative self-refinement
- import retrieval (BM25 over library knowledge base)
- Isabelle/HOL and Lean 4
- miniF2F / ProofNet

**Basis:** inferred · **Confidence:** high · **Location:** Fig. 1, p.616

> The system comprises agent, LLM, knowledge base, retriever, and theorem prover.

*Justification:* Keywords chosen to describe the approach.

## Reviewer flags

1. CIRCULAR SEMANTIC EVALUATION: GPT-4.1-mini is both the soft critic that drives informal refinement (the "G4M+AF/FC" rows in Table 2) and the judge that scores AF and FC. Gains in AF/FC therefore partly measure agreement with the same judge rather than real faithfulness. The same likely applies to Fig. 2, but the text says Alg. 3 uses "a same backend LLM" while the algorithm creates a separate m2 for the soft critic, so the judge used in Fig. 2 is unclear. No human check is reported. *(Sec. 4 p.619; Table 2 caption p.620; Alg. 3 p.620)*
2. THE ABSTRACT OVERSTATES THE USE CASE: the abstract mentions "use cases on real-world mathematical definitions" (plural), but there is only one (softmax), and it ends without a valid formalization. After import retrieval and formal refinement "the inner syntax error is still not fixed". The informal-refinement output in Appendix B is identical to the import-retrieval version that had already failed with "Inner syntax error". *(Abstract p.615; Sec. 3.4 p.618; Appendix B p.624)*
3. THE HEADLINE GAIN FOR QWEN IS SMALL AND COMES WITH A DROP IN PASS RATE: reading Fig. 2a (approximate, from the plot), Qwen2.5-7B's pass rate falls from about 49% at iteration 0 to about 35% after iteration 1, and AF ends lower than it started (about 54% → 49.5%, peak ≈55% at iteration 1). Only "Both" rises, from about 32% to 35.25%. The intro presents 35.25% without this baseline. *(Fig. 2a, p.620; Sec. 1 p.616)*
4. ONLY SYNTACTIC + PROXY SEMANTICS: semantic quality is measured only by n-gram similarity to one reference and by an LLM judge. The authors themselves call BLEU/ChrF/RUBY "proxy metrics", and with GPT-4.1-mini self-refinement they mostly drop while pass rate rises (the paper: "Although some metric scores decrease"). *(Sec. 4.1, p.619; Table 1)*
5. CONTAMINATION NOT DISCUSSED: miniF2F and ProofNet are public benchmarks with public ground truth, and GPT-4.1-mini, Qwen2.5 and Deepseek-Math are recent models. The paper says nothing about possible overlap with training data. *(Sec. 4, p.618)*
6. DETAILS MISSING: test-set sizes; whether the 3 exemplars are fixed or retrieved; temperature and sampling; the value of n in Alg. 3; Deepseek-Math variant. ProofNet percentages fit 182 items, which you may want to compare with the official ProofNet test split. *(Tables 1–2; Fig. 2)*
7. CODING DIFFICULTY (multi-agent vs fixed pipeline vs agentic): coded multi-agent + fixed-pipeline-with-feedback, not agentic. The "agents" are role-specific prompted LLM instances plus a prover wrapper, wired in an author-fixed loop; no model decides its next action (protocol §7.3). Sec. 7 confirms there is no orchestrating agent. If "multi-agent" were to require autonomous interaction, only fixed-pipeline-with-feedback would remain. *(Sec. 7, p.621; Alg. 1–3)*
8. INCOMPLETE EXPERIMENTAL GRID: Table 1 uses Deepseek-Math but not Qwen; Table 2 uses both; Fig. 2 uses Qwen and GPT-4.1-mini only. Table 2 and Fig. 2 are miniF2F/Lean 4 only, and ProofNet is not used for the soft-critique or iterative systems. *(Tables 1–2; Fig. 2)*
9. SAME RESEARCH GROUP: the reference list includes "Autoformalization in the wild" (Zhang, Valentino, Freitas, 2025) and "Consistent autoformalization for constructing mathematical libraries" (Zhang et al., 2024), same first author. By title these match Study 3 (AF in the wild) and Study 4 (consistent AF). The denoising agent comes from Zhang et al. (2024). Useful for clustering. *(Sec. 3.3 p.617; references pp.622–623)*

## Revision log (protocol v1.1, 2026-11-24)

1. Study ID: (none) → 10. Reason: protocol §7.1 explicit Study ID = file prefix.
2. Venue type: "conference (system demonstrations track)" → "conference"; track moved to Notes. Reason: §7.1 cell rule.
3. Bibliographic notes: peer-review note reworded to cite the proceedings footer as the only evidence; added arXiv/DOI note (absent from PDF and from Zotero record JV2MEGMH). Reason: §7.1 "check Zotero record too"; verification report.
4. Eligibility reason: "Published 2025, which is inside the protocol range (Jan 2022–2026)" → "E5: published 2025 … inside Jan 2022 – search date (2026), E5 does not apply"; removed the justification about `instructions.md` placeholders (no longer true). Reason: §5/§7.3 date range. Decision unchanged (include).
5. ai_strategy: "retrieval-augmented (use case only, not in the evaluated systems)" → "retrieval-augmented"; qualifier kept in justification. Justification for multi-agent / fixed-pipeline-with-feedback / not agentic expanded against §7.3 (Alg. 1–3 fixed control flow; separate LLM instances m1/m2/m3 with distinct roles; Sec. 7 "lacks a central intelligence agent"). Final values: prompting, multi-agent, fixed-pipeline-with-feedback, retrieval-augmented. Reason: §7.1 cell rule; §7.3 agentic vs fixed-pipeline rule.
6. Models used: GPT-4o "closed" → "not reported"; GPT-4.1-mini "closed" → "not reported"; "Mistral (variant not stated)" / "open (inferred)" → "Mistral" / "not reported" (variant note moved to Role). Deepseek-Math-7B and Qwen2.5-7B stay "open" (paper: "open-sourced", p.618). Reason: §7.3 model openness only when stated or linked; §7.1 cell rule.
7. granularity_level (new derived field): Statement, Definition. Reason: §7.2 rule 3 from formalized_object = theorem/lemma statement, definition and scope = set of independent problems.
8. Input domain: "mixed (competition math + undergraduate math; one applied definition)" → "mixed"; qualifier moved to justification. Reason: §7.1 cell rule.
9. Input format: "natural language (with inline mathematical notation)" → "natural language"; qualifier moved to justification. Reason: §7.1 cell rule.
10. Libraries used: "Isabelle/HOL library (…); Mathlib (implicit)" → two values "Isabelle/HOL library", "Mathlib"; qualifiers moved to justification. Reason: §7.1 cell rule (one value per cell).
11. Datasets: "miniF2F (test split; …)" → "miniF2F"; "ProofNet (test split; Lean 4)" → "ProofNet"; removed the "Isabelle/HOL knowledge base" row (framework component, not a dataset/benchmark; status was not existing|introduced) and described it in the justification. Reason: §7.1 cell rule; §7.3 canonical names.
12. Headline results: "BLEU, ChrF and RUBY drop slightly after refinement" → per-setting description (BLEU-4 drops clearly under GPT-4.1-mini self-refinement, e.g. 32.46 → 25.64; ChrF rises 33.83 → 34.35 in miniF2F zero-shot; scores rise when GPT-4.1-mini refines Deepseek-Math outputs; drop under Deepseek-Math self-refinement). Reason: verification report; re-confirmed against PDF Table 1 p.619.
13. Human in the loop: "fully automatic (evaluated systems); the softmax use case is orchestrated step by step by a human" → "fully automatic"; qualifier moved to justification. Reason: §7.1 cell rule.
14. Research method: "controlled experiment/benchmark evaluation (plus prototyping and a single illustrative use case)" → "controlled experiment/benchmark evaluation"; qualifier moved to justification. Reason: §7.1 cell rule.
15. Document-level relevance: "The related work cites the same group's library-construction work" → "The references include library-construction work by the same first author (…, EMNLP 2024)". Reason: wording limited to what this PDF shows (§7.3).
16. Reviewer flag 3: "about 53% → 49%" → "about 54% → 49.5%, peak ≈55% at iteration 1". Reason: verification report; re-confirmed on the rendered PDF page (Fig. 2a, p.620).
17. Reviewer flag 4: "these drop when pass rate rises" → "with GPT-4.1-mini self-refinement they mostly drop while pass rate rises". Reason: consistency with corrected Table 1 reading.
18. Reviewer flag 7: rewritten to state the final coding (multi-agent + fixed-pipeline-with-feedback, not agentic) per §7.3. Reason: §7.3 agentic rule.
19. Reviewer flag 9: "same first author and group as the earlier extractions …" → names the two titles from MASA's reference list and cross-references them as Study 3 (AF in the wild) and Study 4 (consistent AF). Reason: §7.3 cross-references by Study ID + short name; no claims about other papers beyond this PDF.
