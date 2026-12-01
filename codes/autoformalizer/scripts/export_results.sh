#!/usr/bin/env bash
# export_results.sh -- rebuild the human-readable results/E*/ from runs/ (no API, no GPU, no Lean).
# Report outputs are the experiment scripts' own report phases; tables are scripts/export_csv.py.
# Run from codes/autoformalizer after restoring runs/ (see REPRODUCE.md). Deterministic: running it
# twice on the same runs/ gives identical files.
#
# E2's report needs the AutoformBench subset in data/benchmarks/autoformbench (in git); without it
# E2 gets the CSV and pages without the task files.
set -euo pipefail
cd "$(dirname "$0")/.."
R=$PWD/results
UV=${UV:-uv}
csv() { "$UV" run python scripts/export_csv.py "runs/$1" "$R/$2"; }
report() { out=$1; shift; (cd experiments && "$UV" run python "$@") > "$R/$out"; }
mkdir -p "$R"/E0 "$R"/E3 "$R"/E4

# E0 smoke test (report phase queries the DeepSeek balance, so its outputs are copied instead)
cp runs/E0/smoke_summary.json "$R/E0/"
csv E0/smoke.jsonl E0/smoke.csv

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

# E3 case study
report E3/stageA.txt e3.py report
report E3/statements.txt e3.py statements_report
report E3/proofs_finish.txt e3.py proofs_report
cp runs/E3/outcomes_main.txt "$R/E3/proofs_main.txt"
for j in critic_32b critic_8b_bf16; do report "E3/judges_$j.txt" e3.py judge_report "$j"; done
report E3/flags.txt e3.py flags
csv E3/statements_deepseek.jsonl E3/statements.csv
csv E3/backtrans_statements.jsonl E3/backtrans_statements.csv
csv E3/critic_32b_statements.jsonl E3/critic_32b_statements.csv
csv E3/critic_8b_bf16_statements.jsonl E3/critic_8b_bf16_statements.csv
csv E3/proofs_assembled_main.jsonl E3/proofs_main.csv
csv E3/proofs_assembled.jsonl E3/proofs_finish.csv
csv E3/flags.jsonl E3/flags.csv
csv E3/mathlib_gap.jsonl E3/mathlib_gap.csv

# E4 ablations
report E4/report.txt e4.py report critic_32b
csv E4/statements_no_context_deepseek.jsonl E4/statements_no_context.csv
csv E4/statements_no_bundle_deepseek.jsonl E4/statements_no_bundle.csv
csv E4/backtrans_statements.jsonl E4/backtrans_statements.csv
csv E4/critic_32b_statements.jsonl E4/critic_32b_statements.csv
csv E4/proofs_wholeproof_deepseek.jsonl E4/proofs_wholeproof.csv
echo "results/ rebuilt"
