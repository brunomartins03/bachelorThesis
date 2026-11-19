# Towards a Common Framework for Autoformalization

*Agnieszka Mensfelt, David Tena Cucala, Santiago Franco, Angeliki Koutsoukou-Argyraki, Vince Trencsenyi, Kostas Stathis* — 2026 — The Fortieth AAAI Conference on Artificial Intelligence (AAAI-26)

## Bibliographic data

| Field | Value | Basis | Confidence | Location |
|---|---|---|---|---|
| Title | Towards a Common Framework for Autoformalization | stated | high | Title, p.1 (proc. p.40971) |
| Authors | Agnieszka Mensfelt; David Tena Cucala; Santiago Franco; Angeliki Koutsoukou-Argyraki; Vince Trencsenyi; Kostas Stathis | stated | high | Author block, p.1 |
| Year first version | 2025 (arXiv extended version); 2026 (AAAI-26) | inferred | medium | p.1 ("Extended version — https://arxiv.org/abs/2509.09810"); page header |
| Venue | The Fortieth AAAI Conference on Artificial Intelligence (AAAI-26), pp. 40971–40980 | stated | high | Page header, p.1; page numbers |
| Venue type | conference | stated | high | Page header, p.1 |
| Peer review status | peer-reviewed | inferred | medium | Page header and copyright notice, p.1 |
| arXiv ID | 2509.09810 (extended version) | stated | high | p.1 |
| DOI | not reported | stated | high | — |

Notes:

- **Authors:** Royal Holloway, University of London. Koutsoukou-Argyraki is also affiliated with the University of Cambridge. File name is towards_common_framework_af.pdf.
- **Year first version:** The arXiv ID 2509.xxxxx implies September 2025. This is inferred from the ID format, not stated as a date. Paper 20 cites it as "arXiv preprint arXiv:2509.09810, 2025". Both dates are inside the range.
- **Peer review status:** Inferred from the AAAI-26 proceedings. The track (main technical, senior member, blue sky, etc.) is not stated, and the 6-page body with no experiments suggests a non-main track.

## Eligibility

**Decision:** exclude  
**Exclusion codes:** E4 (also partly E1)

**Reason:**
- **A secondary study:** The paper reviews 81 papers to compare how "autoformalization" is defined across four subfields: mathematics with ITPs, logical inference/declarative programming, planning, and knowledge representation. It then proposes a unifying definition (informal language Lᵢ, formal reasoning language L_f, semantic-equivalence criterion E, validation criterion V).
- **No primary method or data:** It presents no method, system, dataset or experiment.
- **Also partly E1:** Most of the reviewed scope (FOL, Prolog, ASP, LTL, PDDL, OWL) is outside informal → formal *mathematics*.
- **Other criteria:** English, 2025/2026, inside the range.

**Basis:** stated · **Confidence:** high · **Location:** Abstract, p.1; "Review of Definitions", p.2

> Our goal is to review—explicit or implicit—instances of what can be considered autoformalization and to propose a unifed framework, encouraging cross-pollination between different felds

*Justification:* Per the protocol, secondary studies are "tracked separately for your Related Work section, not counted as primary studies". The paper is also partly a position paper (a proposed definition plus open problems). Data extraction stops here, as `instructions.md` asks.

## Reviewer flags

1. RELATED-WORK VALUE (DEFINITIONS): Definition 1 separates the semantic-equivalence criterion E from a computable validation criterion V. This framing could be useful for your thesis's definition section and for coding "evaluation type". The "Challenges" section names scalability to research-level mathematics, contextual gap-filling, interactive (clarifying-question) formalization and cross-domain transfer, all of which bear on document-level formalization. *(Proposed Definition p.3; Challenges p.6)*
2. SNOWBALLING: CITED WORKS ALREADY IN OUR SET:
   - Zhang, Quan & Freitas 2024 (#4)
   - Zhang, Valentino & Freitas 2025, "Formalizing Complex Mathematical Statements…" (probably the preprint of #3)
   - Li et al. 2024 (#6)
   - Murphy et al. 2024 (#5)
   - Lu et al. 2025 FormalAlign (#7)
   - Zhou et al. 2024 (#9)
   - Jiang, Li & Jamnik 2024 (#11)
   - Liu et al. 2024b/2025b (#14)
   - Poiroux et al. 2024a/b, arXiv:2406.07222 (probably an earlier version of #15)
   - Wang et al. 2020, Mizar NMT (screened in batch 3, see note 7; not in the current Summary table)
   - Cunningham et al. 2023 [sic] (#19)
   - *(References, pp.7–10)*
3. SNOWBALLING: CANDIDATES NOT YET SCREENED (math autoformalization only):
   - Wu et al. 2022, "Autoformalization with LLMs"
   - Agrawal et al. 2022; Gadgil et al. 2022 (NeurIPS MATH-AI workshop)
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
   - Jiang 2025 (thesis)
   - For Related Work (E4): Weng et al. 2025, "Autoformalization in the Era of LLMs: A Survey" (arXiv:2505.23486)
   - *(References, pp.7–10)*
4. NOT SYSTEMATIC, AND THE COUNTS DO NOT ADD UP: there is no search protocol or inclusion criteria, and the authors "do not claim that our review is exhaustive". The per-subfield counts (32 + 30 + 16 + 8 = 86) exceed the stated 81 surveyed papers, perhaps because of the overlaps the authors mention, but this is not explained. *(Review of Definitions, pp.2–3)*
5. CITATION QUALITY: some reference entries are duplicated (Poiroux et al. 2024a / 2024b, same title; Liu et al. 2024b / 2025b, same title, "Rethinking and Improving Autoformalization"). Cunningham et al. is cited as 2023, but #19's PDF shows December 2022 (MathNLP). Do not take bibliographic data from this list without checking. *(References pp.7–9; cf. #19 p.1)*
6. SAME GROUP AS PAPER 20 (LELMA): the authors' own NL → Prolog game-formalization works (Mensfelt et al. 2024, 2025) are classified under "Logical Inference and Declarative Programming", not mathematics. This supports the E1 reading of #20. *(p.2; Case Studies "Logic Programming", p.5)*
