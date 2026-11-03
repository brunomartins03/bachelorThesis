from autoformalizer.prompts import Task, extract_lean, repair_prompt, task_prompt


def test_extract_last_lean_block_and_drop_imports() -> None:
    text = (
        "Here:\n```lean\ntheorem a : True := trivial\n```\nBetter:\n"
        "```lean4\nimport Mathlib\ntheorem b : True := trivial\n```\n"
    )
    assert extract_lean(text) == "theorem b : True := trivial"


def test_extract_falls_back_to_any_block_then_raw_text() -> None:
    assert extract_lean("```\nexample : 1 = 1 := rfl\n```") == "example : 1 = 1 := rfl"
    assert extract_lean("example : 1 = 1 := rfl") == "example : 1 = 1 := rfl"
    assert extract_lean("```lean\nexample : 1 = 1 := rfl") == "example : 1 = 1 := rfl"


def test_task_prompt_contains_context() -> None:
    task = Task(
        latex=r"$G$ is abelian.",
        level="proof",
        kind="lemma",
        title="Key lemma",
        proof="Obvious.",
        macros=r"\newcommand{\Z}{\mathbb{Z}}",
        section="Groups",
        informal_context="Let $G$ be a group of order 4.",
        lean_context="def foo : ℕ := 1",
    )
    prompt = task_prompt(task)
    for piece in (
        "def foo",
        r"\newcommand{\Z}",
        "Section: Groups",
        "order 4",
        "Lemma (Key lemma):",
        "Obvious.",
    ):
        assert piece in prompt
    assert not task.sorry_allowed


def test_statement_prompt_omits_proof_and_repair_includes_feedback() -> None:
    task = Task(latex="x", level="statement", proof="secret proof")
    assert "secret proof" not in task_prompt(task)
    assert task.sorry_allowed
    repair = repair_prompt(task, "theorem t : bad := sorry", "unknown identifier 'bad'")
    assert "theorem t : bad" in repair and "unknown identifier 'bad'" in repair
