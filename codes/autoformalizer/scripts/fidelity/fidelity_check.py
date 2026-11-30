"""Does a vLLM-served (quantized) CriticLean-32B match the unquantized model? One E3 critic prompt
(``fidelity_prompt.txt``, critic_prompt() of E3 Bruno thm_1_2_10): vLLM samples an answer with
logprobs; then the unquantized model in float32 on the CPU (HF transformers) scores the same
tokens. Prints per-token logprob deviations and greedy top-1 agreement (milestones.md, table
"Fidelity test").

Usage (vLLM venv, model served as ``criticlean`` by serve_vllm.sh; ~130 GB RAM for fp32):
  python scripts/fidelity/fidelity_check.py <bf16_snapshot_dir> <out.json>

Committed outputs: ``fidelity_w8g128.json`` (INT8 W8A16 group-128, the served judge) and
``fidelity_check.json`` (FP8 per-tensor, rejected).
"""

import json
import sys
import time
from pathlib import Path

import requests
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

BF16, OUT = sys.argv[1], sys.argv[2]
N_GEN = 1200
PROMPT = (Path(__file__).parent / "fidelity_prompt.txt").read_text()

tok = AutoTokenizer.from_pretrained(BF16)
prompt_ids = tok.apply_chat_template(
    [{"role": "user", "content": PROMPT}],
    add_generation_prompt=True,
)
prompt_ids = list(prompt_ids["input_ids"] if hasattr(prompt_ids, "keys") else prompt_ids)
r = requests.post(
    "http://localhost:8000/v1/completions",
    json={
        "model": "criticlean",
        "prompt": prompt_ids,
        "max_tokens": N_GEN,
        "temperature": 0.6,
        "top_p": 0.95,
        "seed": 0,
        "logprobs": 1,
        "return_tokens_as_token_ids": True,
    },
    timeout=3600,
).json()["choices"][0]
gen_ids = [int(t.split(":")[1]) for t in r["logprobs"]["tokens"]]
vllm_lp = r["logprobs"]["token_logprobs"]
print(f"prompt {len(prompt_ids)} tok, generated {len(gen_ids)} tok")

t0 = time.time()
model = AutoModelForCausalLM.from_pretrained(BF16, dtype=torch.float32)
torch.set_num_threads(56)
ids = torch.tensor([prompt_ids + gen_ids])
with torch.no_grad():
    logits = model(ids).logits[0, len(prompt_ids) - 1 : -1].float()
lp = torch.log_softmax(logits, -1)
hf_lp = lp[torch.arange(len(gen_ids)), torch.tensor(gen_ids)]
print(f"fp32 CPU forward {time.time() - t0:.0f}s")

d = (torch.tensor(vllm_lp) - hf_lp).abs()
top1 = (lp.argmax(-1) == torch.tensor(gen_ids)).float().mean()
print(
    f"|logprob vLLM - fp32|: mean {d.mean():.4f}, median {d.median():.4f}, "
    f"p99 {d.quantile(0.99):.3f}, max {d.max():.3f}"
)
print(f"sampled token = fp32 argmax: {top1:.1%}; off by > 3 nats: {int((d > 3).sum())}/{len(d)}")
mean_vllm = sum(vllm_lp) / len(vllm_lp)
print(f"mean logprob of sampled tokens: vLLM {mean_vllm:.4f}, fp32 {hf_lp.mean():.4f}")
Path(OUT).write_text(json.dumps({"gen_ids": gen_ids, "vllm_lp": vllm_lp, "hf_lp": hf_lp.tolist()}))
