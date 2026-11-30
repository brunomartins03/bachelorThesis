# autoformalizer

Agentic autoformalization of LaTeX mathematics into Lean 4 / Mathlib, built with LangGraph.
It works at every granularity, from a standalone expression to a statement, a statement with its
proof, a paper, or a multi-file thesis. Every candidate is compiled by Lean, and the compiler's
errors are fed back to the model for repair.

The model is pluggable: an API provider, a local model server, Claude Code itself, or a fake model
for tests.

## Setup

```bash
uv sync                                   # Python deps (add --extra anthropic / --extra ollama)
cd lean_workspace && lake exe cache get   # prebuilt Mathlib oleans (Lean v4.32.2, Mathlib 905b958)
cd .. && uv run autoformalizer check-env  # compiles a Mathlib theorem twice and reports timings
```

`lean_workspace/` is a Lake project that only requires Mathlib. Candidates are elaborated as if
they followed `import Mathlib`.

## Experiments (E0–E4)

The thesis experiments are the scripts in `experiments/` (one per experiment, phases as
subcommands); helper scripts for the local models are in `scripts/`. Results are in `results/`
(`results/README.md` explains each file), and `REPRODUCE.md` lists the environment, model
revisions and the exact commands, both to recompute every number from the saved runs and to re-run
the pipeline.

## Usage

```bash
# one expression / statement / proof / definition
uv run autoformalizer formalize --level expression '$\sum_{k=1}^n k = \frac{n(n+1)}{2}$'
uv run autoformalizer formalize --level statement  'Every finite group of prime order is cyclic.'
uv run autoformalizer formalize --level proof 'If $n$ is odd, $n^2$ is odd.' --proof 'Write n = 2k+1 ...'

# a document: \input / \include / \subfile are followed, so a thesis' main.tex works
uv run autoformalizer document thesis/main.tex -o runs/thesis            # statements only
uv run autoformalizer document thesis/main.tex -o runs/thesis --prove    # also the proofs

# a benchmark (JSONL; see src/autoformalizer/bench.py for the format)
uv run autoformalizer bench benchmarks/baseline.jsonl -o runs/baseline-sonnet --model sonnet
```

`document` writes `<name>.lean`, one file with every unit (failed units are kept as comments), and
`report.json`, which records every attempt with its code, Lean errors and timings. `bench` appends
to `results.jsonl` as it goes, so an interrupted run resumes where it stopped. It then writes
`summary.json`.

### Choosing the model

| provider | example |
|---|---|
| Claude Code (default) | `--provider claude-code --model sonnet` (uses the local `claude` CLI; no tools) |
| OpenAI-compatible API | `--provider openai --model gpt-4.1 --api-key-env OPENAI_API_KEY` |
| any OpenAI-compatible server (vLLM, llama.cpp, LM Studio, OpenRouter, ...) | `--provider openai --model <name> --base-url http://host:port/v1 --api-key-env KEY` |
| Ollama | `--provider ollama --model qwen2.5-coder:1.5b` (`uv sync --extra ollama`), or its `/v1` endpoint with `--provider openai` |
| Anthropic API | `--provider anthropic --model claude-sonnet-5-5 --api-key-env ANTHROPIC_API_KEY` (`--extra anthropic`) |
| fake | `--provider fake --fake-response '```lean ... ```'` (repeatable; answers cycle) |

Any other LangChain chat provider works too, through `init_chat_model` (`google_genai`, `mistralai`,
`groq`, ...), once its integration package is installed.

To exercise the API/local-server path without a model:

```bash
uv run python -m autoformalizer.fake_server --port 8765 &
uv run autoformalizer formalize --provider openai --model fake \
    --base-url http://127.0.0.1:8765/v1 --api-key dummy 'There are infinitely many primes.'
```

The LLM/Lean options belong to each subcommand, so they go after it.

## How it works

```
src/autoformalizer/
  llm.py          model factory: fake | claude-code | any LangChain provider
  latex.py        LaTeX -> units (definitions, theorem-like environments + attached proofs,
                  section path, preceding prose, macros); follows \input/\include
  prompts.py      prompts per level + extraction of the ```lean block
  lean.py         Lean checking: persistent `lean --server` (default) or one-shot `lean --json`
  graph.py        the LangGraph agents
  bench.py        benchmark runner + metrics
  cli.py          command-line interface
  fake_server.py  fake OpenAI-compatible server
```

**Unit graph:** `generate -> check -> (retry with Lean's errors | done)`, for up to
`--max-attempts` rounds. A unit's status is one of:

* `success`: it compiles, and it respects the level's `sorry` policy. `expression` and `statement`
  may leave proofs as `sorry`, while `proof` and `definition` must be sorry-free.
* `partial`: some attempt compiled but used a forbidden `sorry`. Its code is kept.
* `failed`: no attempt compiled.
* `error`: the LLM call itself failed.

`axiom` declarations, and answers with no declaration at all, are rejected before Lean runs.

**Document graph:** `formalize_unit` (the unit graph) loops over the units in reading order, then
`assemble` runs. Each `success` or `partial` unit is appended to the Lean context, which is shown to
the model and is in scope when compiling later units, so later results can reuse earlier
definitions. Every unit is tagged with its id, `\label` and section. At the end the whole document
is written as one Lean file and compiled again. With `--prove`, theorem-like units that have a proof
in the source are formalized at `proof` level; the others are formalized at `statement` level.

**Lean checking:** on the first development machine (3 GB RAM, 7 GB of Mathlib oleans) a cold
`import Mathlib` takes about 3 minutes. The default `LeanServer` backend therefore keeps one `lean --server` process alive
and edits one virtual file whose header never changes. Mathlib is imported once, and each later
check only re-elaborates from the first changed command onward. A typical check takes well under
a second, and the growing context in document mode stays cheap. `--lean-backend file` runs a fresh
`lean --json` for every check instead.

## Baseline

`benchmarks/baseline.jsonl` holds 12 expressions, 12 statements and 10 statements with informal
proofs. It also runs a short paper (`documents/divisibility.tex`, 8 units) and a multi-file thesis
(`documents/thesis/`, 10 units over two `\include`d chapters and one nested `\input`), each
statements-only and with `--prove`. All items are original.

Claude Code with Haiku 5.5 (`--provider claude-code --model haiku`), at most 3 attempts, on
2026-11-03. Full records, with every attempt's code and errors, are in
`benchmarks/results/claude-code-haiku/`.

| level | n | success | success@1 | mean attempts |
|---|---|---|---|---|
| expression | 12 | 12 | 12 | 1.00 |
| statement | 12 | 12 | 11 | 1.08 |
| proof (sorry-free) | 10 | 10 | 10 | 1.00 |
| document: definitions | 10 | 10 | 9 | 1.10 |
| document: statements | 18 | 18 | 18 | 1.00 |
| document: proofs | 8 | 8 | 8 | 1.00 |

All 4 assembled document files compile. The only `sorry`s are in theorems that have no proof in
the source. Excluding the one-off Mathlib import, a unit takes about 4 to 10 s, almost all of it
LLM time; a Lean check takes about 0.3 s.

How to read these numbers:

* `success` means Lean accepts the code. It does not mean the formalization is faithful. Spot
  checks look right, but nothing measures faithfulness yet.
* The set is saturated, so it shows that the pipeline works rather than separating models.
  Harder benchmarks (e.g. ProofNet, miniF2F, real arXiv papers) are needed for that.
* Some proofs simply cite Mathlib, e.g. `irrational_sqrt_two`.

## Development

```bash
uv run pytest            # fast tests (fake LLM, stub Lean)
uv run pytest -m lean    # integration tests against the real Lean + Mathlib (~4 min)
uv run ruff check . && uv run ruff format --check . && uv run mypy src tests
```
