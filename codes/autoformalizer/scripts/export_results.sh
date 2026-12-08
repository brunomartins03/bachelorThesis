#!/usr/bin/env bash
# export_results.sh -- rebuild every experiments/E*/results/ from experiments/E*/runs/ (no API,
# no GPU, no Lean).
# Report outputs are the experiment scripts' own report phases; tables are scripts/export_csv.py.
# Run from anywhere (it changes to codes/autoformalizer). Deterministic: running it twice on the
# same runs gives identical files.
#
# E2's report needs the AutoformBench subset in data/benchmarks/autoformbench (in git); without it
# E2 gets the CSV and pages without the task files.
set -euo pipefail
cd "$(dirname "$0")/.."
UV=${UV:-uv}

# E0 smoke test (self-contained in experiments/E0/: runs/ in, results/ out). Its report phase
# queries the DeepSeek balance, so its outputs are copied instead of recomputed.
E0=experiments/E0
mkdir -p "$E0/results"
cp "$E0/runs/smoke_summary.json" "$E0/results/"
"$UV" run python scripts/export_csv.py "$E0/runs/smoke.jsonl" "$E0/results/smoke.csv"

# E1 MathAtlas statements (self-contained in experiments/E1/: runs/ in, results/ out)
E1=experiments/E1
mkdir -p "$E1/results"
for j in 32b 8b_bf16; do
  (cd "$E1" && "$UV" run python e1.py report --judge "$j" >/dev/null)
  cp "$E1/runs/summary_$j.json" "$E1/results/"
  "$UV" run python scripts/export_csv.py "$E1/runs/e1_$j.jsonl" "$E1/results/e1_$j.csv"
  "$UV" run python "$E1/to_markdown.py" "$E1/results/e1_$j.csv" >/dev/null  # per-entity pages
done
(cd "$E1" && "$UV" run python e1.py flags --judge 32b) > "$E1/results/flags.txt"
"$UV" run python scripts/export_csv.py "$E1/runs/flags.jsonl" "$E1/results/flags.csv"

# E2 AutoformBench proofs (self-contained in experiments/E2/: runs/ in, results/ out)
E2=experiments/E2
mkdir -p "$E2/results"
if [ -d data/benchmarks/autoformbench ]; then
  (cd "$E2" && "$UV" run python e2.py report) > "$E2/results/report.txt"
fi
"$UV" run python scripts/export_csv.py "$E2/runs/runs_deepseek.jsonl" "$E2/results/runs_deepseek.csv"
"$UV" run python "$E2/to_markdown.py" "$E2/results/runs_deepseek.csv" >/dev/null  # per-task pages

# E3 case study (self-contained in experiments/E3/: runs/ in, results/ out)
E3=experiments/E3
mkdir -p "$E3/results"
e3() { out=$1; shift; (cd "$E3" && "$UV" run python e3.py "$@") > "$E3/results/$out"; }
e3csv() { "$UV" run python scripts/export_csv.py "$E3/runs/$1" "$E3/results/$2"; }
e3 stageA.txt report
e3 statements.txt statements_report
e3 proofs_finish.txt proofs_report
cp "$E3/runs/outcomes_main.txt" "$E3/results/proofs_main.txt"
for j in critic_32b critic_8b_bf16; do e3 "judges_$j.txt" judge_report "$j"; done
e3 flags.txt flags
e3csv statements_deepseek.jsonl statements.csv
e3csv backtrans_statements.jsonl backtrans_statements.csv
e3csv critic_32b_statements.jsonl critic_32b_statements.csv
e3csv critic_8b_bf16_statements.jsonl critic_8b_bf16_statements.csv
e3csv proofs_assembled_main.jsonl proofs_main.csv
e3csv proofs_assembled.jsonl proofs_finish.csv
e3csv flags.jsonl flags.csv
e3csv mathlib_gap.jsonl mathlib_gap.csv
"$UV" run python "$E3/to_markdown.py" >/dev/null  # per-entity pages (results/entities/)

# E4 ablations (self-contained in experiments/E4/: runs/ in, results/ out)
E4=experiments/E4
mkdir -p "$E4/results"
(cd "$E4" && "$UV" run python e4.py report critic_32b) > "$E4/results/report.txt"
e4csv() { "$UV" run python scripts/export_csv.py "$E4/runs/$1" "$E4/results/$2"; }
e4csv statements_no_context_deepseek.jsonl statements_no_context.csv
e4csv statements_no_bundle_deepseek.jsonl statements_no_bundle.csv
e4csv backtrans_statements.jsonl backtrans_statements.csv
e4csv critic_32b_statements.jsonl critic_32b_statements.csv
e4csv proofs_wholeproof_deepseek.jsonl proofs_wholeproof.csv
"$UV" run python "$E4/to_markdown.py" >/dev/null  # per-entity pages (results/entities/)
echo "experiments/E0..E4/results/ rebuilt"
