# autoformalizer

An LLM agent that formalizes LaTeX mathematics in Lean 4 (v0.0.1 baseline).

For each definition, lemma, proposition, theorem or corollary of the input it
asks the model for Lean code, compiles it against Mathlib, and sends compiler
errors back to the model until the code compiles or the attempt budget runs
out. The agent is a small [LangGraph](https://langchain-ai.github.io/langgraph/)
graph: `generate → check → (generate | end)`.

"Compiles" is the only thing checked. Whether the Lean statement means the same
as the LaTeX one is not verified.

## Setup

Requires [elan](https://github.com/leanprover/elan) (Lean 4) and
[uv](https://docs.astral.sh/uv/).

```sh
uv sync
cd lean && lake update   # downloads prebuilt Mathlib, about 7 GB
```

`lean/` is a Lake workspace pinned to Lean 4.35.0 and Mathlib `v4.35.0`.

## Usage

```sh
uv run autoformalizer paper.tex -o out
echo 'For every real $x$, $x^2 \ge 0$.' | uv run autoformalizer - -o out
```

This writes two files to the output directory:

- `<name>.lean`: the formalization. Each item is marked `proved` (compiles,
  no `sorry`) or `stated` (compiles with `sorry`). Items that never compiled
  are kept as comments marked `FAILED`, so the file itself compiles.
- `<name>.jsonl`: one record per item with every attempt, its code and the
  compiler output.

### Choosing the model

Any server with an OpenAI-compatible chat endpoint works (Ollama, llama.cpp,
vLLM, LM Studio, OpenRouter, OpenAI, ...).

| Option | Environment variable | Default |
| --- | --- | --- |
| `--model` | `AUTOFORMALIZER_MODEL` | `qwen2.5-coder:1.5b` |
| `--base-url` | `AUTOFORMALIZER_BASE_URL` | `http://localhost:11434/v1` (Ollama) |
| `--api-key-env` | | `AUTOFORMALIZER_API_KEY` (name of the variable holding the key) |

The defaults target a local Ollama server: `ollama pull qwen2.5-coder:1.5b`.
That model only exercises the pipeline; it mostly writes Lean 3 syntax and
rarely produces code that compiles.

```sh
export AUTOFORMALIZER_API_KEY=...
uv run autoformalizer paper.tex --base-url https://openrouter.ai/api/v1 --model <model>
```

From Python, `autoformalizer.agent.build_graph` accepts any LangChain chat
model, so providers without an OpenAI-compatible endpoint can be used too.

### Other options

- `--max-attempts N`: model attempts per item (default 3).
- `--imports MODULE ...`: Lean modules imported by every check (default
  `Mathlib`).
- `--lean-timeout SECONDS`: limit per Lean check (default 600).
- `--lean-dir PATH`: the Lake workspace (default `lean`).

## Performance on small machines

Each check starts a new Lean process. With `import Mathlib` on a machine with
4 GB of RAM a single check takes about 165 s, because Mathlib does not fit in
memory and is re-read from disk. Narrowing the imports brings it to about 4 s:

```sh
uv run autoformalizer paper.tex --imports Mathlib.Basic.Real.Basic
```

## Limitations

- LaTeX is split with a regular expression over theorem-like environments;
  macros, `\input` and custom environment names are not resolved.
- No retrieval of Mathlib lemmas, no persistent Lean session.
- Later items see earlier accepted Lean code, but not earlier LaTeX prose.

## Development

```sh
uv run pytest
uv run ruff check . && uv run ruff format --check .
uv run mypy src tests
```

The tests that run Lean are skipped when Mathlib is not installed.
