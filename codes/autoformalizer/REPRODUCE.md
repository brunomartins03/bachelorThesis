# Reproducing the experiments (E0–E4)

Two levels:

1. **Recompute every reported number** from the saved runs. No API, GPU or Lean is needed, and
   the output is byte-identical (checked 2026-11-30 on a clean checkout):

   ```bash
   cd codes/autoformalizer
   uv sync --extra anthropic
   bash scripts/export_results.sh              # rewrites experiments/E0..E4/results/
   git status experiments/                     # no changes = reproduced
   ```

   Each experiment is self-contained in `experiments/E<n>/`: its script, `runs/` (the raw run
   files, with every attempt, raw judge answer and token count; in git except `*.log`) and
   `results/` (reports, CSVs and per-entity Markdown pages, all generated). The runs merge the
   three machines used (2026-11-30, `../milestones.md`, "Merged runs"). Shared across
   experiments: `runs/search_cache/` (LeanSearch / Loogle answers) and `runs/vllm/`.

   `results/runs_final.tar.gz` is the archive of the merged runs, logs included, in the layout
   before 2026-11-30: `runs/E<n>/` is now `experiments/E<n>/runs/` and `runs/E1_pilot/` is
   `experiments/E1/runs_pilot/`. It is a backup and need not be extracted. Mapped that way, its
   files equal the ones in git except four E1 report outputs (`e1_*.jsonl`, `summary_*.json`)
   that predate the Goedel compiles@1 fix and that the export recomputes; git also holds a few
   files the archive leaves out (old E0 files, `baseline-haiku/`, `cli-thesis/`,
   `E3/flags_v1.jsonl`).

2. **Re-run the pipeline** with the commands below. Expect close but not identical numbers:
   DeepSeek and Claude Haiku are not deterministic at T = 0.6, vLLM with `--seed 0` still
   varies with batching, and LeanSearch / Loogle are live services. Their answers are cached in
   `runs/search_cache/`, so a re-run reuses the same search hits.
   Every phase skips rows already in its output file, so **delete (or move) the output file
   first** to re-run a phase from scratch.

Where the numbers are explained: `results/README.md` and each experiment's
`results/` pages; the full log of decisions and findings:
`../milestones.md`; the plan: `../experiment_plan.md`.

## Environment

| Component | Version used |
|---|---|
| Lean / Mathlib | `v4.32.2` / `905b95818eb32af7874a58b427f50c1711a5e96c` (pinned in `lean_workspace/`) |
| Python deps | `uv.lock` (`uv sync --extra anthropic`) |
| vLLM (local models) | `vllm==0.30.0` (torch 2.13.0+cu130) in its own venv, plus `ninja` |
| Quantization | `llmcompressor==0.15.0` in its own venv |
| GPUs | 2× NVIDIA A10 (23 GB each), tensor parallel 2; 470 GB RAM |

```bash
cd codes/autoformalizer
uv sync --extra anthropic
(cd lean_workspace && lake exe cache get)    # Mathlib oleans; first import takes minutes
uv run pytest -q && uv run pytest -m lean -q # fast tests, then the real-Lean tests
```

API keys (git-ignored, one line each): `codes/deepseek_key` (DeepSeek, model `deepseek-flash` =
DeepSeek-V4.1-Flash at `https://api.deepseek.com`) and `codes/anthropic_key` (Claude Haiku 5.5,
the back-translation judge).

Data (paths the scripts expect; only the PDFs must be added by hand):

| Data | Path | Used by |
|---|---|---|
| MathAtlas (HF rev `52bfda12`) | `data/benchmarks/mathatlas/` | in git; E0, E1 |
| AutoformBench @ `af1aa38` | `data/benchmarks/autoformbench/` | in git, only the E2 subset (see its `SUBSET.md`); E2 (run, grade, report, pages) |
| UnB theses, Mathpix LaTeX | `data/corpus/<doc_id>/latex.tex` (+ PDF) | `latex.tex` in git, PDF not; E3 Stage A |
| arXiv sources (`arxiv_scraper`) | `data/corpus/arxiv/<area>/sources/` | in git; E3 Stage A |

E3 Stage B and E4 need only `data/e3/entities.jsonl` (in git), not the documents.

## Local models

Revisions on Hugging Face:

| Model | Revision | Served as |
|---|---|---|
| `Goedel-LM/Goedel-Formalizer-V2-8B` | `fe2d362d899601abe79d7d5e95eaa7fe9883a0cb` | bf16, name `goedel` |
| `m-a-p/CriticLeanGPT-Qwen3-32B-RL` | `cfb7767638705caf1c33e93a236b8c767a320755` | INT8 W8A16 g128, name `criticlean` |
| `m-a-p/CriticLeanGPT-Qwen3-8B-RL` | `2f9e8aa0e4965cfbd9ad9c0985c5fa1e944b4f40` | bf16, name `criticlean` |

```bash
hf download Goedel-LM/Goedel-Formalizer-V2-8B --revision fe2d362d899601abe79d7d5e95eaa7fe9883a0cb
hf download m-a-p/CriticLeanGPT-Qwen3-32B-RL --revision cfb7767638705caf1c33e93a236b8c767a320755
hf download m-a-p/CriticLeanGPT-Qwen3-8B-RL  --revision 2f9e8aa0e4965cfbd9ad9c0985c5fa1e944b4f40
# the 32B does not fit 2x 23 GB in bf16: quantize it on the CPU (data-free, minutes)
<llmc-venv>/bin/python scripts/quantize_int8.py <32b_snapshot_dir> <out_dir>
# optional: check the quantized judge against the fp32 model (milestones.md, "Fidelity test")
<vllm-venv>/bin/python scripts/fidelity/fidelity_check.py <32b_snapshot_dir> out.json
```

One model is served at a time on `localhost:8000`; switch with
`VENV=<vllm-venv> bash scripts/serve_vllm.sh <model_dir> <name>` and `bash scripts/stop_vllm.sh`.
Sampling for every model (plan §2.4): T = 0.6, top_p = 0.95, max_tokens = 8192,
max_model_len = 16384.

## Commands per experiment

Run each experiment from its folder, `codes/autoformalizer/experiments/E<n>/`, with
`uv run python ...`. `--workers N` only changes speed. Costs are the logged ones (all input priced uncached, an upper bound).

### E0 — smoke test (2026-11-26)

E0 is self-contained in `experiments/E0/` (`e0_smoke.py`, `runs/`, `results/`); run these from
there. E1–E4 import `e0_smoke.py`'s helpers (`append`, `read_jsonl`, `spec`) as `E0.e0_smoke`.

```bash
python e0_smoke.py sample                 # data/e0/smoke_ids.txt (in git)
python e0_smoke.py generate goedel        # Goedel served as `goedel`
python e0_smoke.py generate deepseek
python e0_smoke.py critic                 # CriticLean served as `criticlean`
python e0_smoke.py backtrans              # DeepSeek back-translation
python e0_smoke.py report                 # also queries the DeepSeek balance
```

Not exactly reproducible: E0 ran on the first machine with FP8 Goedel and FP8 CriticLean-8B on
vLLM 0.11 (the FP8 quantizer is in git history, `experiments/quantize_fp8.py`, removed on
`exp/fix`). E0 only checks that the harness works. Cost $0.13.

### E1 — MathAtlas statements (2026-11-26 – 11-29)

E1 is self-contained in `experiments/E1/` (`e1.py`, `runs/`, `results/`); run these from there.

```bash
python e1.py sample                                     # data/e1_ids.txt (in git, frozen)
for c in S1 S2a S2b S3b; do python e1.py generate deepseek $c; done      # ~$4.1
# serve Goedel-V2-8B bf16 as `goedel`
for c in S1 S2a S3a; do python e1.py generate goedel $c; done
python e1.py backtrans                                  # Haiku, ~$0.7
# serve CriticLean-32B INT8 as `criticlean` (~7.5 h)
python e1.py critic --judge 32b
python e1.py report --judge 32b                         # e1_32b.jsonl, summary_32b.json (headline)
python e1.py flags --judge 32b                          # needs Lean
# serve CriticLean-8B bf16 as `criticlean` (side result, ~30 min)
python e1.py critic --judge 8b_bf16
python e1.py report --judge 8b_bf16
# human-readable pages per entity (results/e1_<judge>/), from the CSVs of scripts/export_results.sh
python to_markdown.py results/e1_32b.csv
python to_markdown.py results/e1_8b_bf16.csv
```

S3 runs only on the better S2 (S3b for DeepSeek: Haiku tie, compile rate tie-break); Goedel cannot
call tools, so it gets S2a/S3a. `--n N` runs a pilot of N ids into `experiments/E1/runs_pilot/`.

### E2 — AutoformBench proofs, 5 tasks (2026-11-26)

E2 is self-contained in `experiments/E2/` (`e2.py`, `runs/`, `results/`); run these from there.

```bash
bash ../../scripts/build_grader.sh         # Comparator + nanoda into ~/tools/autoformbench/bin
python e2.py run                           # the 5 ids in data/e2_ids.txt, $10 cap; ~$1.9
python e2.py report
# human-readable pages per task (results/runs_deepseek/); task files only with the checkout
python to_markdown.py results/runs_deepseek.csv
```

### E3 — UnB theses + arXiv case study (2026-11-27 – 11-29)

E3 is self-contained in `experiments/E3/` (`e3.py`, `runs/`, `results/`); run these from there.

```bash
python e3.py stageA                        # data/e3/entities.jsonl + data/e3_ids.txt; $0.60
python e3.py statements                    # 162 statements; $2.44
python e3.py proofs                        # have-skeleton + goals, cap $17.5; $17.36
python e3.py reassemble                    # assembly from the logged goals (Lean, no LLM)
mv runs/proofs_assembled.jsonl runs/proofs_assembled_main.jsonl   # main-run headline
python e3.py proofs_report > runs/outcomes_main.txt
python e3.py finish                        # budget-sensitivity pass on 9 entities; $2.33
python e3.py reassemble                    # proofs_assembled.jsonl = main run + finish pass
python e3.py gap                           # Mathlib-gap tag; $0.19
python e3.py judge backtrans backtrans     # Haiku; $0.26
# serve CriticLean-32B INT8, then the 8B bf16, as `criticlean`
python e3.py judge critic critic_32b
python e3.py judge critic critic_8b_bf16
python e3.py flags                         # needs Lean
python e3.py report; python e3.py statements_report; python e3.py proofs_report
python e3.py judge_report critic_32b; python e3.py judge_report critic_8b_bf16
# human-readable pages per entity (results/entities/), after scripts/export_results.sh
python to_markdown.py
```

The proof budget caps (`GOAL_ATTEMPTS`, the per-entity $0.12 and global caps in `e3.py`) bind,
so a re-run with a different spend profile reaches a different set of goals.

### E4 — ablations on the E3 corpus (2026-11-28 – 11-29)

E4 is self-contained in `experiments/E4/` (`e4.py`, `runs/`, `results/`); run these from there.

```bash
python e4.py ids                           # data/e4_ids.txt (79 entities, in git)
python e4.py statements no_context         # $1.34
python e4.py statements no_bundle          # $0.94
python e4.py wholeproof                    # 94 entities; $22.66
python e4.py recheck                       # needs Lean, no LLM: re-runs the final axiom check
                                           # (fixed 2026-12-07; old rows: runs/bug_wholeproof_axioms.jsonl)
python e4.py judge backtrans backtrans     # Haiku
# serve CriticLean-32B INT8 as `criticlean`
python e4.py judge critic critic_32b
python e4.py report critic_32b
# human-readable pages per entity (results/entities/), after scripts/export_results.sh
python to_markdown.py
```

E3 must have been run first (E4 reuses its context file, bundle and statements).

## Not reproducible from this repository

- The old FP8 CriticLean-8B verdicts (`experiments/E1/runs/critic_8b.jsonl`, `experiments/E3/runs/critic_8b_statements.jsonl`,
  E1 pilot): FP8 on vLLM 0.11 had a q/k/v scale bug; superseded by `critic_8b_bf16`.
- E0, as above.
