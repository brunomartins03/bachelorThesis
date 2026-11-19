# Data Extraction — Systematic Mapping Study on AI-based Autoformalization

Extraction follows `instructions.md`. Each paper has one JSON object, built only from the PDF in `papers/`. Page numbers are PDF pages (1-based). For the EMNLP paper, the printed proceedings page numbers are also given.

## Notes that apply to the whole batch (please read first)

1. **The date range is not set.** `instructions.md` still contains the placeholders `[START_YEAR]` and `[END_DATE]`, so I could not apply E5. All three papers are dated 2024–2025. Each record says "E5 not assessable" and the decision assumes the range covers those years.
2. **One file name has the wrong bibliographic data.** `Klein et al. - 2018 - An Evaluation Benchmark for Autoformalization in Lean4.pdf` is actually **Gulati, Ladsaria, Mishra, Sidhu & Miranda (2024)**, ICLR 2024 Tiny Paper, arXiv:2406.06555. "Klein et al., 2018" is the first reference the paper cites, so the reference manager probably picked it up by mistake. Please fix the entry in your reference manager.
3. **One file name has no year.** `Zhang et al. - Autoformalization in the Wild...pdf` is from the EMNLP 2025 proceedings. The PDF does not say whether an earlier preprint exists, so `year_first_version` is based on the proceedings only. Please check this yourself, because E5 depends on the *first* version.
4. **Output format.** The instructions ask for "a single JSON object and nothing else" per paper, and you asked for a markdown file. So each paper gets one fenced JSON block, with nothing else inside the block. All ten blocks parse as valid JSON.
5. **Batch 2 (papers 4–6).** These were extracted after `papers/` was updated with three new PDFs; papers 1–3 are no longer in that folder. Two more file names lack a year (`Murphy et al. - ...`, `Li et al. - ...`); both are 2024 according to the PDFs.
6. **Shared authors (useful for clustering).** Papers 3 and 4 share first author Lan Zhang and the Freitas group; Paper 3 builds on Paper 4. Papers 5 and 6 share co-author Zhaoyu Li.
7. **Batch 3 (papers 7–10).** These were extracted after `papers/` was replaced with four new PDFs with short file names (`af_mizar.pdf`, `formal_align.pdf`, `fgeo-parser.pdf`, `dont_trust_verify.pdf`). Papers 1–6 are no longer in the folder. Things to check for E5: Paper 7 is from **2020** (pre-LLM), so it is the most likely to fall outside your range. Paper 9 was published online in Dec 2024 but is cited as 2025.
8. **Cross-references in batch 3.** Paper 10 cites Paper 7, and Paper 9 cites Paper 5 (LeanEuclid). Paper 8 evaluates on FormL4, a benchmark by its own first author. Paper 9's dataset, formal system, solver and strongest baseline all come from the same group.
9. **Scope decisions you may want to revisit.** Paper 8 is an *evaluator* of autoformalization output, not a generator. Paper 10 uses autoformalization as a means to verify answers. Paper 9 targets a domain-specific geometry language from text plus diagrams. I marked all three "include", explain why in each `eligibility.justification`, and give a reason you might choose "borderline" instead.
10. **Batch 4 (papers 10–12).** These were extracted from `masa.pdf`, `multilanguage_af.pdf` and `math_lms_survey.pdf` into `results/10_masa.md`, `results/11_multilanguage_af.md` and `results/12_math_lms_survey.md`, using the markdown template rather than JSON. File numbers differ from the table numbers because `results/` was renumbered. E5 was applied using the range in `mapping-protocol.md` (Jan 2022–2026); all three papers are inside it. MASA shares its first author and group with Papers 3 and 4, and it cites Paper 12.
11. **Batch 5 (papers 13–15).** These were extracted from `rlme_val.pdf`, `rethinking_improving_af.pdf` and `reliable_eval_bench.pdf` into `results/13_rlmeval.md`, `results/14_rethinking_af.md` and `results/15_reliable_eval_bench.md`. All three are from 2025 and inside the range.
    - **Shared authors and data:** Papers 13 (RLMEval) and 15 (Reliable evaluation) are by the same EPFL group and use the same six Lean blueprint projects, but with different item counts (613 vs 619).
    - **Metric lineage:** Paper 15 builds BEq+ on Paper 14's BEq.
    - **Earlier versions to check:** Papers 13 and 14 cite "Poiroux et al. 2024, arXiv:2406.07222". This is probably an earlier version of Paper 15 under another title.
    - **MMA preprint:** Papers 14 and 15 use MMA (Paper 11) baselines. MMA is cited elsewhere as Jiang, Li & Jamnik 2023, "Multilingual Mathematical Autoformalization", arXiv:2311.03755. That looks like a 2023 preprint of Paper 11, whose published title is "Multi-language Diversity Benefits Autoformalization".
    - **Check both** for the year_first_version field and RQ3.
12. **Batch 6 (papers 16–18).** These were extracted from `sita.pdf`, `stepfun.pdf` and `theorem_prover_judge.pdf` into `results/16_sita.md`, `results/17_stepfun_formalizer.md` and `results/18_theorem_prover_judge.md`. All three are from 2025–2026 and inside the range. Paper numbers in notes 11 and 12 follow the Summary table.
    - **Missing appendices:** SITA's PDF is the 9-page AAAI version without the appendices it cites (A–H).
    - **Extended version:** StepFun defers many details to its arXiv extended version (2508.04440).
    - **Shared metric:** StepFun uses Paper 14's BEq both as its RL reward and as its evaluation metric. SITA follows Paper 14's settings for its LLM majority-voting evaluation. Both cite Paper 14 under its exact title.
    - **Exact-title citations:**
      - SITA cites Paper 6.
      - StepFun cites Paper 9 (same arXiv ID, 2403.18120).
      - Paper 18 cites Papers 6 and 9.
    - **Citations that match only by authors and topic:** these use a different title from the paper in our set, so they are probably preprints. Please confirm.
      - SITA and Paper 18 cite Poiroux et al., arXiv:2406.07222 ("Improving Autoformalization using Type Checking"), probably an earlier version of Paper 15.
      - SITA and StepFun cite Jiang, Li & Jamnik 2023, arXiv:2311.03755, probably the preprint of Paper 11.
      - StepFun cites Zhang, Valentino & Freitas 2025, "Formalizing Complex Mathematical Statements with LLMs: A Study on Mathematical Definitions", arXiv:2502.12065. This is probably a preprint of Paper 3; Paper 3's PDF shows no arXiv ID.
    - **Shared author:** Paper 18 shares co-author Wenda Li with Papers 9 and 11. It uses autoformalization the same way as Paper 9, as a verifier rather than as the goal. I marked it "include (borderline)" for consistency with Paper 9.
13. **Batch 7 (papers 19–22).** These were extracted from `towards_af_math_code_correctness.pdf`, `towards_logically_sound_nlr.pdf`, `towards_common_framework_af.pdf` and `thinking_machine_math_reasoning.pdf` into `results/19_af_math_code_correctness.md`, `results/20_lelma.md`, `results/21_common_framework_af.md` and `results/22_thinking_machines.md`. All four are from Dec 2022 to Jan 2026 and inside the range.
    - **Close to the range start:** Paper 19 is December 2022 (MathNLP workshop). It is a pre-LLM seq2seq model trained from scratch, so check it for RQ3.
    - **Two reviews excluded (E4):** Papers 21 and 22 are reviews, so only the bibliographic and eligibility fields plus snowballing flags are filled. Paper 21 is also partly E1, because most of its scope is non-math (FOL, Prolog, PDDL, OWL).
    - **One borderline:** Paper 20 (LELMA) autoformalizes LLM game-theory reasoning into Prolog queries. It leans E1, and the translation step itself is never evaluated. Decide it together with Papers 9 and 18.
    - **Shared authors:** Papers 20 and 21 are by the same Royal Holloway group (Mensfelt, Stathis, Trencsenyi). Paper 20 cites Paper 21 for the term "autoformalization".
    - **Cross-references:** Papers 21 and 22 both cite Paper 19, and Paper 21 cites it as 2023. Paper 22's summary of Paper 19 differs from Paper 19's own Table 1, so take numbers from the primary source. Both reviews cite Zhang, Valentino & Freitas 2025 (arXiv:2502.12065), probably the preprint of Paper 3. Paper 21 also cites Papers 4, 5, 6, 7, 9, 11, 14 and the probable preprint of 15.
    - **New snowballing candidates:** Wu et al. 2022; ReForm (arXiv:2510.24592); Patel et al. 2023; Tarrach et al. 2024; ATLAS; Lean-ing on Quality; Process-Driven Autoformalization; StepProof; and others. The full lists are in the reviewer flags of `results/21_common_framework_af.md` and `results/22_thinking_machines.md`.

## Summary

| # | Paper | Decision | Paper type | Target | Evaluation |
|---|---|---|---|---|---|
| 1 | Doan & Nguyen 2025, AutoForm4Lean (ICSE-NIER) | include | method+resource (inferred) | Lean (version not stated; Lean 4 inferred) | syntactic + LLM-judge + human (authors), on **10 problems** |
| 2 | Gulati et al. 2024, Lean4 autoformalization benchmark (ICLR Tiny Paper) | include | resource | Lean 4 | **human correction-effort score only**, with **no compile check** |
| 3 | Zhang, Valentino & Freitas 2025, Definitions in the wild (EMNLP) | include | method+resource | Isabelle/HOL (+ Lean 4 secondary) | **syntactic only** in quantitative results; semantics only qualitative |
| 4 | Zhang, Quan & Freitas 2024, Consistent autoformalization for libraries (EMNLP) | include | method+resource | **Isabelle/ZF** (Other) | syntactic + reference similarity (BLEU/ChrF/RUBY/CodeBERTScore); **no human or equivalence check** |
| 5 | Murphy et al. 2024, Autoformalizing Euclidean Geometry (ICML) | include | method+resource (authors: "benchmark") | Lean 4 (custom system E) | SMT equivalence (E3) + small human validation + Lean proof checking + manual repair |
| 6 | Li et al. 2024, Symbolic equivalence & semantic consistency (NeurIPS) | include | method | Isabelle/HOL | human labels (MATH) + ATP equivalence with oracle (miniF2F) |
| 7 | Lu et al. 2024, FormalAlign (arXiv preprint, not peer-reviewed) | include (evaluator, not generator) | method+resource (inferred) | Lean 4 | meta-evaluation vs **synthetic** misalignment labels + 80-item human comparison |
| 8 | Zhu et al. 2024/25, FGeo-Parser (Symmetry, MDPI) | include (domain-specific target) | method+resource | **FormalGeo CDL** (Other) | reference match (BLEU-4, match/perfect accuracy) + downstream solving |
| 9 | Zhou et al. 2024, Don't Trust: Verify (ICLR) | include (autoformalization as verifier) | method | Isabelle/HOL | **downstream only** (solve rate); formalization quality never measured directly |
| 10 | Zhang, Valentino & Freitas 2025, MASA (EMNLP System Demos) | include | method (framework/tool) | Isabelle/HOL + Lean 4 | syntactic + reference similarity (BLEU/ChrF/RUBY) + LLM-judge (**same model as the refinement critic**); no human check |
| 11 | Jiang, Li & Jamnik 2024, Multi-language diversity / MMA (NeurIPS) | include | method+resource | Isabelle/HOL + Lean 4 | syntactic + **blinded expert correction effort** (100 outputs per setting) + loss/token-accuracy proxies |
| 12 | Liu et al. 2025, Mathematical Language Models: A Survey (ACM CSUR) | **exclude (E4, also E1)** | — | — | — |
| 13 | Poiroux, Bosselut & Kunčak 2025, RLMEval (Findings of EMNLP) | **borderline** (proof autoformalization ≈ guided proving; E1 risk) | resource | Lean 4 | **Lean proof verification only** (pass@k); no check against the informal proof |
| 14 | Liu, Zheng, Lu, Cao & Yan 2025, Rethinking autoformalization: BEq + RAutoformalizer (ICLR) | include | method+resource | Lean 4 | type-check + BEq (neuro-symbolic equivalence) + human (200 pairs, plus ~100 per experiment) |
| 15 | Poiroux, Weiss, Kunčak & Bosselut 2025, Reliable evaluation & benchmarks: BEq+, ProofNet#, RLM25 (EMNLP) | include | method+resource | Lean 4 | type-check + BEq+ + human accuracy (**single annotator**); RLM25 scored with BEq+ only |
| 16 | Li, Ma, Wang & Wen 2026, SITA: structure-to-instance autoformalization (AAAI-26) | include | method+resource | Lean (version not stated; Lean 4 inferred) + Mathlib/Optlib | type-check of defs/thms/instances/files + **LLM majority-vote judge (same DeepSeek family as the generator)** + proof completion; **no human check**, **42 problems** |
| 17 | Wu et al. 2026 (arXiv 2025), StepFun-Formalizer (AAAI-26) | include | method | Lean 4 | BEq@1/@16 vs ground truth (**BEq is also the RL reward**) + downstream provability + small human error analysis (100 examples); no separate compile rate |
| 18 | Leang, Hong, Li & Cohen 2025, Theorem Prover as a Judge (ACL) | **include (borderline)** (autoformalization as a verifier for synthetic data) | method | Lean (version not stated; Lean 4 inferred) | Lean execution rate + verdict vs **54 single-annotator labels** + downstream solver accuracy; **faithfulness of the formalization never checked**; several internal inconsistencies |
| 19 | Cunningham, Bunescu & Juedes 2022, Autoformalization of math and code correctness (MathNLP workshop, ACL) | include | method+resource | Coq/Rocq | exact match to reference + Coq proof check on **synthetic, grammar-generated** data (length-generalization splits) + manual check of **45 hand-written** pairs; **pre-LLM seq2seq**, no baseline |
| 20 | Mensfelt, Stathis & Trencsenyi 2025, LELMA (IEEE ICTAI) | **borderline** (leans E1: game-theory reasoning → Prolog, autoformalization as a verifier) | method | **Prolog** (Other) | error detection vs **3-annotator labels** (~90 samples/model, κ = 0.31–0.59) + reasoning improvement; **translation faithfulness never measured**; confusion-matrix and FP/FN inconsistencies |
| 21 | Mensfelt et al. 2026 (arXiv 2025), Towards a Common Framework for Autoformalization (AAAI-26) | **exclude (E4, partly E1)** | — | — | — |
| 22 | Asperti, Naibo & Sacerdoti Coen 2026, Thinking Machines (BDCC, MDPI) | **exclude (E4)** | — | — | — |
