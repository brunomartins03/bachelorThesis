"""Source-native proof decomposition (plan §2.3): ``have``-skeleton, then each ``sorry`` alone.

1. The statement phase's code is split into a prelude (auxiliary definitions) and the target
   theorem (:func:`split_target`). The model writes a skeleton of ``have ... := by sorry`` steps
   that follows the informal proof; :class:`FixedTargetChecker` rejects attempts that change the
   target's statement.
2. Each ``sorry`` of the skeleton becomes a standalone theorem via Mathlib's ``extract_goal``
   (:func:`mark_goals`, :func:`extracted_goals`), proved on its own.
3. :func:`assemble` puts the proven goals before the skeleton and closes each ``sorry`` with its
   goal; the result is compiled with ``#print axioms`` (:func:`axioms`).
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Protocol

from autoformalizer.lean import CheckResult, Diagnostic

STANDARD_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}

_TARGET_RE = re.compile(r"(?m)^(?:@\[[^\]]*\]\s*)?(?:theorem|lemma)\s+([^\s(:{\[]+)")
_SORRY_END_RE = re.compile(r":=\s*(?:by\s+)?sorry\s*$")
_SORRY_RE = re.compile(r"\bsorry\b")
_EXTRACTED_RE = re.compile(r"^theorem\s+(\S+)(.*):=\s*sorry\s*$", re.S)
_AXIOMS_RE = re.compile(r"depends on axioms: \[([^\]]*)\]")


def _norm(text: str) -> str:
    return " ".join(text.split())


@dataclass(frozen=True)
class Target:
    prelude: str  # code before the target theorem (auxiliary definitions)
    name: str
    statement: str  # "theorem name binders : type" (no ":= ...")

    def stub(self) -> str:
        return f"{self.statement} := by\n  sorry"


def split_target(code: str) -> Target | None:
    """The last theorem of ``code`` if it is a ``sorry`` stub, else None."""
    matches = list(_TARGET_RE.finditer(code))
    if not matches:
        return None
    last = matches[-1]
    tail = code[last.start() :].rstrip()
    end = _SORRY_END_RE.search(tail)
    if end is None:
        return None
    statement = tail[: end.start()].rstrip()
    return Target(code[: last.start()].rstrip(), last.group(1), statement)


class Checker(Protocol):
    def check(self, code: str, context: str = "") -> CheckResult: ...


class FixedTargetChecker:
    """A checker that first requires ``statement`` verbatim (up to whitespace) in the code, and
    optionally at least one ``have`` step."""

    def __init__(self, inner: Checker, statement: str, need_have: bool = False) -> None:
        self.inner = inner
        self.statement = statement
        self.need_have = need_have

    def check(self, code: str, context: str = "") -> CheckResult:
        if _norm(self.statement) not in _norm(code):
            return CheckResult(
                [
                    Diagnostic(
                        "error",
                        1,
                        0,
                        "The theorem statement was changed. Keep it exactly:\n" + self.statement,
                    )
                ]
            )
        if self.need_have and not re.search(r"\bhave\b", code):
            return CheckResult(
                [Diagnostic("error", 1, 0, "Write the proof as a sequence of `have` steps.")]
            )
        return self.inner.check(code, context)


def mark_goals(code: str) -> tuple[str, int]:
    """Every ``sorry`` replaced by ``(extract_goal; sorry)``, and how many there were."""
    return _SORRY_RE.subn("(extract_goal; sorry)", code)


def extracted_goals(result: CheckResult, prefix: str) -> list[str]:
    """The ``extract_goal`` theorems in line order, renamed ``{prefix}_goal_{k}``, as stubs."""
    goals = []
    infos = sorted(
        (d for d in result.diagnostics if d.severity == "information"), key=lambda d: d.line
    )
    for d in infos:
        m = _EXTRACTED_RE.match(d.message.strip())
        if m:
            goals.append(f"theorem {prefix}_goal_{len(goals) + 1}{m.group(2)}:= by\n  sorry")
    return goals


def close_goals(skeleton: str, names: list[str | None]) -> str:
    """``skeleton`` with its k-th ``sorry`` closed by the proven goal ``names[k]`` (None: kept)."""
    it = iter(names)

    def repl(m: re.Match[str]) -> str:
        name = next(it, None)
        if name is None:
            return m.group()
        return f"(first | (apply {name} <;> assumption) | solve_by_elim [{name}])"

    return _SORRY_RE.sub(repl, skeleton)


def assemble(skeleton: str, target: Target, solved: list[str | None], prefix: str) -> str:
    """Code above the target in the skeleton, then the solved goals' code, then the target with
    its ``sorry``s closed, then ``#print axioms``."""
    start = list(_TARGET_RE.finditer(skeleton))
    main = next((m for m in reversed(start) if m.group(1) == target.name), None)
    head, body = (skeleton[: main.start()], skeleton[main.start() :]) if main else ("", skeleton)
    names = [f"{prefix}_goal_{k}" if code else None for k, code in enumerate(solved, 1)]
    goals = "\n\n".join(code.strip() for code in solved if code)
    parts = [head.strip(), goals, close_goals(body, names).strip(), f"#print axioms {target.name}"]
    return "\n\n".join(p for p in parts if p)


def axioms(result: CheckResult) -> list[str] | None:
    for d in result.diagnostics:
        m = _AXIOMS_RE.search(d.message)
        if m:
            return [a.strip() for a in m.group(1).split(",") if a.strip()]
    return None


def error_class(result: CheckResult) -> str | None:
    """Plan §8.5: ``timeout`` | ``syntactic`` | ``unsolved_goals`` | ``semantic_type`` | None."""
    if result.timed_out:
        return "timeout"
    messages = [d.message for d in result.errors]
    if not messages:
        return None
    if any(re.search(r"unexpected token|^expected |unexpected end", m) for m in messages):
        return "syntactic"
    if all(m.startswith("unsolved goals") for m in messages):
        return "unsolved_goals"
    return "semantic_type"
