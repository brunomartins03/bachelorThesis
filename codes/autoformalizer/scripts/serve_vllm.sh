#!/usr/bin/env bash
# serve_vllm.sh MODEL_DIR NAME [extra vllm args] -- one vLLM server on localhost:8000 across both
# GPUs (TP = 2), as used on the 2x A10 for every local model (2026-11-28/29):
#
#   Goedel-Formalizer-V2-8B bf16        bash scripts/serve_vllm.sh <goedel_snapshot> goedel
#   CriticLeanGPT-Qwen3-32B-RL INT8     bash scripts/serve_vllm.sh <quantize_int8.py output> criticlean
#   CriticLeanGPT-Qwen3-8B-RL bf16      bash scripts/serve_vllm.sh <criticlean_8b_snapshot> criticlean
#
# VENV: a venv with vllm==0.30.0 (and ninja) installed. Log: runs/vllm/vllm_<NAME>.log.
set -euo pipefail
VENV=${VENV:?set VENV to a venv with vllm==0.30.0}
export PATH=$VENV/bin:$PATH
dir=$1 name=$2; shift 2
logs=$(cd "$(dirname "$0")/.." && pwd)/runs/vllm
mkdir -p "$logs"
nohup vllm serve "$dir" --served-model-name "$name" --host 127.0.0.1 --port 8000 --seed 0 \
    --max-model-len 16384 --gpu-memory-utilization "${UTIL:-0.95}" --tensor-parallel-size 2 "$@" \
    > "$logs/vllm_$name.log" 2>&1 &
for _ in $(seq 1 60); do
  curl -sf localhost:8000/v1/models | grep -q "\"$name\"" && { echo "serving $name"; exit 0; }
  pgrep -f "[v]llm serve" >/dev/null || { echo "vLLM died"; tail -5 "$logs/vllm_$name.log"; exit 1; }
  sleep 10
done
echo "timeout"; exit 1
