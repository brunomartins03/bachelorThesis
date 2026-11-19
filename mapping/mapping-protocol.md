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

### Exclusion
- Not about translating informal → formal mathematics (e.g., NL-to-code synthesis unrelated to math,
  general theorem-proving without a formalization/translation component)
- Purely *informalization* (formal → informal) with no autoformalization component
- Duplicate/overlapping publications — keep the most complete version; if a preprint has a later
  peer-reviewed version, keep the peer-reviewed one but note the preprint's earlier date if relevant
  to timeline analysis (RQ3)
- Secondary/tertiary studies (existing surveys/SoKs on autoformalization) — tracked separately for
  your Related Work section, not counted as primary studies
- Non-English studies
- Full text unavailable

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

| Data item | Value | Maps to |
|---|---|---|
| Study ID | Integer | — |
| Title / Authors / Year | — | RQ3 |
| Venue + type (journal/conference/workshop/preprint) | — | RQ3 |
| Peer-review status | Peer-reviewed / Preprint-only | RQ3 |
| AI strategy | Prompting / Fine-tuning / Agentic / RAG / RL / Neuro-symbolic / Hybrid | RQ1 |
| Granularity level | Expression / Lemma / Theorem / Proof / Section / Full paper-thesis | RQ2 |
| Target formal system | Lean 4 / Lean 3 / Isabelle/HOL / Coq / Rocq / Metamath / HOL Light / ACL2 / Other | RQ4 |
| Dataset(s)/benchmark(s) used | e.g., MiniF2F, ProofNet, custom | RQ4 |
| Evaluation metric(s) | Compilation success, pass@k, similarity, human eval | RQ4 |
| Human-in-the-loop degree | Fully automatic / Semi-automatic / Human-verified | RQ4 |
| Research type (Wieringa) | Evaluation / Validation / Solution proposal / Philosophical / Experience / Opinion | classification |
| Research method | Case study / Experiment / Survey / Simulation / Math. analysis / Prototyping | classification |
| Quality checklist score | (see Section 6) | quality |
| Notes / identified gaps | free text | RQ5 |

## 8. Classification Scheme

**Topic-independent facets** (per guideline recommendation): venue type, research type, research method.

**Topic-specific facets** (emergent via keywording on abstracts — open coding, then grouped):
- Granularity level (expression → whole document)
- AI strategy/technique category
- Target formal system
- Human-in-the-loop degree
- Dataset/benchmark
- "Resource paper" flag (see Section 5 borderline case)

## 9. Visualization Plan
- **Bar plots**: publications per year, per granularity level, per formal system
- **Bubble plot**: granularity level × AI strategy (directly supports RQ1/RQ2 and highlights the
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

---
*Next update to this document should fill in: actual search string test results, PRISMA-ScR flow
diagram counts, and finalized classification categories once keywording is performed on the
included set.*
