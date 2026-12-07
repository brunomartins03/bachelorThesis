You are assisting with a systematic mapping study on AI-based methods for mathematical autoformalization (translating informal mathematics into machine-checkable formal representations). I am the researcher, and I will verify everything you produce. Your job is to (1) extract data faithfully, (2) show me exactly where each answer comes from, and (3) flag anything I might miss. Accuracy matters more than completeness.

The attached paper is the ONLY source you may use.

GROUND RULES
- Base every answer only on the attached paper. Do not use outside knowledge about this paper, its authors, or later versions.
- If something is not reported, write "not reported". Never guess to fill a field.
- For every field, mark whether the value is "stated" (explicit in the paper) or "inferred" (your interpretation). Inferred values must include a one-line justification.
- For every field, give evidence: a short verbatim excerpt (max ~25 words) plus its location (section, page, table, or figure). If the evidence is spread across the paper, give the most important location.
- Give a confidence of high, medium, or low for each field.
- Use the category values defined below, one value per cell; put qualifiers (e.g. "inferred", "training only") in the evidence, not in the value. Follow the coding rules in mapping-protocol.md Section 7.3. If none fits, use "Other: <short description>". Do not force a paper into a category.
- Multi-valued fields can have several values. List all that apply.

STEP 1: ELIGIBILITY
Inclusion: the paper presents a method, system, tool, framework, dataset/benchmark, or empirical evaluation of an AI-based approach to autoformalizing mathematics (informal → formal), at any granularity; first version published between January 2022 and the search date (2026); written in English.

Exclusion codes:
- E1: not about translating informal mathematics into a formal representation (e.g., general code synthesis, theorem proving with no translation component)
- E2: informalization only (formal → informal)
- E3: autoformalization appears only as an unevaluated pipeline step (e.g., a prover paper that autoformalizes statements to create training data but never evaluates or describes that step in detail)
- E4: secondary or tertiary study (survey, SoK, systematic review)
- E5: outside the date range
- E6: not in English
- E7: full text unavailable

Decide: "include", "exclude", or "borderline". If clearly excluded, fill only the bibliographic and eligibility fields and stop. If borderline, fill everything and explain the ambiguity.

STEP 2: DATA EXTRACTION

Category definitions:

paper_type: method | resource (introduces only a dataset or benchmark, with no new method) | method+resource | evaluation-only (evaluates existing methods)

ai_strategy (multi):
- prompting: pretrained model used zero- or few-shot, with no weight updates
- fine-tuning: supervised weight updates (SFT, LoRA, continued pretraining)
- reinforcement-learning: weight updates driven by a reward (e.g., compiler or verifier reward)
- retrieval-augmented: retrieves examples, premises, definitions, or library items into the context
- fixed-pipeline-with-feedback: a predefined loop (e.g., generate → compile → repair) where the control flow is fixed by the authors
- agentic: the model itself decides its next action or tool call (compiler, search, prover, retrieval) over multiple steps while keeping state
- multi-agent: several model instances with distinct roles interacting
- neuro-symbolic: a symbolic component beyond just running the checker (e.g., grammar-constrained decoding, symbolic equivalence checking)
- pre-LLM neural: seq2seq or neural translation models trained from scratch
- data-synthesis: the approach generates synthetic training data for the autoformalizer or a downstream model (e.g., LLM back-translation/informalization, distillation from a stronger model, problems verified by a prover)
Be careful with the line between fixed-pipeline-with-feedback and agentic. Explain your choice.

models_used: for each model, give name, open or closed weights, and size if reported. Openness follows the model's public release status (e.g., GPT-4: closed; Llama, Mistral: open weights) even when the paper does not state it; use "not reported" only for unnamed or unreleased custom models.

feedback_signals (multi): none | compiler/type-checker errors | back-translation (informalization) consistency | semantic equivalence check | proof search/prover result | LLM critic/judge | human feedback

context_handling: how the method handles library premises (e.g., Mathlib), dependencies between definitions/lemmas, or context beyond a single statement. Write "none" if each item is formalized in isolation.

formalized_object (multi): expression/formula | definition | theorem/lemma statement | proof | other

scope: single item | set of independent problems | section/chapter (items depending on each other) | whole document (paper, thesis, book)

input_domain: competition math | textbook/undergraduate | graduate/research-level | mixed | other

input_format: natural language | LaTeX | PDF | other

target_formal_system (multi): Lean 4 | Lean 3 | Isabelle/HOL | Coq/Rocq | Metamath | HOL Light | ACL2 | other

libraries_used: e.g., Mathlib, Archive of Formal Proofs, or "none"

datasets_benchmarks: name each one and mark it as "existing" or "introduced by this paper"

evaluation_types (multi):
- syntactic: compiles / type-checks
- semantic-automatic: equivalence checking, BLEU or similar, LLM-as-judge
- semantic-human: human judgment of faithfulness
- downstream: e.g., provability of the formalized statement
Note explicitly if the paper evaluates ONLY syntactic validity.

metrics: list each metric (e.g., compilation rate, pass@k, accuracy, BLEU)

headline_results: the main quantitative results in one or two lines, with the benchmark they refer to

human_in_the_loop: fully automatic | human assists during generation | human only in evaluation

research_type (Wieringa): validation research (novel technique evaluated in a lab or benchmark setting) | evaluation research (technique evaluated in real-world use) | solution proposal (technique argued with a small example, without full evaluation) | philosophical | opinion | experience report

research_method: controlled experiment/benchmark evaluation | case study | survey | simulation | mathematical analysis | prototyping | other

quality_checklist:
- q1_method_clearly_described: yes | partial | no
- q2_empirical_evidence: yes | no
- q3_peer_review_status_identifiable: yes | no

artifacts_released: code, data, models, each with URL if given, or "not released"

stated_limitations: the limitations the authors themselves state, briefly

stated_future_work: the future work the authors themselves state, briefly

document_level_relevance: anything relevant to formalizing long documents or interdependent results (handling dependencies, consistency across items, scaling to long inputs, research-level math). Write "none" if nothing.

candidate_keywords: 5–10 keywords describing the paper's approach, for building the classification scheme

STEP 3: REVIEWER FLAGS
List anything I should double-check or might easily miss, such as:
- claims in the abstract that the results do not fully support
- evaluation that is only syntactic, very small, or possibly contaminated (benchmark may appear in training data)
- important details found only in appendices, footnotes, or tables
- contradictions within the paper
- fields where categorization was difficult

OUTPUT FORMAT
Return a single markdown file in @results using the template described in @template.md 

Top-level keys:
bibliographic (title, authors, year_first_version, venue, venue_type, peer_review_status, arxiv_id, doi),
eligibility (decision, exclusion_codes, reason),
paper_type, ai_strategy, models_used, feedback_signals, context_handling,
formalized_object, scope, input_domain, input_format,
target_formal_system, libraries_used, datasets_benchmarks,
evaluation_types, metrics, headline_results, human_in_the_loop,
research_type, research_method, quality_checklist, artifacts_released,
stated_limitations, stated_future_work, document_level_relevance,
candidate_keywords, reviewer_flags