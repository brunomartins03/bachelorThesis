# Verification Report: Extraction Results vs. Zotero Papers

*Date: 2026-11-24. Each `results/*.md` file was checked against its full-text PDF in Zotero (group library "Capstone Project SWE", collection "Mapping"). Each file and `extraction_results.md` were also checked against `mapping-protocol.md`. The check was read-only: no project or Zotero data was changed.*

## 1. Bottom line

- **No hallucinations were found in any of the 22 files.** All quoted numbers, models, datasets and bibliographic data checked out, apart from the small inaccuracies listed below.
- **All 22 selection decisions match the Zotero tags.** The two `Pending` papers now have recommendations (Section 3).
- **The main problem is the protocol, not the content.** The files were coded with the `instructions.md` vocabulary, not the Section 7 extraction form of the protocol. Section 5 below gives the details.
- **Zotero metadata is incomplete or wrong** for several items. This matters for the RQ3 venue and year statistics.

## 2. Status per paper

| # | File | Zotero tag | Status | Main issue |
|---|------|-----------|--------|------------|
| 1 | 1_combinatorics | Included | ⚠️ Minor | "Solution proposal" is borderline; "Validation research" may fit better (3 variants compared). The "+resource" flag is used for a dataset that was never released. |
| 2 | 2_evaluation_benchmark | Included | ⚠️ Minor | The file is correct (ICLR 2024 Tiny Paper, arXiv 2406.06555). **Zotero is wrong**: it lists CACM with DOI 10.1145/3230627, which belongs to Klein et al. 2018. |
| 3 | 3_autoformalization_in_the_wild | Included | ⚠️ Minor | Coded "retrieval-augmented", but the library definitions are chosen by hand, not retrieved. Rule-based fixes are coded neuro-symbolic, while #4 does not use that label for the same kind of component. Some table values could not be checked (the PDF text is garbled). |
| 4 | 4_consistent_autoform | Included | ⚠️ Minor | DOI missing (10.18653/v1/2024.emnlp-main.233). The venue is the EMNLP 2024 **main** conference, not Findings. The final-iteration numbers (70.80 / 38.01 / 11.17) need a visual check. |
| 5 | 5_autoform_euclidian | Included | ⚠️ Minor | Quality Q1 is scored "Yes", but the file's own justification lists gaps, so "Partial" fits better. Zotero has no venue or date (it is ICML). |
| 6 | 6_autoform_symbolic_equivalence | Included | ⚠️ Minor | DeepSeek-v2 open/closed status is handled inconsistently with the other models. "Year first version" is marked as stated, but the PDF is v2 and shows no v1 date. Zotero has no venue or date (it is NeurIPS). |
| 7 | 7_formalalign | Included | ⚠️ Minor | **Re-checked claim by claim:** 89 of 92 claims are found in the PDF and none is missing. The one contradiction is that the file names the source "formal_align.pdf", while the Zotero attachment has a different name; this is about the file, not the paper's content. The other 2 are the coder's own notes, not claims about the PDF. The PDF is arXiv 2410.10135v1, its headers say only "Work in progress" and it never mentions ICLR 2025, so coding it as a preprint matches the PDF. A possible ICLR 2025 version came only from the verifier's background knowledge. Resolve it with the version step in the protocol, Section 5. Full table: `scratchpad/verify_07_grounding.md`. |
| 8 | 8_fgeo_parser | Included | ⚠️ Minor | The rule-based generator that turns solutions back into natural language (Sec. 4.3) is not mentioned. |
| 9 | 9_dont_trust | Included | ⚠️ Minor | Flag 11 cites "Paper 7 (Wang et al., CPP 2020)", left over from the old numbering. Zotero types this item as a preprint, but it is an ICLR 2024 paper. |
| 10 | 10_masa | Included | ⚠️ Minor | It says BLEU, ChrF and RUBY "drop slightly" after refinement. In fact BLEU falls from 32.46 to 25.64 (Table 1), and ChrF rises in one setting. Summary note 10 wrongly says MASA cites Paper 12. |
| 11 | 11_multilanguage_af | Included | ⚠️ Minor | Validation loss and token accuracy are coded as "semantic-automatic" evaluation, which doesn't fit that category. |
| 12 | 12_math_lms_survey | Excluded | ✅ Verified | E4 (secondary study) is confirmed. The PDF is dated December 2025, but Zotero has 2026-04-30. |
| 13 | 13_rlmeval | **Pending** | ⚠️ Minor | "max 2.73% on Carleson": Table 5 shows 3.64% in easy mode. **Recommendation: Include as a resource paper** (Section 3). |
| 14 | 14_rethinking_af | Included | ⚠️ Minor | Flag 7 says both in-context baselines used T = 0.7. That holds only for DeepSeek-V2.5; GPT-4o used default settings. |
| 15 | 15_reliable_eval_bench | Included | ⚠️ Minor | The leakage footnote is said to cover MiniF2F only. App. A.11 also admits possible ProofNet leakage. The guess that arXiv:2406.07222 is an earlier version (making 2024 the first year) needs checking on arXiv. |
| 16 | 16_sita | Included | ⚠️ Minor | DeepSeek models are coded "open (inferred)"; this should be "not reported". The size of Opt-bench is taken as equal to the 88/449/222 output counts, which the paper doesn't state. Fig. 3 values were not checked. |
| 17 | 17_stepfun_formalizer | Included | ⚠️ Minor | Repeats the paper's claim that the 7B model is "comparable to or slightly better than" the 32B, although Table 3 shows the 32B ahead everywhere. Says "13 baselines" where Table 3 lists 12. |
| 18 | 18_theorem_prover_judge | Included | ⚠️ Minor | Inclusion is confirmed: there is a real, evaluated Lean autoformalization step. The paper's cost figure doesn't add up ($50 / 300 samples ≈ $0.17, not $0.60 per sample), and the file doesn't flag it. The "±4–6 pp std" figure holds for only one of the two models. |
| 19 | 19_af_math_code_correctness | Included | ⚠️ Minor | Flags 7–8 cite claims from papers 21 and 22, which breaks the "the attached paper is the only source" rule. The DOI 10.18653/v1/2022.mathnlp-1.4 is in Zotero but recorded as "not reported". |
| 20 | 20_lelma | **Pending** | ⚠️ Minor | **Recommendation: Exclude (E1)** (Section 3). Three category values are outside the Section 7 sets. |
| 21 | 21_common_framework_af | Excluded | ⚠️ Minor | E4 (secondary study) is confirmed. **Zotero is wrong**: it has no date or venue, but the paper is in the AAAI-26 proceedings (pp. 40971–40980). Agrawal 2022 is called a workshop paper, and Draft, Sketch, and Prove is missing from the snowballing list. |
| 22 | 22_thinking_machines | Excluded | ⚠️ Minor (cosmetic) | E4 is confirmed. Wording only: Minerva and DeepSeek-R1 are called "provers", and Sec. 6 runs pp. 16–20, not 16–21. |

**Totals:** 0 hallucinations · about 13 small inaccuracies · 1 ✅ verified · 21 ⚠️ minor · 0 ❌ significant.

## 3. Decisions to make

1. **#13 RLMEval (Pending) → Include, tagged as a resource paper.** Proof autoformalization (informal proof + formal statement → Lean proof) is an evaluated informal-to-formal task at proof granularity. The theorem-proving exclusion only covers its neural theorem proving part. Note that it checks whether proofs are valid, not whether they are faithful to the informal proof.
2. **#20 LELMA (Pending) → Exclude (E1).** It translates game-theory chain-of-thought into a hand-built Prolog query vocabulary, not informal *mathematics* into a mathematical formal system. Paper #21, by the same authors, files this line of work under logic programming.
3. **#18 Theorem Prover as a Judge:** the file says "include (borderline)". The verifier confirms plain *include*. The justification "consistent with Paper 9" doesn't fit, because #9 is a plain include.
4. **Missing record:** Wang et al. 2020 (Mizar, CPP 2020) was screened but has no file, Zotero tag or summary row. Log it as **excluded (E5, outside the date range)** so the PRISMA-ScR counts are complete.

## 4. Zotero metadata to fix (affects RQ3)

| Item | Problem |
|------|---------|
| RVF3FSSZ (#2) | Wrong venue and DOI (CACM, 10.1145/3230627, which belongs to another paper). Should be ICLR 2024 Tiny Paper, arXiv 2406.06555. |
| PD5ZW2N5 (#4) | Confirm EMNLP 2024 main conference (not Findings). |
| QDUB4F27 (#5), MAFKXCH6 (#6) | Typed journalArticle with no date or venue. Should be conference papers (ICML, NeurIPS). |
| KU79A6GA (#7) | Preprint. Check whether there is an ICLR 2025 version. |
| 7RUV54FF (#9) | Stored as a preprint, but it is ICLR 2024. |
| JV2MEGMH (#10), DK2SR7QZ (#11), PG5EX6GP (#3) | No date or venue. |
| HBWDTSGH (#17), 8MKFM2KU (#18) | No date or venue (the verifier confirmed them from the PDF headers). |
| SN3DF6U3 (#21) | Should be AAAI-26, pp. 40971–40980. |
| 6PJIRITG (#12) | The date disagrees with the PDF (December 2025). |

## 5. Protocol compliance issues (affect every file)

1. **Two different vocabularies.** The files use the `instructions.md` codebook, not the value sets in `mapping-protocol.md` Section 7. They differ in 5 of the 7 controlled fields: peer-review status, AI strategy, target system, human-in-the-loop and research method. Examples: "fixed-pipeline-with-feedback" is used instead of Prompting or Hybrid, and "human only in evaluation" instead of Fully automatic. "Hybrid" is never used.
   **Action:** either update the protocol to adopt the codebook, which is easier to defend if you report it as a protocol revision, or add a mapping table from codebook values to Section 7 values before analysis.
2. **There is no "Granularity level" field.** Granularity is split into "Formalized object" and "Scope". The planned granularity × AI-strategy bubble plot (Section 9, the core evidence for RQ5) has no field to draw from yet, so a mapping rule is needed.
3. **Missing fields:** Study ID and an explicit resource-paper flag (Section 8) are absent from every file.
4. **Qualifiers inside values** ("(training only)", "(inferred)") break one value per cell. Move them to Notes.
5. **Out-of-date date criterion:** files #1–#9 still say E5 "cannot be checked (placeholder date range)". The protocol now sets Jan 2022–2026, and all papers are inside it.
6. **Out-of-date numbering and format:** summary notes 7–9 and `results/9_dont_trust.md:313` use the old numbering, which is off by one for Papers 7–10. The header and notes 1, 3 and 4 of `extraction_results.md` still describe JSON output.
7. **Excluded secondary studies (#12, #21, #22)** sit in the same table as the primary studies. The protocol's Section 5 says to track them separately for Related Work.

## 6. Inconsistent coding across files

- **"+resource" flag:** #1 has it for an unreleased dataset, but #17 and #18 don't, although both introduce large datasets.
- **Proof checking** is coded "syntactic" in #5 and #19 but "downstream" in #13.
- **BEq** is counted as neuro-symbolic in #14, but its successor BEq+ is not in #15.
- **A human selecting context before generation** is coded three different ways (#1, #3, #16).
- **Rule-based post-fixes** are coded neuro-symbolic in #3 but not in #4.
- **Model openness:** some files infer it and others write "not reported" (#6, #16).
- **Dataset names** are spelled several ways (miniF2F / MiniF2F, Lean Workbook / Lean-Workbook).
- **Summary vs files:** only 4 small mismatches (BLEU vs BLEU-2/BLEU-4 in #4 and #10; "(leaning include)" dropped for #13; "(framework/tool)" added for #10). The summary table has only Decision, Paper type, Target and Evaluation, so most Section 7 fields can't be checked against it.

## 7. Current counts (17 included, before the Pending decisions)

12 Lean 4 (3 inferred) · 5 Isabelle/HOL · 16 peer-reviewed vs 1 preprint (this may change once the Zotero records for #7 and #9 are fixed) · **0 whole-document scope** · 0 coded "agentic". MASA (#10) is multi-agent but coded under the codebook vocabulary, so check how it maps to the Section 7 "Agentic" value. That gap matters directly for RQ5.

## 8. Limits of this check

- The PDF text of #3 and #4 is partly garbled, and page images could not be rendered because zotero-mcp lacks PyMuPDF. A few table values there and Fig. 3 of #16 still need a visual check.
- The ICLR 2025 claim for #7 and the arXiv earlier-version claim for #15 come from outside the PDFs. Check them on arXiv or OpenReview.

---

# Appendix: Detailed per-paper reports

The sections below are the full verifier outputs, with page, section and table citations for every disagreement.



<!-- ===== verify_01-04 ===== -->

# Verification report: result files 1–4

Sources: Zotero group library 6582437 (item metadata, PDF full text, PDF page text). Page images could not be rendered because PyMuPDF is missing in zotero-mcp, so figure-only content and badly garbled tables (EMNLP two-column tables) were checked only as far as the text layer allows. Where that applies, the table says so.

## Cross-cutting protocol issues (apply to all four files)

| Field | Result files say | Protocol says | Issue type |
|---|---|---|---|
| Category vocabulary | The files use `instructions.md` categories: ai_strategy includes `fixed-pipeline-with-feedback`, `multi-agent`, `pre-LLM neural`; HITL = `fully automatic / human assists during generation / human only in evaluation`; research_method = `controlled experiment/benchmark evaluation` | Sec. 7: AI strategy ∈ {Prompting, Fine-tuning, Agentic, RAG, RL, Neuro-symbolic, Hybrid}; HITL ∈ {Fully automatic, Semi-automatic, Human-verified}; method ∈ {Case study, Experiment, Survey, Simulation, Math. analysis, Prototyping} | PROTOCOL: values are not from the Sec. 7 sets. You need a documented mapping, e.g. fixed-pipeline-with-feedback → Hybrid or Prompting+feedback; "human only in evaluation" → Human-verified?; "controlled experiment/benchmark evaluation" → Experiment. You could also update the protocol to the refined scheme. |
| Granularity level | No single granularity field. It is split into `formalized_object` (definition / theorem statement / proof) and `scope` (independent problems / section / document) | Sec. 7/8: one facet, Expression / Lemma / Theorem / Proof / Section / Full paper-thesis | PROTOCOL: a mapping is needed for the RQ2 bubble plot (Sec. 9). |
| Study ID | Absent (only the filename prefix) | Sec. 7: "Study ID: Integer" | PROTOCOL (minor) |
| Eligibility E5 | "E5 cannot be checked because the date range ... is still a placeholder" | Sec. 5: Jan 2022 – search date (2026). All four papers (2024–2025) are in range. | PROTOCOL: the criterion is defined in the protocol, so it should be recorded as satisfied. `instructions.md` still has `[START_YEAR]`/`[END_DATE]` placeholders. |
| Full-text-accessible criterion | Not recorded explicitly | Sec. 5 inclusion | MINOR (trivially satisfied) |

The include decisions match the Sec. 5 criteria and the Zotero `Included` tag for all four papers.

---

## results/1_combinatorics.md

**Status:** ⚠️ Minor issues (no hallucinations found)

Verified fields: title, authors, year (2025; Zotero date 2025-04-27), venue (ICSE-NIER 2025, IEEE, per page header/footer and Zotero), DOI 10.1109/ICSE-NIER66352.2025.00006, peer review (acknowledgement thanks anonymous reviewers), "NIER paper" (Sec. I). Also verified: pipeline description (queue, repair, max iterations, Sec. III-C(a)), the four LLM-checker criteria (III-C(b)), GPT-4o 3/64 (4.7%) compiling (II-A), 10 seeds → ~40% falsified → 100 problems (Sec. IV), the full Table I (7/6/6, 9/6/6, 10/7/8), "a human evaluator (us)", the training contradiction (III, III-C, IV vs. the future tense in IV), Lean version not stated, mathlib4 ref [21], no artifacts, future work (Sec. V).

| Field | Result file says | Paper says (location) | Issue type |
|---|---|---|---|
| Models used | "Fig. 2 uses an OpenAI-style logo for each LLM component" | Fig. 2 is image-only and its text layer has only labels (p.3). Could not be verified. | MINOR (unverifiable; it is correctly not used as a value) |
| Research type | solution proposal | Sec. IV has a 3-variant comparison on 10 problems with compile, LLM-judge and human counts. The paper calls it "preliminary". | MINOR: borderline, and the file flags it (flag 10). Under Wieringa, an evaluated novel technique leans toward *validation research*. Decide this consistently across NIER/short papers. |
| HITL (protocol mapping) | human only in evaluation | The authors judge correctness (Sec. IV) | PROTOCOL: maps to "Human-verified" or "Fully automatic" in Sec. 7. Decide globally. |
| AI strategy (protocol mapping) | prompting; fixed-pipeline-with-feedback; Other (synthetic data + falsifier) | — | PROTOCOL: "fixed-pipeline-with-feedback" is not in the Sec. 7 set (see the cross-cutting table) |
| Paper type / resource flag | method+resource | Sec. 5 defines a resource paper as dataset-only with no AI method | MINOR: not a resource paper under the Sec. 5 definition. Keep `method+resource` only as an internal label, not as the Sec. 8 "resource paper" flag. |

**Suggested corrections**
- Record E5 as satisfied (2025 ∈ 2022–2026).
- Add Study ID = 1, and map the strategy, HITL, method and granularity values to the Sec. 7 vocabularies.
- Decide solution proposal vs. validation research, and record that the Sec. 8 resource flag = no.

---

## results/2_evaluation_benchmark.md

**Status:** ⚠️ Minor issues in the result file. ❌ The Zotero record itself is wrong (see first row).

Verified fields: title, five authors (Stanford), "Published as a Tiny Paper at ICLR 2024" header, arXiv 2406.06555v1 (1 Jun 2024), URM statement, 101 pairs across 17 topics, Appendix B Table 1 counts (3–9 per topic), zero-shot prompt (Appendix C), no compile check, 0–4 correction-effort scale (Jiang et al.), averages 2.238 / 2.248, more score-4 failures for GPT-4/Gemini, best on Information Theory and Logic and worst on category and model theory. Also verified: problem 8 scores 1/1/1 with Lean 3-style output (`import data.list.basic`, `begin…end`), problem 99 scores 2/3/2 and GPT-4 saying Lean 4 lacks category theory, difficulty-labelling remark, Gemini "training incorporating Lean4 data", HuggingFace link only as hyperlink, "Bard" naming.

| Field | Result file says | Paper / metadata says (location) | Issue type |
|---|---|---|---|
| Zotero metadata (not the result file) | File correctly gives ICLR 2024 Tiny Paper, DOI not reported | The Zotero item RVF3FSSZ is typed `journalArticle`, *Communications of the ACM* 61(10):68–77, DOI 10.1145/3230627. That is the record of Klein et al. 2018, which the paper cites (References, p.3). | Not a result-file error. Fix the Zotero record (type conferencePaper, ICLR 2024 Tiny Papers, arXiv 2406.06555), or RQ3 venue statistics pulled from Zotero will be wrong. |
| Venue type | conference (tiny-paper track) | The header only says "Published as a Tiny Paper at ICLR 2024" (pp.1–6) | MINOR: Tiny Papers is a short, non-archival-style track. The protocol offers journal/conference/**workshop**/preprint, so record the choice and apply it consistently. "Peer-reviewed" is plausible but the PDF does not describe the review (the file notes this). |
| Models used | "Gemini Pro (labelled 'Bard (Gemini)' in Fig. 1)" | Fig. 1 legend is not in the text layer (p.2). "Bard" appears in the Appendix C problem-99 scoring text (p.5). | MINOR: unverifiable for Fig. 1. Cite Appendix C instead. |
| Reviewer flag 3 | "the reported averages are identical for GPT-3.5 and GPT-4 (2.238)" | Sec. 2, p.2: "similar among GPT-3.5 and GPT-4, averaging 2.238". This is ambiguous, as the file's own headline note and flag 8 admit. | MINOR: an internal inconsistency in the file. Flag 3 states as fact what the headline treats as ambiguous. |
| HITL / strategy / method mapping | human only in evaluation; prompting; controlled experiment | — | PROTOCOL (see the cross-cutting table). Human eval is the *only* evaluation, so under Sec. 7 the HITL is arguably "Human-verified". |
| Resource flag | paper_type = resource | Sec. 1: benchmark plus manual evaluation of existing LLMs, no new method | Matches Sec. 5 ✓. Make sure the Sec. 8 resource flag = yes. |

**Suggested corrections**
- Fix the Zotero record (type, venue, DOI, arXiv ID) and the attachment filename "Klein et al. - 2018".
- Change "Fig. 1 legend" to "Appendix C, p.5" for the Bard label, and reword flag 3 so it matches the ambiguity note.
- Record E5 satisfied, add Study ID, set resource flag = yes, decide conference vs. workshop for Tiny Papers.

---

## results/3_autoformalization_in_the_wild.md

**Status:** ⚠️ Minor issues (no hallucinations; one categorization inconsistency)

Verified fields: title, authors, EMNLP 2025 proceedings footer pp.1720–1738 (Nov 4–9, 2025), GitHub URL, three models with greedy decoding (Sec. 3), "open-sourced" wording for DeepSeekMath/Llama3, Def_Wiki 56 (10 dev / 46 test), Def_ArXiv 30 definitions from 7 ICML papers 2019–2021 (App. A), miniF2F-test 244 (Table 5), no gold formal code (Sec. 2.2), the Isabelle-focus rationale, metrics (Pass, FEO, TRO/IVI/SYN/UDF/TUF), refinement variants Plain/Binary/Detailed (3.2), the two SR rules (3.3), manual FDG selection (3.4), Prompt-FDG Soft/Hard (App. D, Table 8), Table 6 (34.78 → 19.57), and "syntactic only" quantitative evaluation (App. B). Numbers verified:
- Table 2 / Table 9 ZS: 25.41 / 10.87 / 13.33.
- Best Direct: miniF2F 41.39 ((ZS)+Detailed+CR-TUF), Def_Wiki 21.74, Def_ArXiv 26.67.
- Post-FDG max: 83.61 miniF2F ((ZS)+Detailed) and 45.65 Def_Wiki.
- Table 4 Lean: 13.93/5.36/0.00 and best 16.80/10.71/6.67.
- The quoted −13.78% / −31.90%: I recomputed these as the mean over ZS and ZS+Binary for the two definition sets, and they match.
- Abstract "16%" = 25.41 → 41.39 and "43%" = UDF 56.66 → 13.33, both plausible as flagged.
- Second refinement round "(ZS + Detailed) + Detailed" appears in Table 10 ✓.
- Limitations section (p.10) ✓.

| Field | Result file says | Paper says (location) | Issue type |
|---|---|---|---|
| AI strategy | includes `retrieval-augmented` (weak) | Sec. 3.4, p.8: "for each individual instance ... we manually determined which formal definitions should be provided". There is no retrieval component. | INACCURACY (categorization): the file itself says it is oracle grounding, not retrieval. Recommend dropping RAG, or coding "Other: manual (oracle) library grounding" so the RQ1 RAG counts are not inflated. |
| AI strategy: consistency with file 4 | `neuro-symbolic` because of rule-based Symbolic Refinement and import substitution | — | PROTOCOL (consistency): file 4 explicitly *refuses* neuro-symbolic for rule-based post-processing (code-based denoising), even though its authors call the framework neuro-symbolic. The same kind of component is coded differently in the two files. Pick one rule. |
| Headline results (Lean 4) | "13.93 / 5.36 / 0.00 ... 16.80 / 10.71 / 6.67" presented next to Def_Wiki-test | Table 4, p.9: 5.36% = 3/56 and 10.71% = 6/56, so the Lean experiment apparently uses all 56 Def_Wiki items, not the 46-item test set. The paper does not state the split. | MINOR: add a note that the Lean Def_Wiki numbers are on n=56 (inferred) and are not directly comparable to the Isabelle Def_Wiki-test numbers. |
| Headline (Def_ArXiv Post-FDG 33.33, best Direct 26.67) | values given | Table 11, p.18: the text layer is badly garbled. The values are plausible ((ZS)+Detailed+CR-All Post-FDG ≈ 33.33; (ZS)+Detailed+CR-UDF Direct 26.67) but could not be confirmed unambiguously. | MINOR (unverified): check Table 11 visually. |
| Bibliographic: affiliations | Manchester; Sheffield; Idiap; CRUK Manchester | The author block is not in the PDF text layer (p.1). | MINOR (unverifiable) |
| Bibliographic: Zotero record (not the result file) | — | Item PG5EX6GP is `journalArticle` with no date, venue or DOI | Fix the Zotero record (EMNLP 2025, ACL) for RQ3. The result file's footer-based venue is correct. Main vs. Findings is not confirmable from the PDF. |
| Stated limitations | "Only the machine-learning domain is covered" | Not in the Limitations section (p.10). Sec. 2.2 mentions "Exploring additional scientific domains" as future work. | MINOR: this is an inference listed as a stated limitation. Move it or mark it inferred. |
| Mappings | HITL split (auto vs. FDG human-assisted); method = controlled experiment | — | PROTOCOL (cross-cutting). FDG → "Semi-automatic" in Sec. 7 terms. |

**Suggested corrections**
- Remove `retrieval-augmented`, or recode it as Other (manual grounding).
- Align the neuro-symbolic rule with file 4.
- Note n=56 for the Lean Def_Wiki numbers.
- Check the Table 11 numbers visually.
- Mark the "ML-domain only" limitation as inferred.
- Fix the Zotero metadata, record E5 satisfied, add Study ID.

---

## results/4_consistent_autoform.md

**Status:** ⚠️ Minor issues (no hallucinations found)

Verified fields: title, authors, EMNLP 2024 footer pp.4020–4033, GitHub URL, three mechanisms (Abstract), the "neuro-symbolic framework" wording (contributions), formal definitions (semantic correctness ∃M; KB consistency; Sec. 2), CBD/PBD, Auto-SEF using the first error (Sec. 2.3; Table 7 "{first syntax error details}"), IsarMathLib / Isabelle/ZF, 2,744 items → 2,470 / 274 random 90/10 split, Mistral informalizations, BM25 top-3, ToolFormer remark plus isabelle-client, the metrics list (BLEU via NLTK, ChrF, RUBY string edit distance, CBS with Llemma 7B), Pearson correlation (Fig. 4). Models verified: Mistral 7B, Llemma 7B, Mixtral 8×7B / 13B active, GPT-3.5-Turbo "175 billion" (App. A). Other checks:
- Table 1 baselines: Mistral 3-shot 5.47 / BLEU 1.77; GPT-3.5 ZS 40.51, 3-shot 38.69 / BLEU 14.23.
- GPT-3.5 MS-RAG+CBD 64.60 / BLEU 36.32 (Table 8).
- Mistral PBD 1D 28.10 (Table 8).
- Final Mistral 33.58 (Sec. 1).
- Up to nine cycles (4.3).
- Table 6 caption mislabelled "Prompts for informalization" ✓.
- The Limitations text and "no future work" both match the paper.

| Field | Result file says | Paper / metadata says (location) | Issue type |
|---|---|---|---|
| DOI | not reported | Zotero metadata: 10.18653/v1/2024.emnlp-main.233 (ACL Anthology URL). Not in the PDF text layer. | MISSING (minor): the PDF-only rule explains the omission, but the DOI belongs in the extraction. Its `emnlp-main` path also settles the "main vs. Findings" question the file leaves open → main conference. |
| Headline: Auto-SEF iteration-9 values | GPT-3.5 Pass 70.80, BLEU-2 38.01; Mistral BLEU-2 17.32 → 11.17 | Table 9, p.14: the text layer only shows the Iteration 1 rows (Mistral 30.66; GPT-3.5 68.98, which match the +2.56 / +4.38 in Sec. 4.3). Iteration-9 rows are garbled or missing. | MINOR (unverified): 33.58 is confirmed by Sec. 1. Check 70.80, 38.01 and 11.17 visually. |
| Headline: Mistral MS-RAG+CBD Pass 21.53 | 21.53% | Table 1, p.5: the Pass column is garbled for the retrieval rows. Sec. 4.1 says T/T gives Mistral its "second highest" Pass, and the 307% relative gain implies a best of ≈22.3. 21.53 is plausible. | MINOR (unverified) |
| AI strategy: consistency with file 3 | neuro-symbolic NOT coded, despite the authors' "novel neuro-symbolic framework" (Sec. 1, contribution 1) | — | PROTOCOL (consistency): file 3 codes neuro-symbolic for comparable rule-based post-processing. Use one rule. Since the authors self-label as neuro-symbolic, at least record that label. |
| Quality Q1 | yes | The CBD rule set *R* is not given (Sec. 2.2). Isabelle version and checkpoints are not given either. | MINOR: arguably "partial", for consistency with file 2 (rated partial for comparable gaps). |
| Input format | natural language + LaTeX (inferred) | The Table 3 NL statement contains "X = ⋃T". Sec. 2 defines input as "natural language and LaTeX symbols". | OK. You could cite Sec. 2 (stated) instead of "inferred". |
| Mappings | Target "Other: Isabelle/ZF"; HITL fully automatic; method controlled experiment | — | Target "Other" is correct under Sec. 7 ✓. Strategy and method mapping: PROTOCOL (cross-cutting). |

**Suggested corrections**
- Add DOI 10.18653/v1/2024.emnlp-main.233 and set the venue to EMNLP 2024 main.
- Check the Table 9 iteration-9 values and the Table 1 Mistral Pass visually.
- Harmonize the neuro-symbolic coding with file 3.
- Consider Q1 = partial.
- Record E5 satisfied and add Study ID.


<!-- ===== verify_05-08 ===== -->

# Verification report: result files 5–8

Sources: Zotero group library 6582437 ("Capstone Project SWE"). Each item's PDF was read: the main text in full, plus the appendix and checklist pages that the result files cite. The Zotero metadata, tags and child notes were also read. All four items are tagged `Included`. Protocol: `mapping-protocol.md`, Sections 5–8.

## Cross-cutting findings (apply to all four files)

The result files follow the `instructions.md` / `template.md` schema, not the Section 7 vocabulary of the protocol. The content is well evidenced. However, several fields need an explicit mapping before the classification/visualisation step:

| Protocol §7 item | What the files contain | Required protocol value set | Issue type |
|---|---|---|---|
| Study ID | absent; only the file number | Integer | PROTOCOL |
| Granularity level | split into `Formalized object` + `Scope` | Expression / Lemma / Theorem / Proof / Section / Full paper-thesis | PROTOCOL (needs mapping) |
| AI strategy | instructions.md codes plus `Other: ...` free text (e.g. "multimodal input", "sample-then-rerank", "contrastive representation learning") | Prompting / Fine-tuning / Agentic / RAG / RL / Neuro-symbolic / **Hybrid** | PROTOCOL (multi-strategy papers may need to be coded "Hybrid"; the "Other" values are input modalities or sub-techniques, not strategies) |
| Human-in-the-loop degree | "human only in evaluation" / "fully automatic" | Fully automatic / Semi-automatic / Human-verified | PROTOCOL ("human only in evaluation" is not a protocol value; for all four papers generation is fully automatic) |
| Research method | "controlled experiment/benchmark evaluation" | Case study / **Experiment** / Survey / Simulation / Math. analysis / Prototyping | PROTOCOL (map to "Experiment") |
| Peer-review status | "peer-reviewed" / "not peer-reviewed (preprint)" | Peer-reviewed / Preprint-only | MINOR (wording) |
| Resource-paper flag (§5, §8) | implicit in `Paper type` only | explicit flag | PROTOCOL (no paper here is dataset-only, so the flag should be "no" for all four, but it is not recorded) |
| Eligibility E5 | Files 5–8 all say "E5 cannot be checked because of the placeholder date range" | §5: Jan 2022 – search date (2026) | PROTOCOL (all four papers are 2024, so they are in range. Rewrite the sentence as "E5: in range") |

The Zotero metadata for QDUB4F27 and MAFKXCH6 has no date, venue or publication field. Both are typed `journalArticle`, although both papers are conference papers (ICML, NeurIPS). This does not affect the result files, but it will matter if RQ3 data is exported from Zotero.

---

## results/5_autoform_euclidian.md

**Status:** ⚠️ Minor issues (no hallucinations, no numeric errors)

**Verified fields:** title; all six authors; affiliations; arXiv 2405.17216v1 (27 May 2024); ICML 2024 / PMLR 235 footer (p.1); peer-reviewed. This is also confirmed independently by FGeo-Parser ref. 42, which cites it as ICML 2024, vol. 235. Also verified:
- Dataset: 173 = 48 Elements + 125 UniGeo, with 25 per category (Sec. 3.4). Evaluation sets: 43 + 100 proofs (Sec. 5.2).
- Models: gpt-4-1106-preview and gpt-4-1106-vision-preview (Table 1/2 captions). Lean 4 (App. D.1, p.23).
- Table 1, all values: 18.9 / 21.0 overall; Elements 16.3 / 20.9; UniGeo 20.0 / 21.0; 0-shot 2.8 / 4.2.
- Table 2: UniGeo 25 / 31; Elements 2/43 (Props 1 and 17); overall 18.8 / 23.1 (= 27/143, 33/143).
- Levenshtein medians 61.7 / 64.0. E3 false-negative rate 15.8% (3/19, from 86 samples).
- The 67/31/15/21 split; 36 rejected and 10 amenable to approximate checking.
- Context: Props 1..n−1 are available (Sec. 4.2; App. D.2, p.25).
- Manual shortening of the Elements text (App. D.1, p.23). The "41 vs 43" internal inconsistency (Sec. 5.2, p.8 vs App. F.1, p.39) is confirmed.
- Limitations, future work and the GitHub URL.

| Field | Result file says | Paper says (location) | Issue type |
|---|---|---|---|
| Eligibility reason | "E5 cannot be checked because of the placeholder date range" | arXiv v1 May 2024; ICML 2024 (p.1). Protocol §5 range is Jan 2022–2026 | PROTOCOL |
| AI strategy | prompting; neuro-symbolic; "Other: multimodal input (diagram images to GPT-4V)" | 0/1/5-shot ICL plus SMT engine (Sec. 4.1, 3.3) | PROTOCOL. "Multimodal" is an input modality (it is already captured under Input format). In protocol terms this is Prompting + Neuro-symbolic, which may need to be coded "Hybrid" |
| Human in the loop | "human only in evaluation" | Generation is single-query and automatic (Sec. 5.2) | PROTOCOL. Protocol value: "Fully automatic" |
| Research method | "controlled experiment/benchmark evaluation" | — | PROTOCOL. Map to "Experiment" (possibly + "Prototyping") |
| Granularity / Study ID / resource flag | Formalized object = statement + proof; scope = section + independent problems; no ID; no flag | — | PROTOCOL. Protocol granularity would be Theorem + Proof. Resource flag = no, because the paper has a neuro-symbolic method and not only a dataset |
| Q1 method clearly described | "yes", while the justification lists gaps (number of "rounds", decoding settings) | Sec. 5.1 p.7: "two rounds of autoformalization" is not defined; no temperature or decoding settings are given | MINOR. "Partial" is arguably more consistent with the justification |
| Metrics / headline | median Levenshtein only | The 75th percentile is also reported: ≥75.2% (GPT-4), ≥72.9% (GPT-4V) (Sec. 5.2, p.8) | MINOR (omission) |
| Context handling | "UniGeo proof prompts contain relevant Elements theorems" (App. D.3) | Not re-verified in full: the App. D.3 text extraction is garbled | MINOR (unverified, plausible) |

**Suggested corrections**
- Replace the E5 sentence with "E5: within range (2024)".
- Add explicit protocol-vocabulary values: AI strategy = Prompting + Neuro-symbolic (or Hybrid); Granularity = Theorem, Proof; HITL = Fully automatic; Method = Experiment; Resource flag = no; Study ID.
- Consider changing Q1 to "Partial". Optionally add the 75th-percentile Levenshtein values.

---

## results/6_autoform_symbolic_equivalence.md

**Status:** ⚠️ Minor issues (no hallucinations, no numeric errors)

**Verified fields:** title; seven authors and affiliations; arXiv 2410.20936v2 (6 Dec 2024); NeurIPS 2024 footer (p.1); "anonymous reviewers" acknowledgment (p.10); NeurIPS checklist. Also verified:
- Datasets: MATH random subset of 400; miniF2F 488 (Sec. 4.1).
- Models: the five LLMs, with "GPT-4 (version 0710)". Temperature 0.7; eight few-shot examples (Sec. 4.1, App. F). k = 10.
- ATP tactics: 12 Isabelle tactics plus Z3 and CVC5. BERT embeddings.
- Correctness: manual labels on MATH, ATP equivalence against the oracle on miniF2F (Sec. 4.1).
- Table 1: GPT-4 MATH 37.5 → 42.0; miniF2F 32.9 → 41.1; Codex SymEq 46.1.
- Fig. 5 log-comb: 45.3, 43.6, 49.4. Gains +7.8 / +10.7 (Sec. 1).
- Labeling efficiency 8.4–21.9% (Sec. 1; Table 3).
- α = 0.5 and the sweet spot 0.32–0.6 (Sec. 4.2; App. D).
- Limitations (App. B, p.15). Future work (Sec. 5).
- Checklist: Q4 "We will public the code" (p.24), Q7 No (p.25), Q13 "does not release new assets up to now" (p.28).
- Reviewer-flag observations on SemCo ties and wins (Table 1).

| Field | Result file says | Paper says (location) | Issue type |
|---|---|---|---|
| Eligibility reason | "E5 cannot be checked because of the placeholder date range" | 2024 (p.1). Protocol §5 range is 2022–2026 | PROTOCOL |
| Year first version | "2024 — stated — high — p.1" | The PDF is v2 (6 Dec 2024). The v1 date is not printed (the file's own note admits this) | MINOR. Basis should be "inferred", not "stated" |
| Models — DeepSeek-v2 weights | "not reported", while Mistral, Llemma, Codex and GPT-4 open/closed are inferred from names | The paper labels none of them (Sec. 4.1: "proprietary and open-source") | MINOR. Apply the inference rule consistently, i.e. infer "open" for DeepSeek-v2 too, or mark all as not reported |
| Artifacts / reviewer flag 9 | Abstract URL conflicts with checklist Q4 / Q13 | Checklist Q5 (p.25) says "[Yes] We provide the code ... as well as a small part of the generated data, in the supplementary material" | MINOR. Q5 should be cited too: it partly reconciles the conflict |
| AI strategy | prompting; neuro-symbolic; "Other: sample-then-rerank" | Sec. 3; Alg. 1 | PROTOCOL. Protocol = Prompting + Neuro-symbolic (Hybrid?). Rerank is a technique, not a protocol category |
| Human in the loop | "human only in evaluation" | Method is fully automatic; humans label MATH (Sec. 4.1) | PROTOCOL. Protocol value: "Fully automatic" |
| Research method / granularity / Study ID / resource flag | "controlled experiment/benchmark evaluation"; formalized object = statement; no ID or flag | — | PROTOCOL. Map to Experiment; Granularity = Theorem (statement); resource flag = no |

**Suggested corrections**
- Fix the E5 sentence. Change the "Year first version" basis to inferred.
- Make the open/closed inference for DeepSeek-v2 consistent with the other models.
- Cite checklist Q5 in reviewer flag 9.
- Add the protocol-vocabulary values as for file 5.

---

## results/7_formalalign.md

**Status:** ⚠️ Minor issues. One RQ3-relevant item needs checking (venue / peer review).

**Verified fields:**
- Bibliographic: title; six authors and affiliations; arXiv 2410.10135v1, 14 Oct 2024. This matches the Zotero date 2024-10-14 and the DOI 10.48550/arXiv.2410.10135. "Work in progress" header on every page.
- Zotero child note DLIAPV4M ("Comment: 23 pages, 13 tables, 3 figures") is consistent with the PDF (23 pages, Tables 1–13, Figs. 1–3). It contains no other information.
- Training: FormL4 + MMA training (Sec. 4.1). Test sets: FormL4-Basic/Random and MiniF2F valid/test.
- 21 negatives (Sec. 4.3, p.8) vs 20 (App. D, p.19). θ = 0.7.
- Base models: Mistral-7B main; Phi-2 2.7B, LLaMA2-7B, DeepSeekMath-7B (Sec. 5.1).
- Baselines: gpt-4-1106-preview and gpt-3.5-turbo-0125 at temperature 0 (App. C.2).
- All Table 3 values cited (99.21/88.91, 85.85/90.52, 66.39/64.34, 64.61/68.31; precision 93.65 vs 26.33).
- Abstract gains are relative: 11.58 = 99.21/88.91 − 1 and 3.19 = 66.39/64.34 − 1.
- Inconsistencies: 64.61 vs 66.70 (Tables 4–6), and Table 9 swapped.
- Hyperparameter contradiction: batch 512 / LR 2e×10⁻⁶ vs Table 7 batch 128 / LR 5×10⁻⁶ (p.18).
- Experts: "four" (p.21) vs three in Table 11. Table 11: 65.00 / 47.50 / 79.58; κ = 0.49.
- The App. F "L_CL" mislabel and the undefined metric (40.92 → 43.14). Fig. 1 arithmetic: the correct value is 0.5944. Contamination losses (Table 8). In-domain note: w/ cer 98.98 (Table 6). Same first author as FormL4.

| Field | Result file says | Paper says (location) | Issue type |
|---|---|---|---|
| Venue / peer-review status | arXiv preprint, not peer-reviewed. The note says "a later peer-reviewed version may exist but cannot be checked from this file" | The PDF is arXiv v1 only, "Work in progress" (all pages). The Zotero item is typed `preprint`. Outside the PDF: to my knowledge FormalAlign was later published at **ICLR 2025**. **Not confirmable from the paper — please verify** | PROTOCOL. §5 duplicate rule: if a peer-reviewed version exists, keep that one and recode venue/type/peer-review for RQ3. The extraction itself is correct for the file it was given |
| Eligibility reason | "E5 cannot be checked because of the placeholder date range" | Oct 2024 | PROTOCOL |
| Reviewer flag 3 (experts) | Flags "four" experts vs three in Table 11 | The same results sentence (App. G, p.22) also says "GPT-4", while Table 11 lists **GPT-4o** | MINOR (a second inconsistency in the same sentence was not flagged) |
| AI strategy | fine-tuning; "Other: contrastive representation learning ... jointly with SFT" | Sec. 3.2; App. C.1 (full-parameter fine-tuning) | PROTOCOL. Contrastive loss is a fine-tuning objective, so protocol value = Fine-tuning |
| Human in the loop | "human only in evaluation" | The evaluator runs automatically; experts are used only for the comparison (App. G) | PROTOCOL. Protocol value: "Fully automatic" |
| Research method / granularity / Study ID / resource flag | "controlled experiment/benchmark evaluation"; statement; paper type method+resource | — | PROTOCOL. Map to Experiment; Granularity = Theorem (statement); resource flag = no (the paper has a method). Consider an "evaluator" sub-code, as the file itself suggests |

**Suggested corrections**
- Check whether a peer-reviewed version exists (ICLR 2025). If it does, apply the §5 duplicate rule: record the peer-reviewed venue and keep Oct 2024 as the first-version date for RQ3. If the PDF is replaced, re-verify the numbers.
- Fix the E5 sentence. Add the GPT-4 vs GPT-4o inconsistency to reviewer flag 3.
- Add the protocol-vocabulary values.

---

## results/8_fgeo_parser.md

**Status:** ⚠️ Minor issues (no hallucinations, no numeric errors)

**Verified fields:**
- Bibliographic: title; six authors, all at Shanghai University; Symmetry 2025, 17, 8. Zotero gives Vol. 17, Issue 1, p.8. DOI 10.3390/sym17010008. Received 22 Nov, revised 17 Dec, accepted 19 Dec, published 24 Dec 2024 (p.1). Reviewer acknowledgment (p.14).
- Method: BLIP / T5 parsers (Abstract; Sec. 4.1–4.2). T5-base 220M and T5-large 770M; ViT-B 12 blocks, ViT-L 24 (Sec. 5.2, p.11).
- FormalGeo: 88 predicates / 196 theorems (Sec. 3.1, p.6). Grades 6–12 textbook problems (p.5). Geometry3K 2848 + GeoQA+ 4152 = 7000.
- Splits: 0.7/0.15/0.15 vs "4700 training samples" (p.10); 14,700 augmented samples. Rule-based de-formalisation of the text (Sec. 3.2).
- Table 1 best row: 90.40 / 91.51 / 56.47. Table 2: NGS 30.49, DFE-GPS 64.76 (evaluated with GPT-4o-mini), Ours 63.45, gt 85.53. Table 3: Cons+Image perfect 40.10.
- Table 4 deltas: +3.03 / +7.43 vs text 2.9 / 7.2. Table 5: +15.33 vs text 15.1.
- "Fine-tuned ... with the validation set" (p.9, p.11). Fully automated solving "without human intervention" (Sec. 5.1).
- GitHub URL (p.14). Limitations and future work (Sec. 5.4, 6).
- Same-group ecosystem: refs. 16, 17, 57 and 59 all share Zhang / Zhu / Leng. Paper 5 is cited as ref. 42.

| Field | Result file says | Paper says (location) | Issue type |
|---|---|---|---|
| Eligibility reason | "E5 cannot be checked because of the placeholder date range" | Published 24 Dec 2024 / issue 2025. Both are within Jan 2022–2026 | PROTOCOL (the online vs issue date question in reviewer flag 9 is moot under the protocol range) |
| Contributions / formalized object / AI strategy | No mention of the solution generator | Abstract, Sec. 1 and Sec. 4.3 (p.9): a rule-based "deformalizer" / solution generator turns the FGPS hypertree into human-like natural-language solutions ("reverse formalization") | MISSING (minor). It is not AI-based, but it is part of the claimed pipeline and is an informalization component. Worth a note |
| Models — BLIP-14M | "pretrained on 14M images" | Sec. 5.2 p.10: "pre-trained on 14 million diagrams" (p.11 says "images") | MINOR (the paper itself is inconsistent) |
| AI strategy | fine-tuning; "Other: multimodal vision-language parsing" | Sec. 4.1–4.2 | PROTOCOL. Multimodality is an input property, so protocol value = Fine-tuning |
| Human in the loop | "fully automatic" | Sec. 5.1 | ✓ matches the protocol value. No issue |
| Target formal system / granularity | Other: FormalGeo CDL; formalized object = "Other: geometry problem specification" | — | PROTOCOL. Protocol granularity needs a mapping. The closest is Theorem (problem statement = premises + goal); otherwise use "Other" |
| Research method / Study ID / resource flag | "controlled experiment/benchmark evaluation"; method+resource | — | PROTOCOL. Map to Experiment; resource flag = no (the paper has a method) |

**Suggested corrections**
- Fix the E5 sentence and drop or soften reviewer flag 9.
- Mention the rule-based solution generator (deformalizer) in the notes or in the formalized-object justification.
- Add the protocol-vocabulary values.

---

## Overall

No hallucinations or wrong numbers were found in files 5–8. Every quoted figure was checked against the tables and text. The reviewer flags raised by the extractor are accurate as well; they correctly identify real internal inconsistencies in the papers. The remaining work is protocol alignment:
- Map the `instructions.md` categories onto the Section 7 value sets, especially Human-in-the-loop, Research method, Granularity and Hybrid AI strategy.
- Add Study IDs and the resource flag.
- Replace the outdated "placeholder date range" sentence.
- Check FormalAlign (file 7) for a peer-reviewed version, which would change its RQ3 coding.


<!-- ===== verify_09-12 ===== -->

# Verification report: results 9–12

Sources checked: the Zotero group library "Capstone Project SWE" (6582437), which gave item metadata, child notes and attachments. I read the PDFs in full with `pdftotext -layout`. I rendered Fig. 2 of MASA and Fig. 2 of MMA as images to check the values read off the plots. Page numbers below are PDF pages unless a printed proceedings page is given.

## Cross-cutting protocol issues (apply to 9, 10, 11; not repeated per paper)

The result files follow `instructions.md`/`template.md`, not `mapping-protocol.md` §7. The two codebooks differ in the following ways:

| Field | Result files use | Protocol §7/§8 says | Issue type |
|---|---|---|---|
| Granularity level | No such field. It is split into `formalized_object` (definition / statement / proof) and `scope` (single / set / section / whole document) | One value from Expression / Lemma / Theorem / Proof / Section / Full paper-thesis (RQ2) | PROTOCOL (needs a mapping rule; e.g. DTV → Theorem + Proof, MASA → Theorem (+ definition use case), MMA → Theorem) |
| AI strategy | prompting / fine-tuning / RL / retrieval-augmented / fixed-pipeline-with-feedback / agentic / multi-agent / neuro-symbolic / Other | Prompting / Fine-tuning / Agentic / RAG / RL / Neuro-symbolic / Hybrid | PROTOCOL. The categories "fixed-pipeline-with-feedback" and "multi-agent" are not in the protocol, and the protocol's "Hybrid" is never used; files list several values instead. Decide whether multi-valued counts as "Hybrid". |
| Human-in-the-loop | fully automatic / human assists during generation / human only in evaluation | Fully automatic / Semi-automatic / Human-verified | PROTOCOL (the labels do not match one to one; "human only in evaluation" has no protocol equivalent) |
| Research method | "controlled experiment/benchmark evaluation" | "Experiment" | MINOR (maps cleanly) |
| Study ID | implicit in file name only | explicit integer field | MINOR |
| Quality Q2 | template allows "partial" | Yes/No only | MINOR. All four files answer yes/no, so there is no actual deviation. |

The §5 inclusion/exclusion criteria are applied correctly in all four files (E-codes map onto §5). The resource-paper flag is carried by `paper_type`, which is correct for all three included papers: none is a resource-only paper, and MMA is method+resource.

---

## results/9_dont_trust.md

**Status:** ⚠️ Minor issues

The Zotero tag is `Included`, which matches the decision. The Zotero note "Comment: ICLR 2024" matches the PDF header "Published as a conference paper at ICLR 2024" (every page). The Zotero item type is `preprint`, while the PDF and the note say ICLR.

| Field | Result file says | Paper says (location) | Issue type |
|---|---|---|---|
| Reviewer flag 11 | "Cites Paper 7 (Wang et al., CPP 2020)" | The citation exists (Wang, Brown, Kaliszyk, Urban, CPP 2020, refs p.12). But in the current `results/` numbering Paper 7 is FormalAlign (`7_formalalign.md`). The Wang 2020 (af_mizar) extraction no longer exists in `results/` | INACCURACY (stale cross-reference from the batch-3 numbering) |
| Eligibility reason | "E5 cannot be checked because of the placeholder date range" | Protocol §5 sets Jan 2022–2026. The paper is arXiv v1 26 Mar 2024 / ICLR 2024 (p.1), so it is in range | PROTOCOL (E5 should be marked as satisfied; batch 4 onwards already uses the protocol range) |
| Bibliographic: year note | "please check whether an earlier public version exists before applying E5" | Not needed: any version of an ICLR 2024 paper is ≥2022 | MINOR |
| DOI | "not reported" | Not in the PDF. The Zotero record has the arXiv DOI 10.48550/arXiv.2403.18120 | MINOR (correct per the "PDF-only" rule, but worth recording) |
| Reviewer flag 1 (Table 5) | "only 45.2–62.3% have the correct answer … 38–55% of 'verified' solutions have a wrong answer" | The numbers are correct (Table 5, p.20: 50.5/45.6/45.2 Minerva; 62.3/56.1/54.9 GPT-3.5). However, Table 5 covers only the MATH Number Theory/Algebra/Prealgebra subsets, not GSM8K or MultiArith | MINOR (scope of the claim omitted) |
| Headline: Minerva 8B | "DTV raises GSM8K from 27.7 to 48.4" | Correct (Table 2, p.7). This is with Minerva 62B as formalizer, and Table 2 has no GPT-3.5 row for GSM8K/MultiArith | MINOR (formalizer not named) |
| Zotero metadata | — | Item type `preprint`, although the item is an ICLR 2024 conference paper | MINOR (fix in Zotero, not in the file) |

**Verified fields:** title, authors and affiliations (including the Google Research footnotes), venue, venue type and peer review (ICLR header), arXiv ID, decision; AI strategy reasoning (few-shot, "no training or finetuning", Sec. 5 p.9); models (Minerva 8B/62B/540B; GPT-3.5 for statements only, and for solutions in App. C Table 4); feedback signals; the 10 statement attempts, 25 demos per category, 10 manual full examples, and Sledgehammer + 11 tactics (Sec. 4.3 p.6); datasets and the MATH subsets; Isabelle/HOL inference (Nipkow ref p.11); all of Table 1 (61.5/65.0/68.2; GSM8K 67.2/71.4/79.4; NT 23.7/31.9/36.1); Table 3 ablation range 0.4–2.7; the "8B, 64B and 540B" and "state-of-the-art" claims in the conclusion; limitations and future work (Sec. 4.7, App. C); code URL; self-critique leakage flag (5+5 examples from preliminary experiments, p.6); research type and method; quality checklist.

**Suggested corrections**
- Flag 11: renumber the cross-reference, or name the paper explicitly ("Wang et al. 2020, Mizar NMT; no longer in results/").
- Eligibility: replace the placeholder-E5 sentence with "E5 satisfied (2024; protocol range Jan 2022–2026)".
- Flag 1: add "(MATH NT/Algebra/Prealgebra only)".
- Headline: add "(Minerva 62B formalization)" after the 8B GSM8K figure.
- Optional: add the arXiv DOI. In Zotero, change the item type to conference paper (ICLR 2024).

---

## results/10_masa.md

**Status:** ⚠️ Minor issues

The Zotero tag is `Included`, which matches the decision. The Zotero record is a bare `journalArticle` with no date or venue. The PDF footer (p.1/615) reads "Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing: System Demonstrations, pages 615–624", ©2025 ACL, which confirms the venue claim.

| Field | Result file says | Paper says (location) | Issue type |
|---|---|---|---|
| Headline results (Table 1) | "BLEU, ChrF and RUBY drop slightly after refinement" | Not slight for BLEU: G4M+FS miniF2F BLEU 32.46 → 25.64 (−6.8 pts); G4M+ZS miniF2F BLEU 26.13 → 21.78; ProofNet FS 21.35 → 18.98. ChrF actually rises for G4M+ZS miniF2F (33.83 → 34.35). Table 1, p.619 (PDF p.5) | INACCURACY |
| Reviewer flag 3 (Fig. 2a reading) | "AF ends lower than it started (about 53% → 49%)" | The plot shows AF ≈ 54 at iteration 0, peaking ≈ 55 at iteration 1, ending ≈ 49.5 at iteration 4. Pass ≈ 49 → 35 and Both ≈ 32 → 35.25 are confirmed (Fig. 2a, p.620) | MINOR (start value slightly off; direction correct) |
| `extraction_results.md` note 10 (not this file) | "MASA … cites Paper 12" | MASA's reference list (pp.621–623) does not cite "Mathematical Language Models: A Survey". Its "Liu et al. 2025a/b" are "Rethinking and improving autoformalization" (= Paper 14) and ATLAS. MASA does cite MMA (= Paper 11) | INACCURACY (in the batch summary; probably meant Paper 11 or 14) |
| Peer review status | "peer-reviewed (inferred, medium)" | The PDF does not describe a review process. The ACL proceedings footer is the only evidence | MINOR (correctly marked as inferred; cannot be confirmed from the PDF itself) |
| Zotero metadata | — | No date, venue or pages; item type journalArticle | MINOR (fix in Zotero) |

**Verified fields:** title, authors and affiliations; venue and pages 615–624; arXiv/DOI not in the PDF; decision; agent roster (Fig. 1 p.616); GPT-4o as the sole backend in the softmax use case (p.617); models GPT-4.1-mini, Deepseek-Math-7B, Qwen2.5-7B ("open-sourced", p.618); Mistral only in the App. C heading; hard and soft critique definitions (Sec. 3.2); the BM25 ImportRetrievalAgent used only in the use case (Sec. 3.3); footnote 11 (default imports); footnote 5 (Isabelle2025); the lack of a controlling agent (Sec. 7); Algorithms 1–3 (Alg. 3 refinement agents use m1, soft critic m2); Table 1 pass rates 76.23→86.48 and 12.09→14.84; Table 2 54.51/62.70 → 73.77/66.39 and 93.44/85.25; the 35.25% / 61.89% headline (Sec. 1); denominators 244/182 (arithmetic checks out: 160/244 = 65.57%, 6/182 = 3.30%); the App. B informal-refinement output identical to the import-retrieval version (both `imports Main "HOL.Complex"`, `sum_list`); the abstract's plural "use cases"; limitations and future work (Sec. 7); code URL and notebook (footnotes 1 and 9); the circular-judge flag (Table 2 caption: judges are GPT-4.1-mini); research type and method; quality checklist.

**Suggested corrections**
- Headline results: replace "drop slightly" with "mostly drop (e.g. BLEU 32.46→25.64 on miniF2F 3-shot); ChrF rises slightly in the zero-shot Isabelle setting".
- Flag 3: change "about 53% → 49%" to "about 54% → 49.5% (peak ≈55% at iteration 1)".
- `extraction_results.md` note 10: correct "cites Paper 12" (MASA cites Papers 11, 14, 6, 4 and 3, not the survey).

---

## results/11_multilanguage_af.md

**Status:** ⚠️ Minor issues (paper-specific facts all verified)

The Zotero tag is `Included`, which matches the decision. The Zotero record is a bare `journalArticle` with no date or venue. The PDF footer p.1 reads "38th Conference on Neural Information Processing Systems (NeurIPS 2024)", and the NeurIPS checklist is on pp.22–27, which confirms the venue claim.

| Field | Result file says | Paper says (location) | Issue type |
|---|---|---|---|
| Evaluation types | Lists "semantic-automatic (proxy only: validation loss and teacher-forced token accuracy)" | Validation loss and token accuracy are training-time likelihood proxies on MMA's own validation split (Sec. 5 p.6, Fig. 1 p.7). They are not equivalence checks, BLEU-type scores or LLM judges on generated formalizations, which is how `instructions.md` defines semantic-automatic | MINOR (classification). The file already flags this as a proxy; consider removing it from evaluation_types and keeping it only under metrics. |
| Reviewer flag 5 | "Single-language validation loss rises after about 20K steps … looks like overfitting" | Correct (Sec. 5 p.6). Note that Fig. 1 shows the LLaMA model only | MINOR (scope omitted) |
| Zotero metadata | — | No date, venue or pages; item type journalArticle | MINOR (fix in Zotero) |

**Verified fields:** title, authors and affiliations; NeurIPS 2024 footer; "published after our experiments" note on Llemma and DeepSeekMath (Sec. 6 p.10; both cited as 2024); decision and E2 reasoning; method+resource; LLaMA-33B and Mistral 7B ("open-weights", p.6); GPT-4 informalization with greedy decoding, 512 tokens; 244,238 + 88,536 pairs (Table 2 p.5); Portal-to-Isabelle and LeanDojo; "as of May 2024"; the 3.3/4.4/13.2 epochs; the $2885 and ~$3500 costs; 50 + 50 benchmark problems; compile rates 36/30, 24/18, 14/6, 20/4 (p.7); Likert 0–4 with two blinded experts (p.8); all acceptable-rate figures (LLaMA 6/10 → 18/16, Mistral 20/26 → 29/31; p.9); all of Table 3 (2.785/2.415, 2.67/2.495, CIs, base 3.995 [3.985–4.005]); the 74% dataset accuracy (81/100, 67/100) and 29/200 "Misunderstanding concept"; the 22% / 12% few-shot comparison paragraph (p.9); the Fig. 2 reading of Mistral-joint effort-0 at about 7 (Isabelle) / 11 (Lean 4) out of 100, which I confirmed visually; the prompt-direction contradiction (Sec. 3 p.4 vs Sec. 4 p.6); the "3x more accurate" comparison (p.5, p.10); checklist Q5 p.24 ("code used is from a public repository") and Q13 p.27 ("derivatives of the LLaMA and Mistral models"); the contamination argument (p.7, pp.9–10); limitations and future work; research type and method; quality checklist.

**Suggested corrections**
- Evaluation types: drop "semantic-automatic", or relabel it "Other: training-loss/token-accuracy proxy". The paper's only semantic evaluation is human.
- Flag 5: add "(Fig. 1, LLaMA only)".
- Optional: note that MASA cites this paper as NeurIPS vol. 37, pp. 83600–83626 (MASA refs p.622). That gives the missing bibliographic page range.

---

## results/12_math_lms_survey.md

**Status:** ✅ Verified

The Zotero tag is `Excluded`, which matches "exclude (E4)". E4 (secondary study) is the correct protocol §5 reason: "Secondary/tertiary studies … tracked separately for your Related Work section". The abstract (p.2) calls the paper "a comprehensive survey of mathematical LMs".

| Field | Result file says | Paper says (location) | Issue type |
|---|---|---|---|
| Year | 2025 | The PDF says "Publication date: December 2025", ©2025, ACM 0360-0300/2025/12-ART146 (p.1). The Zotero record has Date 2026-04-30 | MINOR (the file matches the PDF; the Zotero date is inconsistent and should be fixed or explained, since it affects RQ3 timelines if Zotero is exported) |
| Eligibility "also E1" | Autoformalization gets "only passing mentions (one sentence in Sec. 2.2.2 …)" | Sec. 2.2.2 has two relevant sentences: "automating formalization processes [89, 234]" (p.6) and the LLEMMA "few-shot proof auto formalization" sentence (p.7) | MINOR (wording: "one sentence" should be two; the conclusion is unaffected) |

**Verified fields:** title; all 11 authors and their ECNU / Shanghai Innovation Institute affiliations; venue (ACM CSUR 58(6), Article 146) and journal type; DOI 10.1145/3773985; peer review ("Received 18 December 2023; revised 8 January 2025; accepted 17 October 2025", p.37); no arXiv ID in the PDF; abstract quote (p.2); the snowballing citations [234] Wu et al. 2022, [89] DSP, miniF2F+informal [89] (Table 1 continued, p.18; text p.20), ProofNet [9] with "prompt retrieval and distilled back translation … for statement autoformalization" (Sec. 4.1 p.9), LLEMMA [10] (p.7), and LINC [158] / LeanReasoner [90] (Sec. 4.2 p.11; references confirm NL→FOL and Lean logical reasoning); no search protocol or inclusion criteria (Sec. 1 pp.2–3 only describe a taxonomy). The extraction correctly stops after eligibility, as instructed.

**Suggested corrections**
- Change "one sentence in Sec. 2.2.2" to "two sentences in Sec. 2.2.2 (pp.6–7)".
- In Zotero, reconcile the date (2026-04-30) with the PDF's December 2025 publication date.


<!-- ===== verify_13-16 ===== -->

# Verification report: results 13–16

Sources: the Zotero group library 6582437 (metadata and PDF attachments, read in full through `pdftotext -layout` from the local Zotero storage), plus `mapping-protocol.md` (§5–§8), `instructions.md` and `template.md`.
Page numbers below are PDF page numbers (p.1 = first page). Proceedings page numbers are given where useful.

**Cross-cutting PROTOCOL note (applies to all four files).** The files follow the category vocabulary in `instructions.md`, which differs from protocol §7/§8. The values can be mapped, but before you aggregate, check these differences:
- §7 has a single **Granularity** field (Expression / Lemma / Theorem / Proof / Section / Full paper-thesis). The files replace it with *Formalized object* + *Scope*, so no Granularity value is ever stated.
- §7 **AI strategy** set: Prompting / Fine-tuning / Agentic / RAG / RL / Neuro-symbolic / Hybrid. The files use "retrieval-augmented" (= RAG), "fixed-pipeline-with-feedback" and "Other: …", which are not in the §7 set.
- §7 **Human-in-the-loop** set: Fully automatic / Semi-automatic / Human-verified. Files 14 and 15 use "human only in evaluation", which is not in the §7 set.
- §7 **Research method** "Experiment" is written as "controlled experiment/benchmark evaluation" (a harmless synonym).
- No explicit **Study ID** field (it appears only in the file name), and no explicit **resource-paper flag** (§5/§8). The flag can only be derived from *Paper type*.
- Zotero metadata: all four items have type `journalArticle` and no publication/venue field. Items 13, 15 and 16 have no date. This does not affect the extraction, but it matters if RQ3 data are exported from Zotero.

---

## results/13_rlmeval.md

**Status:** ⚠️ Minor issues (needs a final decision)

| Field | Result file says | Paper says (with page/section) | Issue type |
|---|---|---|---|
| Eligibility decision | "borderline (leaning include)" | — | PROTOCOL: §5 needs Include/Exclude, and the Zotero tag is still `Pending`. See recommendation below. |
| Headline results, per project | "at most 2.73% on Carleson" | The text (Sec. 4, p.4) says "max 2.73 %". Table 5 (p.8), DeepSeek-Prover-V2-7B, Easy, p@128, Carleson = **3.64**. So 2.73 holds only for normal mode. | INACCURACY (repeats an internal inconsistency of the paper without noting it; should say "normal mode" or flag it) |
| Reviewer flag 4 | "DeepSeek-Prover-V2, Goedel and Kimina were released in 2025" | The paper only cites them as 2025 references (pp.6–7) and says they were "released more recently" than Llemma (Limitations p.5). No release dates are given. | MINOR (outside knowledge stated as fact; should be "cited as 2025") |
| Reviewer flag 7 / Datasets | RLM25 counts (619; Carleson 111, FLT 56, PFR 145) taken from `reliable_eval_bench.pdf` | Not in this paper | MINOR / PROTOCOL: instructions.md says "the attached paper is the ONLY source". The cross-paper information is correct (checked against #15 Table 3, p.5) but should be labelled as such. |
| Granularity (§7) | not given (formalized object = proof; scope = "Other") | Proof autoformalization: informal proof + formal statement → Lean proof (Sec. 3, p.3) | PROTOCOL: set Granularity = **Proof** |
| Resource-paper flag (§5/§8) | only implicit via "Paper type: resource" | Benchmark contribution (Sec. 1, p.1) | PROTOCOL: set the flag explicitly |

**Verified fields:**
- Bibliographic: title, authors, EPFL affiliation, Findings of EMNLP 2025, pp. 10946–10957 (p.1 footer).
- Tasks and modes; models and hyperparameters (Table 4); vLLM / H100.
- 613 theorems and per-project counts 110/52/144/99/84/124. Lean versions v4.7.0-rc2 to v4.14.0-rc3 (Table 1). LeanInteract covers 41 versions, v4.7.0-rc1 to v4.19.0.
- Headline numbers 10.3/16.7 (proof autoformalization) and 8.8/14.7 (NTP), and the ≈1.5-point gain from informal proofs (Fig. 1; Tables 5–6).
- Proof lengths 2.5–6.0 vs 16.6, max 111 (Table 3).
- Limitations and future work. Mathlib is never named; only a `ForMathlib` path appears (p.12).
- All reviewer-flag arithmetic: 55/613 = 8.97%, and the unweighted mean of the six project percentages is 10.33%.
- The "longer" contradiction (p.5); the "RLM25 entry" caption error (Table 4); Kimina 4.17 vs 3.59.
- Quality checklist answers are reasonable.

**Suggested corrections**
1. Replace "borderline" with **Include** (see the recommendation below) and update the Zotero tag from `Pending` to `Included`.
2. Headline: "at most 2.73% on Carleson (normal mode; Table 5 shows 3.64% in easy mode)". Add this as a reviewer flag about an internal inconsistency.
3. Flag 4: "cited as 2025 works" instead of "released in 2025".
4. Mark flag 7 and the RLM25 references as cross-paper information.
5. Add explicit Granularity = Proof and resource-paper flag = yes.

**Recommendation for RLMEval (protocol §5): INCLUDE, as a resource paper.**
- §5 includes papers that present an "empirical evaluation of an AI-based approach to autoformalizing mathematics, at any granularity". The borderline-case rule also includes papers that introduce only a benchmark.
- RLMEval defines *proof autoformalization* (informal proof + formal statement → verified Lean proof) as one of two core tasks (Sec. 3, p.3; Sec. 2 point 3). It evaluates five LLMs on it with separate results (Fig. 1 right; Table 5). That is an informal → formal translation at proof granularity.
- The §5 exclusion "general theorem-proving without a formalization/translation component" applies only to the NTP half. It does not apply to the paper as a whole.
- Caveat to record in Notes/gaps (RQ4/RQ5): the proof-autoformalization score checks only Lean validity, not faithfulness to the informal proof. The models are off-the-shelf provers.

---

## results/14_rethinking_af.md

**Status:** ⚠️ Minor issues

| Field | Result file says | Paper says (with page/section) | Issue type |
|---|---|---|---|
| Reviewer flag 7 | "ICL baselines (GPT-4o, DeepSeek) use T = 0.7 sampling with retries" | Only DeepSeek is stated to use T = 0.7. GPT-4o uses "version gpt-4o-2024-08-06 and default hyperparameters". Both use retry count t = 8 (Sec. 4.2, pp.8–9). | INACCURACY (minor misattribution) |
| Year-first-version note | 2024 preprint "probably exists" because `reliable_eval_bench.pdf` cites "Liu et al., 2024" | Not in this paper (the PDF shows only the ICLR 2025 header). The cross-paper citation does exist (#15 reference list). | MINOR / PROTOCOL (cross-paper source; acceptable as a flag, but label it) |
| Reviewer flags 1 and 10 | "companion paper calls Con-NF semi-synthetic" | Correct for #15 (Sec. 6.3, p.8), but not from this paper | MINOR (cross-paper; label it) |
| Human in the loop | "human only in evaluation" | Generation is fully automatic; humans only label 200 pairs plus ≈100 samples per experiment (Sec. 3.3; App. A.2.1, A.4) | PROTOCOL: not a §7 value. Map to **Fully automatic** (human-verified evaluation recorded in Notes). |
| Granularity (§7) | not given | Statement autoformalization (Sec. 1, p.1) | PROTOCOL: set Granularity = **Theorem** (statement) |
| AI strategy | includes "neuro-symbolic (in the evaluation metric only)" and "Other: topological informalization" | BEq is neuro-symbolic but is an evaluation metric (Sec. 3) | MINOR: already self-flagged (flag 9). Under §7 the generator is Fine-tuning + RAG. |

**Verified fields:**
- Bibliographic: title, 5 authors, SJTU affiliation, corresponding authors, ICLR 2025 header on every page.
- Every headline number: BEq 100 / 72.86 / 90.50 vs MV(D) 70.59 / 85.71 / 82.50 (Table 1). BEq@8 18.18 vs 12.83 and 16.86 vs 4.58 (Table 3). Oracle 31.28 / 55.36. R@5 35.52 / 24.32 (Table 2).
- 243,797 objects / 139,933 theorems; Con-NF 961 theorems, 1,348 objects, 85,762 informalized objects.
- Model roles: InternLM2-Math-Base-7B, BGE-M3, InternLM2-Math-Plus-20B (10-shot informalizer, 5-shot transformation), GPT-4o-2024-08-06, DeepSeek-V2.5, o1-preview, DeepSeek-Math-Base-7B (App. A.3).
- Beam settings n = 8, b = 8, T = 0; 1 training epoch (A.8).
- Lean 4.7.0-rc2, Mathlib 59fdb6b…, Con-NF 16041ae…, ProofNet-lean4 (Table 9, p.29).
- Human@1 definition (Eq. 9). Annotators: one from formal verification and three from computer science, labels by roundtable (A.4). 10 of 19 false negatives (A.4).
- BEq K = 16 → 90.50, K = 8 → 90.00 (Table 4). DeepSeek ICL+RA is worse (Table 10).
- 374-denominator arithmetic (68/374, 273/374, 37/374). "Eq. 9" caption error. Limitations, future work, artifacts URL (Sec. 7).

**Suggested corrections**
1. Flag 7: "DeepSeek-V2.5 uses T = 0.7, GPT-4o default API hyperparameters; both use retry t = 8."
2. Label the cross-paper statements (year note, "semi-synthetic") as coming from #15, not from this PDF.
3. Add §7 values: Granularity = Theorem; HITL = Fully automatic; AI strategy (§7) = Fine-tuning + RAG; resource-paper flag = no (method+resource).

---

## results/15_reliable_eval_bench.md

**Status:** ⚠️ Minor issues

| Field | Result file says | Paper says (with page/section) | Issue type |
|---|---|---|---|
| Reviewer flag 5 | Lean Workbook models are reported on ProofNet#/MiniF2F "with a leakage footnote only for MiniF2F" | App. A.11 text (p.17) states for Lean Workbook: "synthetically generated by a model finetuned on the MiniF2F **and ProofNet** benchmarks, some data leakage might have happened". Table 8 (p.15) also marks "Lean Workbook¹" with the same footnote marker. The contradiction with Sec. 5.1 (p.6) itself is correct. | INACCURACY (ProofNet leakage is acknowledged, though not in Sec. 5.1) |
| Year-first-version note | an earlier version is likely arXiv:2406.07222 "Improving Autoformalization using Type Checking", based on #13 and #14 | Not in this PDF. The cross-paper evidence does exist (RLMEval refs; Rethinking p.3). SITA (#16) also cites Poiroux, Weiss, Kunčak, Bosselut "2025, Improving Autoformalization using Type Checking, arXiv:2406.07222" with the same four authors. | MINOR / PROTOCOL (cross-paper source; the conclusion is plausible, but label it and check it on arXiv) |
| Human in the loop | "human only in evaluation" | Generation is automatic; one annotator labels results (App. A.2, p.12) | PROTOCOL: map to **Fully automatic** for §7 |
| Granularity (§7) | not given | Statement autoformalization (Limitations, p.9) | PROTOCOL: set Granularity = **Theorem** |
| AI strategy | prompting; neuro-symbolic (selection tested, not adopted); fine-tuning (baselines); Other: sample → filter → select | Sec. 5; App. A.3 | MINOR: under §7, the method studied is Prompting (+ Neuro-symbolic for the metric/selection). Fine-tuned models are only baselines. Consider dropping fine-tuning, or marking it as baseline-only in the aggregate. |

**Verified fields:**
- Bibliographic: title, 4 authors, EMNLP 2025 main proceedings pp. 17947–17969 (p.1 footer); "before the reviewing process" (A.2).
- ProofNetVerif 3,752 / 1,142. ProofNet# 118 corrected of 371 (31.8%), Lean 4.7.0–4.16.0-rc2. RLM25 619 pairs with per-project counts (Table 3).
- BEq+ 98.0 / 48.3 / 64.7 vs BEqL 100 / 30.9 / 47.2 (Table 1). Kendall 0.872 vs 0.560 (Table 2). 65 benchmark-level points (counted: 65 rows in A.17).
- GPT-4o 31.0 → 45.1 (Tables 6, 8, A.17). RLM25 without context ≤ 2.78 (Table 4). Greedy 20.3–30.3 and best 33.4 (Table 6). Context ablation (Table 5).
- Recall 62.5 vs 29.6 by length (Table 7). Single annotator, ~200 h, annotated twice/three times. DeepSeek-Prover-V1.5 used for ProofNet#.
- Models and versions (gpt-4o-2024-05-13, gpt-4-turbo-2024-04-09, Codex numbers from Lean 3).
- Contamination analysis: ≤ 2.2%, 4 prompt examples removed, Llemma August 2023.
- "1.4x–3x" vs Llama3 3.3 → 12.0 (3.6x). "2x 185" caption vs 185 + 186. Undefined ensemble 48.4% and "Hyp. Rej." column (A.17). Licences.

**Suggested corrections**
1. Flag 5: note that A.11 (p.17) explicitly acknowledges possible ProofNet leakage for Lean Workbook models, and that Table 8 marks them with a footnote. The contradiction is with Sec. 5.1 only.
2. Label the year/arXiv:2406.07222 note as cross-paper evidence. Verify it externally before RQ3 coding: if it is the same work, the first version is 2024.
3. Add §7 values: Granularity = Theorem; HITL = Fully automatic; resource-paper flag = no (method+resource).

---

## results/16_sita.md

**Status:** ⚠️ Minor issues

| Field | Result file says | Paper says (with page/section) | Issue type |
|---|---|---|---|
| Models used, Weights | DeepSeek-R1 / DeepSeek-V3 "open — inferred" | The paper says nothing about weights or access (Sec. 4.1, p.6). The inference rests on outside knowledge and has no justification from the paper. | MINOR / PROTOCOL (instructions.md: paper is the only source; should be "not reported") |
| Headline results | "SITA-R1 overall: SC 90.72%; PS 51.23%" | Table 2 (p.7) does not name the model. The attribution to SITA-R1 is inferred from Table 3 "Full pipeline" FS = 57.14% matching SITA-R1. | MINOR (mark as inferred) |
| Datasets / Opt-bench | "Opt-bench (88 compiled files, 449 theorems, 222 with correct proofs)" | The paper reports 88 files / 449 theorems / 222 proved as generated output, then "We reorganize the file and obtain a benchmark Opt-bench" (Sec. 4.2, p.7). Opt-bench's own size is not stated. | MINOR INACCURACY (do not equate the counts with Opt-bench's size) |
| Reviewer flag 10 (Fig. 3 values) | "roughly FS 38→57, PS 27→51, SC 66→90" | Fig. 3 (p.7) gives bars only, no numbers. Could not be checked from the text; only the end points 57.14 / 51.23 / 90.72 match Tables 2–3. | MINOR (unverified estimates read from the figure; keep them labelled as approximate) |
| AI strategy | includes "neuro-symbolic" because of the rule-based fixer | Sec. 3.2 (p.5): a "static, rule-based correction module … symbolic rewriting and pattern matching" (formatting, notation, removing unused hypotheses) | MINOR: weak under the instructions.md definition (e.g. grammar-constrained decoding, symbolic equivalence). Already self-flagged (flag 11). Under §7, "Hybrid" (prompting + RAG + compile-repair loop) fits better. |
| AI strategy (§7) | "fixed-pipeline-with-feedback" | Fixed loop: skeleton → rule fixer → LLM fixer → proof refinement (Fig. 1; Sec. 3) | PROTOCOL: not a §7 value. Map to Hybrid (or Prompting + RAG). |
| Granularity (§7) | not given (scope "section/chapter") | Output: a Lean file of definitions, instances, theorem statements and proofs (Sec. 3.1; Table 2) | PROTOCOL: choose a §7 value. "Section" is defensible given the stated caveats; alternatively multi-valued Theorem + Proof. |

**Verified fields:**
- Bibliographic: title, 4 authors and PKU affiliations, Wen as corresponding author, AAAI-26 header, © 2026, pp. 19224–19232. Code URL. APOLLO arXiv:2505.05758 cited.
- One-shot prompting; error knowledge base and retrieval; secondary model; backtranslator; postprocessing with `sorry` / LLM fallback rewrite.
- 42 textbook problems; GD/PGM/Nesterov/BCD/ADMM from Optlib; Mathlib + Optlib.
- Table 1 numbers: 93.8 / 95.6 / 95.4 / 57.14 / 76.9; V3 27.2 / 66.1; Direct 0.0, MV 50.2 / 46.0. 3 attempts, 3 fix iterations.
- Table 2 averages 6.21 / 9.93 / 129.83; ADMM PS 20.0%. Table 3 ablations (9.5, 45.8, 57.14 / 23.45). Runtime 56.5% / 22.5%.
- MV judge DeepSeek-V3, T = 0.7, 16 rounds, 0–100.
- "All four aspects above" vs three listed; denominator arithmetic (27.2 and 45.8 are not k/42).
- "Research-level" vs textbook source; Lean version not stated; appendices A–H absent.
- Limitations, future work, quality checklist.

**Suggested corrections**
1. Models: Weights = "not reported" for both DeepSeek models (drop "open — inferred", or justify it from the paper).
2. Headline: mark the SC/PS attribution to SITA-R1 as inferred.
3. Datasets: "Opt-bench, built by reorganizing the generated outputs (88 files, 449 theorems, 222 proved); its own size is not reported."
4. Add §7 values: AI strategy = Hybrid (Prompting + RAG + compile-repair); Granularity = Section (with caveat); HITL = Fully automatic; resource-paper flag = no.


<!-- ===== verify_17-19 ===== -->

# Verification of extraction files 17–19

Sources: Zotero group library 6582437. Full text came from `zotero_get_item_fulltext` and from `pdftotext -layout` run on the local Zotero PDFs, which were needed for the tables and appendices. Protocol: `mapping-protocol.md` §5–8. The operational schema is in `instructions.md`, which refines protocol §7.

**Systemic protocol note (applies to all three files).** The files follow the `instructions.md` schema, not the literal §7 form:
- There is no explicit "Study ID" field. Only the file-name number (17/18/19) identifies the study.
- §7's single "Granularity level" field has to be derived from `formalized_object` + `scope`.
- Human-in-the-loop uses "human only in evaluation" instead of §7's Fully automatic / Semi-automatic / Human-verified. It maps to "Fully automatic" generation.
- Research method uses "controlled experiment/benchmark evaluation" instead of §7's "Experiment".

These mappings are lossless but must be applied consistently at synthesis time. They are not repeated per file below.

Zotero metadata note:
- HBWDTSGH and 8MKFM2KU are typed `journalArticle` and have no date, venue or DOI in Zotero. The venue and year claims below were therefore confirmed from the PDF headers and footers only.
- RQ8ALJNK has full metadata: conferencePaper, 2022, ACL, DOI 10.18653/v1/2022.mathnlp-1.4.

---

## results/17_stepfun_formalizer.md

**Status:** ⚠️ Minor issues

**Verified fields:**
- Bibliographic data:
  - Title, all 12 authors and affiliations.
  - AAAI-26, pp. 33980–33988. The p.1 header reads "The Fortieth AAAI Conference on Artificial Intelligence (AAAI-26)", and the footer reads "Copyright © 2026, AAAI".
  - arXiv 2508.04440 and the code/model URLs.
- Decision: the include decision is consistent with §5 and the Zotero tag `Included`.
- Method and evaluation coding:
  - AI strategy coding.
  - Base models; GRPO+DAPO; the binary BEq reward.
  - 16 Kimina candidates, about 256K filtered to about 183K pairs, and 5.8K trajectories.
  - Table 2 sizes.
  - 13-gram decontamination.
  - Temperature 0.6, BEq@1/@16.
- Results: all Table 3 numbers quoted; Table 6 (49.4 vs 45.5; 19.4 vs 20.3); 4,940 vs 4,549.
- Reviewer flags: flag 4's Table 1 arithmetic is correct (Kimina 25+25+17+3 = 70; StepFun 28+15+9+4 = 56).
- Classification: research type, research method, quality checklist Q1–Q3.
- Gaps: "Mathlib never named" is correct.

| Field | Result file says | Paper says (location) | Issue type |
|---|---|---|---|
| Quality checklist Q2 justification | "Three benchmarks, 13 baselines" | Table 3 (p.6) lists 12 baselines: 5 general-purpose (o3-pro, Claude4-thinking, Gemini-2.5-thinking, DeepSeek-R1-671B, R1-Distill-7B) and 7 specialised (LeanFormalizer PPO/SFT/CoT, Herald, Goedel ×2, Kimina) | INACCURACY |
| Stated limitations / reviewer flags | Repeats the authors' claim "7B performs comparably to or slightly better than 32B" as a limitation and does not question it | Table 3 (p.6): 32B is higher than 7B on every BEq@1 column (40.5/26.7/6.9 vs 38.3/25.1/5.2) and on 2 of 3 BEq@16 columns. 7B is ahead only on FormalMATH-Lite BEq@16 (61.2 vs 59.3). The Sec. 5.3 text contradicts the paper's own table. | MISSING (internal contradiction not flagged) |
| Reviewer flag 1 | On CombiBench BEq@1, o3-pro, Claude4 and Gemini beat 32B. At BEq@16, "DeepSeek-R1 beats it (20.0 vs 14.0)". | Table 3: at CombiBench BEq@1, DeepSeek-R1 (8.1) also beats 32B (6.9). At BEq@16, o3-pro (16.0), Claude4 (18.0) and Gemini (18.0) also beat 32B (14.0). The flag is correct but understates how far 32B lags. | MINOR |
| Stated limitations | "Downstream provability is not higher in the inequalities domain (19.4% vs 20.3%)" | Table 6 / Sec. 5.5 (p.7): the authors report this as a result ("except inequalities"), not as a limitation | MINOR |
| Models used: StepFun-Formalizer-7B weights | "open (32B link given; 7B release not stated)" | p.1: only the 32B HF link is given. "open" is unsupported for 7B; it should be "not reported". | MINOR |
| AI strategy: neuro-symbolic | Coded neuro-symbolic, for training/data selection only | Defensible under the `instructions.md` definition ("symbolic equivalence checking"). However, the symbolic component never acts at inference. The file already notes this. Keep the coding rule consistent across papers. | MINOR (coding consistency) |

**Suggested corrections:**
1. Change "13 baselines" to "12 baselines".
2. Add a reviewer flag: the Sec. 5.3 claim that 7B is "comparable to or slightly better than 32B" contradicts Table 3, where 32B is ahead on all BEq@1 columns.
3. Extend flag 1: at CombiBench BEq@1, DeepSeek-R1 also beats 32B; at BEq@16, all four large general models beat it.
4. Move "inequalities 19.4 vs 20.3" from stated limitations to headline results or reviewer flags.
5. Set the StepFun-7B weights to "not reported".

---

## results/18_theorem_prover_judge.md

**Status:** ⚠️ Minor issues

**Eligibility double-check:** an autoformalization component is genuinely present.
- Questions and step-by-step NL solutions are translated into Lean by gpt-4o: question formalisation s1–s4 in §2.2.1, answer formalisation in §2.2.2, and iterative autoformalisation in Algorithm 1, p.4.
- The component is evaluated directly: execution rate 60%→87% (Abstract, §2.2.3); error rates in Fig. 4 and Table 11; iteration counts in §4.3, Fig. 6 and Table 6.
- This satisfies the §5 inclusion criterion: an AI-based method for autoformalizing mathematics, with a translation component, so the E1-style exclusion does not apply.
- "Include (borderline)" is therefore defensible and consistent with the Zotero tag `Included`. Caveat, correctly noted in the file: faithfulness of the Lean code is never measured, and the artifacts are mostly `def`/`norm_num`/`#eval` scripts (App. K, pp.33–37).

**Verified fields:**
- Bibliographic data:
  - Title and authors.
  - ACL 2025 Vol. 1 Long Papers, pp. 29941–29977. The p.1 footer reads "July 27 - August 1, 2025 ©2025 ACL", and the last page is 29977.
  - Peer review: the Acknowledgements say "We thank the reviewers".
  - The code URL from footnote 1.
- Models:
  - gpt-4o versions (App. A.1).
  - The 5 solver models; o1-mini, o1, o3-mini; the four Table 3 comparators.
- Prompting and the pipeline:
  - Few-shot settings 10/8/6 (App. A.3); R = 5.
  - The four-phase pipeline; Table 1 SFT/DPO/dispose.
- Data:
  - SIMQA 3,508 = 1,876 + 1,632, and 2,562 SFT + 473 pairs (App. A, Table 8).
  - 54 annotated cases and the single annotator (App. I).
- Evaluation metrics:
  - F1 0.87 / recall 0.91 vs 0.72 / 0.78 (Table 4, §4.2).
  - Error rates 13.10 / 10.00 / 5.40 (Table 11).
  - All abstract and Table 2 gains quoted.
- Reviewer flags 2–9, checked number by number and all correct:
  - 30% vs 23.1%; 40% vs 50%; "seven attempts" vs R = 5.
  - Algorithm 1's early `break` on the first verified step.
  - Confusion-matrix F1 64/72 = 0.889, with 35 vs 32 actual positives.
  - Table 5 denominators not k/54.
  - Table 2 duplicate rows and values; Table 10 98.89 vs Table 2 97.78.
  - The Llama-2 SVAMP standard 54.67 > RLTPF 44.00.
  - Mistral −0.84 GSM8K / −1.2 MATH.
  - Table 7: 81.55 < 82.38 and 83.75 = +1.37.
  - The App. K circular `selling_price`, `#eval "verified"` despite unsolved goals in iteration 1, and Manual Examples 6.1/6.2 ($414,000 False vs $324,468.09 Verified).
- Lean 4 / Mathlib inference: `import Mathlib` and `mathlib-demo.lean`.
- Limitations.

| Field | Result file says | Paper says (location) | Issue type |
|---|---|---|---|
| Reviewer flag 8 | "The seed study shows ±4–6 pp std on GSM-Symbolic/AIME" | App. C, Tables 9–10 (p.16): Llama-3.1-8B ±4.37 (GSM-Sym) and ±5.77 (AIME), but Llama-3.2-3B only ±2.09 and ±1.92. The 4–6 pp range applies to one of the two models. | INACCURACY (minor) |
| Metrics: dataset creation cost | "~$0.60 per sample", without comment | App. A.4 (p.14): "approximately $50 for generating 300 samples, averaging $0.60 per sample". $50/300 ≈ $0.17, so the paper is internally inconsistent. | MISSING (inconsistency not flagged) |
| Models used / metrics: gpt-4o-mini judge | Judge "for MATH-500, AIME, OlympiadBench answers" | §3 (p.5) says MATH-500, AIME and OlympiadBench, comparing the "last two output sentences". App. D (p.15) says only OlympiadBench, and "final three sentences". The paper is inconsistent; the file follows §3 only. | MINOR (inconsistency not flagged) |
| Models used: role split | gpt-4o = "LLM A", chatgpt-4o-latest = "LLM B"; basis "stated" | §2.2 (p.3) says only that both are "two primary models to generate solutions". App. A.1 says they are used "alternatively". The A/B assignment is inferred. | MINOR |
| Reviewer flag 2 (Fig. 6) | "My reading of the Fig. 6 bars gives roughly 55%" | Fig. 6 (p.17) is a bar chart without printed values, so this cannot be verified from text. It is labelled as the extractor's own reading, which is acceptable. | MINOR (unverifiable) |
| Eligibility decision | "include (borderline)" | `instructions.md` treats "include" and "borderline" as distinct values, and the protocol §5 has a resolved-borderline rule only for resource papers. Record a single final value ("include") with the borderline note in the reason, to match the `Included` tag. | PROTOCOL (minor) |

**Suggested corrections:**
1. Flag 8: say "±4.4–5.8 pp for Llama-3.1-8B (±1.9–2.1 for Llama-3.2-3B)".
2. Add a flag for the cost inconsistency ($50/300 ≠ $0.60).
3. Add a flag for the gpt-4o-mini judge inconsistency (§3 vs App. D: which benchmarks, two vs three sentences).
4. Mark the LLM A/B role assignment as inferred.
5. Normalise the decision to "include", with the borderline rationale kept in the reason.

---

## results/19_af_math_code_correctness.md

**Status:** ⚠️ Minor issues

**Verified fields:**
- Bibliographic data:
  - Title and authors (Razvan C. Bunescu) with affiliations.
  - MathNLP 2022 workshop, pp. 25–32. The p.1 footer reads "December 8, 2022 ©2022 ACL", and the ACL Anthology metadata matches.
  - Workshop type and peer-reviewed status (inferred, plausible).
- Decision: include, consistent with §5 and the Zotero tag `Included`.
- Paper type and approach:
  - method+resource, with code and data released (Sec. 1).
  - pre-LLM Universal Transformer + CopyNet.
- Model and training details:
  - Hyperparameters for both models: 32/256/4×4/4 heads, and 8×8/8 heads.
  - One RTX-A6000.
- Data and setup:
  - Dataset sizes (5,000/5,000/2,000; POLY 5,000); 45 hand-written pairs (15 per class).
  - Train lengths {2,3,5,7,9} and {2,3,5,7,9,11}.
  - Libraries Arith/Lia/String/PLF Imp/Hoare.
- Results: every Table 1 number quoted (EVEN-ODD, COMPOSITES, POWERS, POLY); hand-written 53.3/53.3/73.3.
- Limitations and future work.
- Reviewer flags 1–5.

| Field | Result file says | Paper says (location) | Issue type |
|---|---|---|---|
| DOI | "not reported" | Not printed in the PDF, but Zotero metadata and the ACL Anthology give DOI 10.18653/v1/2022.mathnlp-1.4. "Not reported in PDF" is technically correct under the paper-only rule, but the DOI should be recorded for the bibliography. | MINOR |
| Reviewer flag 6 | "Wu et al. 2022 (LLM autoformalization) is cited as concurrent work" | Sec. 1 (p.26): "More recently, Wu et al. (2022) evaluated Codex and PaLM…". It is cited as recent prior work, not described as concurrent. | INACCURACY (minor) |
| Reviewer flags 7–8 | Detailed claims about how Papers 22 and 21 describe this paper | These come from other papers, which violates the `instructions.md` ground rule that "the attached paper is the ONLY source". They were not verified here. | PROTOCOL |
| Evaluation types: syntactic | "syntactic (Coq checks that the generated proof proves the generated theorem)" | Sec. 4 (p.30): Coq checking is part of semantic-level accuracy (exact theorem match + Coq accepts the proof). No separate compile or type-check rate is reported. Coq proving the theorem is more than syntax. Defensible, but semantic-automatic would be a closer fit. | MINOR (coding) |
| Quality checklist Q1 | "yes", while noting that split sizes and epochs are unclear | Sec. 2.1/2.2: the per-split counts and the per-length test denominators are ambiguous, and the number of epochs is not stated. Given flag 4, "partial" would be more consistent. | MINOR |

**Suggested corrections:**
1. Add the DOI 10.18653/v1/2022.mathnlp-1.4, noted as coming from Zotero/ACL Anthology metadata.
2. Flag 6: replace "concurrent" with "more recent prior work (Codex/PaLM)".
3. Move flags 7–8 into a separate cross-paper note outside the extraction, or verify them against Papers 21/22.
4. Consider recoding "syntactic" as part of semantic-automatic (theorem exact match + Coq proof check), and Q1 as "partial".


<!-- ===== verify_20-22 ===== -->

# Verification report: results 20–22

Sources checked: Zotero group library 6582437. T63KPF37 (PDF W5J8ZH7F, 5 pp.), SN3DF6U3 (PDF AQ5ZXL7U, 10 pp.), FEQS3V7A (PDF INBSVESP, 36 pp.). I read the full text of each PDF, and checked the tables and page numbers with `pdftotext -layout`. Protocol: `mapping-protocol.md` §5–8. The result files follow the category scheme in `instructions.md`/`template.md`, which differs from protocol §7 in places (noted under PROTOCOL).

---

## results/20_lelma.md

**Status:** ⚠️ Minor issues. No hallucinations. Every number, quote and location I checked is correct. The open problems are protocol-category mapping and the unresolved eligibility decision.

**Verified fields:** title; authors and order (Mensfelt, Stathis, Trencsenyi, p.1 author block); venue ICTAI 2025, pp. 838–842 (page footers 839–842 confirmed, 5 pp.); DOI 10.1109/ICTAI66417.2025.00122; conference / peer-reviewed (IEEE proceedings); models (GPT-4o gpt-4o-2024-05-13 as Reasoner and as Translator in both setups; Gemini 1.0 Pro as Reasoner; Table II, Sec. III.C); temperature 1, 1024 max tokens, 5 max attempts, 30 repetitions (Table II); one-shot Translator prompt with predicate templates (Sec. II.C, Table I); malformed queries discarded and out-of-set constants replaced by variables (Sec. II.C); Algorithm 1 loop; Prolog/SWI-Prolog target [8]; headline numbers (22.22→77.78%, 18.79→36.65%, Sec. IV.A.3; detection 84%/86%, HD 73%/81%, Sec. IV.B.1; κ = 0.31/0.59, Sec. IV.B.2); cost metrics (Sec. IV.B.3); limitations and future work (Sec. V.a–d, VI); code and appendix URLs (footnotes 1–2); 3 evaluators with the conservative "all agree" rule (Sec. III.D).

**Reviewer flags I recomputed. All are correct:**
- Flag 3. Table VII GPT-4o: per-game HD [[12,6],[2,10]], PD [[0,1],[1,28]], SH [[3,2],[2,23]] sum to [[15,9],[5,61]]. The printed Total is [[15,5],[9,61]], so it is transposed. Gemini (Table VI) shows the same pattern. Total column 1 = 24 / 26 matches Table III attempt-1 counts. Per-game matrices match Table V only if columns = actual.
- Flag 5: 70/90 and 73/90 are incorrect samples, so a trivial baseline scores 78% / 81%.
- Flag 6: Gemini HD = 31 samples (8/31 = 25.81%) and PD = 29 (5/29 = 17.24%).
- Flag 9: the two earlier Mensfelt et al. works are not among LELMA's refs [1]–[14].

| Field | Result file says | Paper says (location) | Issue type |
|---|---|---|---|
| Eligibility decision | "borderline (leaning exclude, E1)" | Protocol §5 allows only include/exclude. Zotero tag is still `Pending` | PROTOCOL (needs a final decision, see recommendation) |
| AI strategy | prompting; fixed-pipeline-with-feedback | Protocol §7 set: Prompting / Fine-tuning / Agentic / RAG / RL / Neuro-symbolic / Hybrid. "fixed-pipeline-with-feedback" is not in it | PROTOCOL (map to **Prompting**, or Hybrid if the Prolog solver loop is counted) |
| Granularity level | not given as a field (only "Formalized object: Other" + "Scope: set of independent problems") | Protocol §7 requires Expression / Lemma / Theorem / Proof / Section / Full paper. The translated units are atomic payoff comparisons such as `higher(3,5)` (Sec. II.D, Table I) | PROTOCOL / MISSING (would be **Expression**) |
| Human-in-the-loop | "human only in evaluation" | Protocol §7 set: Fully automatic / Semi-automatic / Human-verified. The loop runs without humans (Algorithm 1). Humans only label samples (Sec. III.D) | PROTOCOL (map to **Fully automatic**) |
| Evaluation types | "semantic-human (indirect …)" | Humans judge the correctness of the *reasoning*, not the faithfulness of the formalization (Sec. III.D). The file says so itself | MINOR (label is stretched. "downstream" alone fits better, or keep it with the caveat) |
| Reviewer flag 4 (FP/FN) | The paper's consequences are swapped relative to its definition | Correct for Sec. IV.B.1. The file does not mention that Sec. III.D uses the *opposite* convention ("false negatives (missed errors) are more likely than false positives", p.3), so the paper is internally inconsistent on FN/FP | MINOR (worth adding) |
| Year first version | 2025 (low confidence; "an earlier preprint may exist") | The PDF shows only ICTAI 2025 (p.1). Outside the PDF, an earlier arXiv version of LELMA probably exists (Aug 2024, "Logic-Enhanced Language Model Agents for Trustworthy Social Simulations"; not verified here) | MINOR (check for RQ3 timeline. Inside the range either way) |
| Study ID | not stated (only the file number 20) | Protocol §7 has a "Study ID (integer)" field | MINOR |

**Suggested corrections**
1. Make a final decision. **Recommend Exclude (E1, protocol §5 "Not about translating informal → formal mathematics").**
   - The input is LLM chain-of-thought about social-dilemma games, and the formal target is a hand-built domain Prolog query vocabulary (Sec. II.B–C), not a mathematical formal system.
   - The paper frames itself as validating NL reasoning for agentic or social settings (Abstract; Sec. I).
   - Paper 21, by the same authors, classifies this line of work under "Logical Inference and Declarative Programming", not mathematics (AAAI-26, p.2).
   - This differs from #9 (Don't Trust: Verify), which formalizes math problems into Isabelle. So excluding #20 does not conflict with including #9 or #18.
   - Then set the Zotero tag to `Excluded`.
2. If you keep the file as a full extraction, map the categories to protocol §7: AI strategy = Prompting; Granularity = Expression; HITL = Fully automatic; research method = Experiment; research type = Validation.
3. Add the Sec. III.D vs Sec. IV.B.1 FN/FP convention conflict to flag 4.

---

## results/21_common_framework_af.md

**Status:** ⚠️ Minor issues. No hallucinations. The exclusion rationale matches protocol §5.

**Verified fields:** title; 6 authors and order (p.1); AAAI-26 header and pp. 40971–40980 (page footers p.1–10); "Extended version — https://arxiv.org/abs/2509.09810" (p.1); copyright © 2026 AAAI (p.1); no DOI in the PDF; affiliations (RHUL; Koutsoukou-Argyraki also Cambridge); "surveyed 81 research papers" and "do not claim that our review is exhaustive" (p.2); subfield counts 32 / 30 / 16 / 8 = 86 (pp.2–3, flag 4 correct); Definition 1 with Lᵢ, L_f, E, and V as a computable approximation (p.3); Challenges section (scalability/research-level math, interactive formalization, cross-domain transfer, p.6); Mensfelt et al. 2024, 2025 listed under "Logical Inference and Declarative Programming" (p.2) and the Prolog bimatrix case study (pp.4–5) (flag 6 correct); duplicate refs Poiroux 2024a/b and Liu 2024b/2025b (refs, flag 5 correct); Cunningham cited as 2023 (refs); all snowballing names in flags 2–3 are in the reference list.

**Eligibility check:** E4 (secondary study) is correct under protocol §5. The paper reviews definitions across 81 papers and proposes a conceptual definition. It has no AI method, system, dataset or experiment. The "partly E1" note is correct (FOL, Prolog, ASP, LTL, PDDL, OWL). This is consistent with the Zotero tag `Excluded`.

| Field | Result file says | Paper says (location) | Issue type |
|---|---|---|---|
| Eligibility quote | "…propose a unifed framework, encouraging cross-pollination between different felds" | "unified", "fields" (Abstract, p.1). The fi-ligatures were lost in extraction | MINOR |
| Flag 3: Agrawal / Gadgil | "Agrawal et al. 2022; Gadgil et al. 2022 (NeurIPS MATH-AI workshop)" | Only Gadgil et al. 2022 is the NeurIPS MATH-AI workshop. Agrawal et al. 2022 is arXiv:2211.07524 (refs) | MINOR (imprecise attribution) |
| Flag 3: Jiang 2025 | "(thesis)" | The ref is "Jiang, Q. 2025. Language models for verifiable mathematical automation: Interaction, integration, and autoformalization." No venue or thesis label is given (refs) | MINOR (not stated in the paper. Probably right, but it comes from outside knowledge) |
| Flag 3: candidates | list of math candidates | Also cites Jiang et al. 2022 "Draft, Sketch, and Prove" (arXiv:2210.12283, p.2 and refs), which is not listed. (#22's file lists it.) | MINOR / MISSING (snowballing completeness) |
| Zotero record (not the result file) | — | SN3DF6U3 is typed `journalArticle`, with no date, venue or pages. The PDF is AAAI-26 conference proceedings, pp. 40971–40980 | MINOR (fix the Zotero metadata for RQ3 consistency) |

**Suggested corrections**
1. Fix the ligature typos in the quote.
2. Split "Agrawal et al. 2022 (arXiv)" from "Gadgil et al. 2022 (NeurIPS MATH-AI workshop)". Mark Jiang 2025 as "venue not stated".
3. Add DSP (Jiang et al. 2022) to the snowballing candidates.
4. Correct the Zotero item type to conference paper, with date 2026, AAAI-26 and pp. 40971–40980.

---

## results/22_thinking_machines.md

**Status:** ⚠️ Minor issues (cosmetic only). The data is effectively correct. The exclusion rationale matches protocol §5.

**Verified fields:** title; authors (Asperti, Naibo, Sacerdoti Coen) and affiliations (Bologna DISI; Paris 1 Panthéon-Sorbonne); "Review" label (p.1); dates received 5 Dec 2025, revised 2 Jan 2026, accepted 15 Jan 2026, published 22 Jan 2026, Academic Editor Min Chen (p.1 sidebar); Big Data Cogn. Comput. 2026, 10, 38; DOI 10.3390/bdcc10010038 (p.1 footer; matches Zotero); journal / peer-reviewed; "No new data were created or analyzed in this study" (p.30); benchmarks AIME 2024, PGPS9K, miniF2F, FrontierMath (Sec. 4, pp.8–10); systems Minerva, DeepSeek-R1, Kimina-Prover, Lyra, DeepSeek-Prover (Sec. 5); Sec. 6 on autoformalization (pp.16–20); translation vs reconstruction difficulty (Sec. 6 intro, p.17); Kaliszyk/Urban/Wang early work [70–72] (Sec. 6.1); de Bruijn factor of 5–10 (Sec. 7.2, p.24); declarative-proof argument (pp.23–24); "paradigmatic" system choice (Sec. 5.1, p.12; Sec. 5.2, p.14); refs [51] DSP (ICLR 2023), [67] Wu 2022, [69] Zhou 2024, [72] Wang 2018, [74] arXiv:2502.12065 (Def_Wiki / Def_ArXiv, p.18), [75] ReForm arXiv:2510.24592, [76] Cunningham MathNLP 8 Dec 2022, [64–66] Simon 1988/1990, Zinn 2004; "inspired by IMO-style reasoning" and "about 80% for short programs" (Sec. 6.3.1, p.19). Flag 4's comparison with #19 Table 1 (100% at 2–3 lines, 82.1% at 4) matches the #19 extraction.

**Eligibility check:** E4 is correct. The article is labelled "Review" and is a narrative review with no search protocol. It is a secondary study under protocol §5. This is consistent with the Zotero tag `Excluded`.

| Field | Result file says | Paper says (location) | Issue type |
|---|---|---|---|
| Eligibility reason | "informal vs formal provers (Minerva, DeepSeek-R1, Kimina-Prover, Lyra, DeepSeek-Prover)" | Minerva and DeepSeek-R1 are discussed as natural-language (informal) reasoning models, not provers (Sec. 5.1, p.12, Table 3). GOLD is also listed among the discussed systems (Sec. 1 roadmap, p.3) | MINOR (wording) |
| Flag 2 location | "References pp.34" | Refs [69], [74], [76] are on p.34. Fine apart from the typo "pp." | MINOR (cosmetic) |
| Flag 1 location | "Sec. 6 pp.16–21" | Sec. 6 runs pp.16–20. Sec. 7 starts on p.21 | MINOR |

**Suggested corrections**
1. Reword to "informal reasoning models (Minerva, DeepSeek-R1) and formal provers (Kimina-Prover, Lyra, DeepSeek-Prover)".
2. Change the page ranges to "Sec. 6, pp.16–20" and "References, p.34".

---

### Cross-cutting note (all files)
The result files use the `instructions.md` category vocabulary (e.g. "fixed-pipeline-with-feedback", "human only in evaluation", "controlled experiment/benchmark evaluation", E1–E6 codes), not the protocol §7 value sets. For included papers, set up a consistent mapping table before the classification and visualization steps (§8–9). Suggested mapping:
- fixed-pipeline-with-feedback → Prompting/Hybrid
- human only in evaluation → Fully automatic
- formalized_object + scope → Granularity


<!-- ===== verify_summary_consistency ===== -->

# Consistency check: extraction_results.md vs results/*.md vs mapping-protocol.md

Scope: internal consistency only (no comparison against the PDFs). Files were read-only.
Checked: `mapping-protocol.md` (Sec. 5–8), `instructions.md` / `template.md` (the scheme the per-paper files actually follow), `extraction_results.md`, and all 22 files in `results/`.

**Bottom line.** The Summary table agrees with the per-paper files on every field it reports. I found no substantive contradictions, only 4 minor imprecisions. All 22 decisions match the Zotero tags. The real problems are elsewhere:

- The per-paper files are coded against `instructions.md`, not the protocol's Section 7 value sets. Five of the seven controlled fields use different vocabularies, and the protocol's "Granularity level" field does not exist in the files at all.
- Several notes in the summary, and one per-paper file, still use the old paper numbering, which shifted by one at Papers 7–10.
- A screened 2020 paper (Wang et al., Mizar) has vanished from the record.
- Some concepts are coded differently from one file to another.

---

## 1. Summary-vs-file mismatches

The Summary table has only six columns: #, Paper (author/year/venue), Decision, Paper type, Target, Evaluation. Peer-review status, AI strategy, granularity, datasets, metrics, HITL, research type/method and quality scores are **not in the summary**, so they cannot mismatch. They are simply missing (see Section 3). The summary also has **no aggregate counts** ("N papers use Lean 4" and similar).

Comparing the fields that are present:

| Paper | Field | Summary says | File says | Severity |
|---|---|---|---|---|
| 4 Consistent AF | Evaluation (metric) | "BLEU" | BLEU-2 | minor, imprecise |
| 10 MASA | Evaluation (metric) | "BLEU" | BLEU-4 | minor, imprecise |
| 13 RLMEval | Decision | "borderline" | "borderline (leaning include)" | minor, the summary drops the lean |
| 10 MASA | Paper type | "method (framework/tool)" | "method" | cosmetic qualifier |

Everything else matches: year, venue, peer-review status (only stated for #7 in the summary), decision, paper type and target for all 22 rows. This includes the qualified values:

- "Lean (version not stated; Lean 4 inferred)" for #1, #16 and #18.
- "2024/25" for #8 (year of first version 2024, Symmetry 2025).
- "2026 (arXiv 2025)" for #17 and #21.

The specific numbers in the Evaluation column also match the files: 10 problems (#1), 200 pairs plus about 100 per experiment (#14), a single annotator (#15), 42 problems and a DeepSeek-V3 judge (#16), 100 examples (#17), 54 single-annotator labels (#18), 45 hand-written pairs and no baseline (#19), 3 annotators with κ 0.31–0.59 (#20), and the GPT-4.1-mini critic doubling as the judge (#10).

## 2. Decision-status check (vs Zotero tags)

| Zotero tag | Papers | File decision | Summary decision | OK? |
|---|---|---|---|---|
| Included | 1–11, 14–17, 19 | include | include (#7, #8, #9 carry explanatory qualifiers) | yes |
| Included | 18 | "include (borderline)" | "include (borderline)" | yes, but the label is hybrid (see below) |
| Pending | 13 | borderline (leaning include) | borderline | yes |
| Pending | 20 | borderline (leaning exclude, E1) | borderline (leans E1) | yes |
| Excluded | 12 | exclude, E4 (also E1) | exclude (E4, also E1) | yes |
| Excluded | 21 | exclude, E4 (partly E1) | exclude (E4, partly E1) | yes |
| Excluded | 22 | exclude, E4 | exclude (E4) | yes |

That gives 22/22 matches. Issues:

- **#18's label "include (borderline)"** is not one of the allowed values (include | exclude | borderline). Note 12 justifies it as "for consistency with Paper 9", but Paper 9's file says plain **include**. Either #9 should also be "include (borderline)", or #18 should be plain "include".
- **#7, #8, #9 and #18 are scope-borderline**: an evaluator, a domain-specific target, and two papers that use autoformalization as a verifier. They are tagged Included, while #20 is Pending for a similar "autoformalization-as-verifier" reason. That is defensible, but record it in the selection log.
- **Missing record: Wang et al. 2020 (Mizar NMT, `af_mizar.pdf`).** Note 7 says it was screened in batch 3 and is probably outside E5. `results/21_common_framework_af.md:54` and `results/9_dont_trust.md:313` mention it. It has no results file, no Zotero tag and no Summary row. For the PRISMA-ScR flow it should be logged as excluded (E5).

## 3. Protocol compliance issues

### 3a. Section 7 fields vs what the files contain

| Section 7 item | Present in files? | Comment |
|---|---|---|
| Study ID | **no explicit field** | Only the filename prefix. Note 10 says `results/` was renumbered, so IDs are not stable. |
| Title / Authors / Year | yes | — |
| Venue + type | yes | — |
| Peer-review status | yes | Different vocabulary (3b). |
| AI strategy | yes | Different vocabulary (3b). |
| **Granularity level** | **no** | Replaced by two fields, `Formalized object` and `Scope`. There is no "Expression" level, Lemma and Theorem are merged, and "definition" is added. The protocol's bubble plot (Sec. 9: granularity × strategy) has no direct field to draw from. |
| Target formal system | yes | Coq/Rocq merged (3b). |
| Datasets | yes | Naming is inconsistent (Section 4). |
| Metrics | yes | Free text, not normalized. |
| HITL degree | yes | Different vocabulary (3b). |
| Research type | yes | Matches the Wieringa values. |
| Research method | yes | Different spelling of "Experiment". |
| Quality checklist | yes (19/22) | Not present in the excluded #12, #21, #22, which is acceptable per Sec. 5. |
| Notes / gaps | yes | Covered by Limitations, Future work, Document-level relevance and Reviewer flags. |

All 19 full-extraction files (1–11, 13–20) contain every section. The three excluded files contain only Bibliographic data, Eligibility and Reviewer flags, as `instructions.md` specifies.

### 3b. Category values not drawn from the protocol's allowed sets

The files consistently use the `instructions.md` vocabulary, which differs from protocol Section 7:

| Field | Protocol allows | Files use | Where |
|---|---|---|---|
| Peer review | Peer-reviewed / Preprint-only | "peer-reviewed", "peer-reviewed (short-paper track)", "not peer-reviewed (preprint)" | #2, #7 |
| AI strategy | Prompting / Fine-tuning / Agentic / RAG / RL / Neuro-symbolic / Hybrid | Adds fixed-pipeline-with-feedback (#1, #3, #4, #10, #16, #18, #20), multi-agent (#10), pre-LLM neural (#19), and many "Other: …". "Hybrid" and "Agentic" are never used. | many |
| Granularity | Expression / Lemma / Theorem / Proof / Section / Full paper-thesis | definition, theorem/lemma statement, proof, Other; plus a separate Scope field | all |
| Target | … Coq / Rocq (separate) … | "Coq/Rocq" | #19 |
| HITL | Fully automatic / Semi-automatic / Human-verified | fully automatic / human assists during generation / **human only in evaluation**. The last value describes the evaluation design, not the method, and has no protocol equivalent. | 12 files |
| Research method | Experiment | "controlled experiment/benchmark evaluation", often with qualifiers ("(with ablations)", "(plus prototyping…)") | #10, #16, #17, #18 |

Qualified or compound values that break one-value-per-cell coding:

- AI strategy:
  - #10: "retrieval-augmented (use case only, not in the evaluated systems)"
  - #13: "prompting (existing provers used as released…)"
  - #14: "neuro-symbolic (in the evaluation metric BEq, not in generation)"
  - #15: "fine-tuning (only as evaluated baselines)" and "neuro-symbolic (…tested but not adopted)"
  - #17: "neuro-symbolic (training only…)"
- Feedback: #14 "none (in generation)"; #17 "none at inference" listed together with three training-time signals.
- HITL: #3 "fully automatic … ; human assists during generation for FDG"; #10 "fully automatic (evaluated systems); …human"; #16 "fully automatic (a human may optionally pick…)"; #17 "human only in evaluation (plus …)".
- Scope: #5 has two values; #13 and #15 use free text; #16 is "section/chapter …" while the evaluation is "a set of 42 independent problems".
- Target: #16 and #18 put "(inferred…)" inside the value, but #1 is also inferred and its value is plain "Lean 4", with the inference recorded only in Basis.

Spelling: all `Target formal system` values use "Lean 4". "Lean4" appears only inside quotes and dataset names. **No Lean4/Lean 4 inconsistency in the coded values.**

### 3c. Quality checklist (Section 6)

All 19 checklists use the correct scales: Q1 yes/partial/no, Q2 and Q3 yes/no. The distribution is Q1 = yes 10, partial 9, no 0; Q2 = yes 19/19; Q3 = yes 19/19. Q2 and Q3 never vary, so they do not discriminate between papers. Consider recording "small evaluation" (#1: 10 items; #16: 42; #18: 54) somewhere, since Q2 cannot capture it.

### 3d. Resource-paper flag (Sections 5 and 8)

There is no separate flag. It is encoded as `Paper type = resource`, used for #2 and #13, which is consistent with the Sec. 5 definition. The threshold for **method+resource** is applied inconsistently:

- **#1** is coded method+resource for an unnamed, unreleased, "preliminary" 100-problem dataset.
- **#17** is coded method even though it introduces a 183K knowledge dataset and a 5.8K reasoning dataset (release not stated).
- **#18** is coded method even though it introduces SIMQA (3,508 samples).
- **#9** is coded method, and its few-shot demonstration sets are listed as "introduced by this paper".
- **#11**'s own justification says "the main contribution is the MMA dataset (resource)" but it is coded method+resource. That is fine, but #15 says "resource" is also defensible.

Decide whether "+resource" requires a named or released artifact, and recode #1, #17 and #18 to match.

### 3e. Excluded papers (Section 5)

#12, #21 and #22 are handled correctly: E4, extraction stopped, and Related-Work and snowballing value recorded in the Reviewer flags. However:

- They appear as rows in the same Summary table as the primary studies. There is no separate Related-Work register.
- #21's flags list another survey to track (Weng et al. 2025, arXiv:2505.23486).

### 3f. Year range (Jan 2022 – 2026)

All 22 files fall inside it: the earliest is #19 (Dec 2022) and the latest is #22 (Jan 2026). The problems are:

- **Stale eligibility text in #1–#9**: "E5 cannot be checked because the date range … is still a placeholder." The protocol now sets the range, and files #10–#22 apply it.
- Summary notes 1 and 3 are also out of date.
- The Wang 2020 paper (Section 2) is the only out-of-range item, and it is not recorded.

## 4. Cross-file and aggregate issues

**Stale numbering.**

- Notes 7–9 in the summary use the old batch-3 numbering, where Paper 7 was Mizar 2020 and Papers 8/9/10 were FormalAlign / FGeo / Don't Trust. In the current table those are #7 FormalAlign, #8 FGeo and #9 Don't Trust. Examples:
  - "Paper 8 evaluates on FormL4" should be #7.
  - "Paper 9 targets geometry" should be #8.
  - "Paper 10 cites Paper 7" refers to Don't Trust citing Mizar.
  - Note 9's "Paper 8 … Paper 10 … Paper 9" should be 7 / 9 / 8.
- `results/9_dont_trust.md:313` still says "Cites Paper 7 (Wang et al., CPP 2020)", but the current Paper 7 is FormalAlign.
- Note 12 itself says only notes 11–12 follow the Summary numbering.

**Other stale summary text.** The header and note 4 still describe "one JSON object per paper" and "all ten blocks parse as valid JSON", but the files are now markdown.

**The same concept is classified differently in different files.**

| Concept | Coded as | Files |
|---|---|---|
| Lean/Coq proof checking of generated proofs | syntactic | #5, #19 |
| | downstream | #13 (Lean-verified proof is its only evaluation type) |
| BEq-family equivalence used as the evaluation metric | AI strategy neuro-symbolic | #14 (BEq) |
| | not coded as a strategy | #15 (BEq+, a direct successor; only the selection variant is coded) |
| | coded, training only | #17 (BEq as reward) |
| Strategy used only outside the autoformalizer | qualified main value ("fine-tuning (only as baselines)") | #15 |
| | moved to "Other: …" | #18 (SFT/DPO on the solver) |
| Same RLM blueprint setting (one statement plus its preceding project context) | Scope "Other: …" | #13 |
| | "set of independent problems … with preceding context" | #15 (RLM25) |
| Human picks context or structure before generation | "human assists during generation" | #3 (FDG definitions chosen by hand) |
| | "fully automatic" | #16 (human may pick the abstract structure) |
| | "human only in evaluation" | #1 (ICL examples chosen manually) |
| Mathlib implied, never named | "Mathlib (implicit)" | #1, #10 |
| | "not reported (Mathlib implied …)" | #17 |
| Same benchmark, different spellings | miniF2F | #2, #3, #4, #6, #10, #11, #14 |
| | MiniF2F | #7, #13, #15, #17 |
| | Lean Workbook | #1, #15 |
| | Lean-Workbook | #14 |
| | mathlib4 / Mathlib 4 / Mathlib | various |
| | Con-NF / Con(NF) | #14, #15 |
| One metric concept, many names (type-check pass) | Pass rate | #3, #4, #10 |
| | Compilation rate | #11 |
| | Type-check rate / Typecheck@k | #14, #15 |
| | Lean execution rate | #18 |
| | # succ. comp. | #1 |

**Aggregates.** The summary reports none, so none can be wrong. For reference, here are the counts from the files for the 17 Included papers:

- **Target system.**
  - Lean 4: 12 (#1, #2, #3, #5, #7, #10, #11, #14, #15, #16, #17, #18). Three of these are inferred (#1, #16, #18), and #3 uses it only as a secondary target.
  - Isabelle/HOL: 5 (#3, #6, #9, #10, #11).
  - Other: 2 (#4 Isabelle/ZF, #8 FormalGeo CDL).
  - Coq/Rocq: 1 (#19).
  - The Pending papers add #13 (Lean 4) and #20 (Prolog).
- **Year of first version.** 2022: 1 (#19); 2024: 8 (#2, #4, #5, #6, #7, #8, #9, #11); 2025: 7 (#1, #3, #10, #14, #15, #17, #18); 2026: 1 (#16). Note that #11 may be a 2023 preprint and #15 a 2024 preprint (summary notes 11–12), which affects RQ3.
- **Peer review.** 16 peer-reviewed, 1 preprint (#7).
- **Scope.** Section/chapter: #16, and #5 partially. Whole document: **0**.
- **AI strategy.** Agentic: 0. Multi-agent: 1 (#10). RL: 1 (#17).

**Count discrepancy noted but not resolved.** #13 (613 items) and #15 (619 items) use the same six blueprint projects. Summary note 11 records this.

## 5. Recommendations

1. **Reconcile the vocabularies.** Either update protocol Section 7 to the `instructions.md` category sets, which are richer and are what was actually coded, or add an explicit mapping table from instructions categories to protocol categories. Document this as a protocol deviation. In particular:
   - Define how Formalized object + Scope maps to "Granularity level" for the Sec. 9 bubble plot.
   - Decide whether "human only in evaluation" means "Fully automatic" (method HITL) or "Human-verified".
   - Merge or split Coq / Rocq.
   - Decide whether fixed-pipeline-with-feedback, multi-agent and pre-LLM neural are new strategy categories.
2. **Strip qualifiers from coded values.** Move "(training only)", "(baselines only)", "(inferred)" and similar into the justification, and add a role field (generation / evaluation / training / baseline) if the distinction matters.
3. **Fix the stale numbering** in summary notes 7–9 and in `results/9_dont_trust.md:313`. Fix the out-of-date notes 1, 3 and 4 and the "JSON" header text.
4. **Update the eligibility text in #1–#9** to apply the Jan 2022–2026 range explicitly, instead of "placeholder".
5. **Log Wang et al. 2020 (Mizar) as excluded (E5)** in Zotero and the PRISMA flow.
6. **Settle the #9 / #18 decision labels.** Use one convention ("include", plus a borderline note) and apply it to #7, #8, #9 and #18 alike.
7. **Apply one rule for "+resource"** (for example, a named or released artifact) and recode #1, #17 and #18 to match.
8. **Normalize dataset and metric names** (miniF2F, Lean Workbook, Mathlib, and type-check rate as the shared metric name) before counting for RQ4.
9. **Recode the inconsistent concepts in Section 4**: proof checking as syntactic or downstream, the BEq metric as a strategy or not, and the HITL cases in #3, #16 and #1.
10. **Extend the Summary table**, or add a second one, with the remaining Section 7 fields: year, peer review, AI strategy, granularity/scope, HITL, research type and method, and Q1–Q3. Add the aggregate counts above, and move #12, #21 and #22 to a separate Related-Work register.
