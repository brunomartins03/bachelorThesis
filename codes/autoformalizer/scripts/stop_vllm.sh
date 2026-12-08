#!/usr/bin/env bash
# stop_vllm.sh -- stop the vLLM server on :8000 and wait until the GPUs are free
pkill -f "[v]llm serve"
while pgrep -f "[v]llm serve" >/dev/null; do sleep 2; done
while nvidia-smi --query-compute-apps=pid --format=csv,noheader | grep -q .; do sleep 2; done
echo stopped
