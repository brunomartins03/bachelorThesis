"""Convert a bf16 Hugging Face checkpoint to INT8 weight-only (W8A16), one scale per 128 weights.

Used for CriticLeanGPT-Qwen3-32B-RL on 2x A10 (2026-11-28). Data-free round-to-nearest with
llm-compressor on the CPU; output is a compressed-tensors checkpoint that vLLM serves with Marlin
on Ampere. Per-tensor FP8 (the former ``quantize_fp8.py``) was measured against the fp32 model
and was not faithful enough for the 32B (logprobs off by up to 50 nats); INT8 group-128 matched
the bf16 noise floor (see milestones.md, E1/E3 judge).

Usage (llm-compressor venv): python scripts/quantize_int8.py <hf_snapshot_dir> <out_dir>
"""

from __future__ import annotations

import sys

import torch
from llmcompressor import oneshot
from llmcompressor.modifiers.quantization import QuantizationModifier
from transformers import AutoModelForCausalLM, AutoTokenizer

src, dst = sys.argv[1], sys.argv[2]
model = AutoModelForCausalLM.from_pretrained(src, dtype=torch.bfloat16)
recipe = QuantizationModifier(
    config_groups={
        "group_0": {
            "targets": ["Linear"],
            "weights": {
                "num_bits": 8,
                "type": "int",
                "symmetric": True,
                "strategy": "group",
                "group_size": 128,
            },
        }
    },
    ignore=["lm_head"],
)
oneshot(model=model, recipe=recipe)
model.save_pretrained(dst, save_compressed=True)
AutoTokenizer.from_pretrained(src).save_pretrained(dst)
