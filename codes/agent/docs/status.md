# Status: where the project was left

As of 2026-10-14, version `0.1.0`, branch `agent2`, last code commit `1a8a264`.

The goal of this first phase was **an end-to-end working system, even if the
results are wrong**. That goal is met. Any LaTeX input (snippet, paper,
multi-file thesis) produces a Lean package that compiles, a report and a full
trace, using a small local model and the Docker Lean service. Formalization
quality is limited by the 8B development model, and it has not been measured
systematically.

## Milestones (from `PLAN.md` §6)

| # | Milestone | State | Evidence |
|---|---|---|---|
| 0 | Dev model on Ollama | done | `qwen3:8b` pulled; `doctor` round-trip in 0.1 s |
| 1 | Scaffold, config, CLI, `doctor` | done | ruff, mypy (strict) clean |
| 2 | Lean service | done | ok, sorry, error, context, timeout and parallel requests tested by hand and in `tests/integration` |
| 3 | Ingestion | done | 6 tests, including the Portuguese multi-file fixture and forward references |
| 4 | Model layer | done | fake models in tests; live with Ollama, both natively and through its OpenAI-compatible `/v1` |
| 5 | Unit graph | done | 10 branch tests with fakes; live snippet runs |
| 6 | Document graph and outputs | done | live runs below; the output file also compiles standalone with `lake env lean` |
| 7 | Prove graph | done | live test proves `a + b = b + a` (by automation) |
| 8 | Checkpoint/resume, Studio, API | done | a run killed after unit 3 resumed with only unit 4's model calls; `langgraph dev` ran a snippet over HTTP |
| 9 | Batch over `arxiv_scraper` | done* | tested on a hand-made scraper directory (dedup, `no_source`, `--limit`, resume). *Not yet run on real scraped papers.* |
| 10 | Docs | done | `README.md`, `docs/`, `PLAN.md` §8 |

## Live results with `qwen3:8b`

These come from fixtures, not from a benchmark. They show behaviour, not
accuracy.

| Input | Units | Accepted | Failed | Skipped | Proved | Judge said faithful | Time |
|---|---|---|---|---|---|---|---|
| `snippet_def.tex` (definition) | 1 | 1 | 0 | 0 | – | 1/1 | 7 s |
| `small_paper.tex` (def, lemma, remark, theorem) | 4 | 3 | 0 | 1 | 0 | 2/3 | 19–23 s |
| `mini_thesis/` (Portuguese, 2 chapters) | 4 | 2 | 1 | 1 | 0 | 2/2 | n/a (interrupted and resumed on purpose) |
| Snippet "sum of two odd integers is even" (through the OpenAI-compatible API) | 1 | 1 | 0 | 0 | – (`--no-prove`) | 1/1 | not measured |

What these runs show:

- **Repairs work for naming and syntax.** For example, `def Even ...` gave
  "`Even` has already been declared", and the repair renamed it to `IsEvenNat`.
- **The judge is not reliable.** It accepted:
  - *"sum of two odd **integers**"* formalized over `ℕ`
  - *"every subgroup of an abelian group is abelian"* formalized **without**
    the hypothesis that `G` is abelian (`theorem ... (G) [Group G] (H : Subgroup G) : IsAbelian H`)

  So "judge: faithful" in a report must not be read as correct.
- **The model reinvents Mathlib notions** (`IsEvenNat` instead of `Even`),
  even though the prompt says to reuse Mathlib.
- **The prover never closed a goal live, beyond automation.** It writes Lean 3
  syntax (`cases h with a b`, `induction n with ...`). Automation tactics close
  arithmetic and algebra goals, but not goals that need a custom definition
  unfolded (`IsEvenNat (m + n)`).
- **The model fails on degenerate output.** Before the token cap, one reply was
  97k characters of repetition and took 9 minutes. Now it is capped and rejected.

## Known issues

Verified problems that should be fixed:

1. **Role specs inherit Ollama defaults.** A role spec is a full `ModelSpec`,
   so `extra` defaults to `{reasoning, num_ctx, num_predict}` and `base_url` to
   Ollama's URL even when `provider` is something else. With `provider: openai`
   and no explicit `extra`, `ChatOpenAI` fails validation (`reasoning — Input
   should be a valid dictionary`).
2. **`doctor` crashes instead of reporting** when a model cannot even be
   constructed (the issue above, a missing provider package, a missing API key
   variable). Models are built in `make_deps`, outside the per-model `try`.
3. **No retries for transient errors.** A model or HTTP error aborts the run.
   It can be resumed, but it isn't retried automatically. In batch mode the
   paper is marked `error` and is only retried by the next `batch` call.
4. **`drop_redeclared` compares bare names.** A declaration `foo` inside
   `namespace A` in an earlier unit causes a new top-level `foo` to be dropped,
   because namespaces are not tracked.
5. **Unclosed scopes leak.** A unit whose code opens a `namespace`/`section`
   without closing it changes name resolution for all later units, in checks
   and in the final file alike.
6. **Regex-level Lean handling** (`lean/decls.py`):
   - `statements()` splits at the first `:=`, which breaks for binders with
     default values.
   - `sorry_proofs()` ends a proof at the first line starting in column 0.

   Both are heuristics and fail safe (worst case: a false "statement changed",
   or no sorry fallback).
7. **Lenient JSON fallback** escapes every backslash that starts a LaTeX-like
   word. That is only applied when strict parsing fails, but it can corrupt an
   already-escaped `\\` in the same reply.

## Limitations by design (in this phase)

- **Sequential.** Units are processed one by one and papers one by one. The
  service's 4 workers are only used in parallel by concurrent clients.
- **Context selection is shallow.**
  - The prompt shows Lean code only for units the LaTeX `\ref`s or the planner
    lists in `uses`, truncated to `context_chars`.
  - Notions defined in prose outside theorem environments are only visible
    through the 1500 characters of preceding prose.
  - Macros are listed, not expanded.
- **Retrieval is a name grep** over about 507k Mathlib names: no types, no
  docstrings, no embeddings.
- **The prover is single-shot per attempt.** It doesn't use the REPL's
  `proofState`s or tactic mode, and it has no search tree or sampling.
- **The output is a single Lean file.** It has been checked with the REPL and
  with `lake env lean`, but never with `lake build` of the generated package,
  which would download Mathlib.
- **The Studio view is coarse.** The unit and prove graphs run inside a
  document node, so Studio shows each unit as one step. Runs started from
  Studio write no run directory, report or trace.
- **No evaluation harness.** Nothing measures compile rate, faithfulness or
  proof rate on a benchmark yet.
- **Untested at scale.** It has never been run on a real thesis or arXiv
  paper. Unusual LaTeX (theorems inside other environments, `\begin{proof}` far
  from its statement, theorem lists defined via `thmtools`/`cleveref` options,
  definitions in `description` lists) is likely to need work in `segment.py`.
- **Operational**:
  - The Lean image is about 15.5 GB.
  - The service runs arbitrary Lean as root with no authentication, so it is
    bound to localhost only.
  - The root filesystem of the dev machine is about 99% full; see
    [getting started](getting-started.md#disk-space-on-the-development-machine).

## State of the environment

| Thing | State |
|---|---|
| Lean service | Container `agent-lean-service-1` running, `restart: unless-stopped`, image `autoformalizer/lean-service:v4.35.0` |
| Ollama | `qwen3:8b` pulled (5.2 GB) in `/mnt/sda4/ollama/models` |
| Runs | Example runs in `/mnt/sda4/runs/autoformalizer/` |
| Git | Everything committed on `agent2`; nothing pushed |
