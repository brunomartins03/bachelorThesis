# Roadmap: proposals for the next release

The first release proved the pipeline works end to end. The next release
should make results **measurable**, then **better**, then **scalable**, in that
order: without measurement, improvements in the later sections can't be
judged.

Priorities: **P1** = do first, **P2** = high value, **P3** = later / nice to
have. Item numbers in [status](status.md) are referenced as "issue N".

## 1. Fix the known issues (P1, small)

- **Provider-aware model defaults** (issue 1). Make `ModelSpec.base_url` and
  `extra` default to `None`. Fill in the Ollama defaults (`reasoning: false`,
  `num_ctx`, `num_predict`, `localhost:11434`) only when
  `provider == "ollama"`. Let a role spec inherit unset keys from
  `models.default` (merge instead of replace).
- **`doctor` reports model construction errors** per role instead of crashing
  (issue 2).
- **Retries with backoff** for model and Lean HTTP calls (issue 3): `tenacity`,
  or LangGraph's `RetryPolicy` on the nodes. Add a per-run wall-clock and token
  budget.
- **Namespace-aware declaration handling** (issues 4, 5). Track `namespace`
  and `section` in `lean/decls.py`. Reject or auto-close unbalanced scopes in a
  unit. Compare fully qualified names.
- **Aggregate tokens, time and model calls** per unit and per run in
  `report.json`. They are already in the trace.

## 2. Evaluation harness (P1)

A `autoformalize eval` command and a `bench/` directory:

- **Datasets with reference Lean statements**, such as miniF2F, ProofNet and
  PutnamBench (Lean 4 versions). Also a small hand-curated set from the
  thesis's own domain, in Portuguese and English.
- **Metrics:**
  - compile rate, with a split of syntax vs. type errors
  - repairs needed
  - judge agreement
  - **semantic equivalence** with the reference: ask Lean to prove `ours ↔
    reference`, or each direction, with the automation portfolio plus the
    prover. A cheap, objective faithfulness signal.
  - proof rate
  - tokens and time
- **Human evaluation sheet.** Sample N accepted units per run for manual
  "faithful / not" labels. That calibrates the judge, which [status](status.md)
  shows is overconfident.
- Results stored per (model config, prompt version, commit), for model and
  prompt comparisons.

## 3. Better formalization (P2)

- **Stronger or specialized models per role**, now that roles are separate:
  - a larger general model (for example a 30B-class Qwen) for
    `formalizer`/`repairer`
  - a Lean-specialized autoformalization or prover model (several 7–8B models
    exist) served by vLLM on the second A10 for `prover`
  - a different, stronger model for `judge`, to avoid self-grading
- **Retrieval over Mathlib.** Dump names *with types and docstrings* at image
  build time. Build an embedding index (or call LeanSearch/Loogle, opt-in) and
  feed the top-k signatures, not only names, to `draft` and `repair`.
- **Error-specific repair hints.** For "unknown identifier", search similar
  names. For "already declared", suggest a rename. For type mismatches, show
  the coercion hint.
- **Use Mathlib first.** Make the planner map notions to existing Mathlib
  definitions (`Even`, `CommGroup`, `IsMulCommutative`, ...) and check that they exist
  before drafting. Penalize new `def`s that duplicate Mathlib.
- **Sampling and selection.** Draft k candidates (temperature > 0), keep those
  that compile, and choose by judge score or by agreement among
  back-translations.
- **Document-level understanding.**
  - Extract notation and conventions ("throughout, rings are commutative",
    "let `G` be a finite group") into a document context and Lean `variable`
    blocks.
  - Expand LaTeX macros (e.g. with `pylatexenc`/plasTeX).
  - Pick up definitions written in prose.
  - One `namespace` per chapter.

## 4. Better proving (P2)

- **Tactic-level search** with the REPL's `proofState`s (`{"tactic": ...,
  "proofState": n}`): best-first search over tactic suggestions, instead of
  whole-proof rewrites.
- **More automation.** `exact?`/`apply?` with a time limit. `unfold` of the
  document's own definitions before `simp`/`omega` (this alone would close the
  `IsEvenNat (m + n)` goals seen in testing). More hammers as they become
  available for this Mathlib version.
- **Proof sketches.** Turn the LaTeX proof into `have` steps with `sorry`, then
  prove each step separately.
- Retry proofs of units whose dependencies were proved later, with the new
  lemmas available.

## 5. Scale and throughput (P2)

- **Parallel units.** Process independent units (no path between them in the
  dependency graph) concurrently with LangGraph's `Send` API, which uses the
  service's worker pool. Keep a deterministic final order.
- **Parallel batch** across papers, with a global concurrency limit per model
  endpoint.
- **Test on real data.** Run `batch` on a few hundred `arxiv_scraper` papers
  and a real thesis. Then harden `segment.py` with the failures found
  (environment variants, `thmtools`, `cleveref`, theorem environments nested
  in lists or figures).
- **Long contexts.** Send only the needed context to the service, using a
  stable "accepted prefix" id instead of resending all chunks. Revisit the
  per-worker cache size for theses with hundreds of units.

## 6. Usability (P3)

- **Human in the loop.** Add LangGraph `interrupt`s after `judge` (and
  optionally after `fail`) so a person can approve, edit or reject a unit in
  Studio, then resume.
- **Subgraphs as real nodes** so Studio shows each unit's steps. Make Studio
  runs write the same run directory, report and trace as the CLI.
- **An HTML report** that puts each LaTeX unit next to its Lean code,
  back-translation and errors.
- **Multi-module output** (one module per chapter, with imports), verified
  with a real `lake build` against a cached Mathlib in the service.
- Ship a `--model provider:name` shortcut for quick experiments.

## 7. Engineering (P3)

- CI: lint, mypy and offline tests on every push; integration tests nightly
  against the service with a small model.
- Publish the Lean service image and shrink it (multi-stage build, drop the
  Mathlib git history and sources that aren't needed at run time).
- Service hardening: auth token, non-root user, a resource limit per request.
- Version prompts (a hash in the trace and report), so evaluation results can
  be traced to the prompt that produced them.
- Use traces of successful repairs and judged-faithful formalizations as
  fine-tuning data for a domain-adapted formalizer (a separate research track).

## Suggested scope for 0.2

1. Every item of §1.
2. The §2 evaluation harness on one benchmark plus a small thesis-domain set,
   with the equivalence-based faithfulness metric.
3. From §3–4: Mathlib signature retrieval, a stronger or specialized model per
   role, and `unfold` + automation in the prover.
4. From §5: a real batch run on scraped papers, with the segmenter fixes it
   reveals.

These choices are the ones most likely to move compile and faithfulness rates
measurably, at modest cost.
