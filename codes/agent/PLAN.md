# autoformalizer: implementation plan

Status: **implemented** (first end-to-end phase). Section 8 lists where the code departs from this plan.

## 1. Goal

An agentic system, built on LangGraph, that takes LaTeX mathematics as input
and returns a Lean 4 + Mathlib formalization. It works at any granularity:

| Level | Input | Output |
|---|---|---|
| Unit | one `definition` / `lemma` / `theorem` (a snippet) | one or more Lean declarations |
| Section / paper | a `.tex` file with several units | one Lean file, in dependency order |
| Thesis | a multi-file project (`\input`, `\include`) | a Lean package, one module per chapter |

The first milestone is **end to end and working, not correct**. Every stage
must run and produce an artifact plus a report. Quality comes later.

Agreed scope (answers of 2026-10-14):

- **Output.** Definitions and statements must compile, with proofs as `sorry`.
  An optional **proving stage** then tries to replace each `sorry`. A failed
  proof never fails the run.
- **Lean runtime.** Lean 4.35.0 + Mathlib `v4.35.0` + `leanprover-community/repl`
  `v4.35.0` run in a **Docker service** (compose) behind a small HTTP API. The
  agent runs locally with `uv`.
- **Models.** Model-agnostic, so any chat model can be plugged in per role. For
  development I'll use a small general model with tool calling on Ollama
  (`qwen3:8b`).
- **Interfaces.** CLI on files, LangGraph Studio/server (`langgraph dev`), batch
  over `arxiv_scraper` output (resumable), and a plain Python API.

## 2. Environment (probed 2026-10-14)

| Item | State |
|---|---|
| GPUs | 2x NVIDIA A10, 24 GB each, idle |
| RAM / CPU | 471 GiB / 60 cores |
| Disk | `/mnt/sda4`, 586 GB free. **All data, caches and volumes go here.** |
| Ollama | 0.33.2, `OLLAMA_MODELS=/mnt/sda4/ollama/models`, **no models pulled** |
| Lean | elan 4.2.4 in `/mnt/sda4/lean/elan`, Lean 4.35.0. No Mathlib project anywhere. |
| Docker | 29.8.1, Compose v5.5.1 |
| Python | uv available. Project pinned to 3.12, like the sibling packages. |

Conventions follow `codes/arxiv_scraper`: uv, `src/` layout, ruff, strict mypy,
pytest, frozen dataclasses or pydantic models, `PLAN.md` + `README.md`.

## 3. Architecture

```
            ┌──────────────────────── agent (uv, local) ────────────────────────┐
 .tex ──▶   │ ingest ─▶ plan ─▶ [unit loop: formalize subgraph] ─▶ assemble ─▶  │
            │                                       prove subgraph ─▶ report     │
            │       │ LLM calls (per-role)                │ Lean checks          │
            └───────┼─────────────────────────────────────┼──────────────────────┘
                    ▼                                     ▼
       any chat model (Ollama, OpenAI-compatible,   lean-service (docker compose)
       vLLM, Anthropic, Gemini, ...)                FastAPI + pool of Lean REPLs
                                                    with Mathlib preloaded
```

### 3.1 LaTeX ingestion (`ingest/`, no LLM)

1. **Resolve** `\input` / `\include` / `\subfile` recursively from a main file,
   or detect the main file like `arxiv_scraper` does. Strip comments.
2. **Collect macros.** Read `\newcommand`, `\DeclareMathOperator`, `\def` and
   `\newtheorem` from the preamble. The macros are passed to the LLM as
   context, not expanded textually, because expansion is fragile.
3. **Segment** the document into `Unit`s: theorem-like environments, including
   custom names from `\newtheorem`. Each `Unit` gets its kind, label, title,
   body, attached `proof` (if any), chapter/section path and source location.
   Prose between units is kept as `context` for the following unit, truncated.
4. **Dependencies.** Edges come from `\ref`/`\cref`/`\eqref` to labels. The
   planner step adds LLM-inferred edges ("uses the notion defined in Def 2.3").
   The result is a topological order, with cycles broken by source order.

Plain snippets with no environment become a single `Unit` of kind `auto`. The
planner classifies it.

Parsing approach: a hand-written environment scanner, plus `pylatexenc` for
robust brace and argument handling. No full LaTeX engine.

### 3.2 Lean service (`lean_service/`, Docker)

- **Image.** Based on Debian slim, with elan, Lean `v4.35.0`, Mathlib `v4.35.0`
  (`lake exe cache get`, no source build) and the REPL `v4.35.0`. The Mathlib
  `.lake` lives in a named volume bound under `/mnt/sda4/lean/service/`, so
  rebuilding the image doesn't re-download about 5 GB.
- **API** (FastAPI):
  - `POST /check {code, env_id?, timeout}` returns `{ok, messages[], sorries[], env_id}`.
  - `POST /env {header}` returns `{env_id}`. It creates a base environment
    (`import Mathlib` + opens) once and reuses it, so each check skips the
    roughly 10 s import.
  - `GET /health`
- **Pool** of N REPL processes, configurable. Each check has a timeout and a
  memory limit. A process that crashes or times out is restarted. Environments
  are pickled (REPL `pickleTo`/`unpickleEnvFrom`), so incremental envs survive
  restarts.
- **Incremental checking.** Unit *k* is compiled against the env produced by
  the units accepted before it. That makes thesis-scale runs cheap: each check
  covers only the new declarations.
- Optional extra endpoint: `POST /search {query}` for Mathlib name lookup.
  For v1 this is a grep over a declaration-name dump generated at image build
  time. Online Loogle/LeanSearch can be added later as an opt-in tool.

The agent talks to it through a `LeanChecker` protocol, with two
implementations: `HttpLeanChecker` (default) and `FakeLeanChecker` for tests.

### 3.3 Model layer (`llm/`)

- Roles: `planner`, `formalizer`, `repairer`, `judge`, `prover`. Each role
  maps to a model spec in config:
  ```yaml
  models:
    default:    {provider: ollama, model: "qwen3:8b", base_url: "http://localhost:11434", temperature: 0.2}
    prover:     {provider: openai, model: "deepseek-prover", base_url: "http://gpu-box:8000/v1", api_key_env: VLLM_KEY}
    judge:      {provider: anthropic, model: "claude-sonnet-5-5"}
  ```
- Built on `langchain.chat_models.init_chat_model`, so any provider LangChain
  supports works. The `openai` provider plus a `base_url` covers every
  OpenAI-compatible server (vLLM, llama.cpp, LM Studio, TGI, OpenRouter).
  Provider packages are optional extras (`uv sync --extra anthropic` and so on).
- **Robust output for small models.** Nodes ask for plain text with a fenced
  ```` ```lean ```` block and extract it with a regex. Pydantic structured output
  is used only where it's needed (planner, judge), with a "re-ask once, then
  fall back to a default" policy. No node *requires* native tool calling, so
  weak models still complete the graph.
- Prompts live as Jinja templates in `prompts/`, one per role, so they can be
  changed without touching code.

### 3.4 Graphs (`graph/`)

**Document graph** (top level, `StateGraph[DocState]`):

```
ingest → plan → select_next_unit ─┬─▶ formalize_unit (subgraph) ─▶ record ─┐
                                  │            ▲                          │
                                  │            └──────────────────────────┘
                                  └─(none left)─▶ assemble → final_check
                                                     → prove (optional, subgraph per sorry)
                                                     → write_outputs → END
```

- `plan` (LLM, planner) classifies each unit as *formalize*, *skip* (remarks,
  motivation) or *context-only*. It proposes Lean names, adds dependency
  edges and notes the Mathlib concepts that may already exist (for example,
  "group" means use `Group`, don't redefine it).
- `select_next_unit` picks the next unit in topological order whose
  dependencies are all *done*, meaning accepted or failed.

**Unit subgraph** (`StateGraph[UnitState]`):

```
gather_context → draft → check ─┬─ ok ─▶ judge ─┬─ faithful ─▶ accept
                    ▲           │               └─ not ─▶ draft (with critique, ≤ J times)
                    └─ repair ◀─┴─ errors (≤ R times)
                                └─ budget exhausted ─▶ fallback
```

- `gather_context` collects the Lean code of dependencies that were already
  accepted, the relevant macros, the surrounding prose, and Mathlib name hits
  from `/search` for the key terms the planner listed.
- `draft` (formalizer) writes Lean declarations, with proofs as `sorry`.
- `check` sends the draft to the Lean service against the current env.
- `repair` (repairer) gets the code, the Lean error messages and the original
  LaTeX.
- `judge` (judge) back-translates the Lean statement to English and compares
  it with the LaTeX. It returns `{faithful: bool, score, critique}`. The verdict
  is advisory: it's recorded, and it can trigger a redraft.
- `fallback`: if a definition never compiles, emit a compiling stub (`opaque`
  or an `axiom` with the intended type, otherwise `sorry`-typed), marked
  `failed`. Dependents can still compile, and the report flags the gap.

**Prove subgraph** (per `sorry` in an accepted theorem):
`attempt (prover) → check → repair loop ≤ P` → the proof replaces the `sorry`
or the `sorry` stays. The LaTeX proof, when present, is given as a sketch.

Budgets `R`, `J` and `P`, timeouts and the max tokens of context are all in
config. LangGraph `recursion_limit` is derived from them.

**State and persistence.** States are pydantic models. A
`SqliteSaver` checkpointer (under the run directory) makes every run
resumable and inspectable, and it is what `langgraph dev` / Studio shows.

### 3.5 Outputs (per run directory)

```
runs/<run-id>/
  lean/                     # a lake package requiring Mathlib v4.35.0
    lakefile.toml
    Autoformalized/Chapter1.lean ...
    Autoformalized.lean
  report.json               # per unit: kind, label, status, attempts, errors, judge score, sorries left
  report.md                 # human-readable summary table
  trace.jsonl               # every LLM call and Lean check (prompt, response, latency, tokens)
  checkpoints.sqlite
```

Each Lean declaration gets a docstring with the original LaTeX label and a
source location, which helps with traceability in a thesis context.

### 3.6 Interfaces

- **CLI** (`autoformalize`, argparse like the sibling packages):
  - `autoformalize run INPUT.tex [-o DIR] [--config cfg.yaml] [--no-prove] [--units LABELS]`
  - `autoformalize snippet "<latex>"` for a quick single-unit check printed to stdout
  - `autoformalize batch ARXIV_SCRAPER_DIR [--limit N]`: reads the scraper's
    JSONL/CSV store, uses each paper's detected main `.tex`, logs to a JSONL
    run log and skips finished papers on resume
  - `autoformalize resume RUN_DIR`
  - `autoformalize doctor`: checks the model endpoints, the Lean service and
    the Mathlib env
- **LangGraph server.** `langgraph.json` exposes `document_graph` and
  `unit_graph` for `langgraph dev` (Studio).
- **Python.** `from autoformalizer import formalize_file, formalize_snippet, build_graph`.

## 4. Package layout

```
agent/
  PLAN.md  README.md  pyproject.toml  langgraph.json  config.example.yaml
  docker/lean-service/{Dockerfile, server.py, repl_pool.py}
  compose.yaml                     # lean-service (+ optional ollama profile)
  src/autoformalizer/
    config.py                      # pydantic-settings: YAML + env overrides
    ingest/{resolve.py, segment.py, macros.py, deps.py}
    lean/{checker.py, http_checker.py, fake_checker.py, assemble.py}
    llm/{models.py, extract.py, trace.py}
    prompts/*.j2
    graph/{state.py, document.py, unit.py, prove.py, nodes/*.py}
    report.py  batch.py  api.py  cli.py
  tests/
    fixtures/{snippet_def.tex, small_paper.tex, mini_thesis/...}
    unit tests per module, graph tests with FakeListChatModel + FakeLeanChecker
    integration/ (marked; needs the Lean service and/or Ollama)
```

## 5. Dependencies

Runtime: `langgraph`, `langgraph-checkpoint-sqlite`, `langchain-core`,
`langchain` (`init_chat_model`), `langchain-ollama`, `langchain-openai`,
`pydantic`, `pydantic-settings`, `pyyaml`, `jinja2`, `httpx`, `pylatexenc`,
`networkx`.
Optional extras: `langchain-anthropic`, `langchain-google-genai`, and so on.
Dev: `pytest`, `pytest-asyncio`, `respx`, `ruff`, `mypy`, `langgraph-cli[inmem]`.
Lean service image: `fastapi`, `uvicorn`.

## 6. Milestones (each one is a small set of atomic conventional commits)

| # | Step | Verify |
|---|---|---|
| 0 | Pull `qwen3:8b` into Ollama, smoke-test chat + tool call | `ollama run` answers; a LangChain `ChatOllama` call works |
| 1 | Scaffold: pyproject, config, CLI skeleton, `doctor` | `uv run autoformalize doctor` runs; ruff + mypy clean |
| 2 | Lean service image + compose, Mathlib cache in a `/mnt/sda4` volume | `curl /check` on `theorem t : 1 + 1 = 2 := by norm_num` returns ok; a `sorry` is reported; a bad term returns errors; env reuse timing is under 1 s |
| 3 | Ingestion: resolve, segment, macros, deps | unit tests on fixtures: correct units, labels, order |
| 4 | Model layer + extraction + tracing | tests with a fake model; a live call through the Ollama and OpenAI-compatible paths |
| 5 | Unit subgraph with repair + judge + fallback | graph tests with fakes cover all branches; live: `snippet` on a definition returns compiling Lean |
| 6 | Document graph + assembly + report | `run tests/fixtures/small_paper.tex` produces a lake package that `lake build`s inside the service (with `sorry` warnings) |
| 7 | Prove subgraph | at least one trivial lemma in the fixtures gets its `sorry` replaced |
| 8 | Checkpoint/resume, `langgraph.json`, Python API | killing a run mid-way and resuming finishes it; `langgraph dev` loads both graphs |
| 9 | Batch over `arxiv_scraper` output | runs on 2–3 scraped papers, resumes, writes the run log |
| 10 | README, mark PLAN implemented, list departures | — |

Definition of done for this phase: one command takes a small multi-unit
`.tex` file to a Lean package that compiles, plus a report, using only the
local Ollama model and the Docker Lean service.

## 7. Risks and open points

- **Small-model quality.** An 8B general model will often produce Lean 3 or
  Mathlib names that no longer exist. Mitigation: repair loop with real
  errors, the Mathlib name search, and few-shot examples in the prompts.
  Results are expected to be poor, and that's acceptable for this phase.
- **Context size for theses.** Never send the whole thesis. Each unit only
  sees its dependency closure (Lean code + labels), local prose and macros,
  with a token budget per section.
- **Mathlib download** is about 5 GB on first build of the image or volume, a
  one-time cost.
- **Judge reliability.** A small model judging faithfulness is noisy, so its
  verdict is recorded but only triggers limited redrafts.
- **Lean REPL memory.** Each process with Mathlib loaded uses several GB. The
  pool size defaults to 4, which RAM handles easily.
- **Not in scope now:** fine-tuning, RAG over Mathlib docs with embeddings,
  benchmark evaluation (miniF2F/ProofNet). The architecture leaves hooks for
  these (the retrieval node and the trace data).

## 8. Departures from the plan

Found while implementing, or prompted by live runs with `qwen3:8b`:

- **Lean service state.** REPL env ids only exist inside one process, so
  environments are not pickled between workers. Requests are stateless and carry
  `context` (the accepted chunks) plus `code`. Each worker caches the env of
  every context prefix it has elaborated and reuses the longest match, so
  incremental checks still only elaborate the new code. The `/env` endpoint was
  dropped.
- **Lean header.** The service header is `import Mathlib` plus
  `set_option autoImplicit false`. With auto-implicits on, an unknown identifier
  silently became a variable and nonsense statements compiled.
- **Worker restarts.** `lake env` runs the REPL as a child process. Workers run
  in their own process group, and a timeout kills the whole group; otherwise the
  orphaned REPL kept the pipe open and the restart hung.
- **No `pylatexenc`/`networkx`.** A small environment scanner and Kahn's
  algorithm (with a heap for source-order ties) were enough.
- **Planning is per unit.** There is no document-level `plan` node. Remarks,
  examples, exercises, notation, questions and problems are skipped based on
  their environment. Every other unit gets an `analyze` step (name, search terms,
  which earlier units it uses). The model may only mark untyped `auto` text as
  not formal.
- **Failed units.** A failed unit isn't replaced by an `opaque`/`axiom` stub,
  because a stub with a guessed type would be silently wrong. Its last draft is
  kept, commented out, and later units are told it is unavailable. `axiom` in a
  draft is rejected.
- **One Lean file.** The package has a single `Autoformalized.lean`, with
  chapters and sections in comments, rather than one module per chapter. The
  REPL can't import the package's own modules, so the file that is shipped is
  exactly the one that is checked.
- **Final check.** The assembled file is checked through the REPL, not with
  `lake build`. It was also verified once standalone with `lake env lean`.
- **Robustness additions** (none were planned; each fixes a failure seen live):
  - an output token cap (`num_predict`), after one 97k-character repetitive
    reply took 9 minutes
  - rejection of degenerate, repetitive drafts before calling Lean
  - dropping declarations a draft repeats from earlier units
  - a retry with theorem proofs replaced by `sorry`, since this stage is about
    statements
  - keeping the last compiling draft if a judge-requested redraft fails
  - JSON parsing that tolerates LaTeX backslashes in strings
  - an unparsable verdict counts as "unknown", not faithful
- **Automation before the prover.** The prove graph first tries
  `omega`, `simp`, `norm_num`, `ring`, `linarith`, `positivity`, `decide` and
  `aesop`, each on its own. The 8B model failed even on `a + b = b + a`.
- **Compose has no Ollama profile.** Ollama already runs on the host as a
  systemd service, with its models on `/mnt/sda4/ollama`.
