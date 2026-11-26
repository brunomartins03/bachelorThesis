import json
from pathlib import Path

from conftest import StubChecker

from autoformalizer.bench import read_jsonl, run_benchmark
from autoformalizer.llm import LLMSpec, make_llm


def test_benchmark_runs_all_levels_and_resumes(tmp_path: Path, stub_checker: StubChecker) -> None:
    (tmp_path / "doc.tex").write_text(r"\begin{theorem}T\end{theorem}")
    items = tmp_path / "items.jsonl"
    items.write_text(
        "\n".join(
            json.dumps(i)
            for i in [
                {"id": "e1", "level": "expression", "latex": "$1+1$"},
                {"id": "s1", "level": "statement", "latex": "T"},
                {"id": "p1", "level": "proof", "latex": "T", "proof": "P"},
                {"id": "d1", "level": "document", "path": "doc.tex"},
            ]
        )
    )
    llm = make_llm(LLMSpec("fake", fake_responses=["```lean\ntheorem t : True := sorry\n```"]))
    out = tmp_path / "out"
    summary = run_benchmark(items, out, llm, stub_checker, llm_label="fake", log=lambda _: None)

    levels = summary["levels"]
    assert levels["expression"]["success"] == 1
    assert levels["statement"]["success_at_1"] == 1.0
    # the fake model repeats itself, so the proof loop stops on attempt 2 (repetition)
    assert levels["proof"] == {**levels["proof"], "partial": 1, "mean_attempts": 2.0}
    assert levels["document/statement"]["success"] == 1
    assert levels["document"]["final_file_compiles"] == 1
    assert (out / "d1.lean").read_text().startswith("import Mathlib")

    checks = len(stub_checker.texts)
    run_benchmark(items, out, llm, stub_checker, llm_label="fake", log=lambda _: None)
    assert len(stub_checker.texts) == checks  # everything was already done
    assert len(read_jsonl(out / "results.jsonl")) == 4
