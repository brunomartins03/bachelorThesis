# Usage and configuration

## Command line

All commands are `uv run autoformalize <command>`. Progress goes to stderr.
`run`, `snippet` and `resume` exit with 0 when the assembled Lean file compiles,
and 1 otherwise.

| Command | What it does |
|---|---|
| `run INPUT.tex [-o RUN_DIR]` | Formalizes a file, inlining `\input`, `\include` and `\subfile` |
| `snippet LATEX [-o RUN_DIR]` | Formalizes LaTeX given as an argument (`-` reads stdin) and prints the Lean file |
| `batch SCRAPER_DIR [-o BATCH_DIR] [--limit N]` | Formalizes every paper in an `arxiv_scraper` output directory |
| `resume RUN_DIR` | Continues an interrupted run from its last checkpoint |
| `doctor` | Checks the Lean service and every configured model |

Shared flags (all but `resume`):

| Flag | Effect |
|---|---|
| `-c, --config FILE` | YAML settings file |
| `--no-prove` | Skips the proving stage |
| `--no-judge` | Skips the faithfulness judge (accepts any draft that compiles) |
| `--output-dir DIR` | Parent directory for new run directories |

### Batch mode

`batch` reads `papers.jsonl` from an `arxiv_scraper` output directory:

- The last record per paper wins, because the scraper's log is append-only.
- It keeps records with `status == "ok"` and a non-empty `main_tex`, and
  formalizes `<scraper_dir>/<source_dir>/<main_tex>`.
- Each paper gets its own run directory, `BATCH_DIR/<paper id with version>/`.
  The default batch directory is `<output_dir>/batch-<scraper dir name>`.
- `BATCH_DIR/batch.jsonl` is appended with one line per paper:
  `paper, source, run_dir, status (done|error), units, accepted, failed, skipped, final_ok`
  or `error`. On error the traceback goes to `<paper>.error.txt`.
- Rerunning the same command skips papers marked `done` and retries papers
  marked `error`. A paper interrupted mid-run is resumed from its checkpoint.
- `--limit N` caps how many papers are *started* in this call.

## Python API

```python
from pathlib import Path
from autoformalizer.api import formalize_file, formalize_snippet, resume
from autoformalizer.config import load_settings

settings = load_settings(Path("config.yaml"), prove=False)   # kwargs override file and env
result = formalize_file(Path("thesis/main.tex"), settings, progress=print)

result.run_dir          # Path of the run directory
result.report           # dict, same as report.json
result.state            # final DocState (document, order, results, lean_file, final)
result.lean_file        # Path to lean/Autoformalized.lean
```

`formalize_snippet(latex, ...)` and `resume(run_dir, ...)` return the same
`RunResult`. For lower-level use, `autoformalizer.api.make_deps(settings)` plus
`autoformalizer.graph.document.build_document_graph(deps)` (or
`graph.unit.build_unit_graph`, `graph.prove.build_prove_graph`) give the
compiled LangGraph graphs.

## LangGraph Studio / server

```bash
AF_CONFIG=config.yaml uv run langgraph dev          # add --no-browser on a server
```

`langgraph.json` registers two graphs:

| Graph | Input |
|---|---|
| `document` | `{"source": "<snippet>", "text": "<latex>"}` or `{"source": "/abs/path/main.tex"}` |
| `unit` | a `UnitState`: at least `{"unit": {"id": "u1", "kind": "theorem", "env": "theorem", "body": "..."}}` |

Through the HTTP API:

```bash
curl -s localhost:2024/runs/wait -H 'content-type: application/json' \
  -d '{"assistant_id":"document","input":{"source":"<snippet>","text":"\\begin{theorem}...\\end{theorem}"}}'
```

The dev server keeps its own in-memory checkpoints. Runs started this way don't
write a run directory, a report or a trace. Use the CLI or the API for those.

## Configuration

Settings are resolved in this order, later winning:

1. built-in defaults (`src/autoformalizer/config.py`)
2. the YAML file (`-c` or `AF_CONFIG`)
3. environment variables `AF_<SECTION>__<KEY>`, for example
   `AF_MODELS__DEFAULT__MODEL=qwen3:14b` or `AF_BUDGETS__REPAIRS=5`
4. explicit overrides (CLI flags, `load_settings(..., **overrides)`)

The settings of a run are saved to `<run_dir>/settings.json`, and `resume`
reuses them.

### Models

Five roles, each with an optional model of its own. Unset roles use
`models.default`.

| Role | Used by | Output format |
|---|---|---|
| `planner` | `analyze` node | JSON: `formalize, name, uses, search, notes` |
| `formalizer` | `draft` node | a ```` ```lean ```` block |
| `repairer` | `repair` node | a ```` ```lean ```` block |
| `judge` | `judge` node | JSON: `back_translation, faithful, score, critique` |
| `prover` | `attempt` node of the prove graph | a ```` ```lean ```` block |

A model spec:

| Key | Default | Meaning |
|---|---|---|
| `provider` | `ollama` | Any `init_chat_model` provider: `ollama`, `openai`, `anthropic`, `google_genai`, ... |
| `model` | `qwen3:8b` | Model name for that provider |
| `base_url` | `http://localhost:11434` | Endpoint. Set it to `null` for hosted APIs that don't need one. |
| `api_key_env` | `null` | *Name* of the env var holding the API key |
| `temperature` | `0.2` | |
| `max_tokens` | `null` | Passed as `max_tokens` when set. For Ollama use `extra.num_predict` instead. |
| `extra` | `{reasoning: false, num_ctx: 16384, num_predict: 4096}` | Passed as-is to the chat model class |

> **Important:** a role spec is a *complete* `ModelSpec`, not a patch on top of
> `default`. Its unset keys take the built-in defaults above, which are
> Ollama-specific. For another provider, set `base_url` and `extra` explicitly
> (often `extra: {}`). Otherwise the model class rejects or misuses the Ollama
> keys.

Examples:

```yaml
models:
  default: {provider: ollama, model: qwen3:8b}            # extra/base_url default to Ollama values
  prover:                                                 # vLLM / llama.cpp / LM Studio
    provider: openai
    model: deepseek-prover
    base_url: http://localhost:8000/v1
    api_key_env: VLLM_API_KEY                             # any non-empty value if the server ignores it
    extra: {max_completion_tokens: 4096}
  judge:                                                  # hosted, needs `uv sync --extra anthropic`
    provider: anthropic
    model: claude-sonnet-5-5
    base_url: null
    api_key_env: ANTHROPIC_API_KEY
    extra: {}
```

Provider packages: `langchain-ollama` and `langchain-openai` are installed by
default. Install the others as extras (`uv sync --extra anthropic`,
`--extra google`) or with `uv add`.

### Lean, budgets, switches

| Key | Default | Meaning |
|---|---|---|
| `lean.url` | `http://127.0.0.1:8765` | Lean service |
| `lean.timeout` | `120` | Seconds per check (the service kills and restarts a worker after that) |
| `lean.header` | `import Mathlib` + `set_option autoImplicit false` | Header of the assembled file; **must match the service's `LEAN_HEADER`** |
| `budgets.repairs` | `3` | Repair attempts after a draft fails to compile |
| `budgets.redrafts` | `1` | New drafts after the judge says "unfaithful" |
| `budgets.proof_attempts` | `2` | Model attempts per unit in the prove graph (after automation) |
| `budgets.context_chars` | `6000` | Dependency Lean code shown in a prompt (the latest part is kept) |
| `budgets.prose_chars` | `1500` | Preceding LaTeX prose shown in a prompt |
| `budgets.search_hits` | `8` | Mathlib names per search term |
| `judge` | `true` | Run the faithfulness judge |
| `prove` | `true` | Run the proving stage |
| `output_dir` | `/mnt/sda4/runs/autoformalizer` | Parent of new run directories |

## Outputs

```
<output_dir>/<YYYYmmdd-HHMMSS>-<name>/
  settings.json         settings of the run (used by resume)
  checkpoints.sqlite    LangGraph checkpoints, one per finished unit / proof
  trace.jsonl           every model call and Lean check
  report.json           machine-readable summary
  report.md             the same as a table
  lean/                 lake package: lean-toolchain, lakefile.toml (Mathlib v4.35.0),
                        Autoformalized.lean
```

**`Autoformalized.lean`** starts with the header and a title banner. Then, for
each unit in processing order, it has a `/-! ## <Kind> <label> ... Source:
file:line · section path -/` comment, followed by either:
- the accepted code, or
- `/- FAILED: <errors> <last draft, at most 3000 characters> -/` for a failed unit.

Skipped units are left out.

**`report.json`** has these top-level fields:
- `source`, `title`
- `units`, `accepted`, `failed`, `skipped`, `pending`
- `judged`, `judged_faithful` (units with an unparsable verdict are not counted)
- `proved`, `sorries_left`
- `final_ok`, `final_errors`
- `results`: one entry per processed unit, with `unit_id`, `name`, `kind`,
  `status`, `lean`, `attempts`, `redrafts`, `errors` (one string per failed
  check), `judge {faithful, score, critique}`, `sorries`, `proved` and `reason`

**`trace.jsonl`** has one JSON object per line, with `time` and `kind`:
- `kind: "llm"`: `role, task, system, user, response, latency, usage` (token
  counts when the provider reports them)
- `kind: "lean"`: `code, context_chunks, ok, sorries, errors, elapsed`

Useful one-liners:

```bash
# every model reply with its latency
jq -r 'select(.kind=="llm") | "\(.task)\t\(.latency|floor)s\t\(.response[:80])"' trace.jsonl
# Lean errors in order
jq -r 'select(.kind=="lean" and .ok==false) | .errors' trace.jsonl
```
