# autoformalizer

Agentic autoformalization of LaTeX mathematics into Lean 4 / Mathlib, built with LangGraph.

## Layout

```
src/autoformalizer/   the package (CLI + agents)
lean_workspace/       Lake project pinned to Lean v4.32.2 / Mathlib 905b958
benchmarks/           small original baseline set, its documents and its results
data/                 inputs of the experiments
  benchmarks/           MathAtlas and the AutoformBench subset used by E2
  corpus/               UnB theses (Mathpix LaTeX) and 30 arXiv sources; E3 uses 2 + 3 of them
  search_cache/         cached LeanSearch / Loogle answers (makes re-runs reuse the same hits)
  e<n>_ids.txt          frozen entity lists per experiment; e3/entities.jsonl is E3's Stage A output
experiments/E0–E4/    one folder per experiment: script, runs/ (raw run files) and results/
scripts/              local-model serving, result export, thesis tables and figures
results/              thesis_facts.{md,json}: every number cited by the thesis results chapter
runs/                 git-ignored scratch space for CLI output and vLLM logs
```

## Setup

```bash
uv sync                                   # add --extra anthropic / --extra ollama as needed
cd lean_workspace && lake exe cache get   # prebuilt Mathlib oleans
cd .. && uv run autoformalizer check-env  # compiles a Mathlib theorem twice and reports timings
```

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

`document` writes `<name>.lean`, a single file with every unit (failed units are kept as
comments), and `report.json`, which records every attempt with its code, Lean errors and timings.
`bench` appends to `results.jsonl` as it goes, so an interrupted run resumes where it stopped, and
then writes `summary.json`. The model and Lean options belong to each subcommand, so they go after
it.

<!-- | Provider | Example |
|---|---|
| Claude Code (default) | `--provider claude-code --model sonnet` (uses the local `claude` CLI, without tools) |
| OpenAI-compatible API or server (vLLM, llama.cpp, OpenRouter, ...) | `--provider openai --model <name> [--base-url http://host:port/v1] --api-key-env KEY` |
| Ollama | `--provider ollama --model qwen2.5-coder:1.5b` (`--extra ollama`) |
| Anthropic API | `--provider anthropic --model claude-sonnet-5-5 --api-key-env ANTHROPIC_API_KEY` (`--extra anthropic`) |
| fake | `--provider fake --fake-response '```lean ... ```'` (repeatable; answers cycle) |

Any other LangChain chat provider also works through `init_chat_model`, once its integration
package is installed.

## How it works

| Module | Role |
|---|---|
| `llm.py` | model factory: fake, Claude Code, or any LangChain provider |
| `latex.py` | LaTeX → units (definitions, theorem-like environments with their proofs, macros); follows `\input` / `\include` |
| `prompts.py` | prompts per level; extraction of the ` ```lean ` block |
| `lean.py` | Lean checking: a persistent `lean --server` (default) or a one-shot `lean --json` |
| `graph.py` | the LangGraph agents |
| `search.py` | Loogle / LeanSearch premise search, filtered by `#check` on the pinned Mathlib and cached on disk |
| `skeleton.py` | `have`-skeleton proofs: each `sorry` is extracted as a goal, proved alone, and reassembled |
| `judge.py` | faithfulness judges: CriticLean verdict and back-translation |
| `flags.py` | mechanical flags: trivial / vacuous tactics, non-standard axioms, dependency use |
| `bench.py`, `cli.py` | benchmark runner and command-line interface |

**Unit graph:** `generate → check → (retry with Lean's errors | done)`, for up to
`--max-attempts` rounds. Each unit ends with one of these statuses:

- `success`: it compiles and respects the level's `sorry` policy (`expression` and `statement`
  may leave proofs as `sorry`; `proof` and `definition` must be sorry-free);
- `partial`: it compiled, but with a forbidden `sorry`;
- `failed`: no attempt compiled;
- `error`: the LLM call failed.

Answers that declare an `axiom` or no declaration at all are rejected before Lean runs.

**Document graph:** the units are formalized in reading order. Each `success` or `partial` unit
joins the Lean context, which is shown to the model and in scope for later units. At the end the
whole document is compiled again as one file. With `--prove`, theorems that have a proof in the
source are formalized at `proof` level.

**Lean checking:** a cold `import Mathlib` takes minutes, so `LeanServer` keeps one
`lean --server` alive and edits a virtual file whose header never changes. A check then takes
well under a second.

## Baseline

`benchmarks/baseline.jsonl` holds 12 expressions, 12 statements and 10 statements with informal
proofs. A short paper (`documents/divisibility.tex`) and a multi-file thesis (`documents/thesis/`)
are also run, both statements-only and with `--prove`. All items are original. With Claude Code
Haiku 5.5 and at most 3 attempts (2026-11-03; records in `benchmarks/results/claude-code-haiku/`),
every unit at every level succeeds (34 items, 36 document units). The set is saturated: it shows
that the pipeline works, not how good a model is, and `success` means that Lean accepts the code,
not that the formalization is faithful.

## Experiments

| | Task | Data | Headline (Correct = compiles ∧ CriticLean-32B ok ∧ Haiku ok) |
|---|---|---|---|
| E0 | smoke test of the harness | 10 MathAtlas entities | DeepSeek 10/10 compile, Goedel 2/10 |
| E1 | statements, conditions S1–S3 | 120 MathAtlas entities | DeepSeek S1 26/120, best condition |
| E2 | proofs, low budget | 5 AutoformBench tasks | 3/5 accepted by the benchmark's grader |
| E3 | case study: statements + proofs | 162 entities from 2 UnB theses and 3 arXiv papers | 162/162 compile, 16/162 Correct |
| E4 | ablations on E3 | 79 E3 entities | context and bundle ablations; whole-proof vs `have`-skeleton |

Each `experiments/E<n>/` folder is self-contained: its script (phases as subcommands, documented
in its docstring), `runs/` (raw run files and logs) and `results/` (reports, CSVs and per-entity
Markdown pages, all generated). `results/README.md` describes every result file.

Models: DeepSeek-V4.1-Flash (API) and Goedel-Formalizer-V2-8B (local) generate; Claude Haiku 5.5
(back-translation) and CriticLeanGPT-Qwen3-32B-RL (local, INT8) judge.

## Reproducing

**Recompute every number from the saved runs.** No API, GPU or Lean is needed, and the output is
byte-identical:

```bash
uv sync --group experiments --group thesis --extra anthropic
bash scripts/export_results.sh                 # rewrites experiments/E*/results/
uv run --group thesis --group experiments python scripts/thesis_results.py  # thesis tables, figures and results/thesis_facts.*
git status                                     # nothing changed = reproduced
```

`thesis_results.py` writes into `../../thesis/latex/` and refuses to write anything if a
recomputed number differs from the exported reports. Only the EPS creation dates change.

**Re-run the experiments.** Expect close, not identical, numbers: the models sample at T = 0.6,
and LeanSearch / Loogle are live services (their answers are cached in `data/search_cache/`).
Every phase skips the rows already in its output file, so delete the output file to re-run a
phase from scratch.

- API keys, one line each, git-ignored: `codes/deepseek_key` (model `deepseek-flash` at
  `https://api.deepseek.com`) and `codes/anthropic_key` (Claude Haiku 5.5).
- Sampling for every model: T = 0.6, top_p = 0.95, max_tokens = 8192, max_model_len = 16384,
  vLLM `--seed 0`.
- Local models run on 2× NVIDIA A10 (23 GB each) with `vllm==0.30.0` in a separate venv,
  one at a time on `localhost:8000`:

  | Model (Hugging Face) | Revision | Served as |
  |---|---|---|
  | `Goedel-LM/Goedel-Formalizer-V2-8B` | `fe2d362d899601abe79d7d5e95eaa7fe9883a0cb` | bf16, `goedel` |
  | `m-a-p/CriticLeanGPT-Qwen3-32B-RL` | `cfb7767638705caf1c33e93a236b8c767a320755` | INT8 W8A16, `criticlean` |
  | `m-a-p/CriticLeanGPT-Qwen3-8B-RL` | `2f9e8aa0e4965cfbd9ad9c0985c5fa1e944b4f40` | bf16, `criticlean` (side result) |

  ```bash
  <llmc-venv>/bin/python scripts/quantize_int8.py <32b_snapshot> <out_dir>  # llmcompressor==0.15.0
  VENV=<vllm-venv> bash scripts/serve_vllm.sh <model_dir> <name>             # log in runs/vllm/
  bash scripts/stop_vllm.sh
  ```

  `scripts/fidelity/` checks the quantized judge against the fp32 model.

Run each experiment from its own folder with `uv run python`:

```bash
# E0
python e0_smoke.py sample && python e0_smoke.py generate deepseek
python e0_smoke.py generate goedel                                     # serve `goedel`
python e0_smoke.py critic                                              # serve `criticlean`
python e0_smoke.py backtrans && python e0_smoke.py report
# E1
python e1.py sample
for c in S1 S2a S2b S3b; do python e1.py generate deepseek $c; done
for c in S1 S2a S3a; do python e1.py generate goedel $c; done          # serve `goedel`
python e1.py backtrans
python e1.py critic --judge 32b && python e1.py report --judge 32b       # serve `criticlean`
python e1.py flags --judge 32b
# E2
bash ../../scripts/build_grader.sh && python e2.py run && python e2.py report
# E3
python e3.py stageA && python e3.py statements && python e3.py proofs && python e3.py reassemble
mv runs/proofs_assembled.jsonl runs/proofs_assembled_main.jsonl
python e3.py proofs_report > runs/outcomes_main.txt
python e3.py finish && python e3.py reassemble && python e3.py gap
python e3.py judge backtrans backtrans && python e3.py judge critic critic_32b
python e3.py flags
# E4 (after E3)
python e4.py ids && python e4.py statements no_context && python e4.py statements no_bundle
python e4.py wholeproof && python e4.py recheck
python e4.py judge backtrans backtrans && python e4.py judge critic critic_32b
```

The side-result judge (CriticLean-8B bf16) runs as `--judge 8b_bf16` in E1 and `critic_8b_bf16`
in E3. Then `scripts/export_results.sh` rebuilds the reports and pages.

Not reproducible from this repository: E0 ran with FP8 models on vLLM 0.11, and the FP8
CriticLean-8B verdicts (`critic_8b*.jsonl`) were superseded after an FP8 scale bug.

## Development

```bash
uv run ruff check . && uv run ruff format --check . && uv run mypy src -->
```
