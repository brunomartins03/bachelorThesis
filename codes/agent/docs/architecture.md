# Architecture

## Overview

```mermaid
flowchart LR
    tex[".tex / snippet"] --> ingest
    subgraph agent["agent (uv, local Python)"]
        ingest["ingest<br/>(no LLM)"] --> doc["document graph"]
        doc --> unit["unit graph<br/>(per unit)"]
        doc --> prove["prove graph<br/>(per unit with sorry)"]
        doc --> out["assemble + report"]
    end
    unit <-->|"chat"| models["chat models per role<br/>Ollama / OpenAI-compatible / hosted"]
    prove <--> models
    unit <-->|"HTTP /check /search"| lean["lean-service (Docker)<br/>FastAPI + Lean REPL pool + Mathlib"]
    prove <--> lean
    doc <--> lean
    out --> files["run dir: Lean package, report, trace, checkpoints"]
```

Three external parts, all swappable:

- **Chat models**: one per role, built with LangChain's `init_chat_model`
  (`llm/models.py`).
- **Lean**: behind the `LeanChecker` protocol (`lean/checker.py`). The HTTP
  client talks to the service; a fake is used in tests.
- **Checkpointer**: SQLite per run (`api.py`), or whatever the LangGraph server
  provides in Studio.

## Ingestion (`ingest/`, deterministic)

1. **Resolve** (`resolve.py`): reads the main file and strips `%` comments and
   `verbatim`/`lstlisting`/`comment` environments. It inlines `\input`,
   `\include` and `\subfile` recursively, skipping missing files and cycles.
   Each inlined part is wrapped in `\afsourcefile{name}` markers so units can
   report their file.
2. **Segment** (`segment.py`):
   - Splits the preamble (before `\begin{document}`) from the body.
   - Collects macro definition lines (`\newcommand`, `\DeclareMathOperator`,
     `\def`, ...). They are shown to the model, not expanded.
   - Builds the map *environment → kind* from a default list plus
     `\newtheorem` and `\declaretheorem`. Kinds come from name/title prefixes in
     English and Portuguese (`teo`, `lema`, `defini`, `obs`, ...).
   - Scans the body for those environments, handling nesting, optional
     `[title]`, an attached `proof` environment, `\label`, references
     (`\ref`, `\cref`, `\eqref`, ...), the chapter/section/subsection path,
     `file:line`, and up to 3000 characters of preceding prose.
   - Text with no theorem-like environment becomes a single unit of kind `auto`.
3. **Order** (`order.py`): Kahn's algorithm over *unit → units whose labels it
   references*, with ties broken by source position. Cycles (forward references)
   release the earliest waiting unit.

Units of kind `remark`, `example`, `exercise`, `notation`, `question` and
`problem` are skipped without any model call.

## Graphs (`graph/`)

All nodes are closures over a `Deps(llm, lean, settings)` bundle. Node functions
take `state` and return a partial update. States are pydantic models
(`graph/state.py`).

### Document graph (`document.py`)

```mermaid
flowchart LR
    START --> ingest
    ingest -->|units| formalize_unit
    ingest -->|no units| assemble
    formalize_unit -->|units left| formalize_unit
    formalize_unit -->|done, prove on, sorries| prove_unit
    formalize_unit -->|done| assemble
    prove_unit -->|queue left| prove_unit
    prove_unit --> assemble
    assemble --> final_check --> END
```

- `formalize_unit` processes **one unit per superstep**: the next id in `order`
  that has no result yet. Every unit is therefore its own checkpoint, which is
  what makes `resume` fine-grained. The node builds the unit's view of the
  world:
  - `earlier`: id, name, 200-character summary, status and Lean code of every
    processed unit
  - `ref_ids`: processed units it `\ref`s
  - `context`: the accepted Lean chunks, in order

  It then invokes the unit graph and stores a `UnitResult`.
- `prove_unit` pops one unit from `prove_queue`. The queue holds accepted
  theorem-like units with `sorries > 0`, computed once. The node invokes the
  prove graph and, on success, replaces the unit's code.
- `assemble` builds the file (`lean/assemble.py`). `final_check` sends the whole
  body to Lean as a single command with no context.

### Unit graph (`unit.py`)

```mermaid
flowchart LR
    START --> analyze
    analyze -->|skipped| END
    analyze --> gather --> draft --> check
    check -->|ok, judge on| judge
    check -->|ok, judge off| accept
    check -->|errors, repairs left| repair --> check
    check -->|errors, no repairs left| fail
    judge -->|faithful / unknown / no redrafts left| accept
    judge -->|unfaithful| redraft --> draft
    accept --> END
    fail --> END
```

| Node | Model role | Does |
|---|---|---|
| `analyze` | planner | JSON plan: Lean name, Mathlib search terms, earlier units used, notes. An unparsable reply gives an empty plan. Only `auto` units may be declared "not formal". |
| `gather` | — | Up to 4 search terms × `search_hits` Mathlib names. Lean code of referenced and used units that were accepted (latest `context_chars`). Names of the ones that failed. |
| `draft` | formalizer | Prompt with macros, dependency code, unavailable units, Mathlib hits, plan notes, prose and, on a redraft, the previous draft plus the judge's critique. |
| `check` | — | See below. |
| `repair` | repairer | The code, Lean errors (line numbers relative to the code), dependency code and the LaTeX. |
| `judge` | judge | Back-translation and comparison. `faithful` is `true`, `false` or `null` (no usable verdict). |
| `accept` / `fail` | — | Final status. `fail` falls back to `best` (see below) when there is one. |

What `check` does, in order:

1. **Drop re-declarations.** It removes from the draft every declaration whose
   name already exists in `context`. Small models often copy the dependency code
   they were shown.
2. **Sanity check.** An empty draft, a draft containing `axiom`, or a
   degenerate draft (over 2000 characters and compressing more than 12×) is
   rejected without calling Lean.
3. **Lean check** of the draft after `context`.
4. **Sorry fallback.** If it fails, it retries with every theorem, lemma and
   example proof replaced by `by sorry` (`lean/decls.py: sorry_proofs`). This
   stage is about statements, so a correct statement with a broken proof counts
   as a success.

**Best draft.** When the judge rejects a draft that compiles, that draft is
saved as `best`. If the redraft then never compiles, `fail` accepts `best`
instead and keeps its negative verdict in the report.

**Failed units** are stored with their last draft. They appear commented out
in the output. Later units see them as `failed` in `earlier`, and their prompt
says they are unavailable.

### Prove graph (`prove.py`)

```mermaid
flowchart LR
    START --> automate
    automate -->|proved| END
    automate --> attempt --> check
    check -->|proved or out of attempts| END
    check -->|retry| attempt
```

- `automate` tries `omega`, `simp`, `norm_num`, `ring`, `linarith`,
  `positivity`, `decide` and `aesop`, one at a time. Each tactic replaces every
  `sorry` in the unit. It stops at the first that compiles without sorries.
  Each try is one cheap Lean call.
- `attempt` (prover) gets the unit code, the preceding Lean code, the informal
  proof from the LaTeX and, on retries, the previous attempt with its errors.
- `check` rejects an attempt whose declaration headers (text before `:=`,
  whitespace-normalized, docstrings ignored) differ from the original, so the
  statement cannot be weakened. Otherwise it needs `ok` and zero sorries.

## Lean interaction model

- Every check is **stateless** from the agent's point of view: `(context
  chunks, code)`. The service makes it incremental by caching environments of
  context prefixes; see [lean-service.md](lean-service.md).
- Unit *k* is checked after **all** accepted units before it, not just its
  dependencies. That is exactly the prefix of the final file, so whatever the
  unit checks against is what it will compile against.
- `open`, `namespace` and `set_option` in a chunk persist into later chunks,
  because REPL command states carry scopes, the same way they would in the
  concatenated file.

## Persistence and resume

- `api._run` compiles the document graph with a `SqliteSaver` on
  `<run_dir>/checkpoints.sqlite`, thread id `main`. Its serializer
  explicitly allow-lists the project's state classes (`CHECKPOINT_TYPES`).
- `resume` reloads `settings.json`, rebuilds the graph and calls
  `stream(None, ...)`, so LangGraph continues from the last checkpoint.
- The unit and prove graphs run *inside* a document node, so an interruption
  loses at most the unit in progress.

## Design decisions

| Decision | Reason |
|---|---|
| Fixed control flow, no free tool-calling agent | Small local models are unreliable at tool calls and JSON. A deterministic graph with text-in/text-out nodes completes with any model. |
| Lean code from fenced blocks; lenient JSON | Same. The JSON parser also escapes LaTeX backslashes (`\in`, `\mathbb`) that models put into JSON strings. |
| Statements first, proofs later | Formalization quality (faithfulness) and proof search are separate problems, with different budgets and possibly different models. |
| Lean in Docker behind HTTP | Reproducible toolchain (Lean, Mathlib and REPL all at v4.35.0), isolation from model-written code, parallel workers, nothing Lean-related installed on the host. |
| `autoImplicit false` | Otherwise unknown identifiers silently become variables and nonsense statements compile. |
| Single output file | The REPL cannot import the package's own modules, so the shipped file is exactly the checked one. |
| No stub for failed units | A stub with a guessed type would compile and be silently wrong. |
