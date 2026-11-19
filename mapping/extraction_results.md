# Data Extraction — Systematic Mapping Study on AI-based Autoformalization

Extraction follows `instructions.md`. Each paper has one JSON object, built only from the PDF in `papers/`. Page numbers are PDF pages (1-based). For the EMNLP paper, the printed proceedings page numbers are also given.

## Notes that apply to the whole batch (please read first)

1. **The date range is not set.** `instructions.md` still contains the placeholders `[START_YEAR]` and `[END_DATE]`, so I could not apply E5. All three papers are dated 2024–2025. Each record says "E5 not assessable" and the decision assumes the range covers those years.
2. **One file name has the wrong bibliographic data.** `Klein et al. - 2018 - An Evaluation Benchmark for Autoformalization in Lean4.pdf` is actually **Gulati, Ladsaria, Mishra, Sidhu & Miranda (2024)**, ICLR 2024 Tiny Paper, arXiv:2406.06555. "Klein et al., 2018" is the first reference the paper cites, so the reference manager probably picked it up by mistake. Please fix the entry in your reference manager.
3. **One file name has no year.** `Zhang et al. - Autoformalization in the Wild...pdf` is from the EMNLP 2025 proceedings. The PDF does not say whether an earlier preprint exists, so `year_first_version` is based on the proceedings only. Please check this yourself, because E5 depends on the *first* version.
4. **Output format.** The instructions ask for "a single JSON object and nothing else" per paper, and you asked for a markdown file. So each paper gets one fenced JSON block, with nothing else inside the block. All ten blocks parse as valid JSON.
5. **Batch 2 (papers 4–6).** These were extracted after `papers/` was updated with three new PDFs; papers 1–3 are no longer in that folder. Two more file names lack a year (`Murphy et al. - ...`, `Li et al. - ...`); both are 2024 according to the PDFs.
6. **Shared authors (useful for clustering).** Papers 3 and 4 share first author Lan Zhang and the Freitas group; Paper 3 builds on Paper 4. Papers 5 and 6 share co-author Zhaoyu Li.
7. **Batch 3 (papers 7–10).** These were extracted after `papers/` was replaced with four new PDFs with short file names (`af_mizar.pdf`, `formal_align.pdf`, `fgeo-parser.pdf`, `dont_trust_verify.pdf`). Papers 1–6 are no longer in the folder. Things to check for E5: Paper 7 is from **2020** (pre-LLM), so it is the most likely to fall outside your range. Paper 9 was published online in Dec 2024 but is cited as 2025.
8. **Cross-references in batch 3.** Paper 10 cites Paper 7, and Paper 9 cites Paper 5 (LeanEuclid). Paper 8 evaluates on FormL4, a benchmark by its own first author. Paper 9's dataset, formal system, solver and strongest baseline all come from the same group.
9. **Scope decisions you may want to revisit.** Paper 8 is an *evaluator* of autoformalization output, not a generator. Paper 10 uses autoformalization as a means to verify answers. Paper 9 targets a domain-specific geometry language from text plus diagrams. I marked all three "include", explain why in each `eligibility.justification`, and give a reason you might choose "borderline" instead.

## Summary (quick overview; the JSON is authoritative)

| # | Paper | Decision | Paper type | Target | Evaluation |
|---|---|---|---|---|---|
| 1 | Doan & Nguyen 2025, AutoForm4Lean (ICSE-NIER) | include | method+resource (inferred) | Lean (version not stated; Lean 4 inferred) | syntactic + LLM-judge + human (authors), on **10 problems** |
| 2 | Gulati et al. 2024, Lean4 autoformalization benchmark (ICLR Tiny Paper) | include | resource | Lean 4 | **human correction-effort score only**, with **no compile check** |
| 3 | Zhang, Valentino & Freitas 2025, Definitions in the wild (EMNLP) | include | method+resource | Isabelle/HOL (+ Lean 4 secondary) | **syntactic only** in quantitative results; semantics only qualitative |
| 4 | Zhang, Quan & Freitas 2024, Consistent autoformalization for libraries (EMNLP) | include | method+resource | **Isabelle/ZF** (Other) | syntactic + reference similarity (BLEU/ChrF/RUBY/CodeBERTScore); **no human or equivalence check** |
| 5 | Murphy et al. 2024, Autoformalizing Euclidean Geometry (ICML) | include | method+resource (authors: "benchmark") | Lean 4 (custom system E) | SMT equivalence (E3) + small human validation + Lean proof checking + manual repair |
| 6 | Li et al. 2024, Symbolic equivalence & semantic consistency (NeurIPS) | include | method | Isabelle/HOL | human labels (MATH) + ATP equivalence with oracle (miniF2F) |
| 7 | Wang, Brown, Kaliszyk & Urban 2020, NMT for Mizar (CPP '20) | include (**E5 risk: 2020**) | method+resource (inferred) | **Mizar** (Other) | **BLEU / perplexity / edit distance only**; no compile or human check |
| 8 | Lu et al. 2024, FormalAlign (arXiv preprint, not peer-reviewed) | include (evaluator, not generator) | method+resource (inferred) | Lean 4 | meta-evaluation vs **synthetic** misalignment labels + 80-item human comparison |
| 9 | Zhu et al. 2024/25, FGeo-Parser (Symmetry, MDPI) | include (domain-specific target) | method+resource | **FormalGeo CDL** (Other) | reference match (BLEU-4, match/perfect accuracy) + downstream solving |
| 10 | Zhou et al. 2024, Don't Trust: Verify (ICLR) | include (autoformalization as verifier) | method | Isabelle/HOL | **downstream only** (solve rate); formalization quality never measured directly |

---

## Paper 1 — Doan & Nguyen (2025), *AI-Assisted Autoformalization of Combinatorics Problems in Proof Assistants*

```json
{
  "bibliographic": {
    "title": {"value": "AI-Assisted Autoformalization of Combinatorics Problems in Proof Assistants", "basis": "stated", "evidence": "AI-Assisted Autoformalization of Combinatorics Problems in Proof Assistants", "location": "Title, p.1", "confidence": "high", "justification": ""},
    "authors": {"value": ["Long Doan", "ThanhVu Nguyen"], "basis": "stated", "evidence": "Long Doan ... ThanhVu Nguyen, Department of Computer Science, George Mason University", "location": "Author block, p.1", "confidence": "high", "justification": ""},
    "year_first_version": {"value": 2025, "basis": "inferred", "evidence": "2025 IEEE/ACM 47th International Conference on Software Engineering: New Ideas and Emerging Results (ICSE-NIER)", "location": "Header/footer, p.1", "confidence": "medium", "justification": "Only the 2025 proceedings version is visible in the PDF. Any earlier preprint is not reported, so first-version year = proceedings year."},
    "venue": {"value": "ICSE-NIER 2025 (2025 IEEE/ACM 47th International Conference on Software Engineering: New Ideas and Emerging Results)", "basis": "stated", "evidence": "2025 IEEE/ACM 47th International Conference on Software Engineering: New Ideas and Emerging Results (ICSE-NIER)", "location": "Header/footer, p.1", "confidence": "high", "justification": ""},
    "venue_type": {"value": "conference (new-ideas / short-paper track)", "basis": "inferred", "evidence": "In this NIER paper, we propose a new system, AutoForm4Lean", "location": "Sec. I, p.1", "confidence": "high", "justification": "NIER is a track of the ICSE conference for short new-ideas papers."},
    "peer_review_status": {"value": "peer-reviewed", "basis": "inferred", "evidence": "We thank the anonymous reviewers for their helpful comments.", "location": "Acknowledgment, p.4", "confidence": "high", "justification": "Published in IEEE ICSE-NIER proceedings, and the authors thank anonymous reviewers."},
    "arxiv_id": {"value": "not reported", "basis": "stated", "evidence": "", "location": "", "confidence": "high", "justification": "No arXiv identifier appears in the PDF."},
    "doi": {"value": "10.1109/ICSE-NIER66352.2025.00006", "basis": "stated", "evidence": "DOI 10.1109/ICSE-NIER66352.2025.00006", "location": "Footer, p.1", "confidence": "high", "justification": ""}
  },
  "eligibility": {
    "decision": "include",
    "exclusion_codes": [],
    "reason": "Presents an LLM-based system that translates informal (English) combinatorics problems into Lean statements, with a small evaluation. English. E5 cannot be checked because the date range in instructions.md is still a placeholder; the 2025 publication is assumed to be in range.",
    "basis": "stated",
    "evidence": "We introduce AutoForm4Lean, a system designed to leverage LLMs to aid in formalizing combinatorics problems for LEAN.",
    "location": "Abstract, p.1",
    "confidence": "high",
    "justification": ""
  },
  "paper_type": {
    "value": "method+resource",
    "basis": "inferred",
    "evidence": "this project seeks to provide a comprehensive collection of formalized combinatorics problems ... in the end, we obtain a dataset of 100 combinatorics problems.",
    "location": "Abstract p.1; Sec. IV p.4",
    "confidence": "medium",
    "justification": "Main contribution is a method (AutoForm4Lean). It also includes a dataset-construction pipeline and a 100-problem dataset, but that dataset is unnamed, unreleased and described as preliminary. Labelling it plain 'method' would also be defensible."
  },
  "ai_strategy": {
    "value": ["prompting", "fixed-pipeline-with-feedback", "Other: LLM-generated synthetic problems filtered by an LLM-synthesized Python counterexample falsifier (dataset side, not translation side)"],
    "basis": "inferred",
    "evidence": "AutoForm4Lean uses LLM to analyze the error message from LEAN and synthesize a repaired candidate ... The loop terminates when either the queue is empty or AutoForm4Lean reaches a maximum number of iterations.",
    "location": "Sec. III-C(a), pp.3-4",
    "confidence": "medium",
    "justification": "The authors fix the control flow: a queue of candidates goes compile → LLM repair → re-queue until the queue is empty or a maximum iteration count is reached. That makes it fixed-pipeline-with-feedback, not agentic: the LLM never chooses actions or tools. The best variant adds few-shot in-context examples ('iterative + ICL'), i.e. prompting. Fine-tuning is NOT listed: Sec. IV says the dataset 'is then used to train the underlying LLMs', but the experiments compare only oversampling, iterative and ICL, and the authors say training a specialized LLM is something for the future (see reviewer_flags). Several LLM roles exist (generator, falsifier, formalizer, verifier), but they run as sequential pipeline stages rather than interacting agents, so multi-agent is not listed. The LLM-critic filter is recorded under feedback_signals."
  },
  "models_used": {
    "value": [
      {"name": "GPT-4o", "weights": "closed", "size": "not reported", "role": "Baseline in the motivating example only (64 candidates, 3 compile)"},
      {"name": "LLM used inside AutoForm4Lean (formalizer, repairer, verifier, problem generator, falsifier)", "weights": "not reported", "size": "not reported", "role": "Model name not stated; Fig. 2 uses an OpenAI-style logo for each LLM component"}
    ],
    "basis": "stated",
    "evidence": "we apply the latest LLM GPT-4o [26] from OpenAI (the maker of ChatGPT) to our counting example and ask it to candidate statements in LEAN.",
    "location": "Sec. II-A, p.2; Fig. 2, p.3",
    "confidence": "low",
    "justification": "The only model named is GPT-4o, and only for the motivating baseline. The paper never says which LLM AutoForm4Lean uses in Table I. Treating the Fig. 2 logos as OpenAI models would be an inference, so it is not recorded as a value."
  },
  "feedback_signals": {
    "value": ["compiler/type-checker errors", "LLM critic/judge"],
    "basis": "stated",
    "evidence": "If errors exist, AutoForm4Lean uses LEAN feedback to help LLM improve its synthesis process. ... AutoForm4Lean includes an LLM-based checker to determine and filter incorrect candidates.",
    "location": "Sec. II-A and II-B, p.2",
    "confidence": "high",
    "justification": "Lean error messages drive the repair loop. An LLM checker filters candidates on type correctness, completeness, faithfulness and logical correctness (Sec. III-C(b), p.4). The Python counterexample falsifier checks the generated informal problems, not the formalizations, so it is not a feedback signal for translation."
  },
  "context_handling": {
    "value": "none (each problem formalized in isolation; helper definitions are generated inline within each formalization; no premise retrieval or library-context mechanism described)",
    "basis": "inferred",
    "evidence": "Completeness: Are helper definitions (e.g., functions, abbreviations, constructions) properly formalized (with proofs where applicable)?",
    "location": "Sec. III-C(b), p.4; Fig. 1, p.3",
    "confidence": "medium",
    "justification": "No mechanism for retrieving Mathlib premises or managing cross-problem dependencies is described. Auxiliary definitions such as valid_subset_general are produced inside the candidate formalization."
  },
  "formalized_object": {
    "value": ["theorem/lemma statement", "definition"],
    "basis": "inferred",
    "evidence": "translate the combinatorial statement on the number of subsets fitting a criterion (left-hand side) to a proper LEAN statement.",
    "location": "Sec. II, p.2",
    "confidence": "medium",
    "justification": "The target is the theorem statement. 'definition' is included because candidates also define helper functions (e.g., valid_subset_general) that the verifier checks. Proofs are future work."
  },
  "scope": {
    "value": "set of independent problems",
    "basis": "inferred",
    "evidence": "we collect 10 combinatorics problems from math textbooks and contest forum",
    "location": "Sec. IV, p.4",
    "confidence": "high",
    "justification": "Each problem is formalized separately, with no dependency between items."
  },
  "input_domain": {
    "value": "mixed",
    "basis": "inferred",
    "evidence": "we collect 10 combinatorics problems from math textbooks and contest forum",
    "location": "Sec. IV and footnote 1 (artofproblemsolving.com), p.4",
    "confidence": "medium",
    "justification": "Seeds come from textbooks and a competition forum (AoPS). Everything is combinatorics, and seeds are rewritten into abstract 'prove that there are f(n,m,k) ways...' problems (Sec. III-A)."
  },
  "input_format": {
    "value": "natural language",
    "basis": "stated",
    "evidence": "we give the LLM existing combinatoric problems (the informal \"English\" problems) as seeds",
    "location": "Sec. III, p.2",
    "confidence": "high",
    "justification": ""
  },
  "target_formal_system": {
    "value": ["Lean 4"],
    "basis": "inferred",
    "evidence": "Fig. 1 candidates use Finset.range, Nat.choose, Finset.sum; ref [21] cites https://leanprover-community.github.io/mathlib4_docs/",
    "location": "Fig. 1, p.3; Ref. [21], p.5",
    "confidence": "medium",
    "justification": "The paper says only 'LEAN' and never gives a version. Lean 4 is inferred from the Mathlib-4 naming in Fig. 1 and the mathlib4 documentation reference."
  },
  "libraries_used": {
    "value": "Mathlib (implicit)",
    "basis": "inferred",
    "evidence": "We will contribute our results to the LEAN community, e.g., to enrich its mathlib library with formalized combinatorics concepts and theorems.",
    "location": "Sec. I-II, pp.1-2; Fig. 1, p.3",
    "confidence": "low",
    "justification": "Mathlib is discussed and Fig. 1 uses Mathlib identifiers, but the paper never says which imports or library version the pipeline compiles against."
  },
  "datasets_benchmarks": {
    "value": [
      {"name": "AutoForm4Lean synthetic combinatorics dataset (unnamed, 100 problems generated from 10 seeds)", "status": "introduced by this paper"},
      {"name": "10 seed combinatorics problems from textbooks and AoPS forum (evaluation set, apparently)", "status": "introduced by this paper (collected, unnamed)"},
      {"name": "MMA", "status": "existing (discussed only, not used)"},
      {"name": "Lean Workbook", "status": "existing (discussed only, not used)"}
    ],
    "basis": "stated",
    "evidence": "About 40% of the generated problems were falsified, and in the end, we obtain a dataset of 100 combinatorics problems.",
    "location": "Sec. III p.2; Sec. IV p.4",
    "confidence": "medium",
    "justification": "The paper does not say clearly which 10 problems make up the Table I test set. It may be the 10 seeds. See reviewer_flags."
  },
  "evaluation_types": {
    "value": ["syntactic", "semantic-automatic", "semantic-human"],
    "basis": "stated",
    "evidence": "# succ. comp meaning successfully compiled by LEAN (i.e., syntactically correct) and correct (LLM) and correct (human) indicating the number of correct formalizations",
    "location": "Sec. IV and Table I, p.4",
    "confidence": "high",
    "justification": "Not syntactic-only. The semantic-automatic check is an LLM judge. The human judges are the authors themselves ('a human evaluator (us)')."
  },
  "metrics": {
    "value": ["number successfully compiled (out of 10)", "number correct as judged by LLM verifier (out of 10)", "number correct as judged by human (out of 10)"],
    "basis": "stated",
    "evidence": "# suc. comp. | # correct (LLM) | # correct (human)",
    "location": "Table I, p.4",
    "confidence": "high",
    "justification": ""
  },
  "headline_results": {
    "value": "On 10 combinatorics problems: Iterative+ICL 10/10 compile, 7/10 correct (LLM), 8/10 correct (human); Iterative 9/10, 6/10, 6/10; Oversampling (64 candidates, no repair) 7/10, 6/10, 6/10. Motivating example: GPT-4o produced 3/64 compiling candidates.",
    "basis": "stated",
    "evidence": "the iterative + ICL approach outperforms the other two, with 10/10 formalizations successfully compiled and 8/10 formalizations considered correct.",
    "location": "Table I and Sec. IV, p.4; Sec. II-A, p.2",
    "confidence": "high",
    "justification": ""
  },
  "human_in_the_loop": {
    "value": "human only in evaluation",
    "basis": "inferred",
    "evidence": "the number of correct formalizations as judged by the LLM-based verifier and a human evaluator (us).",
    "location": "Sec. IV, p.4",
    "confidence": "medium",
    "justification": "Generation is automatic and the authors act as human judges. The ICL examples are added 'to manually guide the LLM's behaviors', which suggests manual choice of demonstrations. That is prompt design, not interaction during generation."
  },
  "research_type": {
    "value": "solution proposal",
    "basis": "inferred",
    "evidence": "In this NIER paper, we propose a new system, AutoForm4Lean ... preliminary results show that AutoForm4Lean can generate correct formalizations",
    "location": "Sec. I, p.1",
    "confidence": "medium",
    "justification": "A new-ideas paper with a prototype and a preliminary evaluation on 10 problems, which is short of a full validation. 'Validation research' is also defensible because there is a lab comparison of three variants."
  },
  "research_method": {
    "value": "controlled experiment/benchmark evaluation",
    "basis": "inferred",
    "evidence": "In this preliminary study, we compare three approaches: (i) oversampling ... (ii) iterative ... (iii) iterative + in-context learning (ICL)",
    "location": "Sec. IV, p.4",
    "confidence": "medium",
    "justification": "A small controlled comparison of three configurations on one 10-item set, alongside prototyping. Given the scale, 'prototyping' would also be a reasonable label."
  },
  "quality_checklist": {
    "q1_method_clearly_described": {"value": "partial", "basis": "inferred", "evidence": "AutoForm4Lean first generates a list of n candidates formalizations and puts them in a queue.", "location": "Sec. III-C, p.3", "confidence": "medium", "justification": "The pipeline is described at a high level. Missing: the LLM used, prompts, maximum iteration count, number of ICL examples, how a single output per problem is chosen from many candidates, and whether any training happened."},
    "q2_empirical_evidence": {"value": "yes", "basis": "stated", "evidence": "Tab. I PRELIMINARY RESULTS.", "location": "Table I, p.4", "confidence": "high", "justification": "Yes, but very small: 10 problems and no statistics."},
    "q3_peer_review_status_identifiable": {"value": "yes", "basis": "stated", "evidence": "2025 IEEE/ACM 47th International Conference on Software Engineering: New Ideas and Emerging Results (ICSE-NIER)", "location": "p.1", "confidence": "high", "justification": ""}
  },
  "artifacts_released": {
    "value": {"code": "not released", "data": "not released", "models": "not released"},
    "basis": "stated",
    "evidence": "We will contribute our results to the LEAN community, e.g., to enrich its mathlib library",
    "location": "Sec. I-II, pp.1-2",
    "confidence": "high",
    "justification": "No URLs to code, data or models. The release is only stated as an intention."
  },
  "stated_limitations": {
    "value": ["No dedicated limitations section", "The dataset is 'tiny' (100 problems)", "Lean error messages can be ambiguous and cryptic (e.g., meta-variables like ?m.4640)", "LLM hallucination can produce meaningless or incorrect generated problems, which is why the falsifier exists", "Benefits of ICL may diminish as the dataset grows"],
    "basis": "stated",
    "evidence": "We note that error messages from LEAN can be ambiguous and difficult to debug.",
    "location": "Sec. III-B p.3; Sec. III-C p.4; Sec. IV p.4",
    "confidence": "medium",
    "justification": "Collected from scattered remarks, since there is no limitations section."
  },
  "stated_future_work": {
    "value": ["Generate a larger, more diverse combinatorics dataset", "Train a specialized LLM for combinatorics autoformalization", "Synthesize full Lean proofs for combinatorics problems", "Contribute formalized combinatorics to Mathlib"],
    "basis": "stated",
    "evidence": "we next plan to use the generated dataset and ideas here to synthesize the full proof steps in LEAN for combinatorics problems",
    "location": "Sec. V, p.4",
    "confidence": "high",
    "justification": ""
  },
  "document_level_relevance": {
    "value": "Minimal. Problems are formalized independently. The only related point is the observation that Mathlib lacks core combinatorics concepts (generating functions, recurrence relations), so formalizations must invent helper definitions inline. This is a library-coverage issue that matters when formalizing longer combinatorics texts.",
    "basis": "inferred",
    "evidence": "its collection of theorems and lemmas in combinatorics is underdeveloped and misses major combinatorics concepts including generating functions and recurrence relations.",
    "location": "Sec. I, p.1",
    "confidence": "medium",
    "justification": "The paper does not address document-level formalization itself; this relevance is my interpretation."
  },
  "candidate_keywords": {
    "value": ["combinatorics", "Lean", "compiler-feedback repair loop", "iterative bug-fixing", "LLM-as-judge verification", "in-context learning", "synthetic data generation", "counterexample-based falsification", "software-engineering techniques for autoformalization"],
    "basis": "inferred",
    "evidence": "By combining LLMs with techniques from software engineering and formal methods such as validation and synthesis",
    "location": "Abstract, p.1",
    "confidence": "high",
    "justification": "Keywords chosen to describe the approach."
  },
  "reviewer_flags": [
    {"flag": "CONTRADICTION about training: Sec. IV says the generated dataset 'is then used to train the underlying LLMs for autoformalization and correctness checking', yet the compared methods are only oversampling, iterative and iterative+ICL, and the authors later say 'training a specialized LLM is likely to become a more effective strategy' (future tense). Sec. III-C also says 'we use it to train LLMs'. It is unclear whether any weight update happened. I did not code fine-tuning.", "location": "Sec. III-C p.3; Sec. IV p.4"},
    {"flag": "Abstract/conclusion claim that the system works 'more effectively than the current state-of-the-art LLMs' / 'compared to the state-of-the-art'. Evidence: one motivating example with GPT-4o (3/64 compile) and an internal oversampling baseline. No existing autoformalization system or public benchmark is compared.", "location": "Abstract p.1; Sec. II-A p.2; Sec. V p.4"},
    {"flag": "Very small evaluation: 10 problems, one run, no variance. Differences between variants are 1–3 problems.", "location": "Table I, p.4"},
    {"flag": "Possible test/demonstration leakage: the ICL examples come from 'our dataset', which was generated from the same 10 seed problems that apparently form the test set. The test set's identity and its separation from the ICL pool are not described.", "location": "Sec. IV, p.4"},
    {"flag": "The human evaluators are the authors ('a human evaluator (us)'). No blinding, no inter-rater agreement, no evaluation criteria beyond the LLM checker's four criteria.", "location": "Sec. IV, p.4"},
    {"flag": "Unequal compute budgets: oversampling draws 64 candidates and the iterative variant starts from 5 plus repairs. The paper does not say how one per-problem outcome is derived from many candidates (any-compiles? first?) or how the candidate judged for correctness is selected.", "location": "Sec. IV, p.4"},
    {"flag": "The LLM behind AutoForm4Lean is never named, and prompts, maximum iterations and decoding settings are not reported. Reproducibility is low.", "location": "Whole paper"},
    {"flag": "Loose use of 'correct': Sec. II-A says the prototype produced '2 correct LEAN statements', but Sec. II-B then says only one of the two is semantically correct. Sec. IV also uses 'generate formalizations (problem generation)' for generating informal problems.", "location": "Sec. II-A/II-B p.2; Sec. IV p.4"},
    {"flag": "Lean version not stated; 'Lean 4' is inferred from Fig. 1 identifiers and the mathlib4 docs reference.", "location": "Fig. 1 p.3; Ref [21] p.5"},
    {"flag": "Categorization difficulty: paper_type (method vs method+resource) and research_type (solution proposal vs validation research) are both borderline for a NIER paper with preliminary results.", "location": "—"}
  ]
}
```

---

## Paper 2 — Gulati et al. (2024), *An Evaluation Benchmark for Autoformalization in Lean4*

> ⚠️ The file is named "Klein et al. - 2018", but the paper is by Gulati et al., 2024. See batch note 2.

```json
{
  "bibliographic": {
    "title": {"value": "An Evaluation Benchmark for Autoformalization in Lean4", "basis": "stated", "evidence": "AN EVALUATION BENCHMARK FOR AUTOFORMALIZATION IN LEAN4", "location": "Title, p.1", "confidence": "high", "justification": ""},
    "authors": {"value": ["Aryan Gulati", "Devanshu Ladsaria", "Shubhra Mishra", "Jasdeep Sidhu", "Brando Miranda"], "basis": "stated", "evidence": "Aryan Gulati*, Devanshu Ladsaria*, Shubhra Mishra*, Jasdeep Sidhu*, Brando Miranda", "location": "Author block, p.1", "confidence": "high", "justification": "Stanford University. The file name 'Klein et al. - 2018' is wrong; Klein et al. (2018) is a cited reference."},
    "year_first_version": {"value": 2024, "basis": "stated", "evidence": "Published as a Tiny Paper at ICLR 2024 ... arXiv:2406.06555v1 [cs.LG] 1 Jun 2024", "location": "Header and arXiv stamp, p.1", "confidence": "high", "justification": ""},
    "venue": {"value": "ICLR 2024 Tiny Papers Track", "basis": "stated", "evidence": "Published as a Tiny Paper at ICLR 2024", "location": "Header, p.1; URM statement, p.3", "confidence": "high", "justification": ""},
    "venue_type": {"value": "conference (tiny-paper track)", "basis": "inferred", "evidence": "We acknowledge that all the authors of this work meets the URM criteria of ICLR 2024 Tiny Papers Track.", "location": "URM Statement, p.3", "confidence": "high", "justification": "Tiny Papers is a short-paper track of ICLR."},
    "peer_review_status": {"value": "peer-reviewed (short-paper track)", "basis": "inferred", "evidence": "Published as a Tiny Paper at ICLR 2024", "location": "Header, p.1", "confidence": "medium", "justification": "'Published at ICLR' implies acceptance after review. The PDF does not describe the review process for this track."},
    "arxiv_id": {"value": "2406.06555v1", "basis": "stated", "evidence": "arXiv:2406.06555v1 [cs.LG] 1 Jun 2024", "location": "Margin stamp, p.1", "confidence": "high", "justification": ""},
    "doi": {"value": "not reported", "basis": "stated", "evidence": "", "location": "", "confidence": "high", "justification": "No DOI in the PDF."}
  },
  "eligibility": {
    "decision": "include",
    "exclusion_codes": [],
    "reason": "Introduces a benchmark of informal→Lean 4 statement pairs and evaluates LLM autoformalization on it. English. E5 cannot be checked because of the placeholder date range; 2024 is assumed to be in range.",
    "basis": "stated",
    "evidence": "This paper introduces a novel evaluation benchmark designed for Lean4, applying it to test the abilities of state-of-the-art LLMs",
    "location": "Abstract, p.1",
    "confidence": "high",
    "justification": ""
  },
  "paper_type": {
    "value": "resource",
    "basis": "inferred",
    "evidence": "we propose a benchmark of 101 pairs of mathematical formal-informal statements across 17 different topics in math. Then, we manually evaluated three different state of the art LLMs",
    "location": "Sec. 1 (Contribution), p.1",
    "confidence": "high",
    "justification": "No new method: it introduces a benchmark and evaluates existing LLMs on it. 'evaluation-only' is the closest alternative, but the benchmark is the main contribution."
  },
  "ai_strategy": {
    "value": ["prompting"],
    "basis": "stated",
    "evidence": "We employed a zero-shot prompting approach with three advanced LLMs: GPT-3.5, GPT-4, and Gemini Pro.",
    "location": "Sec. 2, p.2",
    "confidence": "high",
    "justification": "Single-shot zero-shot generation with no feedback loop, so neither fixed-pipeline nor agentic applies."
  },
  "models_used": {
    "value": [
      {"name": "GPT-3.5 (gpt_3.5_turbo per Appendix C output keys)", "weights": "closed", "size": "not reported"},
      {"name": "GPT-4", "weights": "closed", "size": "not reported"},
      {"name": "Gemini Pro (labelled 'Bard (Gemini)' in Fig. 1)", "weights": "closed", "size": "not reported"}
    ],
    "basis": "stated",
    "evidence": "test the abilities of state-of-the-art LLMs, including GPT-3.5, GPT-4, and Gemini Pro.",
    "location": "Abstract p.1; Fig. 1 legend p.2; Appendix C p.4",
    "confidence": "high",
    "justification": "'Closed weights' rests on the model names, since the paper does not discuss weights. Model versions, dates and decoding settings are not reported."
  },
  "feedback_signals": {
    "value": ["none"],
    "basis": "inferred",
    "evidence": "This approach involved presenting each model with natural language statements from our dataset and analyzing the formalized outputs they generated",
    "location": "Sec. 2, p.2",
    "confidence": "high",
    "justification": "One-pass zero-shot generation; no compiler, judge or refinement step."
  },
  "context_handling": {
    "value": "none",
    "basis": "inferred",
    "evidence": "\"I am providing you with a mathematical statement in natural language. I want you to formalize it in the Lean4 language. \\n\" + natural_language_statement",
    "location": "Appendix C (prompt), p.3",
    "confidence": "high",
    "justification": "The prompt contains only the NL statement; no Mathlib premises, imports or definitions are provided, even though the ground truths are Mathlib theorems that depend on Mathlib definitions."
  },
  "formalized_object": {
    "value": ["theorem/lemma statement"],
    "basis": "stated",
    "evidence": "we selected a dataset of 101 theorem statements from mathlib4",
    "location": "Sec. 2, pp.1-2",
    "confidence": "medium",
    "justification": "The target is theorem statements. Model outputs (and some ground truths, e.g., id 8) also contain proofs and ad-hoc definitions, and the paper does not say whether those parts were scored."
  },
  "scope": {
    "value": "set of independent problems",
    "basis": "inferred",
    "evidence": "a benchmark of 101 pairs of mathematical formal-informal statements across 17 different topics",
    "location": "Sec. 1, p.1",
    "confidence": "high",
    "justification": "Each statement is formalized on its own."
  },
  "input_domain": {
    "value": "mixed",
    "basis": "inferred",
    "evidence": "Algebra 9 / Analysis 8 / Category Theory 6 / ... / Model Theory 6 / Rep. Theory 3 / Set Theory 5 / Topology 5",
    "location": "Appendix B, Table 1, p.3",
    "confidence": "medium",
    "justification": "Library theorems from mathlib4 across 17 topics, from elementary (e.g., Hamming distance of an element to itself is 0) to graduate-level (category theory, model theory, representation theory). Could also be coded 'Other: Mathlib library theorems'."
  },
  "input_format": {
    "value": "natural language",
    "basis": "stated",
    "evidence": "The dataset includes formal statements, their corresponding natural language informalizations, and the specific mathematical topic.",
    "location": "Sec. 2, p.2",
    "confidence": "high",
    "justification": "How the informal statements were produced (by hand, from docstrings, by an LLM) is not reported."
  },
  "target_formal_system": {
    "value": ["Lean 4"],
    "basis": "stated",
    "evidence": "This paper introduces a novel evaluation benchmark designed for Lean4",
    "location": "Abstract, p.1",
    "confidence": "high",
    "justification": ""
  },
  "libraries_used": {
    "value": "Mathlib (mathlib4) as the source of ground-truth statements; not provided to the models",
    "basis": "stated",
    "evidence": "we selected a dataset of 101 theorem statements from mathlib4, a comprehensive library of mathematical theorems formulated in Lean4.",
    "location": "Sec. 2, pp.1-2",
    "confidence": "high",
    "justification": ""
  },
  "datasets_benchmarks": {
    "value": [
      {"name": "Lean4 autoformalization benchmark (unnamed; 101 NL–Lean 4 pairs, 17 topics, hosted on HuggingFace)", "status": "introduced by this paper"},
      {"name": "mathlib4", "status": "existing (source of formal statements)"},
      {"name": "miniF2F", "status": "existing (mentioned only, not used)"},
      {"name": "ProofNet", "status": "existing (mentioned only, not used)"}
    ],
    "basis": "stated",
    "evidence": "The evaluation benchmark can be accessed via HuggingFace here.",
    "location": "Sec. 1 p.1; Appendix A p.3; References p.3",
    "confidence": "high",
    "justification": ""
  },
  "evaluation_types": {
    "value": ["semantic-human"],
    "basis": "stated",
    "evidence": "we evaluate autoformalizations on a 0-4 scale based on correction effort, as proposed in (Jiang et al., 2023).",
    "location": "Sec. 1, p.1; Sec. 2, p.2",
    "confidence": "high",
    "justification": "ONLY human judgment. There is no syntactic (compile/type-check) evaluation and no automatic metric. The authors reject perplexity/string matching."
  },
  "metrics": {
    "value": ["correction effort score 0–4 (0 = flawless, 4 = as much effort as formalizing from scratch)", "average correction effort per model", "distribution of correction-effort scores per model", "average correction effort per topic"],
    "basis": "stated",
    "evidence": "a score of 0 indicates a flawless autoformalization, while a score of 4 signifies an output requiring as much correction effort as formalizing a statement from scratch.",
    "location": "Sec. 2 p.2; Fig. 1 p.2; Appendix D p.6",
    "confidence": "high",
    "justification": ""
  },
  "headline_results": {
    "value": "On the 101-statement benchmark (lower is better): average correction effort 2.238 for GPT-3.5 and GPT-4, 2.248 for Gemini Pro. All models did best on Information Theory and Logic and worst on category and model theory.",
    "basis": "stated",
    "evidence": "the correction efforts for autoformalizations were similar among GPT-3.5 and GPT-4, averaging 2.238. Gemini Pro showed a slightly higher average effort of 2.248.",
    "location": "Sec. 2, p.2; Fig. 1, p.2",
    "confidence": "medium",
    "justification": "'Averaging 2.238' could mean each model or the two combined. My approximate reading of the Appendix D histograms gives about 2.24 for each of GPT-3.5 and GPT-4 separately."
  },
  "human_in_the_loop": {
    "value": "human only in evaluation",
    "basis": "stated",
    "evidence": "we manually evaluated three different state of the art LLMs (GPT-3.5, GPT-4, and Gemini Pro) on the benchmark.",
    "location": "Sec. 1, p.1",
    "confidence": "high",
    "justification": ""
  },
  "research_type": {
    "value": "validation research",
    "basis": "inferred",
    "evidence": "applying it to test the abilities of state-of-the-art LLMs",
    "location": "Abstract, p.1",
    "confidence": "medium",
    "justification": "Existing LLMs are evaluated in a lab/benchmark setting, not in real-world use. The scheme defines validation research as for *novel* techniques, so it fits imperfectly; the new artifact is the benchmark."
  },
  "research_method": {
    "value": "controlled experiment/benchmark evaluation",
    "basis": "inferred",
    "evidence": "To assess the autoformalization capabilities of contemporary LLMs, we selected a dataset of 101 theorem statements from mathlib4",
    "location": "Sec. 2, p.1",
    "confidence": "high",
    "justification": "Benchmark evaluation of three models under one prompt."
  },
  "quality_checklist": {
    "q1_method_clearly_described": {"value": "partial", "basis": "inferred", "evidence": "We also streamlined the evaluation process by trimming outputs to only include formal Lean statements.", "location": "Sec. 2, p.2", "confidence": "medium", "justification": "The prompt and scoring scale are given. Not reported: how statements were selected from mathlib4, how the informalizations were written, how many graders there were and whether they agreed, model versions and dates, decoding settings, and how 'trimming' was done."},
    "q2_empirical_evidence": {"value": "yes", "basis": "stated", "evidence": "GRAPHING THE CORRECTION EFFORT FOR SEPARATE MODELS", "location": "Fig. 1 p.2; Appendix D p.6", "confidence": "high", "justification": "Yes, but small: 3 to 9 items per topic, one grading pass, and no statistics."},
    "q3_peer_review_status_identifiable": {"value": "yes", "basis": "stated", "evidence": "Published as a Tiny Paper at ICLR 2024", "location": "Header, p.1", "confidence": "high", "justification": ""}
  },
  "artifacts_released": {
    "value": {"code": "not released", "data": "benchmark released on HuggingFace (the URL is only a hyperlink, 'HuggingFace' / 'here', and does not appear as text in the PDF)", "models": "not applicable"},
    "basis": "stated",
    "evidence": "Benchmark Page: HuggingFace",
    "location": "Abstract p.1; Appendix A p.3",
    "confidence": "medium",
    "justification": "Get the URL from the hyperlink in the PDF; I could not read it from the text."
  },
  "stated_limitations": {
    "value": ["No dedicated limitations section", "Statements are not labelled by difficulty, so problem difficulty and autoformalization difficulty may be confounded", "LLMs still fall short of accurate autoformalization (a finding about LLMs, not about the study)"],
    "basis": "stated",
    "evidence": "To improve our dataset, we could label the difficulty of each problem statement to correct for correlation between problem- and autoformalization-difficulty.",
    "location": "Sec. 2, p.2",
    "confidence": "medium",
    "justification": "Collected from the discussion, since there is no limitations section."
  },
  "stated_future_work": {
    "value": ["Label difficulty of each benchmark statement", "Investigate subject-dependence of LLM autoformalization performance", "Use Lean 4 as a testing ground to improve LLM autoformalization and automated theorem proving"],
    "basis": "stated",
    "evidence": "The overall variance suggests that the LLMs' performance is influenced by the subject matter of the theorem, pointing to potential avenues for future research.",
    "location": "Sec. 2 and Sec. 3, p.2",
    "confidence": "medium",
    "justification": ""
  },
  "document_level_relevance": {
    "value": "Limited but non-zero. The benchmark includes graduate/research-level library theorems (category, model, representation theory) whose statements depend on many Mathlib definitions. Without library context, models invent definitions from scratch: GPT-4 builds Category/Functor structures itself and claims Lean 4 lacks category theory. This illustrates how much dependency/library grounding matters, though the paper does not study it.",
    "basis": "inferred",
    "evidence": "Unfortunately, Lean4's standard library does not currently support category theory to the extent required to formalize this statement.",
    "location": "Appendix C, problem 99 GPT-4 output, p.5",
    "confidence": "medium",
    "justification": "This is my interpretation of the example outputs; the paper does not discuss dependencies."
  },
  "candidate_keywords": {
    "value": ["benchmark", "Lean 4", "Mathlib", "zero-shot prompting", "human evaluation", "correction effort", "topic-wise analysis", "closed LLMs"],
    "basis": "inferred",
    "evidence": "we split the statements into math topics, which lets our evaluation extend beyond an accuracy metric",
    "location": "Sec. 1, p.1",
    "confidence": "high",
    "justification": "Keywords chosen to describe the approach."
  },
  "reviewer_flags": [
    {"flag": "WRONG FILE METADATA: the file name says 'Klein et al. - 2018', but the authors are Gulati et al. and the paper is from 2024 (ICLR 2024 Tiny Paper, arXiv:2406.06555).", "location": "p.1"},
    {"flag": "No syntactic validation: outputs were never compiled. Appendix C outputs that got a score of 1 (e.g., problem 8: 'import data.list.basic', 'begin ... end', 'import data.nat.basic') look like Lean 3 / mathlib3 style, not Lean 4. This interpretation of the code is mine, not the paper's. If correct, 'near perfect' human scores may overstate Lean 4 validity.", "location": "Appendix C, p.4"},
    {"flag": "Internal inconsistency: the text says GPT-4 and Gemini Pro 'surpass GPT-3.5', but the reported averages are identical for GPT-3.5 and GPT-4 (2.238), Gemini Pro is slightly worse (2.248), and GPT-4/Gemini have more score-4 failures. The architecture-based explanations (MoE, multimodality, 'monolithic architecture') are speculative and not tested.", "location": "Sec. 2, p.2"},
    {"flag": "Abstract claims a 'comprehensive analysis' and that LLMs struggle 'particularly in more complex areas'. Per-topic results rest on 3–9 items (e.g., Rep. Theory n=3), one grading pass, no statistics, and no difficulty control (which the authors acknowledge).", "location": "Abstract p.1; Appendix B Table 1 p.3; Fig. 1 p.2"},
    {"flag": "Grading procedure not described: number of graders, whether they were blinded to the model, agreement, and whether proofs and auxiliary definitions in outputs were scored. Grading looks lenient in places, e.g., the problem 8 GPT-3.5 output formalizes Hamming distance on singleton lists [x] [x] and still got a score of 1.", "location": "Sec. 2 p.2; Appendix C p.4"},
    {"flag": "High contamination risk: ground truths are public mathlib4 theorems. The paper itself says Gemini had 'recent training incorporating Lean4 data'.", "location": "Sec. 2, pp.1-2"},
    {"flag": "Origin of the natural-language informalizations is not reported (hand-written? Mathlib docstrings? LLM-generated?). This matters for judging input quality and leakage.", "location": "Sec. 2, p.2"},
    {"flag": "The ambiguous phrase 'similar among GPT-3.5 and GPT-4, averaging 2.238' could mean each or combined. My approximate reading of the Appendix D histograms gives about 2.24 for each separately; please verify.", "location": "Sec. 2 p.2; Appendix D p.6"},
    {"flag": "The benchmark URL is only a hyperlink ('HuggingFace' / 'here'); please extract it from the PDF link annotation.", "location": "p.1; Appendix A p.3"},
    {"flag": "Categorization difficulty: research_type (validation vs evaluation research) for a paper that benchmarks existing models; paper_type resource vs evaluation-only.", "location": "—"}
  ]
}
```

---

## Paper 3 — Zhang, Valentino & Freitas (2025), *Autoformalization in the Wild: Assessing LLMs on Real-World Mathematical Definitions*

```json
{
  "bibliographic": {
    "title": {"value": "Autoformalization in the Wild: Assessing LLMs on Real-World Mathematical Definitions", "basis": "stated", "evidence": "Autoformalization in the Wild: Assessing LLMs on Real-World Mathematical Definitions", "location": "Title, p.1 (proc. p.1720)", "confidence": "high", "justification": ""},
    "authors": {"value": ["Lan Zhang", "Marco Valentino", "André Freitas"], "basis": "stated", "evidence": "Lan Zhang1, Marco Valentino2, André Freitas1,3,4", "location": "Author block, p.1", "confidence": "high", "justification": "Affiliations: University of Manchester; University of Sheffield; Idiap Research Institute; CRUK Manchester Institute."},
    "year_first_version": {"value": 2025, "basis": "inferred", "evidence": "Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing, pages 1720–1738 November 4-9, 2025", "location": "Header/footer, p.1", "confidence": "medium", "justification": "Only the proceedings version is visible and the PDF mentions no earlier preprint. The first-version year may be earlier, so please check (relevant to E5)."},
    "venue": {"value": "EMNLP 2025 (Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing), pp. 1720–1738", "basis": "stated", "evidence": "Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing, pages 1720–1738", "location": "Footer, p.1", "confidence": "high", "justification": ""},
    "venue_type": {"value": "conference", "basis": "stated", "evidence": "Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing", "location": "Footer, p.1", "confidence": "high", "justification": "The PDF does not say whether this is the main conference or Findings; the footer reads as main proceedings."},
    "peer_review_status": {"value": "peer-reviewed", "basis": "inferred", "evidence": "©2025 Association for Computational Linguistics", "location": "Footer, p.1", "confidence": "high", "justification": "Published in ACL-anthology EMNLP proceedings."},
    "arxiv_id": {"value": "not reported", "basis": "stated", "evidence": "", "location": "", "confidence": "high", "justification": "No arXiv identifier for this paper in the PDF."},
    "doi": {"value": "not reported", "basis": "stated", "evidence": "", "location": "", "confidence": "high", "justification": "No DOI in the PDF."}
  },
  "eligibility": {
    "decision": "include",
    "exclusion_codes": [],
    "reason": "Introduces datasets of real-world mathematical definitions and evaluates and improves LLM translation of LaTeX definitions into Isabelle/HOL (and Lean 4). English. E5 cannot be checked because of the placeholder date range.",
    "basis": "stated",
    "evidence": "we investigate the task of autoformalizing real-world mathematical definitions ... analyzing their ability to formalize definitions into Isabelle/HOL.",
    "location": "Abstract, p.1",
    "confidence": "high",
    "justification": ""
  },
  "paper_type": {
    "value": "method+resource",
    "basis": "stated",
    "evidence": "We introduce and release two novel datasets for autoformalization ... We investigate refinement-based strategies ... We explore the role of formal definition grounding",
    "location": "Sec. 1 (contributions), p.2",
    "confidence": "high",
    "justification": "Two new datasets (Def_Wiki, Def_ArXiv) plus proposed interventions: Categorical Refinement, Symbolic Refinement and Formal Definition Grounding."
  },
  "ai_strategy": {
    "value": ["prompting", "fixed-pipeline-with-feedback", "neuro-symbolic", "retrieval-augmented"],
    "basis": "inferred",
    "evidence": "(iii) Detailed: instead of just the binary correctness status, provide LLMs with the details of type, message, and line location of individual errors in the code.",
    "location": "Sec. 3.2, p.6; Sec. 3.3-3.4, pp.7-8; Appendix D, p.14",
    "confidence": "medium",
    "justification": "Prompting: zero-shot generation with greedy decoding. Fixed-pipeline-with-feedback: a fixed generate → Isabelle check → refine step (plain/binary/detailed feedback plus category-specific instructions), usually one round (a second round appears once in Table 10). The authors fix the control flow and the LLM chooses no tools, so it is not agentic. Neuro-symbolic: Symbolic Refinement is a rule-based rewrite of Isabelle symbols, and Post-FDG swaps in library imports outside the model. Retrieval-augmented (weak): Prompt-FDG puts library definitions into the context, but they are chosen MANUALLY per instance, so this is oracle grounding rather than automatic retrieval. Not fine-tuning."
  },
  "models_used": {
    "value": [
      {"name": "DeepSeekMath-7B", "weights": "open", "size": "7B"},
      {"name": "Llama3-8B", "weights": "open", "size": "8B"},
      {"name": "GPT-4o", "weights": "closed", "size": "not reported", "note": "Also used to estimate dataset statistics (Table 5) and the only model for refinement, SR, FDG and Lean 4 experiments"}
    ],
    "basis": "stated",
    "evidence": "We evaluate three LLMs with different features: DeepSeekMath-7B (Shao et al., 2024), Llama3-8B (Llama Team, 2024) and GPT-4o",
    "location": "Sec. 3 Empirical Setup, p.4",
    "confidence": "high",
    "justification": "Open/closed status: the paper calls DeepSeekMath-7B and Llama3-8B 'open-sourced'. GPT-4o's closed status is not stated in the paper. Exact model versions/checkpoints are not reported."
  },
  "feedback_signals": {
    "value": ["compiler/type-checker errors"],
    "basis": "stated",
    "evidence": "investigating the self-correction capabilities of LLMs by incorporating errors found by the supporting Proof Assistant.",
    "location": "Sec. 1, p.2; Sec. 3.2, p.6",
    "confidence": "high",
    "justification": "Isabelle feedback comes either as a binary correct/incorrect status or as detailed error type, message and line. No LLM judge, back-translation or human feedback is used in the loop."
  },
  "context_handling": {
    "value": "Formal Definition Grounding (FDG): definitions are extracted from the Isabelle/HOL library and filtered, then the relevant ones are MANUALLY assigned to each instance. (a) Post-FDG replaces the LLM-generated preamble/imports with the theory files holding those definitions. (b) Prompt-FDG (Appendix D) puts the formal definition code in the prompt, with a soft or hard instruction to use it. The prompt can also include natural-language 'preliminaries' that accompany a definition (important for Def_ArXiv 'specialized definitions'). Each definition is otherwise formalized independently.",
    "basis": "stated",
    "evidence": "for each individual instance in Def_Wiki and Def_ArXiv, we manually determined which formal definitions should be provided as contextual elements.",
    "location": "Sec. 3.4, p.8; Appendix D, p.14; Table 8, p.15",
    "confidence": "high",
    "justification": ""
  },
  "formalized_object": {
    "value": ["definition", "theorem/lemma statement"],
    "basis": "stated",
    "evidence": "we investigate the task of autoformalizing real-world mathematical definitions",
    "location": "Abstract, p.1",
    "confidence": "high",
    "justification": "Definitions are the focus. Theorem statements appear only through the miniF2F comparison set."
  },
  "scope": {
    "value": "set of independent problems",
    "basis": "inferred",
    "evidence": "This process yielded 56 definitions for Def_Wiki and 30 definitions for Def_Arxiv.",
    "location": "Sec. 2.2, pp.3-4",
    "confidence": "high",
    "justification": "Each definition is a separate instance, though Def_ArXiv definitions may come with local preliminaries from the source paper. Def_ArXiv's 30 definitions come from only 7 papers, but they are not formalized as interdependent sets."
  },
  "input_domain": {
    "value": "mixed",
    "basis": "inferred",
    "evidence": "we focus on definitions from the field of machine learning ... Wikipedia for common definitions (Def_Wiki) and Arxiv Papers for specialized definitions (Def_ArXiv)",
    "location": "Sec. 2.2, p.3",
    "confidence": "medium",
    "justification": "Def_ArXiv: research-level ML definitions from ICML papers. Def_Wiki: encyclopedic ML definitions (roughly textbook/graduate). miniF2F: competition math, used for comparison. Could also be coded 'Other: machine-learning definitions'."
  },
  "input_format": {
    "value": ["LaTeX", "natural language"],
    "basis": "stated",
    "evidence": "The proposed benchmarks contain only definitions in LaTeX format.",
    "location": "Sec. 2.2, p.4; Appendix A, p.12",
    "confidence": "high",
    "justification": "Natural-language text with LaTeX math. The authors converted Wikipedia definitions to LaTeX by hand."
  },
  "target_formal_system": {
    "value": ["Isabelle/HOL", "Lean 4"],
    "basis": "stated",
    "evidence": "Isabelle/HOL was chosen as the representative formal language ... We further explore the generalizability of our methods ... We select Lean4",
    "location": "Sec. 3, p.4; Sec. 3.5, pp.8-9",
    "confidence": "high",
    "justification": "Isabelle/HOL is primary. Lean 4 is used only in a secondary experiment (GPT-4o, Categorical Refinement only, Table 4)."
  },
  "libraries_used": {
    "value": "Isabelle/HOL library (e.g., HOL.Main, HOL.Real theory files) for FDG. Lean 4 library not reported.",
    "basis": "stated",
    "evidence": "For implementing FDG, we first extracted external formal definitions of mathematical items and their sources from the Isabelle/HOL library.",
    "location": "Sec. 3.4, p.8; Appendix B, p.12",
    "confidence": "high",
    "justification": "The Archive of Formal Proofs is not mentioned. For Lean 4 the paper does not say whether Mathlib was available."
  },
  "datasets_benchmarks": {
    "value": [
      {"name": "Def_Wiki (56 ML definitions from Wikipedia; 10 dev / 46 test)", "status": "introduced by this paper"},
      {"name": "Def_ArXiv (30 ML definitions from 7 ICML papers, 2019–2021; no split)", "status": "introduced by this paper"},
      {"name": "miniF2F (test set, 244 items)", "status": "existing"}
    ],
    "basis": "stated",
    "evidence": "we obtained 56 qualified natural language definitions in LaTeX and divided them into development and test sets, containing 10 and 46 samples ... ultimately obtained 30 definitions from 7 papers.",
    "location": "Appendix A, p.12; Table 5, p.12",
    "confidence": "high",
    "justification": "No ground-truth formalizations are provided, on purpose (leakage and multiple-correct-answers argument, Sec. 2.2)."
  },
  "evaluation_types": {
    "value": ["syntactic"],
    "basis": "stated",
    "evidence": "In this paper we mainly quantitatively evaluate the syntactic aspects of formalizations because syntactic correctness can be systematically and fully validated through the theorem prover.",
    "location": "Appendix B, p.12 (proc. p.1731)",
    "confidence": "high",
    "justification": "Quantitative evaluation is ONLY syntactic: pass rate, first-error position, error-category rates. Semantic faithfulness is discussed only qualitatively, in an appendix case study and manual error analysis, and is not measured."
  },
  "metrics": {
    "value": ["Pass rate (passes the Isabelle check)", "FEO: proportion of correct lines up to the first error", "Error-category rates: TRO (time run-out), IVI (invalid input / fake theory), SYN (syntax), UDF (undefined item), TUF (type unification failed)", "Overall error rate and per-category gain vs. direct test (Figs. 2–3)", "Lean 4 pass rate (Table 4)"],
    "basis": "stated",
    "evidence": "The success rate of passing the check by the Isabelle Proof Assistant across the tested dataset is used as the first metric.",
    "location": "Sec. 3 Evaluation Metrics, p.4; Table 2, p.5",
    "confidence": "high",
    "justification": ""
  },
  "headline_results": {
    "value": "Isabelle/HOL, GPT-4o zero-shot pass rate: miniF2F-test 25.41%, Def_Wiki-test 10.87%, Def_ArXiv 13.33%. Best Direct (no FDG) GPT-4o: 41.39% miniF2F ((ZS)+Detailed+CR-TUF), 21.74% Def_Wiki, 26.67% Def_ArXiv. With Post-FDG (manual import grounding): up to 83.61% / 45.65% / 33.33%. Lean 4 (GPT-4o): zero-shot 13.93 / 5.36 / 0.00, best 16.80 / 10.71 / 6.67.",
    "basis": "stated",
    "evidence": "GPT-4o achieves a significantly lower success rates (-13.78% on average) and FEO (-31.90% on average) compared to results on miniF2F-Test.",
    "location": "Table 2 p.5; Tables 9–11 pp.16–18; Table 4 p.9",
    "confidence": "high",
    "justification": "Numbers were copied from the tables. The 'best' rows were picked by me as the maximum Pass in each table."
  },
  "human_in_the_loop": {
    "value": "fully automatic (zero-shot, refinement, Symbolic Refinement); human assists during generation for FDG variants (definitions chosen by hand per instance)",
    "basis": "inferred",
    "evidence": "for each individual instance in Def_Wiki and Def_ArXiv, we manually determined which formal definitions should be provided as contextual elements.",
    "location": "Sec. 3.4, p.8",
    "confidence": "medium",
    "justification": "The core pipeline is automatic. For FDG, a human chooses which library definitions and imports to supply, which is oracle input. The error analysis is also manual, but it shaped method design and is not evaluation of outputs."
  },
  "research_type": {
    "value": "validation research",
    "basis": "inferred",
    "evidence": "We evaluate three LLMs with different features ... For reproducibility, greedy decoding is used for generation in all settings.",
    "location": "Sec. 3, p.4",
    "confidence": "high",
    "justification": "New datasets and techniques evaluated in a lab/benchmark setting."
  },
  "research_method": {
    "value": "controlled experiment/benchmark evaluation",
    "basis": "inferred",
    "evidence": "we perform a preliminary analysis on miniF2F (Zheng et al., 2022), Def_Wiki and Def_ArXiv using zero-shot prompting (ZS) and binary refinement.",
    "location": "Sec. 3.1, p.4",
    "confidence": "high",
    "justification": "Systematic comparison of models and strategies across three datasets, plus qualitative error analysis."
  },
  "quality_checklist": {
    "q1_method_clearly_described": {"value": "yes", "basis": "inferred", "evidence": "All prompts used for categorical refinement and additional empirical results are provided in Appendix.", "location": "Sec. 3.2 p.6; Table 8 p.15", "confidence": "medium", "justification": "Prompts, models, decoding, SR rules and the FDG procedure are given. Minor gaps: Isabelle/Lean versions, timeout for TRO, exact list of FDG definitions per instance, and the Lean 4 library setup."},
    "q2_empirical_evidence": {"value": "yes", "basis": "stated", "evidence": "Table 2: Autoformalization results.", "location": "Table 2 p.5; Tables 9–13 pp.16–19", "confidence": "high", "justification": ""},
    "q3_peer_review_status_identifiable": {"value": "yes", "basis": "stated", "evidence": "Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing", "location": "Footer, p.1", "confidence": "high", "justification": ""}
  },
  "artifacts_released": {
    "value": {"code": "https://github.com/lanzhang128/definition_autoformalization", "data": "https://github.com/lanzhang128/definition_autoformalization (same repository)", "models": "not applicable (no trained models)"},
    "basis": "stated",
    "evidence": "Code and datasets are available at https://github.com/lanzhang128/definition_autoformalization",
    "location": "Footnote 1, p.1",
    "confidence": "high",
    "justification": ""
  },
  "stated_limitations": {
    "value": ["Error analysis done in Isabelle/HOL only; may not generalize to Lean or other assistants", "Definition datasets are small", "Refinements do not eliminate semantic inconsistencies between NL and formal definitions", "Semantic consistency is not quantitatively evaluated (out of scope)", "SR and FDG need system-specific designs and were not tested on Lean 4", "SR is tied to specific error patterns (no effect on miniF2F)", "Only the machine-learning domain is covered"],
    "basis": "stated",
    "evidence": "Second, the definition datasets proposed, though diverse, are relatively small scale.",
    "location": "Sec. 6 p.10; Sec. 3.3 p.8; Sec. 3.5 p.9; Appendix B p.12",
    "confidence": "high",
    "justification": ""
  },
  "stated_future_work": {
    "value": ["Expand datasets and cover more scientific domains", "Study autoformalization in other formal systems", "Develop reliable quantitative measures of semantic alignment", "Improve LLM self-correction", "Integrate stronger contextual understanding, including how to use in-context formal definitions"],
    "basis": "stated",
    "evidence": "Future research could focus on improving self-correction capabilities and integrating more robust contextual understanding into LLM-based formalization systems.",
    "location": "Sec. 5 p.9; Sec. 2.2 p.4; Appendix B p.13; Appendix D p.14",
    "confidence": "high",
    "justification": ""
  },
  "document_level_relevance": {
    "value": "High relevance. (1) Definitions are the building blocks later results depend on. (2) The paper separates 'common' definitions with implicit preliminaries from 'specialized' definitions with explicit local preliminaries, which the model must also formalize. That is the dependency problem of formalizing papers, and Def_ArXiv is taken from research papers. (3) FDG links concepts to existing library definitions and imports. Correct imports alone raise miniF2F pass rate by over 40 points, i.e. library/context grounding is a major bottleneck. (4) A negative result: putting the relevant formal definitions in the prompt LOWERS pass rate (Def_Wiki-test 34.78 → 19.57 with Post-FDG), so LLMs fail to use supplied dependencies. (5) Errors become entangled in more complex inputs.",
    "basis": "inferred",
    "evidence": "In the latter, the model must not only formalize the definition but also the associated preliminaries.",
    "location": "Sec. 2.2 p.3; Sec. 3.4 p.8; Appendix D Table 6 p.14",
    "confidence": "medium",
    "justification": "The paper does not frame itself as document-level, so mapping these findings to document-level formalization is my interpretation."
  },
  "candidate_keywords": {
    "value": ["mathematical definitions", "Isabelle/HOL", "error taxonomy", "compiler-feedback refinement", "categorical refinement", "symbolic refinement", "formal definition grounding", "library/preamble grounding", "real-world benchmark", "zero-shot LLM evaluation"],
    "basis": "inferred",
    "evidence": "we proposed interventions such as Categorical Refinement and Formal Definition Grounding to enhance performance.",
    "location": "Sec. 5, p.9",
    "confidence": "high",
    "justification": "Keywords chosen to describe the approach."
  },
  "reviewer_flags": [
    {"flag": "EVALUATION IS SYNTACTIC ONLY in its quantitative results: pass, FEO and error categories. The authors admit outputs that pass can still be semantically wrong (e.g., the Bradley–Terry example drops 'probability' and positivity). All improvement claims are therefore about Isabelle acceptance, not faithfulness.", "location": "Appendix B, pp.12-13; Sec. 6, p.10"},
    {"flag": "Abstract numbers need care. 'Up to 16% on self-correction' seems to come from miniF2F (GPT-4o ZS 25.41 → (ZS)+Detailed+CR-TUF 41.39 = +15.98 pp), not from the new definition datasets, whose best gains are about +10.9 (Def_Wiki) and +13.3 pp (Def_ArXiv). '43% reduction of undefined errors' matches Def_ArXiv GPT-4o ZS UDF 56.66 → 13.33 with Post-FDG (−43.3 pp), which relies on MANUALLY chosen definitions. Both are absolute percentage points. This mapping is my inference, so please verify.", "location": "Abstract p.1; Tables 9 and 11, pp.16, 18"},
    {"flag": "FDG is oracle-like: relevant library definitions are chosen by hand per instance (for miniF2F only real/complex numbers). The big Post-FDG gains (e.g., miniF2F 25.41 → 67.21) are an upper bound on what automatic grounding would achieve, and Post-FDG changes only the imports, not the model's output body.", "location": "Sec. 3.4, p.8"},
    {"flag": "Symbolic Refinement lowers the SYN error share but does not change pass rate in any configuration in Table 12 (e.g., Def_Wiki ZS stays 10.87, Def_ArXiv ZS stays 13.33). On Def_ArXiv, UDF rises (56.66 → 66.67), i.e. errors move to another category. The text's 'effective' claim is about SYN rates only.", "location": "Table 12, p.19; Sec. 3.3, pp.7-8"},
    {"flag": "Very small test sets: one item is 2.17 pp on Def_Wiki-test (n=46) and 3.33 pp on Def_ArXiv (n=30). Single greedy run, no variance or significance tests, so many between-strategy differences are 1–2 items. The Lean 4 Def_ArXiv results (0.00 → 6.67) amount to 0 → 2 items.", "location": "Table 5 p.12; Tables 2, 4, 10, 11"},
    {"flag": "Notation is confusing: 'ZS + CR-X' (zero-shot with CR instruction) vs '(ZS) + CR-X' (plain refinement of zero-shot output with CR instruction), and '(ZS)' alone = plain refinement. Table 9 has separate 'ZS' and '(ZS)' rows with different numbers (FEO 48.90 vs 53.15). Easy to misread when extracting numbers.", "location": "Fig. 2 caption p.7; Tables 9–11"},
    {"flag": "The CR instructions were designed from an error analysis of the Def_Wiki dev set (10 items) using GPT-4o. Def_ArXiv has no dev/test split. Refinement, SR, FDG and Lean experiments use only GPT-4o.", "location": "Sec. 3.1.1 p.6; Appendix A p.12"},
    {"flag": "The claim that 'DeepSeekMath-7B can achieve a similar success rate as GPT-4o' holds for the definition sets (10.87 vs 10.87; 13.33 vs 13.33) but not miniF2F (3.28 vs 25.41).", "location": "Sec. 3.1 and Table 2, p.5"},
    {"flag": "Important negative result appears only in an appendix: Prompt-FDG (formal definitions in context) lowers pass rate (34.78 → 19.57 on Def_Wiki-test, with Post-FDG applied).", "location": "Appendix D, Table 6 / Table 13, pp.14, 19"},
    {"flag": "Contamination: miniF2F is public. The authors avoided releasing gold formal code to limit future leakage, but the informal Wikipedia sources are likely in training data. This does not affect formal outputs directly, since there is no gold formal code to memorize.", "location": "Sec. 2.2, p.4"},
    {"flag": "Year of first version cannot be confirmed from the PDF (proceedings only). Please check for an earlier arXiv preprint because of E5. The file name also lacks a year.", "location": "p.1"},
    {"flag": "Lean 4 setup (library/Mathlib availability, how errors were categorised for CR) is not described.", "location": "Sec. 3.5, pp.8-9"},
    {"flag": "Categorization difficulty: ai_strategy 'retrieval-augmented' is weak because grounding is manual, not retrieved. 'neuro-symbolic' rests on rule-based SR and import substitution. human_in_the_loop differs between core and FDG variants.", "location": "—"}
  ]
}
```

---

# Batch 2 (papers 4–6)

## Paper 4 — Zhang, Quan & Freitas (2024), *Consistent Autoformalization for Constructing Mathematical Libraries*

```json
{
  "bibliographic": {
    "title": {"value": "Consistent Autoformalization for Constructing Mathematical Libraries", "basis": "stated", "evidence": "Consistent Autoformalization for Constructing Mathematical Libraries", "location": "Title, p.1 (proc. p.4020)", "confidence": "high", "justification": ""},
    "authors": {"value": ["Lan Zhang", "Xin Quan", "André Freitas"], "basis": "stated", "evidence": "Lan Zhang1, Xin Quan1, André Freitas1,2,3", "location": "Author block, p.1", "confidence": "high", "justification": "University of Manchester; Idiap Research Institute; CRUK Manchester Institute. This is the same group and first author as Paper 3."},
    "year_first_version": {"value": 2024, "basis": "inferred", "evidence": "Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing, pages 4020–4033 November 12-16, 2024", "location": "Header/footer, p.1", "confidence": "medium", "justification": "Only the proceedings version is visible and no earlier preprint is mentioned."},
    "venue": {"value": "EMNLP 2024 (Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing), pp. 4020–4033", "basis": "stated", "evidence": "Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing, pages 4020–4033", "location": "Footer, p.1", "confidence": "high", "justification": ""},
    "venue_type": {"value": "conference", "basis": "stated", "evidence": "Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing", "location": "Footer, p.1", "confidence": "high", "justification": "The PDF does not say whether this is the main conference or Findings."},
    "peer_review_status": {"value": "peer-reviewed", "basis": "inferred", "evidence": "©2024 Association for Computational Linguistics", "location": "Footer, p.1", "confidence": "high", "justification": "Published in the ACL-anthology EMNLP proceedings."},
    "arxiv_id": {"value": "not reported", "basis": "stated", "evidence": "", "location": "", "confidence": "high", "justification": ""},
    "doi": {"value": "not reported", "basis": "stated", "evidence": "", "location": "", "confidence": "high", "justification": ""}
  },
  "eligibility": {
    "decision": "include",
    "exclusion_codes": [],
    "reason": "Proposes and evaluates LLM mechanisms (retrieval, denoising, syntax-error feedback) for translating natural-language library comments into Isabelle/ZF statements, and introduces a dataset. English. E5 cannot be checked because the date range is still a placeholder.",
    "basis": "stated",
    "evidence": "This paper proposes the coordinated use of three mechanisms, most-similar retrieval augmented generation (MS-RAG), denoising steps, and autocorrection with syntax error feedback (AutoSEF) to improve autoformalization quality.",
    "location": "Abstract, p.1",
    "confidence": "high",
    "justification": ""
  },
  "paper_type": {
    "value": "method+resource",
    "basis": "stated",
    "evidence": "Definition of a new task (formalization of mathematical libraries) and creation of a supporting dataset (MathLibForm); 3. Proposal of an evaluation methodology.",
    "location": "Sec. 1 (contributions), p.2",
    "confidence": "high",
    "justification": "Method: MS-RAG, denoising and Auto-SEF. Resource: the MathLibForm dataset."
  },
  "ai_strategy": {
    "value": ["prompting", "retrieval-augmented", "fixed-pipeline-with-feedback", "Other: rule-based output post-processing (code-based denoising) plus an LLM post-hoc cleaning pass (prompt-based denoising)"],
    "basis": "inferred",
    "evidence": "Stage 1 contains one round for retrieval augmented autoformalization; Stage 2 contains one round for denoising; Stage 3 is composed of several iterative rounds to refine the code based on syntax errors.",
    "location": "Fig. 1 caption, p.2; Sec. 2.1–2.3, pp.3–4; Sec. 4.3, p.7",
    "confidence": "high",
    "justification": "Prompting: zero-shot and 3-shot baselines with greedy decoding. Retrieval-augmented: BM25 retrieves the top-3 most similar (NL, formal) pairs from a knowledge base made from the library's training split. Fixed-pipeline-with-feedback: three fixed stages, with the last one an iterative repair loop fed the first Isabelle syntax error, run for up to 9 cycles. It is not agentic, because the authors fix the control flow and the model never chooses actions; Sec. 3.2 says the integration is 'done on a ToolFormer setting', but the loop is still fixed. The authors call the framework 'neuro-symbolic', but the only symbolic parts beyond the checker are hand-written post-processing rules, so I did not code it neuro-symbolic (see reviewer_flags)."
  },
  "models_used": {
    "value": [
      {"name": "Mistral (7B, instruction-tuned)", "weights": "open", "size": "7B", "note": "Also used to informalize KB statements and to make the zero-shot queries for retrieval"},
      {"name": "Llemma 7B", "weights": "open", "size": "7B", "note": "Also used as the representation model for CodeBERTScore"},
      {"name": "Mixtral", "weights": "open", "size": "8×7B (13B active)"},
      {"name": "GPT-3.5-Turbo", "weights": "closed", "size": "175B (as stated by the authors; no source given)"}
    ],
    "basis": "stated",
    "evidence": "We establish baselines in zero-shot and 3-shot settings on several state-of-the-art LLMs: Mistral (Jiang et al., 2023a), Llemma 7B (Azerbayev et al., 2024), Mixtral (Jiang et al., 2024a), GPT-3.5-Turbo",
    "location": "Sec. 4.1, p.4; Appendix A, p.11",
    "confidence": "medium",
    "justification": "The paper calls Llemma 'open' and says open models were prioritized; Mistral and Mixtral are not explicitly labelled open. The denoising and Auto-SEF experiments use only Mistral and GPT-3.5. Exact checkpoint versions are not reported."
  },
  "feedback_signals": {
    "value": ["compiler/type-checker errors"],
    "basis": "stated",
    "evidence": "we design a prompt perr to add an auto-correction component to let LLMs recognize previously produced errors and correct mistakes.",
    "location": "Sec. 2.3, p.4; Table 7 (Auto-SEF prompt: '{first syntax error details}'), p.13",
    "confidence": "high",
    "justification": "Only the first Isabelle syntax error is fed back in each iteration. Informalization is used only to build retrieval indexes, not as feedback."
  },
  "context_handling": {
    "value": "Retrieval of library items as exemplars. The knowledge base is the training split (90%) of the same library (IsarMathLib). For each test item, BM25 retrieves the top-3 most similar (NL, formal) pairs, using query and index variants over NL text, Mistral informalizations and formal statements. The same retrieved exemplars are reused in the denoising and Auto-SEF prompts to keep notation and style consistent with the library. Dependencies between definitions and lemmas are not resolved explicitly; each item is formalized on its own.",
    "basis": "stated",
    "evidence": "with the assumption of the existence of KB, we propose to first retrieve a set of samples based on a similarity relevance function MS(s) ∈ KB",
    "location": "Sec. 2.1, p.3; Sec. 3.1, p.4; Sec. 4.1, p.5",
    "confidence": "high",
    "justification": ""
  },
  "formalized_object": {
    "value": ["theorem/lemma statement", "definition"],
    "basis": "stated",
    "evidence": "Mathematical items, such as lemma, definition, corollary, theorem, along with textual comments and proofs, were first systematically extracted via a script.",
    "location": "Sec. 3.1, p.4; Table 5 prompt ('do not give any proof'), p.12",
    "confidence": "medium",
    "justification": "Statements only; proofs are explicitly excluded in the prompt. The paper does not report how many test items are definitions versus lemmas."
  },
  "scope": {
    "value": "set of independent problems",
    "basis": "inferred",
    "evidence": "This led to a total of 2,744 items, which were then randomly divided into training and test sets in a 90% to 10% split",
    "location": "Sec. 3.1, p.4",
    "confidence": "medium",
    "justification": "Items come from one interdependent library, but each of the 274 test items is formalized individually, with neighbouring items available only as retrieved exemplars."
  },
  "input_domain": {
    "value": "Other: formal-library content (IsarMathLib: e.g., topology, integer arithmetic in ZF)",
    "basis": "inferred",
    "evidence": "the creation of mathematical libraries demands the autoformalization of statements which can be more specialized, conceptually more complex and potentially out-of-distribution.",
    "location": "Sec. 3.1, p.4; Fig. 1 and Table 3 examples, pp.2, 7",
    "confidence": "medium",
    "justification": "Library-level mathematics, roughly undergraduate to graduate. The topic distribution is not reported."
  },
  "input_format": {
    "value": ["natural language", "LaTeX"],
    "basis": "inferred",
    "evidence": "Formal statements in IsarMathLib are frequently accompanied by textual comments, which serve as the corresponding natural language statements of the formal expressions.",
    "location": "Sec. 3.1, p.4; Table 3, p.7",
    "confidence": "medium",
    "justification": "The inputs are author comments from the library, which contain inline LaTeX (e.g., 'X = \\bigcup T' in Table 3). Mistral-generated informalizations are added for indexing only."
  },
  "target_formal_system": {
    "value": ["Other: Isabelle/ZF"],
    "basis": "stated",
    "evidence": "we use IsarMathLib, as a reference setting within the environment of the Isabelle/ZF theorem prover framework.",
    "location": "Sec. 3.1, p.4",
    "confidence": "high",
    "justification": "Isabelle/ZF (Zermelo–Fraenkel set theory), not Isabelle/HOL, so it does not match the predefined category."
  },
  "libraries_used": {
    "value": "IsarMathLib (source of the dataset and of the retrieval knowledge base)",
    "basis": "stated",
    "evidence": "In this work we use IsarMathLib2, as a reference setting",
    "location": "Sec. 3.1 and footnote 2 (https://github.com/SKolodynski/IsarMathLib), p.4",
    "confidence": "high",
    "justification": ""
  },
  "datasets_benchmarks": {
    "value": [
      {"name": "MathLibForm (2,744 items from IsarMathLib; 2,470 train/KB, 274 test)", "status": "introduced by this paper"},
      {"name": "IsarMathLib", "status": "existing (source library)"},
      {"name": "miniF2F", "status": "existing (mentioned only, not used)"}
    ],
    "basis": "stated",
    "evidence": "resulting in 2,470 training samples and 274 test samples for constructing the MathLibForm dataset.",
    "location": "Sec. 3.1, p.4",
    "confidence": "high",
    "justification": ""
  },
  "evaluation_types": {
    "value": ["syntactic", "semantic-automatic"],
    "basis": "stated",
    "evidence": "we propose two distinct proxies to assess code correctness: semantic similarity and syntactic correctness.",
    "location": "Sec. 3.2, p.4",
    "confidence": "high",
    "justification": "Here 'semantic' means only reference-based surface similarity (BLEU-2, ChrF, RUBY, CodeBERTScore) to the ground-truth statement, not equivalence checking. There is no human evaluation (the authors argue it is subjective and costly) and no downstream evaluation."
  },
  "metrics": {
    "value": ["Pass (no Isabelle syntax errors)", "BLEU-2", "ChrF", "RUBY (string edit-distance implementation)", "CodeBERTScore (with Llemma 7B as the representation model)", "Pearson correlation between metrics"],
    "basis": "stated",
    "evidence": "we measure semantic similarity using pairwise metrics, including BLEU (Papineni et al., 2002), ChrF (Popović, 2015), RUBY (Tran et al., 2019), and CodeBERTScore (CBS)",
    "location": "Sec. 3.2, p.4; Appendix B, p.12; Sec. 4.4 / Fig. 4, p.8",
    "confidence": "high",
    "justification": ""
  },
  "headline_results": {
    "value": "MathLibForm test set (274 items). GPT-3.5-Turbo Pass: 3-shot 38.69% → MS-RAG 64.60% → Auto-SEF iteration 9: 70.80% (BLEU-2 14.23 → 36.32 → 38.01). Mistral Pass: 3-shot 5.47% → MS-RAG+CBD 21.53% → PBD 1D 28.10% → Auto-SEF iteration 9: 33.58%; Mistral's BLEU-2 falls from 17.32 to 11.17 across the Auto-SEF iterations.",
    "basis": "stated",
    "evidence": "can significantly enhance the syntactic correctness of formalization results, reaching improvements from 5.47% to 33.58%.",
    "location": "Table 1 p.5; Table 8 and Table 9, p.14; Sec. 1, p.2",
    "confidence": "high",
    "justification": ""
  },
  "human_in_the_loop": {
    "value": "fully automatic",
    "basis": "inferred",
    "evidence": "Assessing the overall correctness of autoformalized code outputs requires resource intensive specialized/expert-level human feedback.",
    "location": "Sec. 3.2, p.4",
    "confidence": "high",
    "justification": "No human role in generation or evaluation; humans appear only in one illustrative case study (Table 3)."
  },
  "research_type": {
    "value": "validation research",
    "basis": "inferred",
    "evidence": "We conduct a systematic empirical analysis with a diverse sample of state-of-the-art LLMs",
    "location": "Sec. 1, p.2",
    "confidence": "high",
    "justification": "Novel mechanisms evaluated on a benchmark in a lab setting."
  },
  "research_method": {
    "value": "controlled experiment/benchmark evaluation",
    "basis": "inferred",
    "evidence": "Greedy decoding is used in generation for reproducibility.",
    "location": "Table 1 caption, p.5",
    "confidence": "high",
    "justification": "Comparison of models and configurations on a held-out test split, plus a correlation analysis of metrics."
  },
  "quality_checklist": {
    "q1_method_clearly_described": {"value": "yes", "basis": "inferred", "evidence": "We provide prompts for informalization, autoformalization, denoising, and Auto-SEF in Table 4, 5, 6, 7, respectively.", "location": "Appendix C, pp.12–13", "confidence": "medium", "justification": "Prompts, retriever, k=3 and decoding are given. Missing: the code-based denoising rules R, the Isabelle version, model checkpoints, and test-set composition by item type."},
    "q2_empirical_evidence": {"value": "yes", "basis": "stated", "evidence": "Table 1: Autoformalization results for different settings.", "location": "Tables 1, 2, 8, 9", "confidence": "high", "justification": "Single greedy run, no variance reported."},
    "q3_peer_review_status_identifiable": {"value": "yes", "basis": "stated", "evidence": "Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing", "location": "Footer, p.1", "confidence": "high", "justification": ""}
  },
  "artifacts_released": {
    "value": {"code": "https://github.com/lanzhang128/retrieval_augmented_autoformalization", "data": "https://github.com/lanzhang128/retrieval_augmented_autoformalization (same repository)", "models": "not applicable (no trained models)"},
    "basis": "stated",
    "evidence": "Code and datasets are available at https://github.com/lanzhang128/retrieval_augmented_autoformalization",
    "location": "Footnote 1, p.1",
    "confidence": "high",
    "justification": ""
  },
  "stated_limitations": {
    "value": ["Some natural-language statements (library comments) are too general or informal to formalize", "More Auto-SEF iterations do not significantly improve Pass", "LLMs cannot generate syntactically correct complex formal representations", "Semantic correctness and consistency are too strict to evaluate with current LLMs, so proxies are used", "Human evaluation is costly and subjective (stated as motivation for automatic metrics)"],
    "basis": "stated",
    "evidence": "Some natural language statements in our dataset are too general or informal, failing to provide a substantial content for autoformalization.",
    "location": "Limitations, p.9; Sec. 3.2, p.4",
    "confidence": "high",
    "justification": ""
  },
  "stated_future_work": {
    "value": "not reported",
    "basis": "stated",
    "evidence": "",
    "location": "Sec. 6 Conclusion, p.9",
    "confidence": "medium",
    "justification": "The conclusion summarizes contributions only and states no future work."
  },
  "document_level_relevance": {
    "value": "High. This is the only paper in the batch framed around building whole libraries. (1) It formally defines library-based autoformalization and 'semantic consistency' with respect to a knowledge base: terms that refer to library items must be used as the KB uses them. (2) It retrieves similar library items so outputs reuse the library's notation, locales (e.g., 'int0') and operator style. (3) The denoising ablations show that keeping the library's syntactic style needs retrieved, not fixed, examples. (4) It names 'library consistency and coherence' as a core challenge. However, KB-consistency is defined but never measured directly, and items are formalized one at a time from a random split.",
    "basis": "inferred",
    "evidence": "new formalized need to be consistently built-up on previously statements, cohering terminologically, syntactically and semantically.",
    "location": "Sec. 1, p.2; Sec. 2 definitions, p.3; Sec. 4.2, p.6",
    "confidence": "medium",
    "justification": "Mapping these points to document-level formalization is my interpretation."
  },
  "candidate_keywords": {
    "value": ["library autoformalization", "retrieval-augmented generation (BM25)", "Isabelle/ZF", "IsarMathLib", "syntax-error feedback loop", "output denoising", "reference-based metrics (BLEU/ChrF/RUBY/CodeBERTScore)", "small vs large LLMs"],
    "basis": "inferred",
    "evidence": "leverages LLMs with most-similar retrieval augmented generation (MS-RAG), denoising steps and iterative feedback-guided syntax error refinement cycles (Auto-SEF)",
    "location": "Sec. 1, p.2",
    "confidence": "high",
    "justification": "Keywords chosen to describe the approach."
  },
  "reviewer_flags": [
    {"flag": "Possible leakage through retrieval: train/KB and test come from a RANDOM 90/10 split of one library. Retrieved exemplars may be near-variants of the test item (e.g., neighbouring lemmas in the same theory/locale), which could explain the large MS-RAG gains (GPT-3.5 Pass 38.69 → 64.60, BLEU-2 14.23 → 36.32). The paper does not analyse retrieval overlap.", "location": "Sec. 3.1 p.4; Table 1 p.5"},
    {"flag": "Contamination is not discussed. IsarMathLib is public on GitHub, so the ground-truth formal statements may be in the models' training data.", "location": "Sec. 3.1, p.4"},
    {"flag": "The abstract says results are 'syntactically, terminologically and semantically more consistent'. Semantics is measured only by n-gram/embedding similarity to the reference, and for Mistral, Auto-SEF LOWERS BLEU-2 (17.32 → 11.17) while raising Pass. The authors acknowledge this trade-off in Sec. 4.3.", "location": "Abstract p.1; Table 9 p.14; Sec. 4.3 p.8"},
    {"flag": "The intro claim 'improvements from 5.47% to 33.58%' is the Mistral Pass trajectory (3-shot baseline → final Auto-SEF), not a range of improvements across models. GPT-3.5 goes from 38.69 to 70.80.", "location": "Sec. 1 p.2; Tables 1, 9"},
    {"flag": "Pass can be gamed: GPT-3.5 zero-shot has higher Pass (40.51) than 3-shot (38.69) but much lower similarity scores. The authors note 'internal LLM style biases' and recommend combining Pass with BLEU.", "location": "Table 1 p.5; Sec. 4.4 p.8"},
    {"flag": "The inputs are library comments, which do not always state the formal content. In Table 3 the comment speaks of 'what we will prove later', and the ground truth adds conclusions the comment doesn't state. Reference-based metrics will penalize models for this mismatch.", "location": "Table 3, p.7; Limitations, p.9"},
    {"flag": "The formal definition of semantic correctness (∃M: M ⊨ s and M ⊨ φ) only requires a shared model, which is very weak. The KB 'semantic consistency' is defined but never measured. This is my reading of Sec. 2.", "location": "Sec. 2, p.3"},
    {"flag": "The denoising and Auto-SEF ablations use only Mistral and GPT-3.5; Llemma has two retrieval rows and Mixtral none. Claims 'across different models' therefore rest mostly on Table 1.", "location": "Tables 1, 2, 8, 9"},
    {"flag": "Minor: the Table 6 caption says 'Prompts for informalization', but the table contains the denoising prompts (PBD 1A–1D). The 175B size for GPT-3.5-Turbo is given without a source.", "location": "Table 6 p.13; Appendix A p.11"},
    {"flag": "Categorization: the authors call the framework 'neuro-symbolic'. I coded it as prompting + retrieval + fixed feedback pipeline + rule-based post-processing. You may prefer to add 'neuro-symbolic' if code-based denoising counts as a symbolic component.", "location": "Sec. 1 contributions, p.2"},
    {"flag": "Related work by the same group: Paper 3 (Zhang et al. 2025) is a follow-up by the same first author and cites this paper. Consider this when clustering contributions.", "location": "—"}
  ]
}
```

---

## Paper 5 — Murphy et al. (2024), *Autoformalizing Euclidean Geometry*

```json
{
  "bibliographic": {
    "title": {"value": "Autoformalizing Euclidean Geometry", "basis": "stated", "evidence": "Autoformalizing Euclidean Geometry", "location": "Title, p.1", "confidence": "high", "justification": ""},
    "authors": {"value": ["Logan Murphy", "Kaiyu Yang", "Jialiang Sun", "Zhaoyu Li", "Anima Anandkumar", "Xujie Si"], "basis": "stated", "evidence": "Logan Murphy 1 * Kaiyu Yang 2 * Jialiang Sun 1 Zhaoyu Li 1 Anima Anandkumar 2 Xujie Si 1", "location": "Author block, p.1", "confidence": "high", "justification": "University of Toronto and Caltech. The file name 'Murphy et al.' has no year."},
    "year_first_version": {"value": 2024, "basis": "stated", "evidence": "arXiv:2405.17216v1 [cs.LG] 27 May 2024", "location": "arXiv stamp, p.1", "confidence": "high", "justification": "The ICML 2024 proceedings and arXiv v1 are both 2024."},
    "venue": {"value": "ICML 2024 (Proceedings of the 41st International Conference on Machine Learning, PMLR 235)", "basis": "stated", "evidence": "Proceedings of the 41 st International Conference on Machine Learning, Vienna, Austria. PMLR 235, 2024.", "location": "Footnote, p.1", "confidence": "high", "justification": ""},
    "venue_type": {"value": "conference", "basis": "stated", "evidence": "Proceedings of the 41 st International Conference on Machine Learning", "location": "Footnote, p.1", "confidence": "high", "justification": ""},
    "peer_review_status": {"value": "peer-reviewed", "basis": "inferred", "evidence": "Proceedings of the 41 st International Conference on Machine Learning, Vienna, Austria. PMLR 235, 2024.", "location": "Footnote, p.1", "confidence": "high", "justification": "The PDF is an arXiv copy carrying the ICML proceedings footer; ICML is peer-reviewed."},
    "arxiv_id": {"value": "2405.17216v1", "basis": "stated", "evidence": "arXiv:2405.17216v1 [cs.LG] 27 May 2024", "location": "p.1", "confidence": "high", "justification": ""},
    "doi": {"value": "not reported", "basis": "stated", "evidence": "", "location": "", "confidence": "high", "justification": ""}
  },
  "eligibility": {
    "decision": "include",
    "exclusion_codes": [],
    "reason": "Introduces a benchmark (LeanEuclid), an automatic semantic evaluator (E3) and a neuro-symbolic setup for autoformalizing geometry theorems and proofs into Lean, and evaluates LLMs on it. English. E5 cannot be checked because of the placeholder date range.",
    "basis": "stated",
    "evidence": "we introduce a neuro-symbolic framework for autoformalizing Euclidean geometry, which combines domain knowledge, SMT solvers, and large language models (LLMs).",
    "location": "Abstract, p.1",
    "confidence": "high",
    "justification": ""
  },
  "paper_type": {
    "value": "method+resource",
    "basis": "inferred",
    "evidence": "Our work focuses on constructing a benchmark for autoformalization rather than introducing a novel model.",
    "location": "Sec. 7, p.9; Contributions, p.3",
    "confidence": "medium",
    "justification": "Resource: LeanEuclid (173 formalized theorems and proofs). Method: an SMT-based symbolic engine that (a) checks semantic equivalence of autoformalized statements (E3) and (b) fills diagrammatic gaps so LLMs formalize only explicit proof steps. The authors stress that it is a benchmark and not a new model, so 'resource' alone is also defensible."
  },
  "ai_strategy": {
    "value": ["prompting", "neuro-symbolic", "Other: multimodal input (diagram images to GPT-4V)"],
    "basis": "inferred",
    "evidence": "we attempted to formalize entire proofs from single queries, rather than using an iterative or search-based autoformalization procedure.",
    "location": "Sec. 4.1 p.6; Sec. 5.2 p.8; Sec. 3.3 p.5",
    "confidence": "high",
    "justification": "Prompting: 0/1/5-shot in-context learning with GPT-4 and GPT-4V. Neuro-symbolic: an SMT-based engine fills diagrammatic reasoning gaps inside the proofs the LLM writes (via the euclid_apply / euclid_finish tactics), and the same engine checks equivalence. There is no feedback loop (single queries), so neither fixed-pipeline nor agentic applies. Giving preceding theorems in the prompt is fixed context, not similarity retrieval, so retrieval-augmented is not coded."
  },
  "models_used": {
    "value": [
      {"name": "GPT-4 (gpt-4-1106-preview)", "weights": "closed", "size": "not reported"},
      {"name": "GPT-4V (gpt-4-1106-vision-preview)", "weights": "closed", "size": "not reported"}
    ],
    "basis": "stated",
    "evidence": "Experiments were conducted in January 2024 using gpt-4-1106-preview and gpt-4-1106-vision-preview.",
    "location": "Table 1 and Table 2 captions, pp.7–8",
    "confidence": "high",
    "justification": "Z3 and CVC5 are the SMT solvers (symbolic, not AI models)."
  },
  "feedback_signals": {
    "value": ["none"],
    "basis": "stated",
    "evidence": "we attempted to formalize entire proofs from single queries, rather than using an iterative or search-based autoformalization procedure.",
    "location": "Sec. 5.2, p.8",
    "confidence": "high",
    "justification": "No feedback during generation. Lean/SMT checking and E3 equivalence are used only for evaluation and for filling gaps after generation. Using Lean feedback is named as future work."
  },
  "context_handling": {
    "value": "(1) Statement prompts contain a description of the LeanEuclid language (sorts, relations, syntax guidelines) plus k in-context pairs. (2) Proof prompts for Elements contain all inference rules used in the manual formalization plus all variants of the PRECEDING propositions (for Proposition n, Propositions 1..n−1), i.e. the dependency order of Book I is respected. UniGeo proof prompts contain relevant Elements theorems. (3) Implicit diagrammatic facts are not formalized by the model; the SMT engine derives them using E's non-construction rules. The preceding propositions are supplied as ground-truth formal statements, not as the model's own earlier outputs.",
    "basis": "stated",
    "evidence": "if we are formalizing the proof of Proposition 10 in Elements, then the set of available helper theorems will include all versions of Propositions 1–9.",
    "location": "Sec. 4.2, pp.6–7; Appendix D.2–D.3, pp.25–34",
    "confidence": "high",
    "justification": ""
  },
  "formalized_object": {
    "value": ["theorem/lemma statement", "proof"],
    "basis": "stated",
    "evidence": "LeanEuclid serves as a benchmark for autoformalizing not only theorems but also proofs.",
    "location": "Sec. 1, p.2",
    "confidence": "high",
    "justification": "Statements and proofs are evaluated in separate experiments (Tables 1 and 2). For proofs, the ground-truth formal statement is given."
  },
  "scope": {
    "value": ["section/chapter (items depending on each other)", "set of independent problems"],
    "basis": "inferred",
    "evidence": "Our system enables formalizing all 48 theorems and proofs from Elements (Book I), following Euclid's original proofs as closely as possible",
    "location": "Sec. 1 p.2; Sec. 4.2 pp.6–7",
    "confidence": "medium",
    "justification": "The Elements part covers one book (Book I), where Proposition n may use Propositions 1..n−1. The UniGeo part is a set of independent problems. Even for Elements, each item is a separate query with ground-truth dependencies supplied, so this is not end-to-end chapter formalization."
  },
  "input_domain": {
    "value": "textbook/undergraduate",
    "basis": "inferred",
    "evidence": "48 examples are from Euclid's Elements (Book I), and 125 are adapted from UniGeo",
    "location": "Sec. 3.4, p.6",
    "confidence": "medium",
    "justification": "Classical textbook geometry (Elements Book I) plus school-level geometry problems (UniGeo, 'generally easier'). Could also be coded 'Other: Euclidean plane geometry'."
  },
  "input_format": {
    "value": ["natural language", "LaTeX", "Other: diagram images (GPT-4V only)"],
    "basis": "stated",
    "evidence": "each example in LeanEuclid has an informal theorem, proof, and diagram in LATEX, as well as a formal theorem and proof in Lean.",
    "location": "Sec. 1, p.2; Sec. 5.1, p.7",
    "confidence": "high",
    "justification": "Inputs were manually curated: Elements statement texts were shortened, and UniGeo texts had missing diagram details added by hand (see reviewer_flags)."
  },
  "target_formal_system": {
    "value": ["Lean 4"],
    "basis": "stated",
    "evidence": "Your task is to take an English statement of a theorem from Euclidean Geometry and formalize it using Lean 4 programming language",
    "location": "Appendix D.1, p.23",
    "confidence": "high",
    "justification": "The target is a custom implementation of Avigad et al.'s formal system E in Lean 4, with its own axioms and tactic DSL, not Mathlib geometry."
  },
  "libraries_used": {
    "value": "none (custom LeanEuclid implementation of system E; Mathlib is not used and is mentioned only as a future interoperability option). SMT solvers Z3 and CVC5 power the symbolic engine.",
    "basis": "inferred",
    "evidence": "it opens up opportunities to interoperate with other branches of mathematics formalized in Lean's mathematical library (The mathlib Community, 2020).",
    "location": "Sec. 2–3, pp.3–4; Fig. 1, p.2",
    "confidence": "medium",
    "justification": ""
  },
  "datasets_benchmarks": {
    "value": [
      {"name": "LeanEuclid (173: 48 Euclid's Elements Book I + 125 UniGeo; evaluation on 43 + 100 after removing few-shot examples)", "status": "introduced by this paper"},
      {"name": "UniGeo (125 sampled, 25 per category)", "status": "existing (source)"},
      {"name": "Euclid's Elements (open-source Heiberg edition)", "status": "existing (source)"}
    ],
    "basis": "stated",
    "evidence": "In constructing LeanEuclid, we manually formalized 173 theorems/proofs in Lean.",
    "location": "Sec. 3.4, p.6; Sec. 5, pp.7–8",
    "confidence": "high",
    "justification": "The evaluation set sizes (43 Elements + 100 UniGeo = 143) are stated for proofs and are consistent with the Table 1 percentages."
  },
  "evaluation_types": {
    "value": ["semantic-automatic", "semantic-human", "syntactic", "Other: manual proof-repair effort (Levenshtein ratio)"],
    "basis": "stated",
    "evidence": "Table 1 shows the accuracies of autoformalizing theorem statements, where correctness is measured by using E3 to check logical equivalence.",
    "location": "Sec. 5.1–5.2, pp.7–8",
    "confidence": "high",
    "justification": "Statements: SMT-based logical equivalence with the ground truth (E3), checked against manual inspection of 86 outputs. Proofs: Lean acceptance as-is, with the symbolic engine filling diagrammatic gaps. Failed Elements proofs were repaired by hand and the edit similarity measured. This is not syntactic-only."
  },
  "metrics": {
    "value": ["% of statements proved logically equivalent to ground truth (E3)", "one-directional implication counts (Tgt ⇒ Tpred, Tpred ⇒ Tgt)", "approximate equivalence: ratio of pre/postcondition clauses proved", "E3 false-negative rate vs. human judgment", "% proofs accepted by Lean", "Levenshtein ratio between autoformalized and repaired proofs (median, 75th percentile)"],
    "basis": "stated",
    "evidence": "This gives us an estimated false negative rate of 15.8%.",
    "location": "Sec. 5.1–5.2, pp.7–8; Fig. 3 p.7; Appendix F.1, p.39",
    "confidence": "high",
    "justification": ""
  },
  "headline_results": {
    "value": "Statements (E3-proved equivalence, 5-shot): GPT-4 18.9%, GPT-4V 21.0% overall (Elements 16.3% / 20.9%; UniGeo 20.0% / 21.0%); 0-shot 2.8% / 4.2%. Proofs (5-shot): UniGeo 25% (GPT-4) / 31% (GPT-4V); Elements 2/43 for both; overall 18.8% / 23.1%. Median Levenshtein ratio of failed Elements proofs to their repaired versions: 61.7% (GPT-4) / 64.0% (GPT-4V). E3 false-negative rate about 15.8% (3 of 19 truly correct).",
    "basis": "stated",
    "evidence": "With 5-shot prompting, GPT-4 can autoformalize only 18.9% of the theorems correctly ... GPT-4V can autoformalize 23.1% of LeanEuclid proofs correctly",
    "location": "Sec. 1 p.3; Table 1 p.7; Table 2 p.8; Sec. 5.2 p.8",
    "confidence": "high",
    "justification": ""
  },
  "human_in_the_loop": {
    "value": "human only in evaluation",
    "basis": "inferred",
    "evidence": "We manually repaired each incorrectly autoformalized proof from Elements, attempting to make as few alterations as required.",
    "location": "Sec. 5.2, p.8; Sec. 5.1 p.7",
    "confidence": "medium",
    "justification": "Generation is automatic. Humans validate E3 on a sample and repair failed proofs. Inputs were also manually curated beforehand (shortened Elements text, added UniGeo diagram details), which is dataset preparation, not interaction during generation."
  },
  "research_type": {
    "value": "validation research",
    "basis": "inferred",
    "evidence": "Using LeanEuclid, we experimentally investigate the capability of GPT-4 (OpenAI, 2023) and GPT-4V (with vision)",
    "location": "Sec. 1, p.3",
    "confidence": "high",
    "justification": "New benchmark and evaluation technique validated in a lab setting."
  },
  "research_method": {
    "value": "controlled experiment/benchmark evaluation",
    "basis": "inferred",
    "evidence": "To see how well E3 correlates with human evaluation, we manually evaluate a sample of formalized theorems from Elements",
    "location": "Sec. 5.1, p.7",
    "confidence": "high",
    "justification": "Benchmark evaluation plus prototyping of the Lean/SMT system and a small validation of the evaluator."
  },
  "quality_checklist": {
    "q1_method_clearly_described": {"value": "yes", "basis": "inferred", "evidence": "The complete prompt template is in Appendix D.", "location": "Sec. 4.1 p.6; Appendices A, D", "confidence": "high", "justification": "Full axiom list, prompts, model versions and dates are given. Minor gaps: number of runs ('rounds') and decoding settings."},
    "q2_empirical_evidence": {"value": "yes", "basis": "stated", "evidence": "Table 1. Percentage of proved semantic equivalences from autoformalized theorem statements from Elements and UniGeo.", "location": "Tables 1–2, pp.7–8", "confidence": "high", "justification": ""},
    "q3_peer_review_status_identifiable": {"value": "yes", "basis": "stated", "evidence": "Proceedings of the 41 st International Conference on Machine Learning, Vienna, Austria. PMLR 235, 2024.", "location": "p.1", "confidence": "high", "justification": ""}
  },
  "artifacts_released": {
    "value": {"code": "https://github.com/loganrjmurphy/LeanEuclid", "data": "https://github.com/loganrjmurphy/LeanEuclid (LeanEuclid, including the shortened Elements texts)", "models": "not applicable"},
    "basis": "stated",
    "evidence": "The data and code are available at https://github.com/loganrjmurphy/LeanEuclid.",
    "location": "Abstract, p.1",
    "confidence": "high",
    "justification": ""
  },
  "stated_limitations": {
    "value": ["LeanEuclid (173 examples) is too small for fine-tuning-based approaches", "E3 is incomplete: false negatives of about 15%, and it cannot apply some construction rules", "Approximate equivalence only works when the bound variables match in number and type", "SMT results cannot be fully certified by Lean", "System E is a proof system, not a specification language, so statements are verbose and error-prone", "The ground truth cannot anticipate every valid formalization", "No new model is proposed"],
    "basis": "stated",
    "evidence": "Nevertheless, more data examples are necessary for finetuning-based approaches.",
    "location": "Sec. 7 p.9; footnotes 1, 5 pp.4, 6; Sec. 5.1 p.8; Appendix E.2 p.37",
    "confidence": "high",
    "justification": ""
  },
  "stated_future_work": {
    "value": ["Automatically translate existing geometry datasets (e.g., AlphaGeometry's synthetic data) into LeanEuclid", "Have LLMs use Lean feedback to improve autoformalization", "Neural theorem provers / proof repair tools on LeanEuclid", "Build similar equivalence tools for other domains with a suitable formal theory", "Domain-agnostic ideas: visual modality, retrieval, learning from feedback"],
    "basis": "stated",
    "evidence": "the LeanEuclid benchmark paves the way for future modeling efforts, such as having LLMs incorporate feedback from Lean to improve autoformalization.",
    "location": "Sec. 7, p.9; Sec. 5.1–5.2, pp.8–9",
    "confidence": "high",
    "justification": ""
  },
  "document_level_relevance": {
    "value": "High. (1) Elements Book I is formalized as an ordered chain of 48 interdependent propositions; each proof may use all earlier propositions, which the prompt provides. (2) It handles a characteristic gap in informal texts: steps left implicit (here diagrammatic) are delegated to an SMT engine so the LLM only formalizes explicit steps. This is an analogue of 'obvious' steps in research papers. (3) Faithful formalization of a whole book surfaced a real logical gap in Euclid (Prop. 24). (4) Automatic semantic equivalence checking (E3) addresses evaluation at scale. Caveat: dependencies are ground-truth statements, not the model's own earlier outputs.",
    "basis": "inferred",
    "evidence": "The language model now only needs to autoformalize the explicit textual proof steps, leaving the \"obvious\" implicit reasoning to the symbolic engine.",
    "location": "Sec. 1, p.2; Sec. 3.4, p.6; Appendix B, pp.18–20",
    "confidence": "medium",
    "justification": "Mapping these points to document-level formalization is my interpretation."
  },
  "candidate_keywords": {
    "value": ["Euclidean geometry", "Lean 4", "formal system E", "SMT solvers", "diagrammatic reasoning gaps", "automatic semantic equivalence checking", "proof autoformalization", "multimodal (vision) LLMs", "benchmark"],
    "basis": "inferred",
    "evidence": "we introduce an SMT-based symbolic engine for automatically evaluating the semantics of theorem statements in Euclidean geometry.",
    "location": "Sec. 1 Contributions, p.3",
    "confidence": "high",
    "justification": "Keywords chosen to describe the approach."
  },
  "reviewer_flags": [
    {"flag": "INTERNAL INCONSISTENCY: the main text says 'The remaining 41 proofs from Elements required some degree of repair' (43 − 2 = 41), but Appendix F.1 says 'For the remaining 43 proofs'.", "location": "Sec. 5.2 p.8 vs Appendix F.1 p.39"},
    {"flag": "The benchmark has 173 items, but the evaluation uses 143 (43 Elements + 100 UniGeo), because 5 Elements propositions and 25 UniGeo problems serve as few-shot examples. The abstract and intro cite 173. The Table 1 percentages match n=43 and n=100 (e.g., 7/43 = 16.3%).", "location": "Sec. 3.4 p.6; Sec. 5.1–5.2 pp.7–8"},
    {"flag": "The claim that E3 'correlates well with human evaluation' rests on 86 Elements statements (GPT-4 + GPT-4V 5-shot). The '15.8% false-negative rate' is 3 of 19 truly correct cases. No correlation statistic, no UniGeo check, and the graders (presumably the authors) are not identified.", "location": "Sec. 1 p.2; Sec. 5.1 p.7"},
    {"flag": "Strong novelty claim: 'we are the first to evaluate the semantics of autoformalized statements reliably and automatically'. The method is domain-specific to system E. Compare with Paper 6 (Li et al. 2024), which also uses ATP-based equivalence.", "location": "Sec. 2, p.3"},
    {"flag": "Inputs were manually curated. The Elements statement text was shortened ('we manually removed the majority of the \"proof\" portion'), and UniGeo texts had missing diagram details added by hand. Results therefore reflect curated inputs, not raw text.", "location": "Appendix D.1 p.23; Sec. 3.4 p.6"},
    {"flag": "Proof results on Elements are tiny (2/43 for both models). The overall 18.8% / 23.1% proof rates are driven by UniGeo, which the authors call 'generally easier'. Proof formalization receives the ground-truth statement, so it is not end-to-end.", "location": "Sec. 5.2, p.8"},
    {"flag": "Unclear experimental protocol: 'two rounds of autoformalization with GPT-4 (1-shot) yielded 67 rejected predictions'. The number of runs per setting is not defined and decoding settings are not given.", "location": "Sec. 5.1, p.7"},
    {"flag": "Contamination: the authors argue it is unlikely because LeanEuclid was not public during the experiments. The informal sources (Elements, UniGeo) are public.", "location": "Sec. 7, p.9"},
    {"flag": "Important details are only in the appendices: the full E axiom set (and the authors' added or strengthened rules), the E3 false negatives/positives, the unsatisfiable-statement examples, and the prompts.", "location": "Appendices A, D, E"},
    {"flag": "Categorization: paper_type (method+resource vs resource; the authors say 'benchmark ... rather than ... a novel model') and scope (Book I is chapter-like, but each item is formalized separately).", "location": "Sec. 7, p.9"},
    {"flag": "Author overlap: Zhaoyu Li is a co-author of both this paper and Paper 6.", "location": "—"}
  ]
}
```

---

## Paper 6 — Li et al. (2024), *Autoformalizing Mathematical Statements by Symbolic Equivalence and Semantic Consistency*

```json
{
  "bibliographic": {
    "title": {"value": "Autoformalizing Mathematical Statements by Symbolic Equivalence and Semantic Consistency", "basis": "stated", "evidence": "Autoformalizing Mathematical Statements by Symbolic Equivalence and Semantic Consistency", "location": "Title, p.1", "confidence": "high", "justification": ""},
    "authors": {"value": ["Zenan Li", "Yifan Wu", "Zhaoyu Li", "Xinming Wei", "Fan Yang", "Xian Zhang", "Xiaoxing Ma"], "basis": "stated", "evidence": "Zenan Li1∗ Yifan Wu2∗ Zhaoyu Li3 Xinming Wei2 Fan Yang4 Xian Zhang4 Xiaoxing Ma1", "location": "Author block, p.1", "confidence": "high", "justification": "Nanjing University, Peking University, University of Toronto, Microsoft Research Asia. The file name has no year."},
    "year_first_version": {"value": 2024, "basis": "stated", "evidence": "38th Conference on Neural Information Processing Systems (NeurIPS 2024). ... arXiv:2410.20936v2 [cs.CL] 6 Dec 2024", "location": "p.1", "confidence": "high", "justification": "This PDF is arXiv v2; the v1 date is not shown, but both versions are from 2024."},
    "venue": {"value": "NeurIPS 2024 (38th Conference on Neural Information Processing Systems)", "basis": "stated", "evidence": "38th Conference on Neural Information Processing Systems (NeurIPS 2024).", "location": "Footer, p.1", "confidence": "high", "justification": ""},
    "venue_type": {"value": "conference", "basis": "stated", "evidence": "38th Conference on Neural Information Processing Systems (NeurIPS 2024).", "location": "Footer, p.1", "confidence": "high", "justification": ""},
    "peer_review_status": {"value": "peer-reviewed", "basis": "inferred", "evidence": "We appreciate the anonymous reviewers for their valuable insights and helpful comments.", "location": "Acknowledgment, p.10", "confidence": "high", "justification": "NeurIPS main conference, and the paper includes the NeurIPS checklist."},
    "arxiv_id": {"value": "2410.20936v2", "basis": "stated", "evidence": "arXiv:2410.20936v2 [cs.CL] 6 Dec 2024", "location": "p.1", "confidence": "high", "justification": ""},
    "doi": {"value": "not reported", "basis": "stated", "evidence": "", "location": "", "confidence": "high", "justification": ""}
  },
  "eligibility": {
    "decision": "include",
    "exclusion_codes": [],
    "reason": "Proposes and evaluates a method for selecting the best LLM autoformalization (NL → Isabelle/HOL statement) among sampled candidates. English. E5 cannot be checked because of the placeholder date range.",
    "basis": "stated",
    "evidence": "we introduce a novel framework that scores and selects the best result from k autoformalization candidates based on two complementary self-consistency methods: symbolic equivalence and semantic consistency.",
    "location": "Abstract, p.1",
    "confidence": "high",
    "justification": ""
  },
  "paper_type": {
    "value": "method",
    "basis": "stated",
    "evidence": "introducing two self-consistency methods, symbolic equivalence and semantic consistency, and three combination strategies to enhance LLM autoformalization performance",
    "location": "Sec. 1 contributions, p.3",
    "confidence": "high",
    "justification": "Existing datasets only, no new dataset."
  },
  "ai_strategy": {
    "value": ["prompting", "neuro-symbolic", "Other: sample-then-rerank (self-consistency selection over k=10 candidates)"],
    "basis": "inferred",
    "evidence": "symbolic equivalence identifies the logical homogeneity among autoformalization candidates using automated theorem provers, and semantic consistency evaluates the preservation of the original meaning by informalizing the candidates",
    "location": "Abstract p.1; Sec. 3, pp.3–5; Sec. 4.1 p.6",
    "confidence": "high",
    "justification": "Prompting: 8-shot prompts at temperature 0.7, k=10 samples. Neuro-symbolic: ATPs (Isabelle tactics, Sledgehammer, Z3, CVC5) check logical equivalence between candidates, after statement standardization and bipartite variable matching. Semantic consistency back-translates each candidate with an LLM and compares BERT embeddings. There is no repair loop: candidates are scored and ranked once, so this is not fixed-pipeline-with-feedback (the checks select rather than regenerate) and not agentic."
  },
  "models_used": {
    "value": [
      {"name": "Mistral-7B", "weights": "open", "size": "7B"},
      {"name": "Llemma-34B", "weights": "open", "size": "34B"},
      {"name": "DeepSeek-v2", "weights": "not reported", "size": "not reported"},
      {"name": "Codex (completion API)", "weights": "closed", "size": "not reported"},
      {"name": "GPT-4 (version 0710)", "weights": "closed", "size": "not reported"},
      {"name": "BERT (pretrained, for embeddings)", "weights": "open", "size": "not reported"}
    ],
    "basis": "stated",
    "evidence": "including Mistral-7B [69], Llemma-34B [45], DeepSeek-v2 [70], Codex (completion api) [22], and GPT-4 (version 0710) [71].",
    "location": "Sec. 4.1, p.6",
    "confidence": "medium",
    "justification": "The paper only says the five models are 'proprietary or open-source' and does not label each one. Open/closed for Mistral, Llemma, Codex and GPT-4 is inferred from the names and the 'completion api' remark. The model used for informalization is not explicitly named (presumably the same LLM)."
  },
  "feedback_signals": {
    "value": ["semantic equivalence check", "back-translation (informalization) consistency"],
    "basis": "stated",
    "evidence": "An autoformalization result is accurate if it can be re-informalized to a version consistent with the original statement in natural language.",
    "location": "Sec. 3.1–3.2, pp.4–5",
    "confidence": "high",
    "justification": "Both signals are used to rank and select candidates, not to regenerate them. The equivalence check compares candidates with each other, not with a reference."
  },
  "context_handling": {
    "value": "none",
    "basis": "inferred",
    "evidence": "As a mathematician familiar with Isabelle, your task is to translate the natural language problem into an Isabelle language version.",
    "location": "Appendix F, Prompt 1, p.17",
    "confidence": "high",
    "justification": "Each problem is formalized in isolation with fixed 8-shot examples. The authors list the lack of library knowledge as a limitation and suggest retrieval as a remedy (Appendix B)."
  },
  "formalized_object": {
    "value": ["theorem/lemma statement"],
    "basis": "stated",
    "evidence": "A stream of research focuses on autoformalizing mathematical statements",
    "location": "Title; Sec. 2, p.3; Fig. 1, p.2",
    "confidence": "high",
    "justification": "Problem statements (including the stated answer) are turned into Isabelle theorem statements; proofs are not formalized."
  },
  "scope": {
    "value": "set of independent problems",
    "basis": "inferred",
    "evidence": "We randomly select a subset of 400 problems from the dataset to serve as our benchmark.",
    "location": "Sec. 4.1, p.6",
    "confidence": "high",
    "justification": ""
  },
  "input_domain": {
    "value": "competition math",
    "basis": "inferred",
    "evidence": "It contains 488 Olympiad-level mathematical problems, each equipped with a formal statement as an oracle in Isabelle and Lean.",
    "location": "Sec. 4.1, p.6",
    "confidence": "high",
    "justification": "MATH (competition-style high-school problems across 7 categories, difficulty levels 1–5) and miniF2F (Olympiad-level)."
  },
  "input_format": {
    "value": ["natural language", "LaTeX"],
    "basis": "inferred",
    "evidence": "Natural language version: \"Find the product of 0.\\\\overline{6} and 6. The answer is 4.\"",
    "location": "Fig. 1, p.2; Appendix E examples",
    "confidence": "high",
    "justification": "Problem text with inline LaTeX, and for MATH the final answer appended."
  },
  "target_formal_system": {
    "value": ["Isabelle/HOL"],
    "basis": "stated",
    "evidence": "the equivalence checker integrates 12 tactics ... provided in Isabelle/HOL [74], as well as two SMT solvers Z3 [29] and CVC5 [30].",
    "location": "Sec. 4.1 Implementation, p.7",
    "confidence": "high",
    "justification": "Lean 4 is named as future work."
  },
  "libraries_used": {
    "value": "not reported (Isabelle/HOL standard library implied)",
    "basis": "inferred",
    "evidence": "LLMs lack the knowledge of formal library.",
    "location": "Appendix B, p.15",
    "confidence": "low",
    "justification": "No imports or library setup are described; the examples use HOL constants (powr, dvd, real)."
  },
  "datasets_benchmarks": {
    "value": [
      {"name": "MATH (random subset of 400 problems)", "status": "existing"},
      {"name": "miniF2F (488 problems, Isabelle oracle statements)", "status": "existing"}
    ],
    "basis": "stated",
    "evidence": "We evaluate the proposed methods on the MATH [23] and miniF2F [25] datasets",
    "location": "Sec. 4.1, p.6",
    "confidence": "high",
    "justification": "The paper does not say whether all 488 miniF2F problems (valid + test) were evaluated or only one split."
  },
  "evaluation_types": {
    "value": ["semantic-human", "semantic-automatic"],
    "basis": "stated",
    "evidence": "the MATH dataset does not contain aligned formal statements, we manually check each formalization result. For the miniF2F dataset, the correctness is automatically derived by checking the symbolic equivalence",
    "location": "Sec. 4.1 Metric, pp.6–7",
    "confidence": "high",
    "justification": "MATH: manual correctness check by humans. miniF2F: ATP-proved equivalence with the oracle. Syntactic validity is not reported as a separate metric."
  },
  "metrics": {
    "value": ["n@k accuracy (n = 1, 2, 3; k = 10)", "pass@k curves (k up to ~10+)", "average labeling cost σ and relative labeling efficiency E = 1 − σ/σ̃"],
    "basis": "stated",
    "evidence": "We use the unbiased n@k accuracy (with k generations) for performance evaluation",
    "location": "Sec. 4.1 p.6; RQ3 p.8; Fig. 2 p.2",
    "confidence": "high",
    "justification": ""
  },
  "headline_results": {
    "value": "1@k with k=10, GPT-4: MATH baseline 37.5 → SymEq 42.0 → log-comb 45.3; miniF2F 32.9 → 41.1 → 43.6. Best MATH 1@k: Codex SymEq 46.1, log-comb 49.4. Gains of +7.8 (MATH) and +10.7 (miniF2F) for GPT-4 over the baseline. Relative labeling efficiency of log-comb: 8.4–21.9%.",
    "basis": "stated",
    "evidence": "our combination strategy can achieve final improvements up to 7.8% and 10.7% using GPT-4 compared with the baseline approaches.",
    "location": "Table 1 p.7; Fig. 5 p.8; Table 3 p.9; Sec. 1 p.2",
    "confidence": "high",
    "justification": "I checked +7.8 = 45.3 − 37.5 and +10.7 = 43.6 − 32.9."
  },
  "human_in_the_loop": {
    "value": "human only in evaluation",
    "basis": "stated",
    "evidence": "we manually check each formalization result.",
    "location": "Sec. 4.1 Metric, p.7",
    "confidence": "high",
    "justification": "The method is fully automatic; humans label correctness on MATH."
  },
  "research_type": {
    "value": "validation research",
    "basis": "inferred",
    "evidence": "we conduct a series of experiments to answer the following four research questions",
    "location": "Sec. 4, p.6",
    "confidence": "high",
    "justification": "Novel technique evaluated on benchmarks."
  },
  "research_method": {
    "value": "controlled experiment/benchmark evaluation",
    "basis": "inferred",
    "evidence": "RQ1: Efficacy – Compared with baselines and alternatives, do our proposed methods ... achieve better autoformalization performance?",
    "location": "Sec. 4, p.6",
    "confidence": "high",
    "justification": "Comparison against a baseline and two alternatives, plus ablations (combination strategies, α sweep, ATP strength)."
  },
  "quality_checklist": {
    "q1_method_clearly_described": {"value": "yes", "basis": "inferred", "evidence": "The overall procedure of our autoformalization framework is presented in Algorithm 1.", "location": "Sec. 3 / Algorithm 1, pp.5–6; Appendix F", "confidence": "medium", "justification": "Algorithm, ATP configuration, prompts and sampling settings are given. Gaps: which model does informalization, which BERT variant, the 8 few-shot examples are referenced but not printed in this PDF, and the human labeling protocol for MATH."},
    "q2_empirical_evidence": {"value": "yes", "basis": "stated", "evidence": "Table 1: Performance (n@k) of our methods (SymEq and SemCo) and comparison methods", "location": "Tables 1–4, Figs. 4–6", "confidence": "high", "justification": "No statistical significance (the checklist answers 'No')."},
    "q3_peer_review_status_identifiable": {"value": "yes", "basis": "stated", "evidence": "38th Conference on Neural Information Processing Systems (NeurIPS 2024).", "location": "p.1", "confidence": "high", "justification": ""}
  },
  "artifacts_released": {
    "value": {"code": "https://github.com/Miracle-Messi/Isa-AutoFormal", "data": "https://github.com/Miracle-Messi/Isa-AutoFormal (same repository)", "models": "not applicable"},
    "basis": "stated",
    "evidence": "The data and code are available at https://github.com/Miracle-Messi/Isa-AutoFormal",
    "location": "Abstract, p.1",
    "confidence": "medium",
    "justification": "The NeurIPS checklist says 'The paper does not release new assets up to now', which conflicts with the abstract (see reviewer_flags)."
  },
  "stated_limitations": {
    "value": ["LLMs lack knowledge of the formal library (non-existent or unknown definitions)", "Autoformalization is more than translation; it requires reasoning and modeling", "ATPs are too weak: they fail to prove some trivial equivalences (e.g., powr vs ^, log vs ln, type inference of numerals)", "Embeddings may miss small but crucial notational differences", "Evaluation still needs humans (formalizations can be equivalent yet oversimplified)", "No statistical significance because of evaluation cost"],
    "basis": "stated",
    "evidence": "ATPs are not strong enough for automation.",
    "location": "Appendix B, p.15; Appendix E, pp.16–22; NeurIPS checklist Q7, p.25",
    "confidence": "high",
    "justification": ""
  },
  "stated_future_work": {
    "value": ["Support other provers such as Lean 4", "Integrate stronger or fine-tuned LLMs (e.g., ProofGPT, MMA)", "Use the framework to synthesize higher-quality aligned informal–formal datasets", "Advanced retrieval mechanisms or more translation pairs with fine-tuning for library knowledge"],
    "basis": "stated",
    "evidence": "Extending the framework to support additional theorem provers, such as Lean 4",
    "location": "Sec. 5, p.9; Appendix B, p.15",
    "confidence": "high",
    "justification": ""
  },
  "document_level_relevance": {
    "value": "Low. Problems are independent competition statements. Indirectly relevant: (1) ATP-based equivalence checking between candidate formalizations could support consistency checks across items. (2) The authors identify missing library knowledge as a key failure mode, which matters more for interdependent content.",
    "basis": "inferred",
    "evidence": "the LLMs may still not generate one correct formalization for some problems due to not knowing the existing functions or definitions in formal library",
    "location": "Appendix B, p.15",
    "confidence": "medium",
    "justification": "The paper does not address document-level formalization; this relevance is my interpretation."
  },
  "candidate_keywords": {
    "value": ["self-consistency", "candidate reranking", "symbolic equivalence (ATP/SMT)", "back-translation / informalization", "embedding similarity", "Isabelle/HOL", "competition math", "n@k / pass@k", "labeling efficiency"],
    "basis": "inferred",
    "evidence": "we propose a novel framework that establishes the self-consistency of autoformalization from two innovative and complementary dimensions: symbolic equivalence and semantic consistency.",
    "location": "Sec. 1, p.2",
    "confidence": "high",
    "justification": "Keywords chosen to describe the approach."
  },
  "reviewer_flags": [
    {"flag": "Evaluation may favour the method: on miniF2F, a candidate counts as correct only if ATPs prove it equivalent to the oracle, and SymEq selects candidates using the same ATP equivalence machinery. Candidates whose equivalences are ATP-provable are favoured by both selection and scoring. This is my interpretation, but it may explain why SymEq's gains are larger on miniF2F.", "location": "Sec. 4.1 Metric, p.7"},
    {"flag": "Hyperparameter chosen on test data: the paper says α 'can be tuned based on the validation set', but α=0.5 is fixed from the α-sweep on the MATH evaluation results (Fig. 4). No separate validation set is described.", "location": "Sec. 3.3 p.5; Sec. 4.2 RQ2 p.8"},
    {"flag": "The abstract's '0.22–1.35x relative improvements' could not be traced to specific table/figure pairs. For example, Mistral miniF2F log-comb vs baseline gives (18.0 − 7.5)/7.5 = 1.40, which exceeds the stated upper bound. Please check which comparisons the range refers to.", "location": "Abstract p.1; Table 1 p.7; Fig. 5 p.8"},
    {"flag": "Possible figure/table mismatch in Fig. 5. On miniF2F, where all 15 bar labels can be read, the 'SemCo' bars (7.5, 20.5, 27.6, 29.7, 34.8) do not match Table 1's SemCo 1@k (8.8, 27.2, 27.6, 33.2, 34.9); several match other columns (Cluster/Naïve). The 'SymEq' bar for Llemma (31.2) also differs from Table 1 (32.0). On MATH, Llemma 35.4 and Codex 42.6 match Table 1's Cluster rather than SemCo (36.5, 44.9). I could not reliably read the MATH Mistral log-comb label, so I cannot check the text's '22.6%' improvement. Readings come from text extraction; please verify them visually.", "location": "Fig. 5 p.8 vs Table 1 p.7; Sec. 4.2 p.8"},
    {"flag": "The claim that 'SymEq demonstrates superior performance on all cases' is slightly overstated: SemCo beats or ties SymEq for some n>1 (e.g., MATH Mistral 3@k 38.8 vs 37.9; GPT-4 3@k tie at 54.5; Llemma 2@k tie at 46.1).", "location": "Sec. 4.2 RQ1 and Table 1, p.7"},
    {"flag": "Human labeling on MATH is not described (who, how many annotators, agreement), and the authors themselves show an expert mislabeling (Example 6). Labels are 'incorrect' for some miniF2F oracles too (Examples 7–8).", "location": "Sec. 4.1 p.7; Appendix E pp.17–20"},
    {"flag": "Inconsistent baseline: log-probability ranking for open models, but prompting the model to rank for Codex and GPT-4. Baseline strength therefore differs by model.", "location": "Sec. 4.1 Baseline, p.7"},
    {"flag": "Contamination: MATH and miniF2F (including the Isabelle oracle statements) are public; this is not discussed.", "location": "Sec. 4.1, p.6"},
    {"flag": "Artifact inconsistency: the abstract gives a GitHub link, while the NeurIPS checklist says 'We will public the code' and 'The paper does not release new assets up to now'.", "location": "Abstract p.1; Checklist Q4, Q13, pp.24, 28"},
    {"flag": "Small single runs: k=10 at temperature 0.7, no repeated sampling or error bars (checklist Q7 'No'). MATH category and difficulty subsets have 32–111 problems.", "location": "Tables 2, 4; Checklist Q7"},
    {"flag": "Categorization: coded as prompting + neuro-symbolic + Other (rerank). The ATP and back-translation checks select among candidates rather than feed back into regeneration, so I did not code fixed-pipeline-with-feedback.", "location": "—"}
  ]
}
```

---

# Batch 3 (papers 7–10)

## Paper 7 — Wang, Brown, Kaliszyk & Urban (2020), *Exploration of Neural Machine Translation in Autoformalization of Mathematics in Mizar*

```json
{
  "bibliographic": {
    "title": {"value": "Exploration of Neural Machine Translation in Autoformalization of Mathematics in Mizar", "basis": "stated", "evidence": "Exploration of Neural Machine Translation in Autoformalization of Mathematics in Mizar", "location": "Title, p.1 (printed p.85)", "confidence": "high", "justification": ""},
    "authors": {"value": ["Qingxiang Wang", "Chad Brown", "Cezary Kaliszyk", "Josef Urban"], "basis": "stated", "evidence": "Qingxiang Wang ... Chad Brown ... Cezary Kaliszyk ... Josef Urban", "location": "Author block, p.1", "confidence": "high", "justification": "University of Innsbruck; CIIRC, Czech Technical University in Prague; University of Warsaw. File name is af_mizar.pdf (no author or year)."},
    "year_first_version": {"value": 2020, "basis": "stated", "evidence": "CPP '20, January 20–21, 2020, New Orleans, LA, USA © 2020 Copyright held by the owner/author(s).", "location": "p.1 footer", "confidence": "medium", "justification": "The PDF shows only the CPP 2020 proceedings version. It does not say whether an earlier preprint exists; please check before applying E5."},
    "venue": {"value": "Proceedings of the 9th ACM SIGPLAN International Conference on Certified Programs and Proofs (CPP '20), pp. 85–98", "basis": "stated", "evidence": "In Proceedings of the 9th ACM SIGPLAN International Conference on Certified Programs and Proofs (CPP '20), January 20–21, 2020", "location": "ACM Reference Format, p.1", "confidence": "high", "justification": ""},
    "venue_type": {"value": "conference", "basis": "stated", "evidence": "International Conference on Certified Programs and Proofs", "location": "p.1", "confidence": "high", "justification": ""},
    "peer_review_status": {"value": "peer-reviewed", "basis": "inferred", "evidence": "We thank the anonymous reviewers for their helpful comments on improving the presentation of this paper.", "location": "Acknowledgement, p.13 (printed p.97)", "confidence": "high", "justification": "ACM CPP proceedings plus thanks to anonymous reviewers."},
    "arxiv_id": {"value": "not reported", "basis": "stated", "evidence": "", "location": "", "confidence": "high", "justification": ""},
    "doi": {"value": "10.1145/3372885.3373827", "basis": "stated", "evidence": "https://doi.org/10.1145/3372885.3373827", "location": "p.1", "confidence": "high", "justification": ""}
  },
  "eligibility": {
    "decision": "include",
    "exclusion_codes": [],
    "reason": "Trains and evaluates neural machine translation models that translate LaTeX mathematical sentences into Mizar statements, and introduces informal-to-formal datasets. English. E5 cannot be checked because of the placeholder date range; at 2020 this paper is the most likely of the batch to fall outside it.",
    "basis": "stated",
    "evidence": "In this paper we share several experiments trying to automatically translate informal mathematics into formal mathematics.",
    "location": "Abstract, p.1",
    "confidence": "high",
    "justification": "Note that one of the four experiments (Mizar → TPTP, Sec. 5) is formal-to-formal; the paper is included because of the LaTeX → Mizar experiments (Sec. 4)."
  },
  "paper_type": {
    "value": "method+resource",
    "basis": "inferred",
    "evidence": "To train these models we also prepared four informal-to-formal datasets. ... we develop a custom type-elaboration mechanism and integrate it in the supervised translation.",
    "location": "Abstract, p.1",
    "confidence": "medium",
    "justification": "Mostly an empirical comparison of three existing NMT models (which alone would be evaluation-only), but the paper also introduces four datasets and a new type-elaboration data-augmentation mechanism."
  },
  "ai_strategy": {
    "value": ["pre-LLM neural", "Other: unsupervised NMT (denoising + back-translation training on non-aligned corpora; XLM with masked-LM pretraining)", "Other: training-time data augmentation loop filtered by a symbolic type elaborator (Mizar → TPTP experiment only)"],
    "basis": "inferred",
    "evidence": "We conducted our experiments against three established neural network-based machine translation models that are known to deliver competitive results on translating between natural languages.",
    "location": "Abstract p.1; Sec. 3, pp.6–8; Sec. 5.4, p.11",
    "confidence": "high",
    "justification": "All three models (LSTM seq2seq NMT, Transformer UNMT, XLM) are trained by the authors on their own corpora; no pretrained LLM is used. The Sec. 5 loop (train → beam search → transform → elaborate → back-translate → add to training data) runs at training time and is not an inference-time repair loop, so it is neither fixed-pipeline-with-feedback nor agentic. I did not code neuro-symbolic because the elaborator acts as a type-checking filter of generated data; if you count type elaboration as 'beyond just running the checker', add it."
  },
  "models_used": {
    "value": [
      {"name": "NMT (Luong et al. TensorFlow seq2seq; 2-layer LSTM, 1024 hidden units, attention, bi-directional encoder)", "weights": "trained by the authors; trained weights not released", "size": "not reported (parameter count)"},
      {"name": "UNMT (Lample et al. 2018; Transformer architecture, fastText embeddings)", "weights": "trained by the authors; trained weights not released", "size": "not reported"},
      {"name": "XLM (Lample & Conneau 2019; masked-LM pretraining + back-translation)", "weights": "trained by the authors; trained weights not released", "size": "not reported"}
    ],
    "basis": "stated",
    "evidence": "Our NMT experiment uses 2-layer LSTM cells in both the encoder and the decoder. The dimension of hidden vectors in a LSTM cell is 1024.",
    "location": "Sec. 3.2 p.7; Sec. 3.3 pp.7–8; Sec. 3.4 p.8",
    "confidence": "medium",
    "justification": "The implementations are public frameworks (TensorFlow, PyTorch), but the paper does not release the trained models. Hyperparameters are given only for NMT."
  },
  "feedback_signals": {
    "value": ["none (all LaTeX → Mizar experiments)", "Other: type-elaboration success (boolean) used to select beam-search outputs added to the training data (Mizar → TPTP experiment only)"],
    "basis": "inferred",
    "evidence": "Our Elaborator takes a TPTP-THF pseudo-formula as input and returns a boolean value indicating whether the pseudo-formula can be elaborated or not.",
    "location": "Sec. 5.4, p.11",
    "confidence": "high",
    "justification": "The informal → formal models use no checker or other feedback (Mizar is not compiled at all). The elaborator signal only exists in the formal → formal experiment and feeds retraining, not regeneration."
  },
  "context_handling": {
    "value": "none",
    "basis": "inferred",
    "evidence": "We have so far not experimented with the inclusion of other features such as the syntax tree of a formula or the required environment declaration of a statement.",
    "location": "Sec. 7, p.12",
    "confidence": "high",
    "justification": "Sentences are translated one by one with no library premises or Mizar environment declarations. The authors note that a single Mizar statement is hard to compile without its environment (Sec. 2.3, p.4) and leave this to future work."
  },
  "formalized_object": {
    "value": ["theorem/lemma statement", "definition", "Other: other Mizar sentences (clusters, reservations, top-level proof statements)"],
    "basis": "inferred",
    "evidence": "a tool that can translate theorems and top-level proof statements from a Mizar article into artificial LaTeX sentences.",
    "location": "Sec. 2.1, p.3; Table 2, p.5; Sec. 2.2, p.4",
    "confidence": "medium",
    "justification": "Synthetic dataset: every statement type in Mizar articles (Table 2 shows cluster, let, mode, attr definitions and formulas). ProofWiki aligned set: theorem statements only. Whole proofs are not translated."
  },
  "scope": {
    "value": "set of independent problems",
    "basis": "inferred",
    "evidence": "given an informal mathematical sentence, we translate it into a formal sentence that has the potential to be further formalized into a proof assistant.",
    "location": "Sec. 1, p.1",
    "confidence": "medium",
    "justification": "Sentence-level translation; each sentence is translated independently even though the sentences come from whole Mizar articles. 'single item' would also be defensible."
  },
  "input_domain": {
    "value": "Other: library-level mathematics (Mizar Mathematical Library rendered as synthetic LaTeX) and ProofWiki theorems (point-set topology, lattice theory)",
    "basis": "inferred",
    "evidence": "All the aligned theorems were in point-set topology and lattice theory.",
    "location": "Sec. 2.1–2.2, pp.3–4",
    "confidence": "medium",
    "justification": "The domain is formal-library content, not problem sets; 'mixed' would also be defensible."
  },
  "input_format": {
    "value": ["LaTeX"],
    "basis": "stated",
    "evidence": "In our context informal mathematics refers to human-written mathematical sentences in the LaTeX format",
    "location": "Abstract, p.1",
    "confidence": "high",
    "justification": "Note that in the main (synthetic) dataset the LaTeX is machine-generated from Mizar, not human-written (Sec. 2.1, p.4); ProofWiki sentences are MathJax LaTeX."
  },
  "target_formal_system": {
    "value": ["Other: Mizar", "Other: TPTP (FOF/THF, prefix format) in the formal → formal Mizar → TPTP experiment"],
    "basis": "stated",
    "evidence": "formal mathematics refers to statements in the Mizar language.",
    "location": "Abstract p.1; Sec. 2.3 p.4",
    "confidence": "high",
    "justification": ""
  },
  "libraries_used": {
    "value": ["Mizar Mathematical Library (MML), as the data source", "MPTP toolchain (Mizar → TPTP translation and back-translation)"],
    "basis": "stated",
    "evidence": "Mizar has more than 55 thousand theorem statements and more than 3 million lines of code in its Mizar Mathematical Library (MML)",
    "location": "Sec. 2, p.2; Sec. 2.3, p.4; Sec. 5.4, p.11",
    "confidence": "high",
    "justification": "The MML is used to build corpora, not as premises during translation."
  },
  "datasets_benchmarks": {
    "value": [
      {"name": "Synthetic LaTeX–Mizar dataset (1,056,478 sentence pairs, 605,232 unique)", "status": "introduced by this paper"},
      {"name": "ProofWiki–Mizar topology dataset (monolingual corpora + 330 aligned pairs)", "status": "introduced by this paper"},
      {"name": "ProofWiki–Mizar full dataset (monolingual corpora + 330 aligned pairs)", "status": "introduced by this paper"},
      {"name": "Mizar–TPTP dataset (53,994 pairs; formal → formal)", "status": "introduced by this paper"},
      {"name": "Bancerek's manual ProofWiki–MML theorem alignment (470 theorems)", "status": "existing (source)"}
    ],
    "basis": "stated",
    "evidence": "We prepared four datasets to test the above models.",
    "location": "Sec. 1 p.2; Tables 1, 3, 4, pp.3–5",
    "confidence": "high",
    "justification": "Release of the datasets is not stated."
  },
  "evaluation_types": {
    "value": ["semantic-automatic"],
    "basis": "inferred",
    "evidence": "It is noted that all the above three metrics only compare the syntactic closeness of a translated corpus from the reference corpus.",
    "location": "Sec. 4, p.8 (printed p.92)",
    "confidence": "medium",
    "justification": "Coded as semantic-automatic only because the protocol lists BLEU under that category. In reality these are reference-similarity metrics; the authors call them syntactic closeness. There is NO compile/type check of Mizar output and NO human evaluation (Section 1 mentions 'visual comparison', but no results are reported)."
  },
  "metrics": {
    "value": ["BLEU", "perplexity", "Levenshtein edit distance distribution (exact match = edit distance 0; ≤1, ≤2, ≤3)"],
    "basis": "stated",
    "evidence": "the BLEU rate [34], the perplexity score and the Levenshtein edit distance.",
    "location": "Sec. 4, p.8",
    "confidence": "high",
    "justification": ""
  },
  "headline_results": {
    "value": "Synthetic LaTeX → Mizar (2,000 test samples): NMT BLEU 70.9, exact match 65.2%; XLM 43.61 / 34.1%; UNMT 27.14 / 26.8%. ProofWiki → Mizar (131 samples, unsupervised only): 0% exact match for all models; best BLEU 7.87 (XLM, topology). Mizar → TPTP with type-elaboration augmentation: BLEU 42.3 (iter. 1) → 88.7 (iter. 3); exact matches 41 → 100 of 2,000 (Fig. 4).",
    "basis": "stated",
    "evidence": "we can see that NMT performs consistently better than both UNMT and XLM in all metrics.",
    "location": "Table 7 p.8; Table 8 p.9; Table 9 p.11; Fig. 4 p.12",
    "confidence": "high",
    "justification": "Exact-match counts for Mizar → TPTP are taken from Fig. 4 because Table 9's iteration-3 value conflicts with it (see reviewer_flags)."
  },
  "human_in_the_loop": {
    "value": "fully automatic",
    "basis": "inferred",
    "evidence": "Bancerek manually aligned 470 theorems",
    "location": "Sec. 2.2, p.4",
    "confidence": "high",
    "justification": "Translation is fully automatic. Humans only appear in creating the (pre-existing) ProofWiki–Mizar alignment, not in generation or evaluation."
  },
  "research_type": {
    "value": "validation research",
    "basis": "inferred",
    "evidence": "In Section 4 we show our preliminary experimental results for training the translation models with our datasets.",
    "location": "Sec. 1, p.2",
    "confidence": "medium",
    "justification": "Techniques evaluated on lab datasets. The paper calls itself exploratory/preliminary."
  },
  "research_method": {
    "value": "controlled experiment/benchmark evaluation",
    "basis": "inferred",
    "evidence": "We compare the three models introduced in Section 3 by three metrics",
    "location": "Sec. 4, p.8",
    "confidence": "high",
    "justification": ""
  },
  "quality_checklist": {
    "q1_method_clearly_described": {"value": "partial", "basis": "inferred", "evidence": "As we are still in the exploration phase, in this paper we will not cover detailed engineering aspects of implementing neural network models", "location": "Sec. 1, p.2", "confidence": "medium", "justification": "NMT configuration and the elaborator algorithm are described in detail. Missing: UNMT/XLM hyperparameters, XLM pretraining corpus, how UNMT/XLM were trained on the synthetic set, how the 330 ProofWiki pairs were split into the 131 evaluated samples."},
    "q2_empirical_evidence": {"value": "yes", "basis": "stated", "evidence": "Table 7 gives the metrics of a 2000-sample evaluation on the synthetic dataset.", "location": "Tables 7–9, Fig. 4", "confidence": "high", "justification": "Single runs, no variance reported."},
    "q3_peer_review_status_identifiable": {"value": "yes", "basis": "stated", "evidence": "CPP '20 ... We thank the anonymous reviewers", "location": "p.1; p.13", "confidence": "high", "justification": ""}
  },
  "artifacts_released": {
    "value": {"code": "not released", "data": "not released", "models": "not released"},
    "basis": "inferred",
    "evidence": "",
    "location": "whole paper",
    "confidence": "medium",
    "justification": "No URL or availability statement for code, datasets or models appears in the PDF."
  },
  "stated_limitations": {
    "value": ["Metrics only measure syntactic closeness to the reference (a missing 'not' changes meaning)", "Synthetic LaTeX looks artificial and has a smaller vocabulary, weakening generalization", "Small aligned ProofWiki corpus causes a large performance drop; even unsupervised learning needs a sizable aligned set for evaluation", "Mizar is hard to compile without an environment declaration and its engine is closed-source, so Mizar's toolchain cannot be used to improve translations", "Overfitting from iteration 4 of the augmentation loop due to limited training data", "Apart from library size, the reasons for choosing Mizar are 'simple and speculative'"],
    "basis": "stated",
    "evidence": "Although in terms of formalization evaluating syntactic closeness is primitive (e.g. missing a 'not' in the statement negates its meaning)",
    "location": "Sec. 2 p.3; Sec. 2.1 p.4; Sec. 2.3 p.4; Sec. 4 p.8; Sec. 5.5 p.12; Sec. 7 pp.12–13",
    "confidence": "high",
    "justification": ""
  },
  "stated_future_work": {
    "value": ["Collect more high-quality data and run more comprehensive experiments", "Merge ideas from new models into a single pipeline", "Add syntax trees and environment declarations as input features; explore non-sequential input formats", "Joint embedding of multiple proof-assistant libraries to increase formal data", "Semantic (not syntactic) closeness metrics for formal statements"],
    "basis": "stated",
    "evidence": "a primary concern is collecting more high-quality data and conducting more comprehensive experiments.",
    "location": "Sec. 7, pp.12–13; Sec. 4, p.8",
    "confidence": "high",
    "justification": "The semantic-metric item is phrased as 'it would be interesting if ... could appear' (Sec. 4), not as a commitment."
  },
  "document_level_relevance": {
    "value": "Low but present. (1) The synthetic corpus comes from translating whole Mizar articles with offset tracking, so sentences could in principle be traced back to document positions. (2) The authors identify Mizar environment declarations (the dependency context of a statement) as necessary for checking single statements and leave them to future work.",
    "basis": "inferred",
    "evidence": "Mizar texts are notoriously hard to compile without a proper environment declaration, let alone a single Mizar statement without any external reference.",
    "location": "Sec. 2.1 p.4; Sec. 2.3 p.4; Sec. 7 p.12",
    "confidence": "medium",
    "justification": "The experiments themselves are sentence-level; this relevance is my interpretation."
  },
  "candidate_keywords": {
    "value": ["neural machine translation", "LSTM seq2seq", "unsupervised NMT / back-translation", "cross-lingual pretraining (XLM)", "synthetic aligned corpus", "Mizar", "soft type elaboration", "data augmentation", "BLEU / edit distance"],
    "basis": "inferred",
    "evidence": "We compare and analyze our results according to whether the model is supervised or unsupervised.",
    "location": "Abstract, p.1",
    "confidence": "high",
    "justification": "Keywords chosen to describe the approach."
  },
  "reviewer_flags": [
    {"flag": "E5 risk: this is a 2020, pre-LLM paper. If your date range starts in the LLM era, it is excluded under E5. Decide once the placeholders are filled.", "location": "p.1"},
    {"flag": "The type-elaboration 'feedback loop' (Sec. 5) only runs on the Mizar → TPTP task, which is formal → formal. The abstract says it is integrated 'in the supervised translation' and calls all four datasets 'informal-to-formal', which can make it look like part of LaTeX → Mizar autoformalization. It is not.", "location": "Abstract p.1; Sec. 2.3 p.4; Sec. 5 pp.8–12"},
    {"flag": "Internal contradiction: Table 9 gives iteration-3 'Edit distance 0' as 2.00%, but Fig. 4 shows 100 of 2,000 sentences (5.00%). All other cells I checked (41/2000 = 2.05%, 48 → 2.40%, 103 → 5.15%, 89 → 4.45%, and the cumulative ≤1/≤2/≤3 values for iteration 3) match Fig. 4, so Table 9 likely has a typo. The text's 'nearly 100% increase' in exact matches (41 → 100) is actually +144%.", "location": "Table 9 p.11; Fig. 4 and Sec. 5.5 p.12"},
    {"flag": "Evaluation is only reference similarity (BLEU, perplexity, edit distance). No Mizar output is compiled and nothing is checked by humans; the authors acknowledge this.", "location": "Sec. 4, p.8"},
    {"flag": "The headline 65.2% exact match is on synthetic LaTeX generated deterministically from Mizar, so the model largely learns to invert a rule-based translator. On real human-written ProofWiki LaTeX, exact match is 0% for all models and BLEU ≤ 7.87.", "location": "Sec. 2.1 p.4; Tables 7–8 pp.8–9"},
    {"flag": "Possible train/test overlap (my inference): the synthetic corpus has 1,056,478 pairs but only 605,232 unique ones, and the paper describes a 90:10 split without saying it was deduplicated.", "location": "Table 1 p.3; Sec. 3.2 p.7"},
    {"flag": "Unexplained sample counts: Bancerek aligned 470 theorems, but the datasets contain 330 aligned pairs, and Table 8 evaluates 131 samples. How 330 became 131 (validation/test split) is not stated.", "location": "Sec. 2.2 p.4; Table 3 p.5; Table 8 p.9"},
    {"flag": "Metrics disagree: in Table 9 BLEU jumps from 42.3 to 85.5 between iterations 1 and 2 while exact match barely moves (2.05% → 2.40%). In Table 8, XLM has better BLEU but much worse perplexity than UNMT (the authors call this 'surprising'). Treat BLEU here with caution.", "location": "Tables 8–9, pp.9, 11"},
    {"flag": "Categorization: coded pre-LLM neural plus two Other values. The elaborator loop is a training-data filter for a formal → formal task, so I coded neither fixed-pipeline-with-feedback nor neuro-symbolic; reconsider if you want neuro-symbolic to cover symbolic data filtering.", "location": "—"}
  ]
}
```

## Paper 8 — Lu et al. (2024), *FormalAlign: Automated Alignment Evaluation for Autoformalization*

```json
{
  "bibliographic": {
    "title": {"value": "FormalAlign: Automated Alignment Evaluation for Autoformalization", "basis": "stated", "evidence": "FORMALALIGN: AUTOMATED ALIGNMENT EVALUATION FOR AUTOFORMALIZATION", "location": "Title, p.1", "confidence": "high", "justification": ""},
    "authors": {"value": ["Jianqiao Lu", "Yingjia Wan", "Yinya Huang", "Jing Xiong", "Zhengying Liu", "Zhijiang Guo"], "basis": "stated", "evidence": "Jianqiao Lu1∗, Yingjia Wan2∗, Yinya Huang4, Jing Xiong1, Zhengying Liu3, Zhijiang Guo3†", "location": "Author block, p.1", "confidence": "high", "justification": "University of Hong Kong, University of Cambridge, Huawei Noah's Ark Lab, City University of Hong Kong. File name is formal_align.pdf."},
    "year_first_version": {"value": 2024, "basis": "stated", "evidence": "arXiv:2410.10135v1 [cs.CL] 14 Oct 2024", "location": "p.1 margin", "confidence": "high", "justification": "This is arXiv v1."},
    "venue": {"value": "arXiv preprint (marked 'Work in progress')", "basis": "stated", "evidence": "Work in progress", "location": "Page header, all pages", "confidence": "high", "justification": "No conference or journal is named."},
    "venue_type": {"value": "preprint", "basis": "stated", "evidence": "arXiv:2410.10135v1 [cs.CL] 14 Oct 2024", "location": "p.1", "confidence": "high", "justification": ""},
    "peer_review_status": {"value": "not peer-reviewed (preprint)", "basis": "inferred", "evidence": "Work in progress", "location": "Page header", "confidence": "high", "justification": "Only the arXiv version is in the PDF; a later peer-reviewed version may exist but cannot be checked from this file."},
    "arxiv_id": {"value": "2410.10135v1", "basis": "stated", "evidence": "arXiv:2410.10135v1 [cs.CL] 14 Oct 2024", "location": "p.1", "confidence": "high", "justification": ""},
    "doi": {"value": "not reported", "basis": "stated", "evidence": "", "location": "", "confidence": "high", "justification": ""}
  },
  "eligibility": {
    "decision": "include",
    "exclusion_codes": [],
    "reason": "Proposes and evaluates an AI method for judging whether an autoformalized Lean 4 statement is semantically aligned with its natural-language source; the same model is trained on and evaluated for NL → Lean 4 autoformalization (Appendix F). English. E5 cannot be checked because of the placeholder date range.",
    "basis": "stated",
    "evidence": "we introduce FORMALALIGN, the first automated framework designed for evaluating the alignment between natural and formal languages in autoformalization.",
    "location": "Abstract, p.1",
    "confidence": "medium",
    "justification": "The main contribution is an evaluator of autoformalization output rather than a generator. I read the inclusion criterion ('method ... of an AI-based approach to autoformalizing mathematics') as covering this; if your scheme restricts to generation methods, treat as borderline."
  },
  "paper_type": {
    "value": "method+resource",
    "basis": "inferred",
    "evidence": "Evaluated across four benchmarks augmented by our proposed misalignment strategies ... Both the dataset and code can be accessed via https://github.com/rookie-joe/FormalAlign.",
    "location": "Abstract, p.1",
    "confidence": "medium",
    "justification": "Main contribution is the method; the misalignment-augmented test sets are a released resource. 'method' alone would also be defensible."
  },
  "ai_strategy": {
    "value": ["fine-tuning", "Other: contrastive representation learning (InfoNCE-style loss on hidden states) jointly with SFT, producing a learned alignment scorer"],
    "basis": "stated",
    "evidence": "FORMALALIGN trains on both the autoformalization sequence generation task and the representational alignment between input and output, employing a dual loss",
    "location": "Abstract p.1; Sec. 3.2 p.4; Appendix C.1 p.18",
    "confidence": "high",
    "justification": "Full-parameter fine-tuning of Mistral-7B (and other 2.7B–7B models) with cross-entropy + contrastive loss. At inference the score is the average of token-level certainty and cosine similarity. GPT-4/GPT-3.5/GPT-4o are only prompted baselines (LLM-as-judge). There is no generate–check–repair loop, so neither fixed-pipeline-with-feedback nor agentic applies."
  },
  "models_used": {
    "value": [
      {"name": "Mistral-7B (main FormalAlign model, fine-tuned)", "weights": "open", "size": "7B"},
      {"name": "Phi-2 (fine-tuned baseline)", "weights": "open", "size": "2.7B"},
      {"name": "LLaMA2-7B (fine-tuned baseline)", "weights": "open", "size": "7B"},
      {"name": "DeepSeekMath-Base 7B (fine-tuned baseline)", "weights": "open", "size": "7B"},
      {"name": "GPT-4 (gpt-4-1106-preview), prompted baseline", "weights": "closed", "size": "not reported"},
      {"name": "GPT-3.5 (gpt-3.5-turbo-0125), prompted baseline", "weights": "closed", "size": "not reported"},
      {"name": "GPT-4o, LLM-as-judge baseline in the human comparison", "weights": "closed", "size": "not reported"}
    ],
    "basis": "stated",
    "evidence": "We fine-tune a Mistral-7B model (Jiang et al., 2023b) as the FORMALALIGN model",
    "location": "Sec. 4.3 p.6; Sec. 5.1 p.9; Appendix C.2 p.18; Appendix G p.22",
    "confidence": "high",
    "justification": "Open/closed is inferred from model names and API use; the paper does not label them."
  },
  "feedback_signals": {
    "value": ["none"],
    "basis": "inferred",
    "evidence": "During the inference phase, the FORMALALIGN model generates an alignment evaluation score Valign for each pair of informal input NLi and formal output FLi.",
    "location": "Sec. 3.3, p.5",
    "confidence": "medium",
    "justification": "The score is used to evaluate or select outputs, not fed back to a generator. The method is itself a learned semantic-alignment check; if you code evaluator papers by the signal they provide, it would be 'Other: learned alignment score'."
  },
  "context_handling": {
    "value": "none",
    "basis": "inferred",
    "evidence": "Statement in natural language: {Informal_Input} Translate the statement in natural language to Lean: {formal_output}",
    "location": "Appendix C.2, p.19",
    "confidence": "high",
    "justification": "Each informal–formal pair is scored in isolation; no library premises or retrieval."
  },
  "formalized_object": {
    "value": ["theorem/lemma statement"],
    "basis": "inferred",
    "evidence": "ensuring semantic alignment between the informal and formalized statements remains challenging.",
    "location": "Abstract p.1; Table 1 p.6",
    "confidence": "high",
    "justification": "Alignment is evaluated on statements. The FormL4 training data also contains proofs (Appendix E), but proofs are not evaluated."
  },
  "scope": {
    "value": "set of independent problems",
    "basis": "inferred",
    "evidence": "Each data example consists of an aligned informal-formal pair, which is considered a positive example.",
    "location": "Sec. 4.3, p.7",
    "confidence": "high",
    "justification": ""
  },
  "input_domain": {
    "value": "mixed",
    "basis": "stated",
    "evidence": "FormL4 ... sourced from Mathlib ... MiniF2F is a benchmark containing 488 manually formalized mathematical competition statements",
    "location": "Sec. 4.1, p.5",
    "confidence": "high",
    "justification": "Mathlib-derived statements (FormL4, MMA) plus competition problems (MiniF2F, used as out-of-domain tests)."
  },
  "input_format": {
    "value": ["natural language", "LaTeX"],
    "basis": "inferred",
    "evidence": "Prove that if x ̸= 0 , 2x = 5y , and 7y = 10z , then z/x = 7/25 .",
    "location": "Table 1 p.6; Table 13 p.23",
    "confidence": "medium",
    "justification": "Natural-language statements with inline math; the raw encoding (LaTeX vs. plain text) is not described."
  },
  "target_formal_system": {
    "value": ["Lean 4"],
    "basis": "stated",
    "evidence": "FormL4, designed to assess the autoformalization capabilities of LLMs in Lean 4",
    "location": "Sec. 4.1 p.5; Appendix A p.17",
    "confidence": "high",
    "justification": ""
  },
  "libraries_used": {
    "value": "Mathlib (as the source of the FormL4 and MMA training data)",
    "basis": "stated",
    "evidence": "we conduct fine-tuning on the FormL4 (Lu et al., 2024b) and MMA (Jiang et al., 2023a) training sets, both of which are derived from Mathlib",
    "location": "Sec. 4.1, p.5",
    "confidence": "high",
    "justification": "No library premises are used at inference."
  },
  "datasets_benchmarks": {
    "value": [
      {"name": "FormL4 (train; Basic and Random test sets)", "status": "existing (Lu et al. 2024b, same first author)"},
      {"name": "MMA (train)", "status": "existing"},
      {"name": "MiniF2F (valid and test)", "status": "existing"},
      {"name": "Misalignment-augmented versions of FormL4-Basic, FormL4-Random, MiniF2F-Valid, MiniF2F-Test (each positive pair + 21 synthetic negatives from 6 strategies)", "status": "introduced by this paper"},
      {"name": "80-item human-evaluation sample from MiniF2F-Test", "status": "introduced by this paper"}
    ],
    "basis": "stated",
    "evidence": "we augment each positive example with 21 negative examples generated through carefully designed misalignment strategies outlined in Table 2.",
    "location": "Sec. 4.1 p.5; Sec. 4.3 p.8; Appendix G p.21",
    "confidence": "high",
    "justification": "Test-set sizes after augmentation are not reported. Appendix D says 20 negatives, not 21 (see reviewer_flags)."
  },
  "evaluation_types": {
    "value": ["semantic-automatic", "semantic-human"],
    "basis": "inferred",
    "evidence": "To assess the performance of models in evaluating the alignment of informal and formal language pairs, we introduce three automated metrics",
    "location": "Sec. 4.2 p.6; Appendix G pp.21–22; Appendix F p.21",
    "confidence": "medium",
    "justification": "The object being evaluated is an evaluator. It is scored automatically against synthetic aligned/misaligned labels, and compared with 3–4 human Lean experts and GPT-4o on 80 items. Appendix F reports autoformalization performance, but its metric is not defined. No syntactic (compile) rate is reported."
  },
  "metrics": {
    "value": ["Alignment-Selection score (AS: picks the aligned candidate among positives + negatives)", "precision and recall of alignment detection at threshold θ = 0.7", "correctness ratio vs. ground-truth labels (human comparison)", "Fleiss' kappa", "undefined autoformalization percentage (Appendix F)", "pretrained-model loss for contamination analysis", "BLEU and BERTScore (case study only)"],
    "basis": "stated",
    "evidence": "Alignment Selection (AS): This metric quantifies how well a model selects the aligned formal output from multiple candidates when given an informal input.",
    "location": "Sec. 4.2 p.6; Appendix D p.19; Appendix G p.22; Appendix H p.23",
    "confidence": "high",
    "justification": ""
  },
  "headline_results": {
    "value": "AS (FormalAlign vs GPT-4): FormL4-Basic 99.21 vs 88.91; FormL4-Random 85.85 vs 90.52; MiniF2F-Valid 66.39 vs 64.34; MiniF2F-Test 64.61 vs 68.31. Precision is much higher than GPT-4 (e.g., 93.65 vs 26.33 on Basic). Human comparison (80 MiniF2F items): FormalAlign 65.00% correct, GPT-4o 47.50%, human experts 79.58% average.",
    "basis": "stated",
    "evidence": "FORMALALIGN outperforms GPT-4, achieving an Alignment-Selection Score 11.58% higher on FormL4-Basic (99.21% vs. 88.91%) and 3.19% higher on MiniF2F-Valid (66.39% vs. 64.34%).",
    "location": "Abstract p.1; Table 3 p.7; Table 11 p.22",
    "confidence": "high",
    "justification": "The abstract's 11.58% and 3.19% are relative gains (absolute: +10.30 and +2.05 points). GPT-4 has the higher AS on FormL4-Random and MiniF2F-Test."
  },
  "human_in_the_loop": {
    "value": "human only in evaluation",
    "basis": "stated",
    "evidence": "provided to four human experts in Lean 4, who are tasked to independently evaluate autoformalization alignment",
    "location": "Appendix G, p.21",
    "confidence": "high",
    "justification": ""
  },
  "research_type": {
    "value": "validation research",
    "basis": "inferred",
    "evidence": "Extensive experiments on established autoformalization benchmarks demonstrate the effectiveness and robustness of FORMALALIGN.",
    "location": "Sec. 1 contributions, p.2",
    "confidence": "high",
    "justification": ""
  },
  "research_method": {
    "value": "controlled experiment/benchmark evaluation",
    "basis": "inferred",
    "evidence": "we conducted seven additional experiments",
    "location": "Sec. 4–5, pp.5–10; Appendices D–H",
    "confidence": "high",
    "justification": "Baseline comparison, ablations (loss terms, score terms, base models, training data) and a small human comparison."
  },
  "quality_checklist": {
    "q1_method_clearly_described": {"value": "partial", "basis": "inferred", "evidence": "with a batch size of 512. The learning rate is set at 2e × 10−6", "location": "Appendix C.1, p.18", "confidence": "medium", "justification": "Loss and score are clearly defined. But hyperparameters contradict Table 7 (batch 128, LR 5×10−6); the number of negatives is 21 vs 20; how GPT baseline 1–5 scores become AS/precision/recall is not specified; the Appendix F metric is undefined."},
    "q2_empirical_evidence": {"value": "yes", "basis": "stated", "evidence": "Table 3 presents the detailed experimental results", "location": "Tables 3–11", "confidence": "high", "justification": "Single runs, no variance."},
    "q3_peer_review_status_identifiable": {"value": "yes", "basis": "stated", "evidence": "Work in progress ... arXiv:2410.10135v1", "location": "p.1", "confidence": "high", "justification": "Identifiable as a non-peer-reviewed preprint."}
  },
  "artifacts_released": {
    "value": {"code": "https://github.com/rookie-joe/FormalAlign", "data": "https://github.com/rookie-joe/FormalAlign (same repository)", "models": "not reported"},
    "basis": "stated",
    "evidence": "Both the dataset and code can be accessed via https://github.com/rookie-joe/FormalAlign.",
    "location": "Abstract, p.1",
    "confidence": "high",
    "justification": ""
  },
  "stated_limitations": {
    "value": "not reported",
    "basis": "inferred",
    "evidence": "",
    "location": "whole paper",
    "confidence": "medium",
    "justification": "There is no limitations section. The only related statement is that FormalAlign (65.00%) trails human experts (79.58%) in Appendix G, which is presented as a result, not a limitation."
  },
  "stated_future_work": {
    "value": ["Scaling FormalAlign towards human-expert-level evaluation", "Further research on improving automated evaluation methods", "Investigating authentic misalignment representations through detailed misalignment-type analysis", "Using contrastive learning to develop more effective autoformalization techniques"],
    "basis": "stated",
    "evidence": "The experiment also highlights the potential for further research in improving automated evaluation methods, as well as investigating the authentic representations of potential misalignments",
    "location": "Appendix G p.22; Appendix F p.21",
    "confidence": "medium",
    "justification": "Stated only loosely in appendices; the conclusion lists none."
  },
  "document_level_relevance": {
    "value": "none",
    "basis": "inferred",
    "evidence": "",
    "location": "",
    "confidence": "high",
    "justification": "Independent statement pairs only."
  },
  "candidate_keywords": {
    "value": ["automated alignment evaluation", "semantic faithfulness checking", "contrastive learning", "fine-tuned LLM evaluator", "synthetic misalignment / negative sampling", "LLM-as-judge comparison", "Lean 4", "Mathlib / FormL4", "MiniF2F"],
    "basis": "inferred",
    "evidence": "We develop a combined loss framework that simultaneously enhances a model for both autoformalization and semantic alignment.",
    "location": "Sec. 1, p.2",
    "confidence": "high",
    "justification": "Keywords chosen to describe the approach."
  },
  "reviewer_flags": [
    {"flag": "Abstract selects favourable comparisons. The quoted gains (11.58%, 3.19%) are relative, not absolute (+10.30 and +2.05 points). The abstract omits that GPT-4 has a higher AS on FormL4-Random (90.52 vs 85.85) and MiniF2F-Test (68.31 vs 64.61), and much higher recall on MiniF2F.", "location": "Abstract p.1; Table 3 p.7"},
    {"flag": "Inconsistent numbers for the same model: the MiniF2F-Test AS is 64.61 in Table 3 but 66.70 in Tables 4, 5 and 6 (66.70 is Table 3's MiniF2F-Test precision). Table 9 swaps them again (Test 66.39, Valid 64.61). Decide which value to record; I used Table 3.", "location": "Table 3 p.7; Tables 4–6 pp.9–10; Table 9 p.20"},
    {"flag": "Contradictions in setup: 21 negatives per positive (Sec. 4.3) vs 20 (Appendix D); text hyperparameters (batch 512, LR 2e×10−6) vs Table 7 (batch 128, LR 5×10−6); 'four human experts' but Table 11 lists three (their mean is 79.58); Appendix F labels the cross-entropy-only baseline as 'L_CL'.", "location": "p.8; p.19; p.18; pp.21–22"},
    {"flag": "Ground-truth labels are synthetic and may be wrong (my interpretation). Some perturbations do not obviously change meaning, e.g. 'variable_new' adds an unused variable, and changing ℝ to ℚ may not change some statements. Human experts agree with the 'ground truth' only 79.58% of the time (Fleiss' κ = 0.49), which may reflect label noise as much as human error.", "location": "Table 2 p.7; Table 11 p.22"},
    {"flag": "Small and loosely specified human comparison: 80 items. GPT-4o's threshold was tuned on the same 80 items. How FormalAlign's 'alignment selection results' become binary labels is not explained.", "location": "Appendix G, pp.21–22"},
    {"flag": "In-domain advantage: FormalAlign is fine-tuned on FormL4 train, and FormL4-Basic is described as 'similar to the training data', so the 99.21% is in-domain. The certainty score alone already gives 98.98 there (Table 6); the contrastive component mainly matters on MiniF2F.", "location": "Sec. 4.1 p.5; Table 6 p.10"},
    {"flag": "Weak contamination analysis: it rests on pretrained-model losses of 1.3–2.5 on MiniF2F compared with a GSM8K heuristic, with no reference set of fresh problems.", "location": "Appendix D, p.19"},
    {"flag": "Undefined metric: Appendix F reports autoformalization 'performance (%)' (40.92 → 43.14) without saying what is measured (compile rate, exact match, ...).", "location": "Appendix F, Table 10, p.21"},
    {"flag": "Minor arithmetic: Fig. 1 gives (0.2474 + 0.9414)/2 = 0.5938; the correct value is 0.5944.", "location": "Fig. 1, p.2"},
    {"flag": "The benchmark FormL4 is by the same first author (Lu et al., 2024b), so the in-domain test sets are self-built.", "location": "Sec. 4.1, p.5; references p.13"},
    {"flag": "Categorization: this is an evaluator, not a generator. I coded evaluation_types as semantic-automatic + semantic-human and feedback_signals as none; you may want a separate code for 'autoformalization evaluation methods'.", "location": "—"}
  ]
}
```

## Paper 9 — Zhu et al. (2024/2025), *FGeo-Parser: Autoformalization and Solution of Plane Geometric Problems*

```json
{
  "bibliographic": {
    "title": {"value": "FGeo-Parser: Autoformalization and Solution of Plane Geometric Problems", "basis": "stated", "evidence": "FGeo-Parser: Autoformalization and Solution of Plane Geometric Problems", "location": "Title, p.1", "confidence": "high", "justification": ""},
    "authors": {"value": ["Na Zhu", "Xiaokai Zhang", "Qike Huang", "Fangzhen Zhu", "Zhenbing Zeng", "Tuo Leng"], "basis": "stated", "evidence": "Na Zhu 1,2 , Xiaokai Zhang 2, Qike Huang 1, Fangzhen Zhu 2, Zhenbing Zeng 3 and Tuo Leng 1,2,∗", "location": "Author block, p.1", "confidence": "high", "justification": "All at Shanghai University. File name is fgeo-parser.pdf."},
    "year_first_version": {"value": 2024, "basis": "stated", "evidence": "Received: 22 November 2024 Revised: 17 December 2024 Accepted: 19 December 2024 Published: 24 December 2024", "location": "p.1 sidebar", "confidence": "medium", "justification": "Published online in December 2024 but cited as 'Symmetry 2025, 17, 8'. Which year counts depends on your E5 rule (online vs. issue date). No preprint is mentioned."},
    "venue": {"value": "Symmetry (MDPI), 2025, vol. 17, article 8", "basis": "stated", "evidence": "Symmetry 2025, 17, 8. https://doi.org/10.3390/sym17010008", "location": "p.1", "confidence": "high", "justification": ""},
    "venue_type": {"value": "journal", "basis": "stated", "evidence": "Symmetry 2025, 17, 8", "location": "p.1", "confidence": "high", "justification": ""},
    "peer_review_status": {"value": "peer-reviewed", "basis": "inferred", "evidence": "Academic Editor: Zhixun Su ... We thank the reviewers for their helpful comments.", "location": "p.1 sidebar; Acknowledgments p.14", "confidence": "high", "justification": "Received/revised/accepted dates and reviewer acknowledgment."},
    "arxiv_id": {"value": "not reported", "basis": "stated", "evidence": "", "location": "", "confidence": "high", "justification": ""},
    "doi": {"value": "10.3390/sym17010008", "basis": "stated", "evidence": "https://doi.org/10.3390/sym17010008", "location": "p.1", "confidence": "high", "justification": ""}
  },
  "eligibility": {
    "decision": "include",
    "exclusion_codes": [],
    "reason": "Proposes and evaluates neural parsers that convert plane-geometry problem text and diagrams into the formal language (CDL) of the FormalGeo system, plus a re-annotated dataset. English. E5 cannot be checked because of the placeholder date range.",
    "basis": "stated",
    "evidence": "we propose an enhanced geometric problem parsing method called FGeo-Parser, which converts problem diagrams and text into the formal language of the FormalGeo.",
    "location": "Abstract, p.1",
    "confidence": "medium",
    "justification": "The target is a domain-specific geometry formal language, not a general proof assistant, and the input includes diagrams. It still fits 'informal → formal' (the authors call it autoformalization), but check that your scope accepts domain-specific formal systems."
  },
  "paper_type": {
    "value": "method+resource",
    "basis": "stated",
    "evidence": "We enhanced the FormalGeo7K dataset to create FormalGeo7K-v2 ... We built FGeo-Parser, an automatic parser for geometric problems",
    "location": "Sec. 1 contributions, p.3",
    "confidence": "high",
    "justification": ""
  },
  "ai_strategy": {
    "value": ["fine-tuning", "Other: multimodal vision-language parsing (diagram image → formal language with BLIP)"],
    "basis": "stated",
    "evidence": "diagram parser leverages the BLIP to generate the construction CDL and image CDL, while text parser employs the T5 to produce the text CDL and goal CDL",
    "location": "Abstract p.1; Sec. 4.1–4.2, pp.8–9",
    "confidence": "high",
    "justification": "Pretrained BLIP and T5 are fine-tuned with cross-entropy loss. An unnamed LLM rewrites problem text for training-data augmentation only. The downstream solver (FGPS + HyperGNet theorem predictor) is neuro-symbolic, but it solves problems after formalization, so I did not code neuro-symbolic for the autoformalization method. No feedback loop and no agentic behaviour."
  },
  "models_used": {
    "value": [
      {"name": "BLIP with ViT-B, pretrained on 14M images (diagram parser)", "weights": "open (inferred)", "size": "not reported (ViT-B: 12 Transformer blocks)"},
      {"name": "BLIP with ViT-B, pretrained on 129M images (diagram parser)", "weights": "open (inferred)", "size": "not reported (ViT-B: 12 blocks)"},
      {"name": "BLIP with ViT-L, pretrained on 129M images (best diagram parser)", "weights": "open (inferred)", "size": "not reported (ViT-L: 24 blocks)"},
      {"name": "T5-base (text parser)", "weights": "open (inferred)", "size": "220M"},
      {"name": "T5-large (mentioned only; no results reported)", "weights": "open (inferred)", "size": "770M"},
      {"name": "ResNet-LSTM (baseline diagram parser)", "weights": "not reported", "size": "not reported"},
      {"name": "Unnamed LLM used to rewrite problem text for augmentation", "weights": "not reported", "size": "not reported"},
      {"name": "HyperGNet (downstream theorem predictor, same group)", "weights": "not reported", "size": "not reported"}
    ],
    "basis": "stated",
    "evidence": "The T5-base model has 220 million parameters, while the T5-large model has 770 million parameters.",
    "location": "Sec. 5.2, pp.10–11; Sec. 4.2 p.9; Sec. 5.3 p.11",
    "confidence": "medium",
    "justification": "Open/closed is not labeled in the paper. Baselines NGS and DFE-GPS ('a 9B-parameter LLM') come from other papers."
  },
  "feedback_signals": {
    "value": ["none"],
    "basis": "inferred",
    "evidence": "Conduct a syntax check on all cdl and add it into parsed_cdl.",
    "location": "Algorithm 1, p.10",
    "confidence": "medium",
    "justification": "A final syntax check filters the parsed CDL, but nothing is regenerated or repaired. FGPS solving is used for evaluation, not as feedback to the parser."
  },
  "context_handling": {
    "value": "none",
    "basis": "inferred",
    "evidence": "Starting with problem diagrams and text as input, the diagram parser outputs the construction CDL and image CDL, while the text parser outputs the text CDL and goal CDL.",
    "location": "Sec. 1, p.3",
    "confidence": "high",
    "justification": "Each problem is parsed independently; the formal system's fixed predicate set is the only shared context."
  },
  "formalized_object": {
    "value": ["Other: geometry problem specification (construction, image, text and goal CDL: premises plus goal) derived from text and diagram"],
    "basis": "stated",
    "evidence": "Together, these components form a geometric problem represented in formal language.",
    "location": "Sec. 1 p.3; Sec. 3.1 p.6",
    "confidence": "high",
    "justification": "Closest standard category would be 'theorem/lemma statement', but most problems ask for a value. Solutions (theorem sequences) are produced by the downstream solver, not by the parser."
  },
  "scope": {
    "value": "set of independent problems",
    "basis": "inferred",
    "evidence": "The FormalGeo7K dataset was divided into 4700 training samples, 1050 validation samples, and 1050 test samples.",
    "location": "Sec. 5.1, p.10",
    "confidence": "high",
    "justification": ""
  },
  "input_domain": {
    "value": "textbook/undergraduate",
    "basis": "stated",
    "evidence": "These problems are exercises drawn from popular textbooks from grades 6 to 12",
    "location": "Sec. 3.1, p.5",
    "confidence": "medium",
    "justification": "School-level (grades 6–12) textbook plane geometry; there is no exact category for secondary-school material, so 'Other: school-level' would also be defensible."
  },
  "input_format": {
    "value": ["natural language", "Other: diagram image (PNG, redrawn in GeoGebra)"],
    "basis": "stated",
    "evidence": "We also used GeoGebra to recreate the geometric problem diagrams, exporting them in both PNG and GGB formats.",
    "location": "Sec. 1 p.2; Sec. 5.1 p.10",
    "confidence": "high",
    "justification": "The dataset has English and Chinese texts; which language(s) the experiments use is not stated."
  },
  "target_formal_system": {
    "value": ["Other: FormalGeo CDL (conditional declaration language of the FormalGeo Plane Geometry System, FGPS)"],
    "basis": "stated",
    "evidence": "converts problem diagrams and text into the formal language of the FormalGeo.",
    "location": "Abstract p.1; Sec. 3.1 p.6",
    "confidence": "high",
    "justification": ""
  },
  "libraries_used": {
    "value": "Other: FormalGeo formal system definitions (88 predicates, 196 geometric theorems)",
    "basis": "stated",
    "evidence": "FormalGeo [45], which includes 88 predicates and 196 geometric theorems, all in machine-readable form.",
    "location": "Sec. 3.1, p.6",
    "confidence": "high",
    "justification": "No general proof-assistant library."
  },
  "datasets_benchmarks": {
    "value": [
      {"name": "FormalGeo7K-v2 (7,000 problems; re-annotated text, GeoGebra diagrams, CDL, theorem sequences)", "status": "introduced by this paper"},
      {"name": "FormalGeo7K", "status": "existing (prior work by the same group)"},
      {"name": "Geometry3K (2,848 problems) and GeoQA+ (4,152 problems), as sources", "status": "existing"}
    ],
    "basis": "stated",
    "evidence": "we re-annotated problem diagrams and text based on the FormalGeo7K dataset.",
    "location": "Abstract p.1; Sec. 3.1–3.2, pp.5–7",
    "confidence": "high",
    "justification": "The experiments section calls the dataset 'FormalGeo7K' throughout; I assume this means v2."
  },
  "evaluation_types": {
    "value": ["semantic-automatic", "downstream"],
    "basis": "stated",
    "evidence": "The first level uses three metrics to assess the quality of the generated formal geometry language: BLEU-4 [58], match accuracy, and perfect accuracy. At the second level, the parsed CDL is input into the FGPS",
    "location": "Sec. 5.1 Evaluation Metrics, p.10",
    "confidence": "high",
    "justification": "BLEU-4 and match/perfect accuracy are reference-based. A sub-statement counts as correct if it conforms to the FGPS principles, i.e. matching modulo equivalent representations. Downstream metric: problem-solving accuracy with FGPS + HyperGNet. No human evaluation and no separate syntactic-validity rate."
  },
  "metrics": {
    "value": ["BLEU-4", "match accuracy (share of correct CDL sub-statements)", "perfect accuracy (share of problems with all sub-statements correct)", "problem-solving accuracy"],
    "basis": "stated",
    "evidence": "Match accuracy represents the ratio of correct sub-statements to the total number of sub-statements",
    "location": "Sec. 5.2, p.11",
    "confidence": "high",
    "justification": ""
  },
  "headline_results": {
    "value": "Best parser (BLIP ViT-L-129M + T5-base) on the 1,050-problem test set: BLEU-4 90.40, match 91.51%, perfect 56.47%. End-to-end solving with FGPS + HyperGNet: 63.45%, versus 85.53% with ground-truth CDL; baselines NGS 30.49% and DFE-GPS 64.76%.",
    "basis": "stated",
    "evidence": "The formalization experiments on the new dataset achieved a match accuracy of 91.51% and a perfect accuracy of 56.47%, while the combination with the theorem predictor achieved a problem-solving accuracy of 63.45%.",
    "location": "Abstract p.1; Tables 1–2, pp.11–12",
    "confidence": "high",
    "justification": "DFE-GPS is slightly better than FGeo-Parser end-to-end, but was evaluated with GPT-4o-mini (stated)."
  },
  "human_in_the_loop": {
    "value": "fully automatic",
    "basis": "stated",
    "evidence": "combined with HyperGNet [59] to solve the problems in a fully automated process without human intervention.",
    "location": "Sec. 5.1, p.10",
    "confidence": "high",
    "justification": "Humans only annotate the dataset."
  },
  "research_type": {
    "value": "validation research",
    "basis": "inferred",
    "evidence": "We conducted comparative and ablation experiments on the FormalGeo7K-v2 dataset for two tasks",
    "location": "Sec. 1 contributions, p.4",
    "confidence": "high",
    "justification": ""
  },
  "research_method": {
    "value": "controlled experiment/benchmark evaluation",
    "basis": "inferred",
    "evidence": "we performed two types of comparative experiments: Geometry Formal Language Parsing and FormalGeo System Problem-Solving.",
    "location": "Sec. 5.1, p.10",
    "confidence": "high",
    "justification": "Plus four ablations (per-CDL type, difficulty level, augmentation, image size)."
  },
  "quality_checklist": {
    "q1_method_clearly_described": {"value": "partial", "basis": "inferred", "evidence": "We fine-tuned the pre-trained models using the online augmented dataset and the validation set.", "location": "Sec. 4.1, p.9", "confidence": "medium", "justification": "Architecture and training settings are given. Not specified: the rewriting LLM; input language; how diagram and text results are 'merged' before scoring; the role of the validation set in fine-tuning; the train-set size (4,700 vs 4,900)."},
    "q2_empirical_evidence": {"value": "yes", "basis": "stated", "evidence": "Table 1. Comparison of match accuracy and perfect accuracy on different formalization methods.", "location": "Tables 1–5, Fig. 5", "confidence": "high", "justification": "Single runs, no variance."},
    "q3_peer_review_status_identifiable": {"value": "yes", "basis": "stated", "evidence": "Received: 22 November 2024 ... Accepted: 19 December 2024", "location": "p.1", "confidence": "high", "justification": ""}
  },
  "artifacts_released": {
    "value": {"code": "https://github.com/RuRuo0/GeoParser", "data": "not stated separately (possibly in the same project repository)", "models": "not reported"},
    "basis": "stated",
    "evidence": "The project is available at https://github.com/RuRuo0/GeoParser (accessed on 18 December 2024).",
    "location": "Data Availability Statement, p.14",
    "confidence": "medium",
    "justification": "The statement says 'project', without saying whether data and trained models are included."
  },
  "stated_limitations": {
    "value": ["Constrained to generating the FGPS-specific formal language", "Solving requires all premise conditions to be generated accurately", "Parses medium- and lower-difficulty problems; much room for improvement on challenging ones", "Diagram parsing (cross-modal) is much harder than text parsing", "Few challenging problems in the dataset; small samples at high difficulty cause oscillating accuracy"],
    "basis": "stated",
    "evidence": "FGeo-Parser effectively supports FGPS in achieving fully automated problem-solving, yet it is constrained by the requirement to generate formal language specific to FGPS.",
    "location": "Sec. 5.4, pp.12–14; Sec. 5.2, p.11",
    "confidence": "high",
    "justification": ""
  },
  "stated_future_work": {
    "value": ["Improve formalization precision, especially for complex geometric problems", "Develop new formal systems for higher-difficulty geometry problems"],
    "basis": "stated",
    "evidence": "we plan to develop new formal systems to respond more flexibly to geometric problems of higher difficulty.",
    "location": "Sec. 5.4 p.14; Sec. 6 p.14",
    "confidence": "high",
    "justification": ""
  },
  "document_level_relevance": {
    "value": "none",
    "basis": "inferred",
    "evidence": "",
    "location": "",
    "confidence": "high",
    "justification": "Independent school-level problems."
  },
  "candidate_keywords": {
    "value": ["geometry autoformalization", "multimodal diagram parsing", "vision-language model (BLIP)", "T5 seq2seq", "fine-tuning", "FormalGeo / CDL", "data augmentation (rule-based + LLM rewriting)", "downstream neuro-symbolic solving", "FormalGeo7K"],
    "basis": "inferred",
    "evidence": "Keywords: geometric problem autoformalization; geometry problem-solving; FormalGeo7K dataset; cross-modal",
    "location": "Keywords, p.1",
    "confidence": "high",
    "justification": "Keywords chosen to describe the approach."
  },
  "reviewer_flags": [
    {"flag": "The text inputs are partly derived from the gold formalization: problem text was regenerated by 'a rule-based method to deformalize the text CDL and goal CDL back into problem text' and then reviewed. The text parser (96–97% match) may therefore be learning to invert templates rather than handle free-form text. Diagrams were also redrawn in GeoGebra from annotations. Whether test texts are template-generated is not stated.", "location": "Sec. 3.2, pp.6–7"},
    {"flag": "Apparent inconsistency: the overall perfect accuracy (56.47%) exceeds the diagram parser's own Cons+Image perfect accuracy (40.10%). Requiring all sub-statements to be correct should make the overall figure ≤ 40.10%. The paper says diagram and text results were 'merged' because image CDL and text CDL overlap, but does not explain how. Ask how a problem counts as 'perfect'.", "location": "Sec. 5.2 p.11; Table 1 p.11; Table 3 p.12"},
    {"flag": "Split and augmentation counts conflict: a 0.7/0.15/0.15 split of 7,000 gives 4,900/1,050/1,050, but Sec. 5.1 says 4,700 training samples. The training set is said to 'double' (two variations per problem), yet it reaches 14,700 (= 3 × 4,900) and Table 4 calls the data 'augmented threefold'.", "location": "Sec. 1 p.2; Sec. 3.3 p.7; Sec. 5.1 p.10; Sec. 5.4 p.13"},
    {"flag": "Possible use of the validation set for training: 'We fine-tuned the pre-trained models using the online augmented dataset and the validation set' and 'fine-tuned them with the validation set'. The role of validation data is unclear.", "location": "Sec. 4.1 p.9; Sec. 5.2 p.11"},
    {"flag": "Evaluation is reference-matching plus downstream solving only. There is no human check of formalization faithfulness and no syntactic-validity rate (Algorithm 1's syntax check is not reported).", "location": "Sec. 5.1–5.2, pp.10–11"},
    {"flag": "Ablation gains in the text do not match the tables: Table 4 gives +3.03 match / +7.43 perfect, while the text says '2.9%' and 'about 7.2%'. Table 5 gives +15.33 perfect vs 'approximately 15.1%'. Minor, but it suggests the text was written against different numbers.", "location": "Sec. 5.4, Tables 4–5, p.13"},
    {"flag": "Self-contained ecosystem: dataset (FormalGeo7K), formal system (FormalGeo/FGPS), solver (HyperGNet) and the strongest baseline (DFE-GPS, ref. 57) all come from the same group. No external benchmark is used, and the DFE-GPS comparison uses a different (GPT-4o-mini) evaluation.", "location": "Sec. 5.3, pp.11–12; refs 16, 17, 57, 59"},
    {"flag": "T5-large is introduced but not reported in Table 1. All reported configurations use T5-base.", "location": "Sec. 5.2, p.11; Table 1"},
    {"flag": "E5: online publication is 24 Dec 2024, but the citation says 2025. Decide which date your rule uses.", "location": "p.1"},
    {"flag": "Scope fit: the target is a domain-specific geometry language and the input is multimodal (diagram + text). Paper 5 (LeanEuclid) is the closest comparison and is cited here as ref. 42.", "location": "Sec. 2.2, p.5"}
  ]
}
```

## Paper 10 — Zhou et al. (2024), *Don't Trust: Verify – Grounding LLM Quantitative Reasoning with Autoformalization*

```json
{
  "bibliographic": {
    "title": {"value": "Don't Trust: Verify – Grounding LLM Quantitative Reasoning with Autoformalization", "basis": "stated", "evidence": "DON'T TRUST: VERIFY – GROUNDING LLM QUANTITATIVE REASONING WITH AUTOFORMALIZATION", "location": "Title, p.1", "confidence": "high", "justification": ""},
    "authors": {"value": ["Jin Peng Zhou", "Charles Staats", "Wenda Li", "Christian Szegedy", "Kilian Q. Weinberger", "Yuhuai Wu"], "basis": "stated", "evidence": "Jin Peng Zhou∗ Charles Staats† Wenda Li Christian Szegedy† Kilian Q. Weinberger Yuhuai Wu†", "location": "Author block, p.1", "confidence": "high", "justification": "Cornell University, University of Edinburgh, xAI; work partly done at Google Research. File name is dont_trust_verify.pdf."},
    "year_first_version": {"value": 2024, "basis": "stated", "evidence": "Published as a conference paper at ICLR 2024 ... arXiv:2403.18120v1 [cs.AI] 26 Mar 2024", "location": "p.1", "confidence": "medium", "justification": "The PDF shows the ICLR 2024 version and arXiv v1 (March 2024). It does not show the original submission date; please check whether an earlier public version exists before applying E5."},
    "venue": {"value": "ICLR 2024 (International Conference on Learning Representations)", "basis": "stated", "evidence": "Published as a conference paper at ICLR 2024", "location": "Page header", "confidence": "high", "justification": ""},
    "venue_type": {"value": "conference", "basis": "stated", "evidence": "Published as a conference paper at ICLR 2024", "location": "Page header", "confidence": "high", "justification": ""},
    "peer_review_status": {"value": "peer-reviewed", "basis": "inferred", "evidence": "Published as a conference paper at ICLR 2024", "location": "Page header", "confidence": "high", "justification": "ICLR main-conference publication."},
    "arxiv_id": {"value": "2403.18120v1", "basis": "stated", "evidence": "arXiv:2403.18120v1 [cs.AI] 26 Mar 2024", "location": "p.1 margin", "confidence": "high", "justification": ""},
    "doi": {"value": "not reported", "basis": "stated", "evidence": "", "location": "", "confidence": "high", "justification": ""}
  },
  "eligibility": {
    "decision": "include",
    "exclusion_codes": [],
    "reason": "Uses few-shot LLM autoformalization of problem statements and solutions into Isabelle, verified with ATPs, to select correct answers; the formalization step is described in detail and its components are ablated. English. E5 cannot be checked because of the placeholder date range.",
    "basis": "stated",
    "evidence": "they can be prompted to translate i.e. autoformalize informal mathematical statements into formal Isabelle code — which can be verified automatically for internal consistency.",
    "location": "Abstract, p.1",
    "confidence": "medium",
    "justification": "Autoformalization is a means (answer verification), not the end, and its accuracy is never measured directly, only through downstream solve rate. I did not apply E3 because the step is central, detailed and ablated. You may still judge it borderline."
  },
  "paper_type": {
    "value": "method",
    "basis": "stated",
    "evidence": "We call our method Don't Trust: Verify (DTV)",
    "location": "Sec. 1, p.2",
    "confidence": "high",
    "justification": "Uses existing datasets only."
  },
  "ai_strategy": {
    "value": ["prompting", "neuro-symbolic", "Other: sample-then-filter (verification-filtered majority voting over 64 informal solutions)"],
    "basis": "stated",
    "evidence": "we leverage the few-shot learning capability of large language models to generate formal representation of the informal statements.",
    "location": "Sec. 3.1 p.3; Sec. 3.2–3.3 p.4; Sec. 4.3 p.6",
    "confidence": "high",
    "justification": "Prompting: few-shot, no training ('DTV is lightweight with no training or finetuning required'). Neuro-symbolic: Sledgehammer plus 11 tactics fill gaps in LLM-generated proof sketches, and a symbolic vacuity check proves 'False' from the hypotheses. An LLM self-critique filter is also used. The pipeline is fixed and uses checker results only to keep or discard candidates (10 formalization attempts, no repair), so I did not code fixed-pipeline-with-feedback or agentic. This matches the coding for Paper 6."
  },
  "models_used": {
    "value": [
      {"name": "Minerva 8B (informal solutions)", "weights": "not reported", "size": "8B"},
      {"name": "Minerva 62B (informal solutions, statement and solution formalization, self-critique)", "weights": "not reported", "size": "62B"},
      {"name": "Minerva 540B (informal solutions)", "weights": "not reported", "size": "540B"},
      {"name": "GPT-3.5 (OpenAI API; statement formalization, and in Appendix C also solutions)", "weights": "closed", "size": "not reported"}
    ],
    "basis": "stated",
    "evidence": "We experiment with the 8B, 62B and 540B Minerva models (Lewkowycz et al., 2022).",
    "location": "Sec. 4.3–4.4, p.6; Appendix C, p.19",
    "confidence": "medium",
    "justification": "The paper does not state Minerva's availability. GPT-3.5 is accessed via 'OpenAI APIs'; its exact version is not given."
  },
  "feedback_signals": {
    "value": ["proof search/prover result", "LLM critic/judge"],
    "basis": "stated",
    "evidence": "Sledgehammer ... along with 11 common tactics ... are used to close low-level open conjectures in the formal solution sketch.",
    "location": "Sec. 4.3, p.6; Sec. 3.3, p.4",
    "confidence": "high",
    "justification": "Both signals are used to filter or select candidates, not to regenerate them. Prover results come from verifying the sketch and from the vacuous-statement filter; the self-critique filter compares the LLM's yes/no likelihood on faithfulness."
  },
  "context_handling": {
    "value": "none",
    "basis": "inferred",
    "evidence": "When prompting the model to formalize an informal statement, we randomly draw and permute 10 examples to form the few-shot prompt.",
    "location": "Sec. 4.3, p.6",
    "confidence": "high",
    "justification": "Each problem is formalized independently with random few-shot examples; no library retrieval."
  },
  "formalized_object": {
    "value": ["theorem/lemma statement", "proof"],
    "basis": "stated",
    "evidence": "we instead generate a formal solution sketch following Wiedijk (2004); Jiang et al. (2023) and employ an automated theorem prover (ATP) to fill in the low-level gaps.",
    "location": "Sec. 1 p.2; Sec. 3.1–3.2, pp.3–4",
    "confidence": "high",
    "justification": "Statements are formalized together with a candidate answer ('Show that it is [answer]'); proofs are formalized as sketches from the informal solution."
  },
  "scope": {
    "value": "set of independent problems",
    "basis": "inferred",
    "evidence": "We evaluate DTV on three quantitative reasoning datasets: GSM8K (Cobbe et al., 2021), MATH (Hendrycks et al., 2021) and MultiArith (Roy & Roth, 2016).",
    "location": "Sec. 4.1, p.4",
    "confidence": "high",
    "justification": ""
  },
  "input_domain": {
    "value": "mixed",
    "basis": "stated",
    "evidence": "GSM8K and MultiArith datasets contain grade-school arithmetic word problems. MATH dataset consists of high school mathematical competition problems",
    "location": "Sec. 4.1, pp.4–5",
    "confidence": "high",
    "justification": "Only the Prealgebra, Algebra and Number Theory subsets of MATH are used."
  },
  "input_format": {
    "value": ["natural language", "LaTeX"],
    "basis": "inferred",
    "evidence": "Informal Statement: Simplify √192. Show that it is 8√3.",
    "location": "Fig. 2 p.5; Appendix A pp.13–18",
    "confidence": "medium",
    "justification": "Word problems in plain text; MATH problems contain inline LaTeX math (rendered in the PDF)."
  },
  "target_formal_system": {
    "value": ["Isabelle/HOL"],
    "basis": "inferred",
    "evidence": "we use Isabelle (Nipkow et al., 2002) as the formal theorem proving environment",
    "location": "Sec. 4.1, p.5; reference list p.11",
    "confidence": "high",
    "justification": "The text says 'Isabelle'. The cited reference is 'Isabelle/hol: A proof assistant for higher-order logic', and the examples use HOL types (nat, real). Lean and Mizar are named as future work."
  },
  "libraries_used": {
    "value": "not reported (Isabelle/HOL standard library implied)",
    "basis": "inferred",
    "evidence": "since it has one of the largest formal corpora that enables formalization of challenging problems",
    "location": "Sec. 4.1, p.5",
    "confidence": "low",
    "justification": "No imports or AFP use are described. Portal-to-ISAbelle is used as the interface."
  },
  "datasets_benchmarks": {
    "value": [
      {"name": "GSM8K", "status": "existing"},
      {"name": "MATH (Prealgebra, Algebra, Number Theory subsets)", "status": "existing"},
      {"name": "MultiArith", "status": "existing"},
      {"name": "Few-shot demonstration sets (25 statement pairs per category; 10 manually written full statement+solution formalizations per dataset)", "status": "introduced by this paper (supplementary material)"}
    ],
    "basis": "stated",
    "evidence": "We prepare 25 paired (informal statement, Isabelle formal statement) examples for each of the three categories from MATH dataset, GSM8K and MultiAirth datasets",
    "location": "Sec. 4.1 p.4; Sec. 4.3 p.6; Appendix B p.19",
    "confidence": "high",
    "justification": "Evaluation-set sizes and splits are not reported for any dataset."
  },
  "evaluation_types": {
    "value": ["downstream"],
    "basis": "inferred",
    "evidence": "we consider a problem being solved correctly if the most common answer matches the ground truth answer.",
    "location": "Sec. 4.2, p.6",
    "confidence": "high",
    "justification": "Formalization quality is never measured directly (no compile rate, no human faithfulness rate, no equivalence check). Only problem solve rate, the correct-answer rate among verified solutions (Table 5), and qualitative case studies are reported."
  },
  "metrics": {
    "value": ["problem solve rate (%)", "correct answer rate among verified informal solutions (%)", "solve rate vs. number of samples (Fig. 6)"],
    "basis": "stated",
    "evidence": "Table 1 shows the percentage of problems solved for baselines and DTV.",
    "location": "Sec. 4.4 p.6; Appendix C Table 5 p.20; Fig. 6 p.20",
    "confidence": "high",
    "justification": ""
  },
  "headline_results": {
    "value": "Minerva 62B informal solutions, 64 samples: average solve rate is 61.5% with majority voting, 65.0% with DTV (Minerva 62B formalization) and 68.2% with DTV (GPT-3.5 statement formalization). GSM8K: 67.2 → 71.4 → 79.4. Number Theory: 23.7 → 31.9 → 36.1. With Minerva 8B, DTV raises GSM8K from 27.7 to 48.4.",
    "basis": "stated",
    "evidence": "our approach provides a consistently better heuristic than vanilla majority voting ... by more than 12% on GSM8K.",
    "location": "Abstract p.1; Table 1 p.7; Table 2 p.7",
    "confidence": "high",
    "justification": "The '>12%' is 79.4 − 67.2 = 12.2 percentage points and needs GPT-3.5 statement formalization; with Minerva 62B formalization the gain is +4.2."
  },
  "human_in_the_loop": {
    "value": "fully automatic",
    "basis": "inferred",
    "evidence": "manually write complete formalization examples including both statements and solutions ... as examples for solution formalization.",
    "location": "Sec. 4.3, p.6",
    "confidence": "high",
    "justification": "Humans only write few-shot demonstrations; generation, verification and evaluation are automatic."
  },
  "research_type": {
    "value": "validation research",
    "basis": "inferred",
    "evidence": "We evaluate our method on GSM8K, MATH and MultiArith datasets",
    "location": "Abstract, p.1",
    "confidence": "high",
    "justification": ""
  },
  "research_method": {
    "value": "controlled experiment/benchmark evaluation",
    "basis": "inferred",
    "evidence": "We compare DTV with two baselines: single sample and multiple samples with majority voting",
    "location": "Sec. 4.2, p.6",
    "confidence": "high",
    "justification": "Plus ablations on model size, sketch and filters, and sample count."
  },
  "quality_checklist": {
    "q1_method_clearly_described": {"value": "yes", "basis": "inferred", "evidence": "We then use Isabelle to verify the formal solution sketch against the generated formal statement.", "location": "Sec. 3 pp.3–4; Sec. 4.3 p.6", "confidence": "medium", "justification": "The procedure, sampling settings, tactics and filters are described. Gaps: evaluation-set sizes/splits, GPT-3.5 version, and where the self-critique demonstrations came from."},
    "q2_empirical_evidence": {"value": "yes", "basis": "stated", "evidence": "Table 1: Comparison of problem solve rate on GSM8K, MATH Number Theory, Algebra, Prealgebra and MultiArith evaluation sets.", "location": "Tables 1–5, Fig. 6", "confidence": "high", "justification": "Single runs, no variance."},
    "q3_peer_review_status_identifiable": {"value": "yes", "basis": "stated", "evidence": "Published as a conference paper at ICLR 2024", "location": "Page header", "confidence": "high", "justification": ""}
  },
  "artifacts_released": {
    "value": {"code": "https://github.com/jinpz/dtv", "data": "few-shot prompts in the supplementary material zip (no URL given in the PDF)", "models": "not released"},
    "basis": "stated",
    "evidence": "The code can be found at https://github.com/jinpz/dtv.",
    "location": "Abstract p.1; Appendix B p.19",
    "confidence": "high",
    "justification": ""
  },
  "stated_limitations": {
    "value": ["Requires the theorem-proving environment to support the domain (Isabelle has limited support for geometry and probability), so those MATH subsets were excluded", "Limited by the LLM's ability to translate statements; mistakes can be subtle (e.g., natural-number subtraction)", "The self-critique filter can reject faithful statements and miss unfaithful ones", "Answer extraction relies on a fixed format and could be harder in other settings"],
    "basis": "stated",
    "evidence": "One limitation of our approach is that it requires the theorem proving environment to support the problem domain in question.",
    "location": "Sec. 4.7 p.8; Sec. 3.3 p.4; Appendix C p.19",
    "confidence": "high",
    "justification": ""
  },
  "stated_future_work": {
    "value": ["Apply DTV to other formal languages (Lean, Mizar)", "More effective filters (e.g., trivial-statement filters)", "RLHF to fine-tune LLMs on aligned formalizations", "A classifier to predict whether a problem suits DTV", "Evaluate geometry/probability once prover support exists", "Combine DTV with informal prompting methods"],
    "basis": "stated",
    "evidence": "Future directions could explore employing more effective filters and leveraging reinforcement learning from human feedback (RLHF)",
    "location": "Sec. 4.1 p.6; Sec. 4.7 pp.8–9; Sec. 5 p.9; Appendix C p.19",
    "confidence": "high",
    "justification": ""
  },
  "document_level_relevance": {
    "value": "Low. Problems are independent. Marginally relevant: (1) formalizing informal solution steps as proof sketches checked by ATPs; (2) the vacuous-hypothesis filter as a cheap faithfulness check that could transfer to longer documents.",
    "basis": "inferred",
    "evidence": "we replace the formal statement goal with a simple statement of False and apply the automated theorem prover.",
    "location": "Sec. 3.3, p.4",
    "confidence": "medium",
    "justification": "This relevance is my interpretation."
  },
  "candidate_keywords": {
    "value": ["autoformalization as verifier", "answer verification", "self-consistency / majority voting", "formal proof sketches", "ATP / Sledgehammer", "vacuous-statement filter", "LLM self-critique", "Isabelle", "quantitative reasoning", "few-shot prompting"],
    "basis": "inferred",
    "evidence": "we only aggregate solutions that can be verified with autoformalization.",
    "location": "Sec. 1, p.2",
    "confidence": "high",
    "justification": "Keywords chosen to describe the approach."
  },
  "reviewer_flags": [
    {"flag": "Many verified solutions are wrong. Table 5 shows that among solutions whose formalization was proved, only 45.2–62.3% have the correct answer. So 38–55% of 'verified' solutions have a wrong answer, which implies frequent unfaithful (or too weak) statement formalizations that still pass the prover. This is the closest thing to a formalization-quality measure in the paper; the abstract does not mention it.", "location": "Appendix C, Table 5, p.20"},
    {"flag": "Formalization quality is never measured directly (no faithfulness rate, no compile rate, no human check). The success examples in Figs. 2–5 are selected cases.", "location": "Sec. 4.6, pp.8–9; Appendix A"},
    {"flag": "The abstract's 'more than 12% on GSM8K' (12.2 points) needs GPT-3.5 for statement formalization; with Minerva 62B formalization it is +4.2. 'Consistently across ... LLM model sizes' varies only the solution generator; the formalizer stays fixed.", "location": "Abstract p.1; Tables 1–2 p.7"},
    {"flag": "Evaluation-set sizes and splits are not reported for GSM8K, the MATH subsets or MultiArith. The share of problems decided by the fallback (plain majority voting when nothing is verified) is also not reported.", "location": "Sec. 3.2 p.4; Sec. 4.1 p.4"},
    {"flag": "Overstated claim: the conclusion says 'state-of-the-art performance', but the only comparisons are single sample and majority voting. It also says '8B, 64B and 540B' (62B elsewhere).", "location": "Sec. 5, p.9"},
    {"flag": "Possible leakage: the self-critique filter uses 5 faithful and 5 unfaithful examples 'generated by the model in the preliminary experiments'. The paper does not say whether these problems are excluded from the evaluation sets.", "location": "Sec. 4.3, p.6"},
    {"flag": "Contamination is not discussed, although GSM8K, MATH and MultiArith are public and Minerva was trained on mathematical web text.", "location": "Sec. 4.1, p.4"},
    {"flag": "Statements are formalized conditioned on a candidate answer ('Show that it is [answer]'), so the formalization task differs from plain statement autoformalization.", "location": "Sec. 3.1 p.3; Fig. 2 caption p.5"},
    {"flag": "Small ablation effects (Table 3: −0.4 to −2.7 points) from single runs without variance.", "location": "Table 3, p.8"},
    {"flag": "Eligibility/categorization: autoformalization serves answer selection. I included it (not E3) because the step is detailed and ablated. ai_strategy is coded like Paper 6 (prompting + neuro-symbolic + Other: filter/rerank, no repair loop).", "location": "—"},
    {"flag": "Cites Paper 7 (Wang et al., CPP 2020) as prior neural autoformalization work.", "location": "References, p.12"}
  ]
}
```
