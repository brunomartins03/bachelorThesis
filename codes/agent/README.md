# autoformalizer

Agentic autoformalization of LaTeX mathematics into Lean 4 + Mathlib, built on
LangGraph. Input can be a snippet (one definition or lemma), a paper, or a
multi-file thesis. The output is a Lean package whose definitions and statements
compile, with proofs attempted afterwards, plus a report and a full trace.

Full documentation is in [`docs/`](docs/README.md): getting started, usage and
configuration, architecture, the Lean service, development, the
[current status](docs/status.md) and the [roadmap](docs/roadmap.md). The original
design is in `PLAN.md`; its section 8 lists where the code departs from the plan.

## Setup

Everything lives on `/mnt/sda4`: code, Docker images, Ollama models and run outputs.

```bash
# 1. Lean 4.35 + Mathlib + REPL service (first build downloads ~5 GB of Mathlib)
docker compose up -d --build          # serves http://127.0.0.1:8765

# 2. A model. The default is qwen3:8b on the local Ollama
ollama pull qwen3:8b

# 3. The package
uv sync
uv run autoformalize doctor           # checks the Lean service and each model
```

On this machine the root filesystem is nearly full, so keep uv's caches on sda4:
`export UV_CACHE_DIR=/mnt/sda4/uv-cache UV_PYTHON_INSTALL_DIR=/mnt/sda4/uv-python`.

## Usage

```bash
# A file, with its \input / \include files
uv run autoformalize run thesis/main.tex

# A snippet (or '-' to read stdin); prints the Lean file
uv run autoformalize snippet '\begin{lemma} If $n$ is even then $n^2$ is even. \end{lemma}'

# Every paper downloaded by ../arxiv_scraper (resumable: rerun to continue)
uv run autoformalize batch ../arxiv_scraper/data --limit 10

# Continue an interrupted run where it stopped
uv run autoformalize resume /mnt/sda4/runs/autoformalizer/20261014-140147-main
```

Common flags: `-c config.yaml`, `--no-prove`, `--no-judge`, `--output-dir DIR`.

From Python:

```python
from pathlib import Path
from autoformalizer.api import formalize_file, formalize_snippet
from autoformalizer.config import load_settings

result = formalize_file(Path("paper.tex"), load_settings(Path("config.yaml")))
print(result.report["accepted"], result.lean_file.read_text())
```

LangGraph Studio / server: `uv run langgraph dev` serves the graphs `document`
and `unit`. A document run takes `{"source": "<snippet>", "text": "<latex>"}` or
`{"source": "/path/to/main.tex"}`. Set `AF_CONFIG=config.yaml` to use a config file.

## Plugging in models

Each role (`planner`, `formalizer`, `repairer`, `judge`, `prover`) can use its
own model. Roles without an entry use `models.default`. Models are created with
LangChain's `init_chat_model`, so any provider it supports works. Any
OpenAI-compatible endpoint (vLLM, llama.cpp, LM Studio, OpenRouter, ...) works
through `provider: openai` and a `base_url`. See `config.example.yaml`.

Env vars override the file, for example
`AF_MODELS__DEFAULT__MODEL=qwen3:14b` or `AF_BUDGETS__REPAIRS=5`.

No step needs native tool calling or JSON mode. Code is read from a fenced
```` ```lean ```` block, and JSON is parsed leniently (it tolerates LaTeX
backslashes), so small local models get through the whole graph.

## How it works

```
ingest ─▶ formalize_unit ⟲ ─▶ prove_unit ⟲ ─▶ assemble ─▶ final_check
          (one unit per step,     (optional)
           dependency order)

unit:  analyze ─▶ gather ─▶ draft ─▶ check ─┬─ ok ─▶ judge ─┬─ faithful ─▶ accept
                             ▲   ▲          │               └─ not ─▶ redraft
                             │   └ repair ◀─┴─ errors (≤ repairs)
                             └──────────────── out of budget ─▶ fail

prove: automate (omega, simp, norm_num, ring, ...) ─▶ attempt ⇄ check
```

- **Ingest** (`ingest/`, no LLM). Inlines `\input`/`\include`/`\subfile` and
  strips comments. It splits the text into units: theorem-like environments,
  including custom `\newtheorem`s and Portuguese names like Teorema, Lema and
  Definição. Each unit keeps its proof, label, section and source line. Units
  are ordered so that anything they `\ref` comes first.
- **Unit graph.**
  - *Analyze*: the planner picks a Lean name, Mathlib search terms and the
    earlier units the current one relies on.
  - *Gather*: collects Mathlib name hits and the Lean code of those
    dependencies.
  - *Draft*: the formalizer writes the declarations, with `sorry` proofs.
  - *Check*: Lean checks the draft after all accepted earlier units.
  - *Repair*: the repairer gets the code, Lean's errors and the original LaTeX.
  - *Judge*: back-translates the Lean statement and compares it with the
    LaTeX.

  The check node also guards against common small-model failures:
  - It drops declarations repeated from earlier units.
  - It rejects degenerate, repetitive output.
  - It accepts a statement whose only errors were in a proof, with that proof
    replaced by `sorry`.
  - If a redraft requested by the judge never compiles, it keeps the earlier
    compiling draft.

  A unit that never compiles stays in the output as a commented-out draft, and
  later units are told it is unavailable.
- **Prove graph.** For each accepted unit with `sorry`s, it first tries
  automation tactics one by one, then asks the prover model with Lean feedback.
  A proof must leave every statement unchanged.
- **Lean service** (`docker/lean-service`). A FastAPI server over a pool of Lean
  REPL processes with Mathlib preloaded (`import Mathlib`, `autoImplicit false`).
  Each worker caches the environments of the context prefixes it has seen, so
  checking unit *k* after units 1..k-1 only elaborates unit *k* (about 10–50 ms).
  Timeouts kill and restart a worker. `/search` greps about 507k Mathlib
  declaration names.

## Outputs

```
/mnt/sda4/runs/autoformalizer/<timestamp>-<name>/
  lean/                    lake package (Mathlib v4.35.0), Autoformalized.lean
  report.md, report.json   per unit: status, attempts, judge verdict, proved, errors
  trace.jsonl              every prompt, reply, latency, token usage and Lean check
  checkpoints.sqlite       LangGraph checkpoints (used by `resume`)
  settings.json            the settings of the run
```

`report.json` → `final_ok` says whether the assembled file compiles as a whole.
Statements that compile can still be wrong. Use the judge columns and the trace
to inspect them.

## Development

```bash
uv run pytest                  # unit tests (fake models and fake Lean checker)
uv run pytest -m integration   # live: needs the Lean service and a model
uv run ruff check src tests && uv run ruff format --check src tests && uv run mypy src tests
```

## Limitations (first, end-to-end phase)

- Quality depends on the model. With `qwen3:8b`, simple definitions and
  statements usually compile after a repair or two. The prover rarely beats the
  automation tactics. The judge is noisy and its verdict is advisory.
- Units are formalized one at a time. Notation and conventions set in prose
  reach a unit only through the surrounding text and the macros.
- There's no embedding-based retrieval over Mathlib, only name search.
