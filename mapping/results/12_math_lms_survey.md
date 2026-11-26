# Mathematical Language Models: A Survey

*Wentao Liu, Hanglei Hu, Jie Zhou, Yuyang Ding, Junsong Li, Jiayi Zeng, Mengliang He, Qin Chen, Bo Jiang, Aimin Zhou, Liang He* — 2025 — ACM Computing Surveys, Vol. 58, No. 6, Article 146

## Bibliographic data

| Field | Value | Basis | Confidence | Location |
|---|---|---|---|---|
| Study ID | 12 | stated | high | File prefix (`12_math_lms_survey.md`) |
| Title | Mathematical Language Models: A Survey | stated | high | Title, p.1 |
| Authors | Wentao Liu; Hanglei Hu; Jie Zhou; Yuyang Ding; Junsong Li; Jiayi Zeng; Mengliang He; Qin Chen; Bo Jiang; Aimin Zhou; Liang He | stated | high | Author block, p.1 |
| Year first version | 2025 | stated | medium | p.1 footer; p.37 |
| Venue | ACM Computing Surveys, Vol. 58, No. 6, Article 146 (December 2025) | stated | high | p.1 footer |
| Venue type | journal | stated | high | p.1 footer |
| Peer review status | peer-reviewed | stated | high | p.37 ("Received … revised … accepted") |
| arXiv ID | not reported | stated | high | — |
| DOI | 10.1145/3773985 | stated | high | p.1 footer |

Notes:

- **Authors:** East China Normal University and the Shanghai Innovation Institute. File name is math_lms_survey.pdf.
- **Year first version:** The journal version is dated December 2025 ("Publication date: December 2025", p.1). The paper was received on 18 December 2023 (p.37), so an earlier preprint may exist; the PDF gives no arXiv ID. Either date is inside the protocol range Jan 2022 – search date (2026). The Zotero record has Date 2026-04-30, which disagrees with the PDF; this is a Zotero fix, the PDF value is kept.
- **arXiv ID:** not in the PDF, and the Zotero record (6PJIRITG) has none.
- **Study status:** Study ID 12 belongs to the separate **Related Work list** (secondary studies, protocol §5 E4). It is not a primary study and is not counted in the primary-study tables.

## Eligibility

**Decision:** exclude  
**Exclusion codes:** E4, E1

**Reason:** This is a secondary study (a survey) of mathematical language models, covering arithmetic, math word problems, theorem proving, CoT, tool use and multimodal methods (E4, primary code). Autoformalization gets only passing mentions (two sentences in Sec. 2.2.2, pp.6–7, plus the ProofNet description in Sec. 4.1), so the paper would also fail the topic criterion (E1, secondary code). English. E5: published 2025 (journal version; received Dec 2023), inside the protocol range Jan 2022 – search date (2026), so E5 does not apply. Per protocol §5 it is tracked in the separate Related Work list.

**Basis:** stated · **Confidence:** high · **Location:** Abstract, p.2

> This article conducts a comprehensive survey of mathematical LMs, systematically categorizing pivotal research endeavors from two distinct perspectives: tasks and methodologies.

*Justification:* Per protocol §5 (E4), secondary studies are "tracked separately in a Related Work list, not counted as primary studies and not mixed into the primary-study tables". Data extraction stops here, as `instructions.md` asks.

## Reviewer flags

1. RELATED-WORK / SNOWBALLING VALUE ONLY: the few autoformalization-relevant citations are Wu et al. 2022, "Autoformalization with large language models" [234]; Draft, Sketch, and Prove [89] and miniF2F+informal [89]; ProofNet [9], described as introducing "prompt retrieval and distilled back translation methods … for statement autoformalization"; and LLEMMA [10], "few-shot proof auto formalization". LINC [158] (NL → first-order logic) and LeanReasoner [90] are logical-reasoning works, not mathematical autoformalization; they are probably E1 if you screen them. *(Sec. 2.2.2 pp.6–7; Sec. 4.1 p.9; Sec. 4.2 p.11; Table 1 p.18)*
2. THE SURVEY IS NOT SYSTEMATIC: it has no search protocol or inclusion criteria, so it is of limited use as a comparator for your mapping study's coverage. *(Sec. 1, p.3)*

## Revision log (protocol v1.1, 2026-11-24)

1. Study ID: (none) → 12. Reason: protocol §7.1 explicit Study ID = file prefix.
2. Year first version: "2025 (journal); submitted Dec 2023" → "2025"; submission date moved to Notes. Reason: §7.1 cell rule.
3. Notes: added Zotero date discrepancy (2026-04-30 vs PDF "December 2025"), arXiv note (none in PDF or Zotero record 6PJIRITG), and that Study 12 belongs to the separate Related Work list. Reason: §5 E4 Related Work list; §7.1 Zotero check; verification report.
4. Exclusion codes: "E4 (also E1)" → "E4, E1" (E4 primary, E1 secondary, explained in the reason). Reason: §7.1 cell rule. Decision unchanged (exclude).
5. Eligibility reason: "one sentence in Sec. 2.2.2, plus the ProofNet and LLEMMA descriptions" → "two sentences in Sec. 2.2.2, pp.6–7, plus the ProofNet description in Sec. 4.1". Reason: verification report; confirmed in PDF (p.6 "automating formalization processes [89, 234]"; p.7 LLEMMA "few-shot proof auto formalization").
6. Eligibility reason: "published in 2025, so it is inside the date range" → explicit E5 statement with the range Jan 2022 – search date (2026); added Related Work list note. Reason: §5/§7.3.
7. Eligibility justification: quote updated to the v1.1 protocol wording of E4 (Related Work list). Reason: §5 revised text.
