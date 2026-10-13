"""Compile Lean 4 code inside the Lake workspace."""

from __future__ import annotations

import re
import subprocess
import tempfile
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path

_FENCE = re.compile(r"```(?:lean4?)?[ \t]*\n(.*?)```", re.DOTALL)
_SORRY = re.compile(r"declaration uses .sorry.")
_MAX_OUTPUT = 4000


@dataclass(frozen=True)
class CheckResult:
    ok: bool
    has_sorry: bool
    output: str


def extract_code(reply: str) -> str:
    """Take the last fenced block of an LLM reply (or the whole reply) as Lean code.

    Imports are dropped: the checker supplies its own header.
    """
    blocks = _FENCE.findall(reply)
    code = blocks[-1] if blocks else reply
    lines = [line for line in code.splitlines() if not line.startswith("import ")]
    return "\n".join(lines).strip()


class LeanChecker:
    def __init__(
        self, workspace: Path, timeout: float = 600, imports: Sequence[str] = ("Mathlib",)
    ) -> None:
        self.workspace = workspace
        self.header = "".join(f"import {module}\n" for module in imports)
        self.timeout = timeout

    def check(self, code: str) -> CheckResult:
        """Compile ``code`` (without imports) and report the compiler's verdict."""
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "Candidate.lean"
            path.write_text(self.header + "\n" + code + "\n")
            try:
                proc = subprocess.run(
                    ["lake", "env", "lean", str(path)],
                    cwd=self.workspace,
                    capture_output=True,
                    text=True,
                    timeout=self.timeout,
                )
            except subprocess.TimeoutExpired:
                return CheckResult(False, False, f"Lean timed out after {self.timeout:g}s")
        output = (proc.stdout + proc.stderr).replace(f"{path}:", "line ").strip()
        return CheckResult(
            ok=proc.returncode == 0,
            has_sorry=bool(_SORRY.search(output)),
            output=output[:_MAX_OUTPUT],
        )
