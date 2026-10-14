from pathlib import Path

import pytest

from autoformalizer.config import load_settings
from autoformalizer.llm.extract import extract_json, extract_lean


def test_extract_lean_prefers_last_lean_block_and_drops_imports() -> None:
    text = (
        "<think>maybe ```lean\nbad\n```</think>Here:\n```lean\ndef a := 1\n```\n"
        "Fixed:\n```lean4\nimport Mathlib.Data.Nat.Basic\nopen Nat\ndef b := 2\n```"
    )
    assert extract_lean(text) == "open Nat\ndef b := 2"


def test_extract_lean_fallbacks() -> None:
    assert extract_lean("```\ndef c := 3\n```") == "def c := 3"
    assert extract_lean("def d := 4") == "def d := 4"
    assert extract_lean("```lean\ndef e := 5") == "def e := 5"  # unterminated fence


def test_extract_json() -> None:
    assert extract_json('Sure! {"a": 1, "b": [2]} done') == {"a": 1, "b": [2]}
    assert extract_json('```json\n{"x": true}\n```') == {"x": True}
    assert extract_json('{not json} then {"y": 2}') == {"y": 2}
    assert extract_json("nothing") is None


def test_settings_yaml_env_and_roles(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    cfg = tmp_path / "c.yaml"
    cfg.write_text(
        "models:\n"
        "  default: {provider: ollama, model: small}\n"
        "  judge: {provider: openai, model: big, base_url: 'http://x/v1', extra: {}}\n"
        "budgets: {repairs: 5}\n"
    )
    monkeypatch.setenv("AF_BUDGETS__REDRAFTS", "4")
    s = load_settings(cfg, prove=False)
    assert s.models.for_role("formalizer").model == "small"
    assert s.models.for_role("judge").provider == "openai"
    assert s.budgets.repairs == 5 and s.budgets.redrafts == 4
    assert s.prove is False


def test_extract_json_tolerates_latex_in_strings() -> None:
    reply = r'{"back_translation": "$n \in \mathbb{N}$, \frac{a}{b} \neq 0", "faithful": true}'
    data = extract_json(reply)
    assert data is not None and data["faithful"] is True
    assert data["back_translation"] == r"$n \in \mathbb{N}$, \frac{a}{b} \neq 0"
    assert extract_json(r'{"a": "line\nbreak \"q\""}') == {"a": 'line\nbreak "q"'}
