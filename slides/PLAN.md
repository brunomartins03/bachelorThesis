# Defense Presentation — Slide Plan

**Thesis:** Formalizing Mathematics: An Agentic LLM with Neuro-Symbolic Feedback for the Autoformalization of Mathematical Proofs
**Format:** Beamer, MU theme (`slides/beamerthemeMU.sty`), 16:9, English
**Total time:** 20:00 = **8:00 context chapters** (Intro, Theory, Tech, Method, Proposal, Conclusion) + **6:00 SMR** + **6:00 Results**

Each slide below has:
- **Message:** the one sentence the audience should remember (not printed on the slide, but it drives the slide title)
- **On slide:** the text that appears (aim for ≤ 4 bullets of ≤ 10 words each)
- **Visual:** the figure, diagram or table (existing file, or `NEW` if it has to be made)
- **Say:** short speaker notes
- **Source:** where the content comes from in the thesis

---

## Timing overview

| # | Section | Slides | Time | Cumulative |
|---|---|---|---|---|
| 0 | Title | 1 | 0:15 | 0:15 |
| 1 | Introduction | 2 | 1:50 | 2:05 |
| 2 | Theoretical Framework | 2 | 1:20 | 3:25 |
| 3 | Technological Support | 1 | 0:20 | 3:45 |
| 4 | Methodology | 1 | 0:50 | 4:35 |
| 5 | Thesis Proposal | 3 | 2:10 | 6:45 |
| 6 | **SMR Results** | 7 | **6:00** | 12:45 |
| 7 | **Results & Discussion** | 7 | **6:00** | 18:45 |
| 8 | Conclusion + Thanks | 3 | 1:15 | 20:00 |
| — | Backup (Q&A only) | ~12 | — | — |

27 timed frames in 20 min is about 45 s per slide, which is fast. See "Where to cut" at the end if the rehearsal runs long.

---

## 0 · Title

### S0 · Title slide (0:15)
- **On slide:** title "Formalizing Mathematics", subtitle "An Agentic LLM with Neuro-Symbolic Feedback for the Autoformalization of Mathematical Proofs"; Bruno Martins Valério Bomfim; Advisor: Prof. Vinícius de Carvalho Rispoli, Ph.D.; University of Brasília — Software Engineering; date.
- **Visual:** UnB logo (replace the `\titlelogo` placeholder in `main.tex`).
- **Say:** Name, advisor, one-line topic.
- **To confirm:** defense date (the methodology chapter says Dec 11, `informacoes.tex` says the approval date is Dec 16); campus/faculty line; whether to list the committee.

---

## 1 · Introduction (1:50)

### S1.1 · Why formalize mathematics? (0:55)
- **Message:** Machines can check proofs with certainty, but only if someone writes them in a formal language, and the compiler cannot tell whether that formal text means what the author meant.
- **On slide:**
  - Human proof checking fails: Wiles' gap, Voevodsky's error
  - Proof assistants (Lean 4 + Mathlib) check every step
  - Formalizing by hand is slow → **autoformalization** with LLMs
  - The compiler checks **form**, not **meaning** → *faithfulness*
- **Visual:** `NEW` TikZ strip: `Informal proof (LaTeX)` → `LLM` → `Lean 4 code` → `Lean kernel ✓`, with a red callout under the first arrow reading "same meaning? (faithfulness)".
- **Say:** Keep the history short (Euclid → Hilbert → computers). Make sure the word "faithfulness" lands here, because the results depend on it.
- **Source:** Ch. 1, §1.1.

### S1.2 · Gap, research questions and objective (0:55)
- **Message:** Autoformalization has been tested on isolated competition problems, not on real research documents with chains of dependencies.
- **On slide:**
  - Gap (block): isolated benchmark statements ≠ research documents with dependency chains
  - **RQ1:** How far can an agentic, compiler-feedback pipeline take recent research documents to Lean 4 that *compiles and is faithful*?
  - **RQ2:** How much do compilation, faithfulness and proof success *degrade* from curated benchmarks to research documents?
  - **Objective:** an open, low-budget agentic pipeline, evaluated on 2 benchmarks + 5 research documents
- **Visual:** two beamer `block`s for RQ1/RQ2, with an `alertblock` for the gap.
- **Say:** Mention that MathAtlas and AutoformBench (2026) started addressing documents. What is new here is the open, low-budget pipeline and the recent, uncurated documents (2 MAT/UnB, 3 arXiv from Nov 2026).
- **Source:** Ch. 1, §1.2–1.4.

---

## 2 · Theoretical Framework (1:20)

### S2.1 · Lean 4 in one slide (0:40)
- **Message:** In Lean, a theorem is a type and a proof is a program that the kernel type-checks.
- **On slide:** left column: informal theorem ∑k = n(n+1)/2 with a 2-line proof sketch; right column: the Lean listing (`sum_first_n_mul_two`, 7 lines).
  - Curry–Howard: proposition = type, proof = term
  - Small trusted kernel → output of any LLM can be trusted *if it compiles*
  - `sorry` = hole → lets us check a **statement** without a proof
  - Mathlib decides what can be stated directly
- **Visual:** the `lstlisting` from Ch. 2 (reuse the `lean` listing style from the thesis).
- **Source:** Ch. 2, §2.2.2–2.2.3.

### S2.2 · From statements to documents (0:40)
- **Message:** In a document, every statement depends on earlier ones, so errors propagate along the dependency graph. LLMs propose and Lean checks.
- **On slide:**
  - Faithful = same objects, hypotheses, quantifiers, conclusion
  - Document = dependency DAG; reading order = topological order
  - Compile–repair: φₖ₊₁ = LLM(s, φₖ, errors(φₖ))
  - Fixed pipeline vs **agent** (model picks its next action: search, retry, stop)
- **Visual:** `NEW` TikZ: a small DAG (Def 1 → Lemma 2 → Thm 3, Def 1 → Thm 3) with "depth" labels, and a small Neuro | Symbolic loop (LLM ⇄ Lean) next to it.
- **Say:** Skip the Transformer/attention material. It is in the thesis but costs time. Name the "Neuro | Symbolic" Kautz category in one sentence.
- **Source:** Ch. 2, §2.2.4–2.2.6, §2.3.5, §2.4.

---

## 3 · Technological Support (0:20)

### S3.1 · Tech stack (0:20)
- **Message:** Everything is open source or cheap, with pinned versions.
- **On slide:** no bullets. A 4-box grid grouped by role:
  - **Lean:** Lean 4 v4.32.2 · Mathlib `905b958` · LeanSearch · Loogle
  - **Models & agents:** LangChain · LangGraph · vLLM (2× A10) · DeepSeek API · Claude Haiku API
  - **Documents:** Mathpix OCR · arXiv/RIUnB collectors (Requests, BeautifulSoup)
  - **Reproducibility:** Python 3.12 · uv · Docker · pytest/Ruff/mypy · GitHub
- **Visual:** `NEW` 2×2 grid of rounded boxes (TikZ or `columns` + `block`s). Logos are optional.
- **Source:** Ch. 3, Table "Summary of tools".

---

## 4 · Methodology (0:50)

### S4.1 · Research design and hypotheses (0:50)
- **Message:** Four procedures and five falsifiable hypotheses, each of which gets a verdict at the end.
- **On slide:**
  - Top line: Quantitative + qualitative · Applied · Exploratory & explanatory
  - Chevron row: **Bibliographic review (incl. SMR)** → **Proofs of concept** → **Experiments (E1–E5)** → **Case study**
  - Hypotheses (compact list):
    - **H1** repair loop ↑ compilation ≫ ↑ faithfulness
    - **H2** dependency bundle ↑ correctness
    - **H3** drop from benchmarks → documents, and with depth
    - **H4** context file (earlier declarations) ↑ later items
    - **H5** Mathlib search (passive / agentic) ↑ correctness
- **Visual:** `NEW` TikZ chevrons for the 4 procedures; the hypotheses go in a `block`.
- **Say:** "Keep these five in mind. The last results slide gives a verdict on each one."
- **Source:** Ch. 4, §4.1 (Table "Research Classification", §4.1.5).

---

## 5 · Thesis Proposal (2:10)

### S5.1 · Pipeline overview (0:45)
- **Message:** Two stages: extract entities with their dependencies, then formalize statements and proofs in reading order with an agent in the loop.
- **On slide:**
  - **Stage A:** PDF (Mathpix) or LaTeX → entities + dependency bundles
  - **Stage B:** statements in reading order (context file) → proofs
  - **Evaluation:** 2 faithfulness judges + mechanical checks
  - No training: all models used as released
- **Visual:** `NEW` left-to-right version of `figuras/mermaid/pipeline_overview` (the thesis version is top-to-bottom and too tall for 16:9). Re-render the `.mmd` with `flowchart LR`, or redraw in TikZ.
- **Source:** Ch. 5, §5.1, §5.2.3.

### S5.2 · Stage B: the generate–check loop (0:40)
- **Message:** Each unit (statement, subgoal, proof) loops between model and compiler until Lean accepts it, the model repeats itself, or the budget runs out.
- **On slide (right column):**
  - Budgets: N = 8 per statement, 4 per subgoal, ≤ 8 searches
  - Search: **passive** (top-8 LeanSearch in prompt) vs **agentic** (tool calls)
  - Proofs: *have*-skeleton → subgoals as lemmas → assemble + `#print axioms`
  - Cost cap: $0.12 per entity
- **Visual:** `figuras/mermaid/unit_loop.pdf` (left column, existing). Optional: a small inset of `proof_decomposition.pdf`.
- **Source:** Ch. 5, §5.4.

### S5.3 · Evaluation design (0:45)
- **Message:** The same configuration is run on benchmarks and documents, and a statement counts as Correct only if it compiles and both judges accept it.
- **On slide:** 3 columns + bottom strip
  - **Data:** MathAtlas (120 entities) · AutoformBench (5 tasks) · 5 documents: UnB PhD + MSc (2025), 3 arXiv (Nov 2026)
  - **Models:** DeepSeek-V4.1-Flash (API; formalizer + agent) · Goedel-Formalizer-V2-8B (open weights)
  - **Judges:** CriticLeanGPT-32B (critic) + Claude Haiku (back-translation)
  - Centered formula: **Correct = compiles ∧ critic ✓ ∧ back-translation ✓**
  - Bottom strip: E1 MathAtlas statements · E2 AutoformBench proofs · E3 case study · E4 ablations · E5 benchmarks vs documents
- **Visual:** `columns`; the formula in an `exampleblock`.
- **Say:** The arXiv papers postdate the models' training data, so they serve as a contamination control.
- **Source:** Ch. 5, §5.2.1–5.2.2, §5.3, §5.5.

---

## 6 · Systematic Mapping Review Results (6:00)

### S6.1 · SMR protocol (0:50)
- **Message:** A reproducible map of the peer-reviewed field, built to find gaps.
- **On slide:**
  - Conduct: Petersen et al. (2015) · Reporting: PRISMA-ScR
  - Scopus · Web of Science · ACM DL · IEEE Xplore (June 6, 2026)
  - `autoformalization AND math*` · peer-reviewed · 2022–2026 · English
  - MQ1 strategies · MQ2 granularity · MQ3 venues · MQ4 evaluation · MQ5 gaps
- **Visual:** the MQs as 5 small labeled boxes (one row) that reappear as section markers on the next slides.
- **Say:** Why a *mapping* review rather than an SLR: the field is young and fast-moving. Preprints are excluded (E8). That costs recency but guarantees peer review.
- **Source:** Ch. 4, §4.2; Ch. 6, §6.1.

### S6.2 · Selection and publication trend (MQ3) (0:50)
- **Message:** 20 studies, almost all from 2024–25, all published in ML/NLP venues and none in formal-methods venues.
- **On slide:**
  - 64 records → 40 unique → 24 full texts → **20 included**
  - 2022: 2 · 2023: 0 · 2024: 8 · 2025: 9 · 2026: 1
  - 18 conference · 1 journal · 1 workshop
  - **0** at formal-methods / ITP venues
- **Visual:** left `figuras/mapping/mapping_prisma_flow`, right `figuras/mapping/mapping_years`.
- **Source:** Ch. 6, §6.2, §6.4.3.

### S6.3 · MQ1 — AI strategies (0:55)
- **Message:** Prompting inside fixed pipelines dominates. No study is agentic.
- **On slide:**
  - Prompting 14/20 · 75% hybrid
  - Fixed pipeline with feedback: 7 · **Agentic: 0**
  - Feedback: compiler errors 8 · none 9 · human 0
  - GPT models in 16/20 · 6 use closed models only
- **Visual:** `figuras/mapping/mapping_ai_strategy` (highlight the empty "agentic" bar, or add an annotation).
- **Say:** Even the one multi-agent system (MASA) runs a fixed sequence, and its authors list the missing coordinator as a limitation.
- **Source:** Ch. 6, §6.4.1.

### S6.4 · MQ2 — Granularity (0:50)
- **Message:** The field formalizes isolated statements. No study formalizes a whole document.
- **On slide:**
  - Statements 16 · definitions 6 · proofs 5 · section 1 · **document 0**
  - 19/20 treat items as independent problems
  - Research-level as main domain: 1 study (RLMEval)
  - No study reads PDFs
- **Visual:** `figuras/mapping/mapping_granularity` (or `mapping_bubble_granularity_strategy` if it reads well at slide size).
- **Source:** Ch. 6, §6.4.2.

### S6.5 · MQ4 — Evaluation (0:55)
- **Message:** Lean 4 is the de facto target, but there is no shared way to measure faithfulness.
- **On slide:**
  - Lean 4: 13/20 · Isabelle/HOL: 6
  - Syntactic 13 · auto-semantic 13 · human 12 · downstream 7
  - 60 datasets, **51 used once** · miniF2F most reused (8)
  - Faithfulness: BLEU, exact match, BEq/BEq+, LLM judges → no standard
- **Visual:** `figuras/mapping/mapping_evaluation_types`.
- **Say:** Most semantic metrics need a reference formalization, which does not exist for new mathematics. That is why this thesis uses reference-free judges.
- **Source:** Ch. 6, §6.4.4.

### S6.6 · MQ5 — Research gaps (0:50)
- **Message:** The empty regions of the map are the Document row and the Agentic column.
- **On slide:** 6 gaps, numbered, short:
  1. No document-level autoformalization
  2. No agentic strategies
  3. Dependencies rarely handled
  4. Research-level input scarce
  5. Faithfulness evaluation fragmented
  6. Low reuse, mostly closed models
- **Visual:** `figuras/mapping/mapping_bubble_two_sided`, with the empty row and column outlined in red (TikZ overlay).
- **Source:** Ch. 6, §6.4.5.

### S6.7 · From gaps to design (0:50)
- **Message:** Each component of the pipeline answers a gap, and each becomes a testable hypothesis.
- **On slide:** 2-column table:

  | Gap | This thesis |
  |---|---|
  | 1, 4 Documents / research level | Whole theses + arXiv papers (H3) |
  | 2 No agents | Agentic Mathlib search vs fixed repair (H5, H1) |
  | 3 Dependencies | Dependency bundle (H2) + context file (H4) |
  | 5 Faithfulness | Two independent reference-free judges |
  | 6 Closed models | Open-weight formalizer + judge; costs reported |
- **Say:** Give the motivating evidence for gap 3: with the true dependencies, S14 rose from 16.9% to 55.4% (BEq), and S15 rose from 2.8% to 33.4% with file context. This is why H2 and H4 were expected to hold.
- **Source:** Ch. 6, §6.4.5 (last paragraph), §6.5.

---

## 7 · Results & Discussion (6:00)

### S7.1 · Results at a glance (0:40)
- **Message:** Compilation is solved. Faithfulness and complete proofs are not.
- **On slide:** 4 big stat tiles, no bullets:
  - **162 / 162** document statements compile
  - **16 (9.9%)** are Correct (both judges)
  - **1 / 94** proofs are a Full Success (3 with extra budget)
  - **US$ 27.38** for all experiments
- **Visual:** `NEW` 4 tiles (TikZ boxes, large number + small caption).
- **Source:** Ch. 7, Tables e3_statements, e3_proofs, costs.

### S7.2 · E1 — Statements on MathAtlas (H2, H5) (0:55)
- **Message:** Search and dependency bundles did not improve correctness, even though the agent did use the search tools.
- **On slide:**
  - Legend: S0 single pass · S1 + repair · S2a passive / S2b agentic search · S3b + bundle
  - DeepSeek Correct: S0 18 · **S1 26** · S2a 21 · S2b 20 · S3b 18 (of 120)
  - Agent searched in 110–115/120 units (~6 calls each)
  - Goedel-8B: ≤ 4/120 Correct (definitions → theorems, context overflow)
  - Verdicts: **H5 ✗ · H2 ✗**
- **Visual:** `NEW` grouped bar chart per condition: compiles (light) vs Correct (dark), DeepSeek only. Data from `results_tables/e1_main.tex`.
- **Say:** For context, single-pass DeepSeek is above the best published MathAtlas rates (10.0% vs 9.2% statements, 23.3% vs 17.0% definitions, same judge), but the sample and setup differ, so this only shows the order of magnitude (backup B5).
- **Source:** Ch. 7, §7.2.

### S7.3 · H1 — More attempts fix compilation, not meaning (0:50)
- **Message:** The repair loop optimizes for the compiler.
- **On slide:**
  - MathAtlas S1: compiles 56 → 117, Correct 18 → 26
  - Documents: compiles 132 → 162, Correct **16 → 16**
  - Every Correct document statement was right on the first attempt
  - **H1 ✓**
- **Visual:** `figuras/results/results_retry_budget` (panel a compile@N, panel b Correct@N).
- **Source:** Ch. 7, §7.4.3.

### S7.4 · E3 — Case study statements (0:55)
- **Message:** On real documents only about 1 in 10 statements is faithful, and documents fail in their own way: objects fixed in the prose get lost.
- **On slide (left):** compact table

  | Document | n | Correct |
  |---|---|---|
  | UnB PhD (algebra) | 32 | 9 (28%) |
  | UnB MSc (real analysis) | 80 | 5 (6%) |
  | arXiv number theory | 30 | 2 (7%) |
  | arXiv algebra | 16 | 0 |
  | arXiv real analysis | 4 | 0 |
  | **Total** | **162** | **16 (9.9%)** · 6 chain-correct |

  - 142/162 entities need theory missing from Mathlib
- **On slide (right):** Lean listing `one_and_generators_not_nonempty_product_of_commutators`, with `(U : Type*) [DivisionRing U]` highlighted in red and the caption "free skew field became *any* division ring → false (counterexample in ℍ)".
- **Source:** Ch. 7, §7.3.1–7.3.2.

### S7.5 · Proofs — skeleton vs whole proof (0:55)
- **Message:** Decomposition proves steps but rarely whole theorems. Whole proofs succeed more often, but mostly by relying on unproved earlier results.
- **On slide:**
  - Skeleton: 375 subgoals, 102 proved (52% of attempted)
  - … yet 85/94 entities stay **Partial Structural**: one open step blocks the proof
  - Whole proof: **41 vs 8** proved (0 proved by skeleton only), +30% cost
  - But 38/41 are **Dependency-Compromised** · no Faithful Full Success
- **Visual:** `NEW` two horizontal stacked bars (skeleton vs whole proof) over 94 entities: FS / DC / PS / ST. Data from `results_tables/e4_proofs.tex`. (Alternative: `figuras/results/results_e3_proofs` for the per-document skeleton view.)
- **Say:** "A proof is only as complete as the chain below it."
- **Source:** Ch. 7, §7.3.3, §7.4.2.

### S7.6 · Can we trust the judges? (H4) (0:50)
- **Message:** The two judges barely agree on documents, so measuring faithfulness, not generating it, is the current bottleneck.
- **On slide:**
  - Critic vs back-translation agreement: κ = **0.37** MathAtlas → **0.13** documents
  - On documents: critic accepts 24, Haiku 75 (of 162)
  - Removing the context file: Haiku ✓ 38 → 19, critic ✓ 7 → 16
  - The judges move in opposite directions → **H4 ✗ on Correct**
- **Visual:** `NEW` small bar chart of κ (E1, E3, E4), plus a 2×2 "with / without context file" mini-table.
- **Say:** Without the context file the model redefines the notions of the document in 62/79 statements. The critic, which sees only the statement's own code, prefers that, while back-translation prefers reuse. Comparisons between conditions are more robust than absolute rates: swapping in the 8B critic changes no verdict.
- **Source:** Ch. 7, §7.4.1, §7.5.

### S7.7 · E5 — From benchmarks to documents and verdicts (0:55)
- **Message:** Moving to documents, compilation stays put, correctness drops by about a third, and proofs drop most.
- **On slide (left):**
  - Compiles: ~98–99% → 100%
  - Correct: 21.7% (S1) / 15.0% (S3b) → **9.9%** (UnB 12.5%, arXiv **4.0%**)
  - Proofs: AutoformBench 3/5 → Full Success 1/94
- **On slide (right):** verdict table

  | H | Verdict |
  |---|---|
  | H1 repair loop | ✓ supported |
  | H2 dependency bundle | ✗ |
  | H3 benchmark → document drop | ◐ partially (Correct, proofs; not compilation) |
  | H4 context file | ✗ on Correct |
  | H5 Mathlib search | ✗ |
  | Design: skeleton | whole proof better at this budget |
- **Visual:** `figuras/results/results_e5` (left) + table (right), with ✓/✗/◐ in green/red/orange.
- **Say:** arXiv being hardest is consistent with contamination of the benchmarks and the older theses, but there are only 50 entities, so it is a tendency. The AutoformBench tasks were chosen to be cheap ones (leaderboard 5/5).
- **Source:** Ch. 7, §7.6, §7.7 (Table hypotheses).

---

## 8 · Conclusion (1:15)

### S8.1 · Answers to the research questions (0:40)
- **On slide:**
  - **RQ1:** well-formedness is no longer the obstacle, faithfulness is: 162/162 compile, 16 Correct, 6 chain-correct; 1 Full Success proof (3), none faithful
  - **RQ2:** the drop is concentrated where the compiler cannot help: meaning (21.7% → 9.9%) and complete proofs (3/5 → 1/94)
- **Visual:** two `block`s.
- **Source:** Ch. 8, §8.2.

### S8.2 · Contributions and future work (0:30)
- **On slide (left), Contributions:**
  - SMR: 20 studies, 6 gaps → standalone paper
  - Open, low-budget document-level pipeline (US$ 27)
  - Same-config benchmark vs document evaluation, negative results included
  - Evidence on judge reliability
  - Released artifacts for MAT/UnB (code, entities, Lean, logs)
- **On slide (right), Future work:**
  - Human audit by mathematicians (calibrate judges)
  - Extraction of objects fixed in prose
  - Build missing theory → reuse as knowledge base
  - Scale, other open models, RL from verified outputs
- **Say (closing line):** "The compiler now handles form. Deciding meaning is still the mathematician's job, so mathematicians are more needed now than ever."
- **Source:** Ch. 8, §8.3–8.5.

### S8.3 · Thank you (0:05)
- **On slide:** "Thank you!" + repo URL `github.com/brunomartins03/bachelorThesis` (optional QR code via the `qrcode` package).

---

## Backup slides (after "Thank you", for Q&A, not timed)

| # | Slide | Content / visual | Source |
|---|---|---|---|
| B1 | Specific objectives | the 7 specific objectives | Ch. 1, §1.4.2 |
| B2 | Proofs of concept | Table `poc` (smoke test, pilot, extraction spot check) | Ch. 7, §7.1 |
| B3 | Case-study corpus & Stage A | Table `e3_stagea` + `mermaid/stage_a.pdf` | Ch. 5 §5.2.2–5.2.3; Ch. 7 |
| B4 | Fixed configuration | Table "fixed configuration" (Lean, Mathlib, sampling, GPUs) | Ch. 5, §5.3.3 |
| B5 | E1 vs published MathAtlas | Table `e1_published` | Ch. 7, §7.2 |
| B6 | E1 by dependency depth (H3) | `figuras/results/results_e1_depth` | Ch. 7, §7.2 |
| B7 | E2 AutoformBench tasks | Table `e2_tasks` | Ch. 7, §7.3 (E2) |
| B8 | Proof outcome taxonomy | `mermaid/proof_taxonomy.pdf` | Ch. 5, §5.4.6.2 |
| B9 | Faithfulness judges flow | `mermaid/faithfulness_judges.pdf` | Ch. 5, §5.5.3 |
| B10 | A judge error | Specker listing (faithful, rejected by Haiku as "wrong object") | Ch. 7, §7.5 |
| B11 | Costs | Table `costs` | Ch. 7, §7.7 |
| B12 | Threats to validity | 8 items, one line each | Ch. 4, §4.6 |
| B13 | Schedule | Sprint table (TCC2) | Ch. 4, §4.7.2 |
| B14 | SMR included studies | Table `studies_overview` (small font) | Ch. 6, §6.3 |

---

## Implementation notes

1. **Figures are EPS, and the slide build runs `pdflatex`.** The Mermaid diagrams already have `.pdf` versions in `thesis/latex/figuras/mermaid/`. The mapping and results plots exist only as `.eps`. Re-export them as PDF from their scripts (`codes/mapping_analysis/`, `codes/autoformalizer/scripts/thesis_results.py`) at **slide size with larger fonts** (e.g. 6 × 3.4 in, ≥ 14 pt labels), because the thesis versions are sized for A4 text width and will be hard to read when projected. Fallback: `epstopdf`, which keeps the small fonts.
2. **New visuals to make:**
   - N1: motivation strip (S1.1)
   - N2: DAG + Neuro|Symbolic loop (S2.2)
   - N3: tech grid (S3.1)
   - N4: procedure chevrons (S4.1)
   - N5: horizontal pipeline (S5.1)
   - N6: stat tiles (S7.1)
   - N7: E1 grouped bars (S7.2)
   - N8: skeleton vs whole-proof stacked bars (S7.5)
   - N9: κ bars (S7.6)

   N7–N9 should come from the same results script so the numbers stay in sync.
3. **Lean listings:** copy the `lean` `lstlisting` style (with Unicode literate mappings) from the thesis preamble into `main.tex`.
4. **Citations:** keep them minimal on slides (short footcites such as "Petersen et al., 2015"). Build `slides/refs.bib` from the thesis `bibliografia.bib` entries that are actually cited, and put the bibliography slide in the backup section.
5. **Color semantics:** the theme's `\alert` for the key number on each results slide; green / red / orange only for the ✓ / ✗ / ◐ verdicts.
6. **Speaker notes:** the "Say" lines can go into `\note{}` if you present with `pdfpc`.

## Where to cut if the rehearsal runs long

- Merge **S6.1 into S6.2** (protocol as a one-line header above the PRISMA flow): saves about 0:40
- Drop **S2.1 (Lean)** and show the listing only if asked (move it to backup): saves 0:40
- Merge **S5.2 into S5.1** (show the loop as an inset): saves 0:30
- Drop **S3.1 (tech stack)** to backup and mention it in one sentence on S5.1: saves 0:20
