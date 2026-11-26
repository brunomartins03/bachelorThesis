from autoformalizer.prompts import Task, extract_lean, goedel_prompt, repair_prompt, task_prompt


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


def test_goedel_prompt_is_the_model_card_prompt_with_a_name() -> None:
    stmt = Task(latex=" 3 is not a sum of two cubes. ", level="statement", name="e0_abc")
    assert goedel_prompt(stmt) == (
        "Please autoformalize the following natural language problem statement in Lean 4. "
        "Use the following theorem name: e0_abc\n"
        "The natural language statement is: \n"
        "3 is not a sum of two cubes.Think before you provide the lean statement."
    )
    defn = goedel_prompt(Task(latex="x", level="definition", name="d"))
    assert "natural language definition" in defn and "definition name: d" in defn
    repair = repair_prompt(stmt, "theorem e0_abc : bad", "unknown identifier", goedel_prompt)
    assert repair.startswith(goedel_prompt(stmt)) and "unknown identifier" in repair


def test_premises_and_dependencies_blocks() -> None:
    task = Task(
        latex="G is cyclic.", level="statement", premises="IsCyclic : Prop", dependencies="Def 1"
    )
    p = task_prompt(task)
    assert p.index("earlier items") < p.index("IsCyclic : Prop") < p.index("G is cyclic.")
    g = goedel_prompt(Task(latex="s.", level="statement", name="n", premises="P : Prop"))
    assert g.startswith("Please autoformalize") and "s.\n\nPossibly relevant" in g
    assert g.endswith("P : Prop\nThink before you provide the lean statement.")
