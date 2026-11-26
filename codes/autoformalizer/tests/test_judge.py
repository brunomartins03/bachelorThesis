from langchain_core.language_models import FakeListChatModel

from autoformalizer.judge import (
    back_translate,
    critic,
    critic_prompt,
    parse_critic,
    parse_equivalence,
)


def test_critic_prompt_embeds_statement_and_code() -> None:
    p = critic_prompt("  Every prime $p>2$ is odd. ", "theorem t : True := by sorry\n")
    assert "— Start of Mathematical_Text —\nEvery prime $p>2$ is odd.\n— End" in p
    assert "import Mathlib\n\ntheorem t : True := by sorry\n— End of Lean4Code —" in p
    assert '"is_assistant_correct": "[Correct/Incorrect]"' in p


def test_parse_critic_takes_last_verdict() -> None:
    thinking = 'maybe "is_assistant_correct": "Correct" ... </think>'
    assert parse_critic(thinking + '{"reasons": "x", "is_assistant_correct": "Incorrect"}') is False
    assert parse_critic('{"is_assistant_correct":"Correct"}') is True
    assert parse_critic("no verdict here") is None


def test_parse_equivalence() -> None:
    text = (
        'Reasoning {"equivalent": true} then '
        '```json\n{"equivalent": false, "issue": "wrong object"}\n```'
    )
    assert parse_equivalence(text) == {"equivalent": False, "issue": "wrong object"}
    assert parse_equivalence('{"equivalent": "yes"}') is None
    assert parse_equivalence("nothing") is None


def test_judges_with_fake_models() -> None:
    out = critic(FakeListChatModel(responses=['{"is_assistant_correct": "Correct"}']), "A", "B")
    assert out["critic_ok"] is True
    llm = FakeListChatModel(responses=["For all n, n = n.", '{"equivalent": true, "issue": null}'])
    bt = back_translate(llm, "A", "B")
    assert (bt["backtrans_ok"], bt["backtrans_english"]) == (True, "For all n, n = n.")
