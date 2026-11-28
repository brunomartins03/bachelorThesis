"""Convert a bf16 Hugging Face checkpoint to an FP8 (W8A16 on Ampere) checkpoint for vLLM.

vLLM's online ``--quantization fp8`` first materialises the bf16 model on the GPU, which does not
fit an 8B model on a 16 GB card. This does the same quantization offline, shard by shard on the
CPU: every linear weight inside the decoder layers becomes ``float8_e4m3fn`` with one per-tensor
``weight_scale`` (absmax / 448); embeddings, ``lm_head`` and norms stay bf16. Activations are
quantized dynamically by vLLM (``activation_scheme: dynamic``).

Usage (with the vLLM venv): python experiments/quantize_fp8.py <hf_snapshot_dir> <out_dir>
"""

from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path

import torch
from safetensors import safe_open
from safetensors.torch import save_file

FP8_MAX = torch.finfo(torch.float8_e4m3fn).max  # 448


def is_quantized(name: str, tensor: torch.Tensor) -> bool:
    return ".layers." in name and name.endswith("proj.weight") and tensor.dim() == 2


def main(src: Path, dst: Path) -> None:
    dst.mkdir(parents=True, exist_ok=True)
    index = json.loads((src / "model.safetensors.index.json").read_text())
    weight_map: dict[str, str] = {}
    for shard in sorted(set(index["weight_map"].values())):
        out: dict[str, torch.Tensor] = {}
        with safe_open(src / shard, framework="pt") as f:
            for name in f.keys():  # noqa: SIM118 (safe_open is not a dict)
                t = f.get_tensor(name)
                if is_quantized(name, t):
                    scale = (t.abs().max().float() / FP8_MAX).clamp(min=1e-12)
                    out[name] = (t.float() / scale).clamp(-FP8_MAX, FP8_MAX).to(torch.float8_e4m3fn)
                    out[name.removesuffix("weight") + "weight_scale"] = scale.reshape(())
                else:
                    out[name] = t
        save_file(out, dst / shard, metadata={"format": "pt"})
        weight_map.update(dict.fromkeys(out, shard))
        print(f"{shard}: {sum(is_quantized(n, t) for n, t in out.items())} tensors quantized")

    (dst / "model.safetensors.index.json").write_text(
        json.dumps({"metadata": {}, "weight_map": weight_map}, indent=2)
    )
    config = json.loads((src / "config.json").read_text())
    config["quantization_config"] = {"quant_method": "fp8", "activation_scheme": "dynamic"}
    (dst / "config.json").write_text(json.dumps(config, indent=2))
    for p in src.iterdir():
        if (
            p.is_file()
            and p.suffix != ".safetensors"
            and p.name
            not in (
                "config.json",
                "model.safetensors.index.json",
            )
        ):
            shutil.copy(p, dst / p.name)


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))
