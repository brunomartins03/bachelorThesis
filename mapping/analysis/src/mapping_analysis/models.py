"""Model families and weight openness of the models each study uses.

Openness follows the relaxed rule decided in December 2026: a model's openness is its
public release status (GPT-4: closed; Llama, Mistral: open weights), not only what the
paper states. The results files keep the stated value ("open", "closed" or "not
reported"); a stated value wins, otherwise the family below decides. A model that matches
no family (custom or unnamed models) counts as not determinable.

To add a family: add (regex, family, "open" | "closed") to FAMILIES. The first match wins,
so put the more specific pattern first (e.g., "deepseek" before "qwen", which also matches
"DeepSeek-R1-Distill-Qwen").
"""

from __future__ import annotations

import re

FAMILIES: tuple[tuple[str, str, str], ...] = (
    (r"\bchatgpt|\bgpt|\bcodex\b|\bo1\b|\bo1-|\bo3\b|\bo3-", "OpenAI GPT / o-series", "closed"),
    (r"\bclaude", "Anthropic Claude", "closed"),
    (r"\bgemini", "Google Gemini", "closed"),
    (r"\bminerva", "Google Minerva", "closed"),
    (r"\bpalm\b", "Google PaLM", "closed"),
    (r"\bllemma", "Llemma", "open"),
    (r"\bdeepseek", "DeepSeek", "open"),
    (r"\bmistral|\bmixtral|\bmathstral", "Mistral", "open"),
    (r"\bqwen", "Qwen", "open"),
    (r"\bllama", "Llama", "open"),
    (r"\binternlm", "InternLM", "open"),
    (r"\bphi-\d", "Phi", "open"),
    (r"\bolmo", "OLMo", "open"),
    (r"\bkimina", "Kimina", "open"),
    (r"\bgoedel", "Goedel", "open"),
    (r"\bherald", "Herald", "open"),
    (r"\bstepfun", "StepFun-Formalizer", "open"),
    (r"\bleanformalizer", "LeanFormalizer", "open"),
    (r"\breprover", "ReProver", "open"),
    (r"self-play theorem prover|\bstp\b", "Self-Play Theorem Prover", "open"),
    (r"\bnuminamath|\bopenmath", "NuminaMath / OpenMath", "open"),
    (r"\bt5\b|\bt5-", "T5", "open"),
    (r"\bblip", "BLIP", "open"),
    (r"\bbert\b|\bbge\b|\bbge-", "Encoders (BERT, BGE)", "open"),
)

ACCESS = ("open", "closed")


def classify(name: str, stated: str) -> list[tuple[str, str]]:
    """(family, access) pairs for one row of a "Models used" table. A row may name
    several models ("OpenAI o3-pro, Gemini-2.5-thinking"); a row with no known family
    gives [("Custom / unnamed", "not determinable")]."""
    stated = stated.strip().lower()
    stated = stated if stated in ACCESS else ""
    plain = re.sub(r"\([^()]*\)", " ", name)
    found: list[tuple[str, str]] = []
    for piece in re.split(r"[,;]", plain):
        for pattern, family, access in FAMILIES:
            if re.search(pattern, piece, flags=re.IGNORECASE):
                pair = (family, stated or access)
                if pair not in found:
                    found.append(pair)
                break
    return found or [("Custom / unnamed", "not determinable")]


def study_access(models: list[tuple[str, str]]) -> str:
    """Codebook value of the derived facet model_access for one study."""
    kinds = {a for _, a in models}
    if "open" in kinds and "closed" in kinds:
        return "open-and-closed"
    if "open" in kinds:
        return "open-only"
    if "closed" in kinds:
        return "closed-only"
    return "not-determinable"
