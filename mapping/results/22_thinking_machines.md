# Thinking Machines: Mathematical Reasoning in the Age of LLMs

*Andrea Asperti, Alberto Naibo, Claudio Sacerdoti Coen* — 2026 — Big Data and Cognitive Computing (MDPI), Vol. 10, Article 38

## Bibliographic data

| Field | Value | Basis | Confidence | Location |
|---|---|---|---|---|
| Title | Thinking Machines: Mathematical Reasoning in the Age of LLMs | stated | high | Title, p.1 |
| Authors | Andrea Asperti; Alberto Naibo; Claudio Sacerdoti Coen | stated | high | Author block, p.1 |
| Year first version | 2026 (received 5 Dec 2025; published 22 Jan 2026) | stated | medium | p.1 sidebar |
| Venue | Big Data and Cognitive Computing 2026, 10(1), 38 | stated | high | p.1 footer |
| Venue type | journal | stated | high | p.1 header/footer |
| Peer review status | peer-reviewed | inferred | high | p.1 sidebar ("Academic Editor", "Received … Revised … Accepted") |
| arXiv ID | not reported | stated | high | — |
| DOI | 10.3390/bdcc10010038 | stated | high | p.1 footer |

Notes:

- **Authors:** University of Bologna (Asperti, Sacerdoti Coen) and Université Paris 1 Panthéon-Sorbonne (Naibo). File name is thinking_machine_math_reasoning.pdf.
- **Year first version:** The journal version only. The PDF does not mention a preprint. Inside the range either way.

## Eligibility

**Decision:** exclude  
**Exclusion codes:** E4

**Reason:**
- **A review:** The article is labelled "Review". It surveys mathematical reasoning with LLMs: training pipeline, benchmarks (AIME 2024, PGPS9K, miniF2F, FrontierMath), informal vs formal provers (Minerva, DeepSeek-R1, Kimina-Prover, Lyra, DeepSeek-Prover), and iterative refinement.
- **Autoformalization coverage:** Autoformalization is one section (Sec. 6) summarizing prior work.
- **No primary contribution:** There is no new method, data or experiment ("No new data were created or analyzed in this study").
- **Other criteria:** English, 2026, inside the range.

**Basis:** stated · **Confidence:** high · **Location:** p.1 ("Review"); Abstract, p.1; Data Availability Statement, p.30

> In this article, we review the current state-of-the-art in mathematical reasoning with LLMs, focusing on recent models and benchmarks.

*Justification:* Per the protocol, secondary studies are tracked separately for Related Work. Data extraction stops here, as `instructions.md` asks.

## Reviewer flags

1. RELATED-WORK VALUE: Sec. 6 has three parts:
   - **A two-part split of the difficulty:** "translation difficulty" vs "mathematical reconstruction difficulty" (recovering implicit steps and background lemmas).
   - **A coverage path:** pre-LLM neural (Kaliszyk/Urban/Wang), LLM statement and definition autoformalization, and proof autoformalization.
   - **Discussion points:** failures from definition choice, scope and implicit assumptions; the de Bruijn factor (5–10×) as a scaling barrier for long proofs (Sec. 7.2); and an argument for declarative proof styles. These bear on document-level formalization.
   - *(Sec. 6 pp.16–21; Sec. 7.2 pp.23–24)*
2. SNOWBALLING: CITED WORKS ALREADY IN OUR SET:
   - Zhang, Valentino & Freitas 2025, arXiv:2502.12065 [74] (probably the preprint of #3; Def_Wiki / Def_ArXiv)
   - Zhou et al. 2024, "Don't Trust: Verify" [69] (#9)
   - Cunningham et al. 2022 [76] (#19)
   - *(References pp.34)*
3. SNOWBALLING: CANDIDATES NOT YET SCREENED:
   - Wu et al. 2022, "Autoformalization with LLMs" [67]
   - Jiang et al. 2023, "Draft, Sketch, and Prove" [51] (formal proof sketches from informal proofs; check against E3/E1)
   - Chen et al. 2025, "ReForm: Reflective Autoformalization with Prospective Bounded Sequence Optimization", arXiv:2510.24592 [75]
   - Pre-2022 works for background only (E5): Kaliszyk et al. 2015/2017 [70, 71]; Wang, Kaliszyk & Urban 2018 [72]; Simon 1988/1990, Zinn 2004 [64–66]
   - *(Sec. 6, pp.17–20; References pp.33–34)*
4. ITS SUMMARY OF #19 DIFFERS FROM #19's OWN PDF:
   - **"IMO-style":** Sec. 6.3.1 calls the arithmetic data "inspired by IMO-style reasoning", which #19 does not say.
   - **"About 80%":** It says code-correctness accuracy "reaches about 80% for short programs", while #19 Table 1 gives 100% at 2–3 lines and 82.1% at 4.
   - **Practical point:** Use the primary source for any numbers. *(p.19 vs #19 Table 1)*
5. NOT SYSTEMATIC: there is no search strategy or inclusion criteria; systems were chosen as "paradigmatic examples". It is of limited use as a coverage comparator for the mapping study. *(Sec. 5, p.12; Sec. 5.2, p.14)*
