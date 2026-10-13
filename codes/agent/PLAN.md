# Autoformalizer v0.0.1 — implementation plan

Goal: a model-agnostic agent that takes LaTeX mathematics and produces Lean 4,
running end-to-end. Correctness of the formalization is not a goal yet; this is
the baseline to improve on.

## Decisions

| Topic | Decision |
| --- | --- |
| Lean libraries | Mathlib, pinned, fetched as prebuilt cache |
| Proofs | Attempt a proof; accept `sorry` and record it |
| Input levels | Single snippets and whole `.tex` files (naive splitting) |
| LLM access | LangChain chat model; the CLI builds one for OpenAI-compatible endpoints |
| Dev model | `qwen2.5-coder:1.5b` served by the local Ollama install |
| Agent shape | LangGraph graph: generate → check → (repair \| end), no tool-calling |
| Success metric | The Lean code compiles; `sorry` count is reported |

## Environment

- Lean 4.35.0, Lake 5.0.0, elan 4.2.4 (the toolchain may move to whatever the
  pinned Mathlib requires)
- Python 3.12, `uv`, same layout and tooling as `arxiv_scraper`
- 4 cores, 4 GB RAM, 8 GB swap, no GPU

## Pipeline

```
.tex / snippet
  -> split into items (definition, lemma, proposition, theorem, corollary)
  -> for each item, in order:
       prompt LLM (item + previously accepted Lean code as context)
       -> extract Lean code
       -> compile with `lake env lean`
       -> on errors: send them back, retry up to N times
  -> out/<name>.lean + out/<name>.jsonl (every attempt, errors, final status)
```

Item statuses: `proved` (compiles, no `sorry`), `stated` (compiles with
`sorry`), `failed` (never compiled within the retry budget). Failed items are
written to the `.lean` file as comments so the file as a whole still compiles.

## Steps

1. **Scaffold** — `pyproject.toml`, `src/autoformalizer/`, CLI entry point.
   Verify: `uv run autoformalizer --help`.
2. **Lean workspace** — `lean/` Lake project, pinned toolchain and Mathlib,
   `lake exe cache get`.
   Verify: a hand-written `import Mathlib` file compiles; record time and
   memory per check.
3. **Lean checker** — write candidate to a file, run `lake env lean` with a
   timeout, parse errors, warnings and `sorry` usage.
   Verify: tests on one valid and one broken file.
4. **LLM layer** — the agent takes any LangChain `BaseChatModel`; the CLI
   builds a `ChatOpenAI` from `base_url`, `model` and an API key environment
   variable.
   Verify: tests against a fake chat model.
5. **Agent loop** — LangGraph `StateGraph` with `generate` and `check` nodes
   and a conditional edge enforcing the retry budget.
   Verify: scripted fake LLM that fails once, then succeeds.
6. **LaTeX splitter** — regex extraction of theorem-like environments; a
   snippet with no environment is treated as one item.
   Verify: tests on a fixture `.tex`.
7. **CLI and outputs** — `autoformalizer input.tex -o out/`.
   Verify: one real run on a small example using the Ollama dev model.
8. **Dev model** — pull a small model with Ollama and document the settings.
   Verify: the endpoint answers a chat request.
9. **README** — setup, configuration, usage, known limitations.

## Out of scope

- Semantic faithfulness of the formalization
- Retrieval over Mathlib
- Persistent Lean REPL (each check starts a new process)
- LaTeX macro expansion and `\input` resolution
- Benchmark harness

## Risks

- **Memory**: measured in step 2 on this machine (4 GB RAM): a check with
  `import Mathlib` takes about 165 s, because the `.olean` files do not fit
  in the page cache and are re-read from disk every time. A check with a
  narrow import (`Mathlib.Basic.Real.Basic`) takes about 4 s. `import Mathlib`
  stays the default; `--imports` narrows it on small machines. A persistent
  Lean REPL or more RAM is the real fix.
- **Dev model quality**: a model small enough for this machine will rarely
  produce Lean that compiles. It exists to exercise the pipeline, not to give
  meaningful results.
