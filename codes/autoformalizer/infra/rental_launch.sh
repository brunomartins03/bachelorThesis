#!/usr/bin/env bash
# Run on YOUR machine. Copies code + data + keys + runs to the rental and starts rental_run.sh there
# (detached, survives SSH disconnects), then lets you watch it and fetch the results.
#
#   infra/rental_launch.sh start  HOST PORT   # copy everything, start the pipeline
#   infra/rental_launch.sh status HOST PORT   # tail the pipeline log
#   infra/rental_launch.sh fetch  HOST PORT   # copy runs/ back (safe to repeat; then stop the instance)
#
# HOST/PORT are the "Direct SSH" ones in the Vast console (e.g. 142.252.100.33 55579).
# SSH key: codes/vast/bruno-vas (override with KEY=...).
set -euo pipefail

cmd=${1:?start|status|fetch}; host=${2:?HOST}; port=${3:?PORT}
AF=$(cd "$(dirname "$0")/.." && pwd)        # codes/autoformalizer
CODES=$(dirname "$AF")
KEY=${KEY:-$CODES/vast/bruno-vas}
SSH="ssh -i $KEY -p $port -o StrictHostKeyChecking=accept-new -o ServerAliveInterval=30"
R="root@$host"

case $cmd in
start)
  [[ -f $CODES/anthropic_key ]] || { echo "missing $CODES/anthropic_key"; exit 1; }
  [[ -d $AF/data/benchmarks/mathatlas/data ]] || { echo "missing MathAtlas data (git-ignored; copy it)"; exit 1; }
  [[ -d $AF/runs/E1 ]] || { echo "missing runs/E1 (tar -xzf results/runs_2026-11-26.tar.gz)"; exit 1; }
  $SSH "$R" 'mkdir -p ~/codes; command -v rsync >/dev/null || (apt-get update -qq && apt-get install -y -qq rsync)'
  rsync -az -e "$SSH" --exclude .venv --exclude .lake --exclude __pycache__ --exclude '.*_cache' \
      --exclude results --exclude data/benchmarks/autoformbench \
      "$AF" "$CODES/anthropic_key" "$R:codes/"
  $SSH "$R" 'cd ~/codes/autoformalizer && mkdir -p runs/rental &&
      setsid nohup bash infra/rental_run.sh > runs/rental/pipeline.log 2>&1 < /dev/null & echo started'
  echo "watch with: $0 status $host $port"
  ;;
status)
  $SSH "$R" 'tail -n 20 ~/codes/autoformalizer/runs/rental/pipeline.log;
      cd ~/codes/autoformalizer/runs/E1 && wc -l gen_*.jsonl critic_32b.jsonl backtrans.jsonl 2>/dev/null | tail -n 8;
      nvidia-smi --query-gpu=utilization.gpu,memory.used --format=csv,noheader'
  ;;
fetch)
  rsync -az -e "$SSH" --exclude rental/vllm_* "$R:codes/autoformalizer/runs/" "$AF/runs/"
  echo "fetched into $AF/runs/ — if the log says DONE, stop the instance in the Vast console"
  ;;
*) echo "unknown command $cmd"; exit 1 ;;
esac
