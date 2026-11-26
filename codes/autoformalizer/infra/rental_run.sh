#!/usr/bin/env bash
# Rental #1, run ON the rented GPU box from a checkout of this repo. Everything runs here:
# vLLM, Lean, the agent loop. Overlaps every slow step so the GPU is busy as early as possible:
#
#   t=0  ┬ vLLM (image's, else venv)┐
#        ├ download Goedel ───────┴→ serve Goedel ─→ generate S1/S2a/S3a ─→ serve CriticLean-32B ─→ critic
#        ├ then download CriticLean-32B (while Goedel generates)   ─────────┘               ├ backtrans (Haiku, API)
#        └ uv + elan + Mathlib cache + Lean check ─┘ (generation waits for this too)      └→ report
#
# Idempotent: re-running skips finished downloads/installs, and every e1.py phase resumes.
#
# Hardware: an 80 GB discrete GPU (A100/H100), or a GB10 / DGX Spark (aarch64, 128 GB memory shared
# by CPU and GPU). On the GB10 rent an image with vLLM preinstalled for Blackwell (e.g. NVIDIA's
# NGC vLLM container): the PyPI vllm==0.11.0 wheel targets x86_64 and is only tried as a fallback.
# Shared memory also means vLLM must leave room for the Lean servers, hence the smaller
# --gpu-memory-utilization below.
# Usage (in the rental's terminal, inside a tmux/screen session so it survives disconnects):
#   git clone <repo> && cd bachelorThesis && git checkout exp/e1
#   # put codes/anthropic_key in place (git-ignored)
#   bash codes/autoformalizer/infra/rental_run.sh 2>&1 | tee rental.log
set -euo pipefail

AF=$(cd "$(dirname "$0")/.." && pwd)  # codes/autoformalizer
CODES=$(dirname "$AF")
MODELS=~/models
VLLM_VENV=~/vllm-venv
HF_VENV=~/hf-venv  # tiny venv so downloads start before vLLM is installed
LOGS=$AF/runs/rental
GEN_WORKERS=${GEN_WORKERS:-16}       # per condition; the three conditions run in parallel
CRITIC_WORKERS=${CRITIC_WORKERS:-32}
export PATH="$HOME/.local/bin:$HOME/.elan/bin:$PATH"
export HF_HUB_ENABLE_HF_TRANSFER=1 PYTHONUNBUFFERED=1
mkdir -p "$LOGS" "$MODELS"

log() { echo "[$(date +%H:%M:%S)] $*"; }

# --- preflight ----------------------------------------------------------------------------------
[[ -f $CODES/anthropic_key ]] || { echo "missing $CODES/anthropic_key"; exit 1; }
[[ -f $AF/data/benchmarks/mathatlas/data/test-00000-of-00001.parquet ]] || { echo "missing MathAtlas data (git pull?)"; exit 1; }
mem=$(nvidia-smi --query-gpu=memory.total --format=csv,noheader,nounits | head -1)
if [[ $mem =~ ^[0-9]+$ ]]; then  # discrete GPU: vLLM may take almost all of it
  UNIFIED=0; GOEDEL_UTIL=${GOEDEL_UTIL:-0.92}; CRITIC_UTIL=${CRITIC_UTIL:-0.92}
else                             # GB10: "[N/A]", memory is the system RAM, shared with Lean
  UNIFIED=1; mem=$(( $(awk '/MemTotal/{print $2}' /proc/meminfo) / 1024 ))
  GOEDEL_UTIL=${GOEDEL_UTIL:-0.45}   # ~58 GB: 16 GB weights + KV; leaves ~60 GB for 3 Lean servers
  CRITIC_UTIL=${CRITIC_UTIL:-0.75}   # ~96 GB: 65 GB weights + KV; no Lean runs in this phase
fi
log "GPU: $(nvidia-smi --query-gpu=name --format=csv,noheader | head -1), ${mem} MiB (unified=$UNIFIED), $(uname -m), $(nproc) CPUs"
(( mem >= 75000 )) || { echo "need >= 80 GB of GPU memory (CriticLean-32B bf16 is ~65 GB)"; exit 1; }
[[ -d $AF/runs/E1 ]] || tar -xzf "$AF/results/runs_2026-11-26.tar.gz" -C "$AF"  # DeepSeek outputs to judge
command -v uv >/dev/null || curl -LsSf https://astral.sh/uv/install.sh | sh

# --- parallel setup -----------------------------------------------------------------------------
# vLLM: the image's own build if there is one (needed on GB10), else vllm==0.11.0 as used locally.
if VLLM=$(command -v vllm); then PREINSTALLED=1; else PREINSTALLED=0; VLLM=$VLLM_VENV/bin/vllm; fi
setup_vllm() {
  if (( ! PREINSTALLED )) && [[ ! -x $VLLM ]]; then
    uv venv -q --python 3.12 "$VLLM_VENV"
    uv pip install -q --python "$VLLM_VENV/bin/python" vllm==0.11.0
  fi
  # fail fast if this build cannot run kernels on this GPU (e.g. an x86/older-arch wheel on GB10)
  "$(head -1 "$VLLM" | sed 's/^#!//')" -c 'import torch, vllm; x = torch.ones(64, 64, device="cuda")
print("vllm", vllm.__version__, "torch", torch.__version__, torch.cuda.get_device_name(), float((x @ x).sum()))'
}
download() {  # repo dir: snapshot_download, then record the revision
  "$HF_VENV/bin/python" - "$1" "$2" <<'EOF'
import sys
from huggingface_hub import HfApi, snapshot_download
repo, out = sys.argv[1:]
snapshot_download(repo, local_dir=out)
print(repo, HfApi().model_info(repo).sha)
EOF
}
setup_lean() {
  command -v elan >/dev/null || curl -sSf https://raw.githubusercontent.com/leanprover/elan/master/elan-init.sh \
      | sh -s -- -y --default-toolchain none
  (cd "$AF" && uv sync -q --extra anthropic)
  (cd "$AF/lean_workspace" && lake exe cache get)
  (cd "$AF/lean_workspace" && printf 'import Mathlib\n#check Real.sqrt\n' > /tmp/warm.lean && lake env lean /tmp/warm.lean)
}

[[ -x $HF_VENV/bin/python ]] || { uv venv -q --python 3.12 "$HF_VENV" && uv pip install -q --python "$HF_VENV/bin/python" "huggingface_hub[hf_transfer]"; }
log "setup: vLLM venv, Lean/Mathlib, model downloads (in parallel)"
setup_vllm > "$LOGS/setup_vllm.log" 2>&1 &  P_VLLM=$!
setup_lean > "$LOGS/setup_lean.log" 2>&1 &  P_LEAN=$!
# Goedel first (needed first, gets the full bandwidth), then the 32B while Goedel generates.
( download Goedel-LM/Goedel-Formalizer-V2-8B "$MODELS/goedel" > "$LOGS/dl_goedel.log" 2>&1 ) &  P_DLG=$!
( wait_for() { while kill -0 "$1" 2>/dev/null; do sleep 5; done; }; wait_for $P_DLG
  download m-a-p/CriticLeanGPT-Qwen3-32B-RL "$MODELS/critic32" > "$LOGS/dl_critic32.log" 2>&1 ) &  P_DLC=$!
wait $P_VLLM || { log "vLLM not usable here, see $LOGS/setup_vllm.log (on GB10: use an image with vLLM preinstalled)"; exit 1; }
log "$(grep '^vllm ' "$LOGS/setup_vllm.log" | tail -1)"

serve() {  # dir name memory-fraction
  pkill -f "[v]llm serve" || true
  while pgrep -f "[v]llm serve" >/dev/null; do sleep 2; done
  # unified memory: the page cache (model files just read) counts as used; free it if allowed
  (( UNIFIED )) && { sync; echo 3 > /proc/sys/vm/drop_caches 2>/dev/null || true; }
  nohup "$VLLM" serve "$1" --served-model-name "$2" --host 127.0.0.1 --port 8000 \
      --seed 0 --max-model-len 16384 --gpu-memory-utilization "$3" > "$LOGS/vllm_$2.log" 2>&1 &
  until curl -sf localhost:8000/v1/models | grep -q "\"$2\""; do
    pgrep -f "[v]llm serve" >/dev/null || { log "vLLM died, see $LOGS/vllm_$2.log"; exit 1; }
    sleep 5
  done
  log "serving $2"
}

wait $P_DLG || { log "Goedel download failed"; exit 1; }
log "Goedel downloaded: $(tail -1 "$LOGS/dl_goedel.log")"
serve "$MODELS/goedel" goedel "$GOEDEL_UTIL"
wait $P_LEAN || { log "Lean setup failed, see $LOGS/setup_lean.log"; exit 1; }
log "Lean ready"

# --- GPU phase 1: Goedel generation (three conditions at once, one Lean server each) ------------
cd "$AF"
pids=()
for c in S1 S2a S3a; do
  uv run python experiments/e1.py generate goedel $c --workers "$GEN_WORKERS" > "$LOGS/gen_$c.log" 2>&1 &
  pids+=($!)
done
for p in "${pids[@]}"; do wait "$p" || { log "a generation failed, see $LOGS/gen_*.log"; exit 1; }; done
log "Goedel generation done"

# --- GPU phase 2: CriticLean-32B on every compiling output; Haiku back-translation alongside -----
wait $P_DLC || { log "CriticLean-32B download failed"; exit 1; }
log "CriticLean-32B downloaded: $(tail -1 "$LOGS/dl_critic32.log")"
serve "$MODELS/critic32" criticlean "$CRITIC_UTIL"
uv run python experiments/e1.py backtrans > "$LOGS/backtrans.log" 2>&1 &  P_BT=$!
uv run python experiments/e1.py critic --judge 32b --workers "$CRITIC_WORKERS" > "$LOGS/critic32.log" 2>&1
uv run python experiments/e1.py critic --judge 32b --workers "$CRITIC_WORKERS" >> "$LOGS/critic32.log" 2>&1  # fill gaps
pkill -f "[v]llm serve" || true
log "GPU work finished — copy runs/ off the box (or commit a snapshot), then stop the instance"
wait $P_BT || log "backtrans failed, see $LOGS/backtrans.log (re-run locally, it needs no GPU)"

uv run python experiments/e1.py report --judge 32b > "$LOGS/report.log" 2>&1
{ grep -h "" "$LOGS"/dl_*.log | grep -E "^(Goedel|m-a-p)"; grep '^vllm ' "$LOGS/setup_vllm.log" | tail -1
  nvidia-smi --query-gpu=name --format=csv,noheader | head -1; } > "$LOGS/revisions.txt" || true
tar -czf "$AF/results/runs_$(date +%F)_rental1.tar.gz" -C "$AF" runs
log "DONE — snapshot: results/runs_$(date +%F)_rental1.tar.gz (git add -f it, commit, push)"
