# Systematic Mapping Study Protocol
## AI-Based Methods for Mathematical Autoformalization

*Following Petersen, Vakkalanka & Kuzniarz (2015) process guidelines, reported per PRISMA-ScR.*
*Status: DRAFT — items marked **[OPEN]** need your decision before the search is executed.*

---

## 1. Need Identification and Scoping

**Motivation.** AI-based mathematical autoformalization (translating informal mathematics into
machine-checkable formal representations) is a very recent, fast-moving field, largely driven by
LLM and agentic approaches. No systematic mapping of this literature currently exists. Given the
pace of publication, a mapping study is appropriate to structure the field (rather than a full SLR,
which would require evidence synthesis this field isn't mature enough for yet).

**Dual purpose.** This mapping study (1) characterizes the state of the art — methods, models,
datasets, granularity levels, evaluation strategies — and (2) identifies gaps that motivate and
inform your own agentic system for autoformalizing whole mathematical documents (dissertations/theses).

## 2. Research Questions

| ID | Question |
|----|----------|
| RQ1 | Which AI-based strategies/methods (LLM prompting, fine-tuning, agentic/multi-agent, RAG, RL, neuro-symbolic, hybrid) are used for mathematical autoformalization? |
| RQ2 | What granularity levels of mathematical content are autoformalized (expressions, lemmas, theorems, proofs, full papers/theses)? |
| RQ3 | Where, when, and in what venue types (peer-reviewed vs. preprint) are these studies published? |
| RQ4 | How is autoformalization evaluated (target formal systems, datasets/benchmarks, metrics, degree of human-in-the-loop)? |
| RQ5 | What research gaps exist, particularly regarding document-level/whole-paper autoformalization? |

*(RQ5 is added beyond the paper's four-RQ template because it directly serves your thesis motivation — confirmed as a formal RQ.)*

## 3. PICO

| Element | Definition |
|---|---|
| **Population** | Mathematical content at any autoformalization granularity: expressions/formulas, lemmas, theorem statements, proofs, full sections, full papers/theses. |
| **Intervention** | AI-based autoformalization methods: LLM prompting (zero/few-shot), fine-tuned models, agentic/multi-agent pipelines, retrieval-augmented generation, reinforcement learning, neuro-symbolic methods, hybrid strategies. |
| **Comparison** | Not used as a filter (standard for mapping studies) — informally noted when studies benchmark against baselines or each other. |
| **Outcomes** | Not used as a filter — extracted as data items: success/compilation rate, pass@k, similarity metrics, human evaluation, etc. |

Only P and I drive the search string, per the guideline's recommendation for mapping studies.

## 4. Search Strategy

### 4.1 Databases
- **Primary:** IEEE Xplore, ACM Digital Library, Scopus, Web of Science, arXiv
- **Snowballing / validation only:** Google Scholar (not used as a primary systematic source — per your decision)

**[OPEN]** arXiv has no boolean advanced-search UI like the others. Recommend using the
[arXiv API](https://arxiv.org/help/api) or the export/listing search restricted to categories
`cs.AI, cs.LO, cs.CL, math.LO` combined with the search string below. Confirm you're comfortable
scripting this, or I can help you build a query/export script.

### 4.2 Search string (Set 1 AND Set 2)

**Set 1 — Autoformalization terms:**
```
"autoformalization" OR "auto-formalization" OR "automatic formalization"
OR "automated formalization" OR "formalizing mathematics"
OR "formalization of mathematics" OR "informal-to-formal"
OR "natural language to formal" OR "natural language to Lean"
OR "natural language to Isabelle" OR "natural language to Coq"
```

**Set 2 — AI/agentic terms:**
```
"large language model*" OR "LLM" OR "GPT" OR "agentic" OR "AI agent*"
OR "multi-agent" OR "neural" OR "deep learning" OR "machine learning"
OR "transformer" OR "reinforcement learning"
```

Deliberately **not** filtering by proof-assistant name (Lean/Isabelle/Coq/Rocq/Metamath/HOL) at the
search-string level — that would risk missing system-agnostic papers. Proof-assistant is instead a
**classification facet** (Section 8), consistent with the guideline's advice to keep P and I broad
and use C/O-like dimensions for classification rather than filtering.

Adapt quotation/wildcard syntax per database (see Table 1 of the source paper for examples of
per-database syntax differences).

### 4.3 Search evaluation — test-set of known papers **[OPEN]**
The guideline recommends validating the search string against a test-set of papers you already
know should be found (e.g., early LLM-autoformalization landmark papers). Please supply 8–10 papers
you're confident belong in the sample — I can then help verify the search string retrieves them, and
missing ones tell us the string needs revision.

### 4.4 Snowballing (secondary role, since Google Scholar handles this)
- Backward snowballing on the reference lists of all included full-text papers
- Google Scholar used to build/expand the validation test-set and catch highly-cited preprints
  the database search might miss due to indexing lag (a known issue for arXiv-heavy fields)

## 5. Study Selection — Inclusion / Exclusion Criteria

### Inclusion
- Presents a method, system, tool, framework, or empirical evaluation of an AI-based approach to
  autoformalizing mathematics, at any granularity level (expression → whole document)
- Published (including arXiv preprints) between **Jan 2022 and search date (2026)**
- Written in English
- Full text accessible

### Exclusion (codes used in the extraction files)
- **E1** — Not about translating informal → formal mathematics (e.g., NL-to-code synthesis unrelated
  to math, translation of non-mathematical reasoning into logic programs, general theorem-proving
  without a formalization/translation component)
- **E2** — Purely *informalization* (formal → informal) with no autoformalization component
- **E3** — Autoformalization appears only as an unevaluated pipeline step (e.g., a prover paper that
  autoformalizes statements to create training data but never evaluates or describes that step)
- **E4** — Secondary/tertiary studies (existing surveys/SoKs/reviews on autoformalization) — tracked
  separately in a **Related Work list**, not counted as primary studies and not mixed into the
  primary-study tables
- **E5** — Outside the date range (first version before Jan 2022 or after the search date)
- **E6** — Non-English studies
- **E7** — Full text unavailable

Every screened record, including those excluded at title/abstract or full-text level, is logged with
its exclusion code so the PRISMA-ScR flow counts are complete.

### Duplicates and versions
Duplicate/overlapping publications — keep the most complete version. If a preprint has a later
peer-reviewed version, keep the peer-reviewed one, but record the preprint's earlier date as
`year_first_version` (RQ3 timeline). Because extraction is restricted to the attached PDF (see
Section 7), **version resolution is a separate researcher step done before extraction**: check
DBLP / OpenReview / ACL Anthology / publisher page, attach the peer-reviewed PDF to Zotero when one
exists, and correct the Zotero record (item type, venue, date, DOI). Venue and peer-review status in
the extraction file must then agree with the attached PDF.

### Borderline case — resolved
Papers that introduce *only* a dataset/benchmark for autoformalization (e.g., a new formalized
corpus) with no accompanying AI method are **included** as primary studies and tagged as a distinct
sub-category ("resource paper") in the classification scheme (Section 8), so they're mapped
alongside method papers rather than only extracted as metadata from citing works.

## 6. Quality Assessment — resolved (light checklist)

Per the guideline, quality assessment is not essential for mapping studies. However, given this
field is preprint-heavy, a **light 3-item checklist** is recommended so you can flag lower-confidence
entries without excluding them:

| # | Question | Score |
|---|---|---|
| 1 | Is the autoformalization method clearly described (reproducible in principle)? | Yes/Partial/No |
| 2 | Is there empirical evidence (results on a benchmark/dataset)? | Yes/No |
| 3 | Is the peer-review status identifiable (peer-reviewed / preprint-only)? | Yes/No |

This produces a lightweight quality signal without imposing a full systematic-review-style
evaluation.

## 7. Data Extraction Form

Extraction is done per paper into `results/<StudyID>_<slug>.md` following `instructions.md`
(codebook) and `template.md`. The attached PDF is the **only** source: no outside knowledge about
the paper, its authors or later versions (version questions are resolved beforehand, Section 5).
Every field records value, stated/inferred, evidence (excerpt + location) and confidence.

**Cell rule:** a field holds only values from its controlled set (one per cell; multi-valued fields
list several). Qualifiers such as "(inferred)", "(training only)", "(leaning include)" go in the
evidence/notes column, never inside the value. Values that fit no category use
`Other: <short description>`.

### 7.1 Fields and controlled values

| Data item | Controlled values | Multi | Maps to |
|---|---|---|---|
| Study ID | Integer = numeric prefix of the results file (stable, never renumbered) | — | — |
| Title / Authors / `year_first_version` | free text / year | — | RQ3 |
| Venue | free text (e.g., "ICLR 2024", "EMNLP 2024 (main)") | — | RQ3 |
| `venue_type` | journal \| conference \| workshop \| preprint | — | RQ3 |
| `peer_review_status` | peer-reviewed \| preprint-only | — | RQ3 |
| arXiv ID / DOI | identifier or "not reported" (check Zotero record too) | — | — |
| Eligibility decision | include \| exclude \| borderline (+ exclusion codes E1–E7) | — | selection |
| `paper_type` | method \| resource \| method+resource \| evaluation-only | — | classification |
| `ai_strategy` | prompting \| fine-tuning \| reinforcement-learning \| retrieval-augmented \| fixed-pipeline-with-feedback \| agentic \| multi-agent \| neuro-symbolic \| pre-LLM neural | ✓ | RQ1 |
| Models used | name; open \| closed \| not reported; size | ✓ | RQ1 |
| `feedback_signals` | none \| compiler/type-checker errors \| back-translation consistency \| semantic equivalence check \| proof search/prover result \| LLM critic/judge \| human feedback | ✓ | RQ1 |
| `context_handling` | free text, or "none" | — | RQ1/RQ5 |
| `formalized_object` | expression/formula \| definition \| theorem/lemma statement \| proof \| Other | ✓ | RQ2 |
| `scope` | single item \| set of independent problems \| section/chapter \| whole document | — | RQ2 |
| **`granularity_level`** (derived) | see Section 7.2 | ✓ | RQ2 |
| `input_domain` | competition math \| textbook/undergraduate \| graduate/research-level \| mixed \| other | — | RQ2 |
| `input_format` | natural language \| LaTeX \| PDF \| other | ✓ | RQ2 |
| `target_formal_system` | Lean 4 \| Lean 3 \| Isabelle/HOL \| Coq/Rocq \| Metamath \| HOL Light \| ACL2 \| Other | ✓ | RQ4 |
| `libraries_used` | e.g., Mathlib, Archive of Formal Proofs, "none" | ✓ | RQ4 |
| `datasets_benchmarks` | canonical name (Section 7.3) + existing \| introduced by this paper | ✓ | RQ4 |
| `evaluation_types` | syntactic \| semantic-automatic \| semantic-human \| downstream | ✓ | RQ4 |
| `metrics` | free text list (e.g., compilation rate, pass@k, BEq, BLEU-4) | ✓ | RQ4 |
| `headline_results` | free text, with benchmark | — | RQ4 |
| `human_in_the_loop` | fully automatic \| human assists during generation \| human only in evaluation | — | RQ4 |
| `research_type` (Wieringa) | validation research \| evaluation research \| solution proposal \| philosophical \| opinion \| experience report | — | classification |
| `research_method` | controlled experiment/benchmark evaluation \| case study \| survey \| simulation \| mathematical analysis \| prototyping \| other | — | classification |
| `quality_checklist` | q1 yes\|partial\|no; q2 yes\|no; q3 yes\|no (Section 6) | — | quality |
| `artifacts_released` | code / data / models with URL, or "not released" | ✓ | quality |
| Limitations / future work / `document_level_relevance` / reviewer flags | free text | — | RQ5 |
| `candidate_keywords` | 5–10 keywords | ✓ | Section 8 |

**Correspondence with the original RQ1/RQ4 categories** (used when reporting):

| Original category | Codebook value(s) |
|---|---|
| Prompting | prompting |
| Fine-tuning | fine-tuning |
| RL | reinforcement-learning |
| RAG | retrieval-augmented |
| Agentic | agentic, multi-agent (reported separately and jointly) |
| Neuro-symbolic | neuro-symbolic |
| *(new)* Fixed pipeline | fixed-pipeline-with-feedback |
| *(new)* Pre-LLM neural | pre-LLM neural |
| Hybrid | **derived, not coded**: a study with ≥ 2 `ai_strategy` values |
| HITL: Fully automatic | fully automatic **and** human only in evaluation (generation is automatic in both) |
| HITL: Semi-automatic | human assists during generation |
| Research method: Experiment | controlled experiment/benchmark evaluation |

### 7.2 Granularity level (derived field)

The original single "Granularity level" mixed two independent things: *what* is formalized (unit)
and *how much* of a source is formalized together (scope). They are coded separately as
`formalized_object` and `scope`, and `granularity_level` is **derived** from them by a fixed rule,
so it is never coded by hand:

1. If `scope` = **whole document** → `granularity_level` = **Document** (paper/thesis/book).
2. Else if `scope` = **section/chapter** → `granularity_level` = **Section**.
3. Else (single item / set of independent problems), map each `formalized_object` value:
   expression/formula → **Expression**; definition → **Definition**;
   theorem/lemma statement → **Statement**; proof → **Proof**; Other → **Other**.
   A study formalizing several object types gets several levels.

Ordered scale: Expression < Definition < Statement < Proof < Section < Document.
"Lemma" and "Theorem" from the original scale are merged into **Statement** (papers do not
distinguish them systematically). Section and Document are the levels relevant to RQ5.

### 7.3 Coding rules (consistency decisions)

- **Resource flag:** `paper_type` includes *resource* when the paper presents a new dataset or
  benchmark as a named contribution, whether or not it is released; release status goes in
  `artifacts_released`.
- **Syntactic vs. downstream:** checking that a produced artifact (statement *or* proof)
  compiles/type-checks is *syntactic*; using a prover to try to prove a produced statement, or
  using the formalization for another task, is *downstream*.
- **Neuro-symbolic** (ai_strategy) requires a symbolic reasoning component inside the *generation
  method* (e.g., symbolic equivalence used for candidate selection, grammar-constrained decoding,
  a solver). Symbolic equivalence used only as an evaluation metric (e.g., BEq, BEq+) is coded in
  `evaluation_types` (semantic-automatic), not in `ai_strategy`. Heuristic text/rule post-fixes
  are not neuro-symbolic (record in notes).
- **Retrieval-augmented** requires automatic retrieval. Context the authors select by hand is
  recorded in `context_handling`, and a human choosing context during generation sets
  `human_in_the_loop` = human assists during generation.
- **Model openness:** record open/closed only when the paper states it or links weights;
  otherwise "not reported".
- **Fixed pipeline vs. agentic:** agentic only if the model itself decides its next action/tool
  call over multiple steps while keeping state; otherwise fixed-pipeline-with-feedback.
- **Canonical dataset names:** miniF2F, ProofNet, Lean Workbook, ProofNet#, FormL4, Con-NF,
  MATH, GSM8K, … (use the spelling of the original paper; add new ones to this list).
- **Cross-references:** extraction files refer to other studies by Study ID *and* short name;
  claims about other papers are not allowed in extraction fields (only the attached paper is a source).
- **Date range** for E5: Jan 2022 – search date (2026).

## 8. Classification Scheme

**Topic-independent facets** (per guideline recommendation): venue type, research type, research method.

**Topic-specific facets** (initial categories fixed in Section 7; refined through keywording of
`candidate_keywords`, open coding, then grouped — new categories are added to Section 7 and
re-applied to all studies):
- Granularity level (derived from formalized object × scope, Section 7.2)
- AI strategy/technique category (Section 7.1, with derived "Hybrid")
- Target formal system
- Human-in-the-loop degree
- Dataset/benchmark
- Paper type (method / resource / method+resource / evaluation-only); "resource" implements the
  Section 5 borderline rule

## 9. Visualization Plan
- **Bar plots**: publications per year, per granularity level, per formal system
- **Bubble plot**: derived `granularity_level` × `ai_strategy` (multi-valued: a study counts once in
  every cell it occupies; directly supports RQ1/RQ2 and highlights the
  gap your thesis targets — e.g., if "full paper/thesis" × "agentic" is sparsely populated, that's
  your evidence-backed research gap for RQ5)
- **Pie chart**: peer-reviewed vs. preprint-only ratio (RQ3)

## 10. Validity Threats & Mitigation (solo researcher)

| Threat | Mitigation |
|---|---|
| Single-reviewer bias in selection | Advisor reviews a **sample** (e.g., 20%) of inclusion/exclusion decisions; calculate inter-rater agreement on that sample |
| Single-reviewer bias in extraction/classification | Advisor spot-checks a sample of extraction forms |
| Search completeness (fast-moving, preprint-heavy field) | Test-set validation (Section 4.3) + backward snowballing + Google Scholar cross-check |
| Preprint reliability/quality variance | Light quality checklist (Section 6), peer-review status tracked as extraction item, not as exclusion criterion |
| Generalizability | Results describe this specific topic area (AI-based autoformalization); not generalized to autoformalization in general (e.g., non-AI symbolic methods) unless you choose to include those |

## 11. Reporting — PRISMA-ScR

Use PRISMA-ScR's 20-item checklist and flow diagram for reporting instead of (or alongside) the
paper's proposed reporting structure (Section 5.3 of the source). Practical mapping:

- PRISMA-ScR flow diagram ↔ your Fig. 1-equivalent (records identified → screened → included, with
  counts at each stage: search results → duplicates removed → title/abstract screened → full-text
  assessed → snowball additions → final included)
- PRISMA-ScR "Eligibility criteria" ↔ Section 5 of this document
- PRISMA-ScR "Synthesis of results" ↔ your classification + visualization sections
- Note in your methods section that you combine **Petersen et al. (2015)** for the *conduct* of the
  mapping and **PRISMA-ScR** for the *reporting* — this is a defensible, increasingly common combination.

## 12. Open Items Requiring Your Decision

1. **Test-set of known papers (Section 4.3)** — still pending. When you're ready, supply 8–10 papers
   you're confident belong in the final sample (from your own reading, your advisor, or a quick
   scan of citations in whatever autoformalization papers you already know). I can help verify the
   search string retrieves them once you have the list — this doesn't need to happen before running
   a first draft search, but should happen before you finalize the search string.
2. **arXiv search execution method (Section 4.1)** — API/script vs. manual export. Let me know when
   you want to move to actually running the search and I can help build the query/script.

*(Dataset-only papers, quality assessment, and RQ5 are now resolved — see Sections 5, 6, and 2.)*

## 13. Revision Log

| Version | Date | Change |
|---|---|---|
| 1.0 | — | Initial draft. |
| 1.1 | 2026-11-24 | After verification of the first 22 extractions (`verification_summary.md`): adopted the `instructions.md` codebook as the controlled vocabulary of Section 7, with a correspondence table to the original categories; replaced the single granularity field by `formalized_object` + `scope` with a derived `granularity_level` (Section 7.2); added coding rules (Section 7.3); added exclusion codes E1–E7, incl. E3 (unevaluated pipeline step); added version-resolution step and separate Related Work list for secondary studies (Section 5). |

---
*Next update to this document should fill in: actual search string test results, PRISMA-ScR flow
diagram counts, and finalized classification categories once keywording is performed on the
included set.*
