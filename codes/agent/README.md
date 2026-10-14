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

## Potential improvements

Roughly in the order they are expected to pay off.

**Lean feedback loop**

- Persistent Lean session (for example the community `repl`, or the language
  server) so Mathlib is loaded once instead of on every check. This is the
  largest speed-up, and the only way to make `import Mathlib` practical on
  small machines.
- Structured diagnostics (`lean --json`): give the model the failing line, the
  goal state and the hypotheses instead of raw compiler text.
- Check the assembled `.lean` file once at the end, and report `sorry` per
  declaration instead of per item.
- Let the model choose its own imports, validated against the workspace.

**Agent**

- Separate statement formalization from proof search: first get a statement
  that type-checks, then spend a separate budget on the proof (automation such
  as `exact?`, `simp`, `aesop`, `grind`, or a dedicated prover model).
- Retrieval over Mathlib (name and type search, or embeddings), so the model
  uses existing definitions and lemma names instead of inventing them.
- Tool-calling variant of the graph for models that support it: search
  Mathlib, inspect a goal, run a tactic.
- Vary the retries: non-zero temperature, several candidates per attempt, or a
  different prompt after a repeated error. Small models tend to return the same
  code again.
- Few-shot examples of LaTeX and Lean 4 pairs in the prompt, mainly to keep
  weaker models out of Lean 3 syntax.
- Decompose long theorems into intermediate lemmas, following the LaTeX proof.

**Faithfulness**

- Back-translation: turn the Lean statement into natural language and compare
  it with the source, by a judge model or by embedding similarity.
- Flag vacuous or trivialised statements (hypotheses that are contradictory,
  conclusions weakened to `True`).
- Human review queue for `stated` items, since compiling says nothing about
  meaning.

**LaTeX handling**

- A real parser instead of a regular expression: `\newtheorem` names, nested
  environments, `\input` and `\include`, macro expansion.
- Carry context along: notation and conventions introduced in prose, and the
  dependencies between items through `\label` and `\ref`.
- For theses: process chapter by chapter, with one Lean file per chapter and a
  dependency graph between them.

**Evaluation**

- Benchmark harness over existing datasets (miniF2F, ProofNet) with compile
  rate, proof rate and a faithfulness score, to compare models and versions.
- Record model, prompt version, token usage and timings in the log, and build
  a regression set from the scraped arXiv and UnB documents.

**Engineering**

- Resume interrupted runs (LangGraph checkpointing) and process independent
  items in parallel where memory allows.
- Configuration file for model and prompt presets, and native provider
  clients selected by name instead of only OpenAI-compatible endpoints.
- Tracing of each run (LangSmith or a local equivalent).

## Development

```sh
uv run pytest
uv run ruff check . && uv run ruff format --check .
uv run mypy src tests
```

The tests that run Lean are skipped when Mathlib is not installed.
