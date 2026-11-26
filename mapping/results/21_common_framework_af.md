# Towards a Common Framework for Autoformalization

*Agnieszka Mensfelt, David Tena Cucala, Santiago Franco, Angeliki Koutsoukou-Argyraki, Vince Trencsenyi, Kostas Stathis* — 2026 — The Fortieth AAAI Conference on Artificial Intelligence (AAAI-26)

## Bibliographic data

| Field | Value | Basis | Confidence | Location |
|---|---|---|---|---|
| Study ID | 21 | stated | high | File prefix of `results/21_common_framework_af.md` (Zotero SN3DF6U3) |
| Title | Towards a Common Framework for Autoformalization | stated | high | Title, p.1 (proc. p.40971) |
| Authors | Agnieszka Mensfelt; David Tena Cucala; Santiago Franco; Angeliki Koutsoukou-Argyraki; Vince Trencsenyi; Kostas Stathis | stated | high | Author block, p.1 |
| Year first version | 2025 | inferred | medium | p.1 ("Extended version — https://arxiv.org/abs/2509.09810"); page header |
| Venue | The Fortieth AAAI Conference on Artificial Intelligence (AAAI-26), pp. 40971–40980 | stated | high | Page header, p.1; page numbers |
| Venue type | conference | stated | high | Page header, p.1 |
| Peer review status | peer-reviewed | inferred | medium | Page header and copyright notice, p.1 |
| arXiv ID | 2509.09810 | stated | high | p.1 ("Extended version") |
| DOI | not reported | stated | high | — |

Notes:

- **Authors:** Royal Holloway, University of London. Koutsoukou-Argyraki is also affiliated with the University of Cambridge. File name is towards_common_framework_af.pdf.
- **Year first version:** 2025 comes from the arXiv extended version: the ID 2509.xxxxx implies September 2025. This is inferred from the ID format, not stated as a date. The attached AAAI-26 version carries "Copyright © 2026" (p.1). Both dates are inside the range Jan 2022 – search date (2026).
- **arXiv ID:** The PDF calls the arXiv version an "Extended version" of this AAAI-26 paper (p.1).
- **Researcher note (cross-ref):** #20 (LELMA) cites this paper as its reference [7].
- **Zotero record (not this file):** SN3DF6U3 is typed `journalArticle`, with no date, venue or pages. The PDF is AAAI-26 conference proceedings, pp. 40971–40980 (page footers, pp.1–10). The researcher should fix this during version resolution (protocol §5).
- **Peer review status:** Inferred from the AAAI-26 proceedings. The track (main technical, senior member, blue sky, etc.) is not stated, and the 6-page body with no experiments suggests a non-main track.

## Eligibility

**Decision:** exclude  
**Exclusion codes:** E4, E1

**Reason:**
- **Deciding code:** E4 — secondary/tertiary study. E1 applies only partly (see below).
- **A secondary study:** The paper reviews 81 papers to compare how "autoformalization" is defined across four subfields: mathematics with ITPs, logical inference/declarative programming, planning, and knowledge representation. It then proposes a unifying definition (informal language Lᵢ, formal reasoning language L_f, semantic-equivalence criterion E, validation criterion V).
- **No primary method or data:** It presents no method, system, dataset or experiment.
- **Also partly E1 (not about translating informal → formal mathematics):** Most of the reviewed scope (FOL, Prolog, ASP, LTL, PDDL, OWL) is outside informal → formal *mathematics*.
- **E5 (date range):** First version 2025 (arXiv), AAAI-26 version 2026. Both are inside the range Jan 2022 – search date (2026), so E5 does not apply.
- **E6 / E7:** Written in English; full text available. Neither applies.
- **Related Work list:** Under protocol §5 (E4), this paper goes to the separate Related Work list. It is not counted as a primary study and is not entered in the primary-study tables.

**Basis:** stated · **Confidence:** high · **Location:** Abstract, p.1; "Review of Definitions", p.2

> Our goal is to review—explicit or implicit—instances of what can be considered autoformalization and to propose a unified framework, encouraging cross-pollination between different fields

*Justification:* Per protocol §5 (E4), secondary studies are "tracked separately in a Related Work list, not counted as primary studies and not mixed into the primary-study tables". The paper is also partly a position paper (a proposed definition plus open problems). Data extraction stops here, as `instructions.md` asks.

## Reviewer flags

1. RELATED-WORK VALUE (DEFINITIONS): Definition 1 separates the semantic-equivalence criterion E from a computable validation criterion V. This framing could be useful for your thesis's definition section and for coding "evaluation type". The "Challenges" section names scalability to research-level mathematics, contextual gap-filling, interactive (clarifying-question) formalization and cross-domain transfer, all of which bear on document-level formalization. *(Proposed Definition p.3; Challenges p.6)*
2. SNOWBALLING: CITED WORKS ALREADY IN OUR SET (researcher notes, cross-refs by Study ID + short name):
   - Zhang, Quan & Freitas 2024 → #4 (consistent AF)
   - Zhang, Valentino & Freitas 2025, "Formalizing Complex Mathematical Statements…" → possibly a version of #3 (AF in the wild); check during version resolution
   - Li et al. 2024 → #6 (symbolic equivalence)
   - Murphy et al. 2024 → #5 (Euclidean)
   - Lu et al. 2025 FormalAlign → #7 (FormalAlign)
   - Zhou et al. 2024 → #9 (Don't Trust)
   - Jiang, Li & Jamnik 2024 → #11 (MMA)
   - Liu et al. 2024b/2025b → #14 (rethinking AF)
   - Poiroux et al. 2024a/b, arXiv:2406.07222 → possibly a version of #15 (reliable eval); check during version resolution
   - Wang et al. 2020, Mizar NMT (CPP 2020) → no current Study ID; first version before Jan 2022 (E5 if screened)
   - Cunningham et al. 2023 [sic] → #19 (AF math&code)
   - *(References, pp.7–10)*
3. SNOWBALLING: CANDIDATES NOT YET SCREENED (math autoformalization only):
   - Wu et al. 2022, "Autoformalization with LLMs"
   - Agrawal et al. 2022, "Towards a Mathematics Formalisation Assistant using Large Language Models", arXiv:2211.07524
   - Gadgil et al. 2022, "Towards automating formalisation of theorem statements using large language models" (NeurIPS 2022 Workshop on MATH-AI)
   - Jiang et al. 2022, "Draft, sketch, and prove", arXiv:2210.12283 (cited p.2; check against E3/E1)
   - Patel, Saha & Flanigan 2023, "A New Approach Towards Autoformalization"
   - Azerbayev et al. 2023, ProofNet
   - Tarrach et al. 2024, "More details, please"
   - Lu et al. 2024, "Process-Driven Autoformalization in Lean 4"
   - Ying et al. 2024, Lean Workbook
   - Chan et al. 2025, "Lean-ing on Quality"
   - Liu et al. 2025c, ATLAS
   - Hu et al. 2025b, StepProof
   - Liu et al. 2025a, Safe
   - Wang et al. 2025c, "Let's Reason Formally"
   - Soroco et al. 2025, PDE-Controller
   - Yu et al. 2025, FormalMATH
   - Karatarakis 2024 (AITP case study)
   - Jiang 2025, "Language models for verifiable mathematical automation: Interaction, integration, and autoformalization" (venue not stated)
   - For Related Work (E4): Weng et al. 2025, "Autoformalization in the Era of LLMs: A Survey" (arXiv:2505.23486)
   - *(References, pp.7–10)*
4. NOT SYSTEMATIC, AND THE COUNTS DO NOT ADD UP: there is no search protocol or inclusion criteria, and the authors "do not claim that our review is exhaustive". The per-subfield counts (32 + 30 + 16 + 8 = 86) exceed the stated 81 surveyed papers, perhaps because of the overlaps the authors mention, but this is not explained. *(Review of Definitions, pp.2–3)*
5. CITATION QUALITY: some reference entries are duplicated (Poiroux et al. 2024a / 2024b, same title; Liu et al. 2024b / 2025b, same title, "Rethinking and Improving Autoformalization"). Cunningham et al. is cited as 2023 without a venue. Researcher note (cross-ref): check the date against the attached PDF of #19 (AF math&code). Do not take bibliographic data from this list without checking. *(References pp.7–9)*
6. SAME GROUP AS PAPER 20 (LELMA): the authors' own NL → Prolog game-formalization works (Mensfelt et al. 2024, 2025) are classified under "Logical Inference and Declarative Programming", not mathematics. Researcher note (cross-ref): relevant to the open E1 question for #20 (LELMA). *(p.2; Case Studies "Logic Programming", p.5)*

## Revision log (protocol v1.1, 2026-11-24)

1. Bibliographic data — Study ID: (missing) → 21. Reason: protocol §7.1.
2. Year first version — "2025 (arXiv extended version); 2026 (AAAI-26)" → "2025"; the AAAI-26 date moved to the notes. Reason: §7 cell rule (one value), §5 version rule (`year_first_version` = earliest version).
3. arXiv ID — "2509.09810 (extended version)" → "2509.09810"; qualifier moved to location/notes. Reason: §7 cell rule.
4. Bibliographic notes — "Paper 20 cites it as …" → researcher note "#20 (LELMA) cites this paper as its reference [7]". Reason: §7.3 cross-reference rule.
5. Bibliographic notes — added a note on the Zotero record (journalArticle, no venue/pages vs. AAAI-26 pp. 40971–40980, confirmed on page footers p.1–10). Zotero was not modified. Reason: verification report; §5 version resolution.
6. Exclusion codes — "E4 (also partly E1)" → "E4, E1"; "partly" and "deciding code E4" moved into the reason; code labels added. Reason: §7 cell rule, §5 code labels. Decision unchanged (exclude).
7. Eligibility reason — "English, 2025/2026, inside the range" → explicit E5 check against Jan 2022 – search date (2026): in range; E6/E7 checked. Reason: protocol §5 / §7.3.
8. Eligibility reason — added: goes to the separate Related Work list (E4). Reason: protocol §5.
9. Eligibility quote — "unifed" → "unified", "felds" → "fields" (ligatures lost in extraction; confirmed in Abstract, p.1). Reason: verification report.
10. Eligibility justification — protocol quote updated to the v1.1 wording of E4. Reason: protocol §5.
11. Reviewer flag 2 — cross-refs rewritten as Study ID + short name; "probably the preprint of" → "possibly a version of …; check during version resolution"; Wang et al. 2020 entry: stale "batch 3, see note 7" reference → "no current Study ID; before Jan 2022 (E5 if screened)". Reason: §7.3 cross-reference rule.
12. Reviewer flag 3 — "Agrawal et al. 2022; Gadgil et al. 2022 (NeurIPS MATH-AI workshop)" → split: Agrawal et al. 2022 = arXiv:2211.07524; only Gadgil et al. 2022 = NeurIPS 2022 MATH-AI workshop (confirmed, References pp.7). Reason: verification report.
13. Reviewer flag 3 — "Jiang 2025 (thesis)" → full title, "venue not stated" (confirmed, References p.8). Reason: verification report; only the PDF is a source.
14. Reviewer flag 3 — added Jiang et al. 2022 "Draft, sketch, and prove", arXiv:2210.12283 (cited p.2, References p.8). Reason: verification report (snowballing completeness).
15. Reviewer flag 5 — removed the claim about #19's PDF date → researcher note to check against #19 (AF math&code). Reason: §7.3 (no claims about other papers).
16. Reviewer flag 6 — "This supports the E1 reading of #20" → researcher note "relevant to the open E1 question for #20 (LELMA)". Reason: §7.3; #20's decision is still open.
17. Venue — unchanged: AAAI-26, pp. 40971–40980 confirmed on the PDF page footers (p.1 = 40971, p.10 = 40980).
