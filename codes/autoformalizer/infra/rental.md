# Rental #1 runbook (E1: Goedel bf16 + CriticLean-32B)

**Automated (preferred):** in the rental's terminal (inside tmux), from a checkout of `exp/e1`
with `codes/anthropic_key` in place, run
`bash codes/autoformalizer/infra/rental_run.sh 2>&1 | tee rental.log`. Everything (vLLM, Lean,
agent loop) runs on the rental; setup, downloads and generation overlap to minimise GPU idle time.
It ends by writing `results/runs_<date>_rental1.tar.gz`. The manual steps below are the fallback.

The rented GPU only **serves models**. The agent loop, Lean, the search cache and all outputs stay
on the local machine, which reaches the rented vLLM through an SSH tunnel on `localhost:8000`
(the address `experiments/e1.py` already uses). Nothing besides vLLM and weights is installed on
the rental, and nothing has to be copied back.

Hardware: 1× 80 GB GPU (A100/H100), or a GB10 / DGX Spark (128 GB unified; use an image with
vLLM preinstalled, see the header of `rental_run.sh`). Goedel-Formalizer-V2-8B bf16 is ~16 GB, CriticLeanGPT-32B
bf16 is ~65 GB: they do not fit together, so they are served one after the other.

## 0. Before renting (local)

- All DeepSeek generation done (S1, S2a, S2b, chosen S3) and Haiku back-translation run.
- `git status` clean on `exp/e1`; note the commit hash in the milestones.

## 1. On the rental: install and download (start both downloads at once)

```bash
pip install vllm==0.11.0 huggingface_hub        # same vLLM as locally
huggingface-cli download Goedel-LM/Goedel-Formalizer-V2-8B --local-dir ~/goedel &
huggingface-cli download m-a-p/CriticLeanGPT-Qwen3-32B-RL --local-dir ~/critic32 &
```

Record both HF revisions (`cat ~/goedel/.cache/huggingface/download/*.metadata` or the commit
printed by the download) in the milestones.

## 2. Serve Goedel (as soon as its download finishes; the 32B keeps downloading)

```bash
vllm serve ~/goedel --served-model-name goedel --host 127.0.0.1 --port 8000 \
    --seed 0 --max-model-len 16384 --gpu-memory-utilization 0.92
```

## 3. Locally: stop the local server, open the tunnel, generate

```bash
kill $(pgrep -f "[v]llm serve")            # the local 8B judge also uses port 8000
ssh -N -L 8000:127.0.0.1:8000 USER@HOST &  # keep open for the whole session
curl -s localhost:8000/v1/models           # should list "goedel"

cd codes/autoformalizer
for c in S1 S2a S3a; do
  uv run python experiments/e1.py generate goedel $c --workers 16
done
```

Goedel cannot call tools, so it runs S1, S2a and S3a only (whatever S3 DeepSeek got).

## 4. On the rental: swap to CriticLean-32B

```bash
kill $(pgrep -f "[v]llm serve")
vllm serve ~/critic32 --served-model-name criticlean --host 127.0.0.1 --port 8000 \
    --seed 0 --max-model-len 16384 --gpu-memory-utilization 0.92
```

## 5. Locally: judge everything, report

```bash
uv run python experiments/e1.py critic --judge 32b --workers 32
uv run python experiments/e1.py backtrans            # Haiku, picks up the new Goedel rows
uv run python experiments/e1.py report --judge 32b
```

## 6. Shut down

Stop the rental as soon as `critic_32b.jsonl` has a row for every compiling output (the `critic`
phase is resumable: re-running it only fills gaps). Then restart the local 8B judge if wanted:

```bash
nohup ~/.venvs/vllm/bin/vllm serve ~/models/criticlean-qwen3-8b-fp8 --served-model-name criticlean \
    --host 127.0.0.1 --port 8000 --seed 0 --max-model-len 16384 --gpu-memory-utilization 0.92 \
    > runs/vllm/criticlean.log 2>&1 &
```
