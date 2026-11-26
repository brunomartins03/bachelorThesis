# Thinking Machines: Mathematical Reasoning in the Age of LLMs

*Andrea Asperti, Alberto Naibo, Claudio Sacerdoti Coen* — 2026 — Big Data and Cognitive Computing (MDPI), Vol. 10, Article 38

## Bibliographic data

| Field | Value | Basis | Confidence | Location |
|---|---|---|---|---|
| Study ID | 22 | stated | high | File prefix of `results/22_thinking_machines.md` (Zotero FEQS3V7A) |
| Title | Thinking Machines: Mathematical Reasoning in the Age of LLMs | stated | high | Title, p.1 |
| Authors | Andrea Asperti; Alberto Naibo; Claudio Sacerdoti Coen | stated | high | Author block, p.1 |
| Year first version | 2026 | stated | medium | p.1 sidebar (received 5 Dec 2025; published 22 Jan 2026) |
| Venue | Big Data and Cognitive Computing 2026, 10(1), 38 | stated | high | p.1 footer |
| Venue type | journal | stated | high | p.1 header/footer |
| Peer review status | peer-reviewed | inferred | high | p.1 sidebar ("Academic Editor", "Received … Revised … Accepted") |
| arXiv ID | not reported | stated | high | — |
| DOI | 10.3390/bdcc10010038 | stated | high | p.1 footer |

Notes:

- **Authors:** University of Bologna (Asperti, Sacerdoti Coen) and Université Paris 1 Panthéon-Sorbonne (Naibo). File name is thinking_machine_math_reasoning.pdf.
- **Year first version:** The journal version only (received 5 Dec 2025, published 22 Jan 2026). The PDF does not mention a preprint. Inside the range Jan 2022 – search date (2026) either way.

## Eligibility

**Decision:** exclude  
**Exclusion codes:** E4

**Reason:**
- **E4 — secondary/tertiary study:** The article is labelled "Review". It surveys mathematical reasoning with LLMs: training pipeline, benchmarks (AIME 2024, PGPS9K, miniF2F, FrontierMath), informal reasoning models (Minerva, DeepSeek-R1; also GOLD) and formal provers (Kimina-Prover, Lyra, DeepSeek-Prover), and iterative refinement.
- **Autoformalization coverage:** Autoformalization is one section (Sec. 6) summarizing prior work.
- **No primary contribution:** There is no new method, data or experiment ("No new data were created or analyzed in this study").
- **E5 (date range):** First version 2026 (received Dec 2025). This is inside the range Jan 2022 – search date (2026), so E5 does not apply.
- **E6 / E7:** Written in English; full text available. Neither applies.
- **Related Work list:** Under protocol §5 (E4), this paper goes to the separate Related Work list. It is not counted as a primary study and is not entered in the primary-study tables.

**Basis:** stated · **Confidence:** high · **Location:** p.1 ("Review"); Abstract, p.1; Sec. 1 roadmap, p.2; Sec. 5.1, p.12; Data Availability Statement, p.30

> In this article, we review the current state-of-the-art in mathematical reasoning with LLMs, focusing on recent models and benchmarks.

*Justification:* Per protocol §5 (E4), secondary studies are "tracked separately in a Related Work list, not counted as primary studies and not mixed into the primary-study tables". Data extraction stops here, as `instructions.md` asks.

## Reviewer flags

1. RELATED-WORK VALUE: Sec. 6 has three parts:
   - **A two-part split of the difficulty:** "translation difficulty" vs "mathematical reconstruction difficulty" (recovering implicit steps and background lemmas).
   - **A coverage path:** pre-LLM neural (Kaliszyk/Urban/Wang), LLM statement and definition autoformalization, and proof autoformalization.
   - **Discussion points:** failures from definition choice, scope and implicit assumptions; the de Bruijn factor (5–10×) as a scaling barrier for long proofs (Sec. 7.2); and an argument for declarative proof styles. These bear on document-level formalization.
   - *(Sec. 6 pp.16–21; Sec. 7.2 pp.23–24)*
2. SNOWBALLING: CITED WORKS ALREADY IN OUR SET (researcher notes, cross-refs by Study ID + short name):
   - Zhang, Valentino & Freitas 2025, arXiv:2502.12065 [74] (Def_Wiki / Def_ArXiv, p.18) → possibly a version of #3 (AF in the wild); check during version resolution
   - Zhou et al. 2024, "Don't Trust: Verify" [69] → #9 (Don't Trust)
   - Cunningham et al. 2022 [76] → #19 (AF math&code)
   - *(References, p.34)*
3. SNOWBALLING: CANDIDATES NOT YET SCREENED:
   - Wu et al. 2022, "Autoformalization with LLMs" [67]
   - Jiang et al. 2023, "Draft, Sketch, and Prove" [51] (formal proof sketches from informal proofs; check against E3/E1)
   - Chen et al. 2025, "ReForm: Reflective Autoformalization with Prospective Bounded Sequence Optimization", arXiv:2510.24592 [75]
   - Pre-2022 works for background only (E5): Kaliszyk et al. 2015/2017 [70, 71]; Wang, Kaliszyk & Urban 2018 [72]; Simon 1988/1990, Zinn 2004 [64–66]
   - *(Sec. 6, pp.17–20; References pp.33–34)*
4. RESEARCHER NOTE (CROSS-REF): CHECK ITS SUMMARY OF #19 (AF math&code) AGAINST #19's OWN EXTRACTION:
   - **"IMO-style":** Sec. 6.3.1 calls the arithmetic data "inspired by IMO-style reasoning".
   - **"About 80%":** It says code-correctness accuracy "reaches about 80% for short programs".
   - **Practical point:** Take any numbers about #19 from #19's own PDF, not from this review. *(Sec. 6.3.1, p.19)*
5. NOT SYSTEMATIC: there is no search strategy or inclusion criteria; systems were chosen as "paradigmatic examples". It is of limited use as a coverage comparator for the mapping study. *(Sec. 5, p.12; Sec. 5.2, p.14)*

## Revision log (protocol v1.1, 2026-11-24)

1. Bibliographic data — Study ID: (missing) → 22. Reason: protocol §7.1.
2. Year first version — "2026 (received 5 Dec 2025; published 22 Jan 2026)" → "2026"; the dates moved to location/notes. Reason: §7 cell rule.
3. Bibliographic notes — "Inside the range either way" → explicit range Jan 2022 – search date (2026). Reason: §7.3 date range.
4. Eligibility reason — "informal vs formal provers (Minerva, DeepSeek-R1, Kimina-Prover, Lyra, DeepSeek-Prover)" → "informal reasoning models (Minerva, DeepSeek-R1; also GOLD) and formal provers (Kimina-Prover, Lyra, DeepSeek-Prover)". Confirmed: Sec. 5.1, p.12 calls Minerva and DeepSeek-R1 systems "for mathematical problem-solving in natural language"; GOLD is listed in the Sec. 1 roadmap on p.2 (the verification report said p.3). Reason: verification report.
5. Eligibility reason — E4 label added; "English, 2026, inside the range" → explicit E5 check against Jan 2022 – search date (2026): in range; E6/E7 checked. Reason: protocol §5 / §7.3. Decision unchanged (exclude, E4).
6. Eligibility reason — added: goes to the separate Related Work list (E4). Reason: protocol §5.
7. Eligibility location — added Sec. 1 roadmap, p.2 and Sec. 5.1, p.12 (evidence for item 4).
8. Eligibility justification — protocol quote updated to the v1.1 wording of E4. Reason: protocol §5.
9. Reviewer flag 2 — cross-refs rewritten as Study ID + short name; "probably the preprint of #3" → "possibly a version of #3 (AF in the wild); check during version resolution"; location "References pp.34" → "References, p.34" (confirmed: [69], [74], [76] on p.34). Reason: §7.3; verification report.
10. Reviewer flag 4 — removed claims about #19's PDF (what #19 says, #19 Table 1 numbers) → researcher note that keeps only what this review says (Sec. 6.3.1, p.19) and points to #19 (AF math&code). Reason: §7.3 (no claims about other papers in extraction fields).
11. Reviewer flag 1 location — NOT changed: the verification report proposed "Sec. 6, pp.16–20", but the PDF shows Sec. 6 starting on p.16 and Sec. 6.4 (Discussion) continuing onto p.21, where Sec. 7 begins. "pp.16–21" is correct.
