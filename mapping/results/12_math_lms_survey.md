# Mathematical Language Models: A Survey

*Wentao Liu, Hanglei Hu, Jie Zhou, Yuyang Ding, Junsong Li, Jiayi Zeng, Mengliang He, Qin Chen, Bo Jiang, Aimin Zhou, Liang He* — 2025 — ACM Computing Surveys, Vol. 58, No. 6, Article 146

## Bibliographic data

| Field | Value | Basis | Confidence | Location |
|---|---|---|---|---|
| Title | Mathematical Language Models: A Survey | stated | high | Title, p.1 |
| Authors | Wentao Liu; Hanglei Hu; Jie Zhou; Yuyang Ding; Junsong Li; Jiayi Zeng; Mengliang He; Qin Chen; Bo Jiang; Aimin Zhou; Liang He | stated | high | Author block, p.1 |
| Year first version | 2025 (journal); submitted Dec 2023 | stated | medium | p.1 footer; p.37 |
| Venue | ACM Computing Surveys, Vol. 58, No. 6, Article 146 (December 2025) | stated | high | p.1 footer |
| Venue type | journal | stated | high | p.1 footer |
| Peer review status | peer-reviewed | stated | high | p.37 ("Received … revised … accepted") |
| arXiv ID | not reported | stated | high | — |
| DOI | 10.1145/3773985 | stated | high | p.1 footer |

Notes:

- **Authors:** East China Normal University and the Shanghai Innovation Institute. File name is math_lms_survey.pdf.
- **Year first version:** The journal version is dated December 2025. The paper was received on 18 December 2023, so an earlier preprint may exist; the PDF gives no arXiv ID. Either date is inside the protocol range.

## Eligibility

**Decision:** exclude  
**Exclusion codes:** E4 (also E1)

**Reason:** This is a secondary study (a survey) of mathematical language models, covering arithmetic, math word problems, theorem proving, CoT, tool use and multimodal methods. Autoformalization gets only passing mentions (one sentence in Sec. 2.2.2, plus the ProofNet and LLEMMA descriptions), so the paper would also fail the topic criterion (E1). English, published in 2025, so it is inside the date range.

**Basis:** stated · **Confidence:** high · **Location:** Abstract, p.2

> This article conducts a comprehensive survey of mathematical LMs, systematically categorizing pivotal research endeavors from two distinct perspectives: tasks and methodologies.

*Justification:* Per the protocol, secondary studies are "tracked separately for your Related Work section, not counted as primary studies". Data extraction stops here, as `instructions.md` asks.

## Reviewer flags

1. RELATED-WORK / SNOWBALLING VALUE ONLY: the few autoformalization-relevant citations are Wu et al. 2022, "Autoformalization with large language models" [234]; Draft, Sketch, and Prove [89] and miniF2F+informal [89]; ProofNet [9], described as introducing "prompt retrieval and distilled back translation methods … for statement autoformalization"; and LLEMMA [10], "few-shot proof auto formalization". LINC [158] (NL → first-order logic) and LeanReasoner [90] are logical-reasoning works, not mathematical autoformalization; they are probably E1 if you screen them. *(Sec. 2.2.2 pp.6–7; Sec. 4.1 p.9; Sec. 4.2 p.11; Table 1 p.18)*
2. THE SURVEY IS NOT SYSTEMATIC: it has no search protocol or inclusion criteria, so it is of limited use as a comparator for your mapping study's coverage. *(Sec. 1, p.3)*
