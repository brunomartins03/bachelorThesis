"""Source-native proof decomposition (plan §2.3): ``have``-skeleton, then each ``sorry`` alone.

1. The statement phase's code is split into a prelude (auxiliary definitions) and the target
   theorem (:func:`split_target`). The model writes a skeleton of ``have ... := by sorry`` steps
   that follows the informal proof; :class:`FixedTargetChecker` rejects attempts that change the
   target's statement.
2. Each ``sorry`` of the skeleton becomes a standalone theorem via Mathlib's ``extract_goal``
   (:func:`mark_goals`, :func:`extracted_goals`), proved on its own. A goal ``extract_goal``
   cannot print (e.g. it hits the heartbeat limit) stays an open ``sorry``.
3. :func:`assemble` puts the proven goals before the skeleton and closes each ``sorry`` with its
   goal; the result is compiled with ``#print axioms`` (:func:`axioms`). Skeleton and goals were
   checked inside the ambient namespace, which the model often re-opens or closes in its answer,
   so their ``namespace X`` / ``end X`` lines are dropped (:func:`strip_namespaces`); each goal
   is wrapped in its own ``namespace Goal_k``, so helper lemmas of different goals cannot clash
   and the skeleton refers to ``Goal_k.<name>``.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Protocol

from autoformalizer.lean import CheckResult, Diagnostic

STANDARD_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}

_TARGET_RE = re.compile(r"(?m)^(?:@\[[^\]]*\]\s*)?(?:theorem|lemma)\s+([^\s(:{\[]+)")
_SORRY_END_RE = re.compile(r":=\s*(?:by\s+)?sorry\s*$")
_END_LINES_RE = re.compile(r"(?:\n[ \t]*end(?:[ \t]+\S+)?[ \t]*)+\s*$")
_SORRY_RE = re.compile(r"\bsorry\b")
_EXTRACTED_RE = re.compile(r"^theorem\s+(\S+)(.*):=\s*sorry\s*$", re.S)
_AXIOMS_RE = re.compile(r"depends on axioms: \[([^\]]*)\]")


def _norm(text: str) -> str:
    return " ".join(text.split())


@dataclass(frozen=True)
class Target:
    prelude: str  # code before the target theorem (auxiliary definitions, ``namespace``)
    name: str
    statement: str  # "theorem name binders : type" (no ":= ...")
    suffix: str = ""  # ``end`` lines after the theorem (the prelude's namespaces/sections)

    def stub(self) -> str:
        return f"{self.statement} := by\n  sorry"


def split_target(code: str) -> Target | None:
    """The last theorem of ``code`` if it is a ``sorry`` stub (possibly followed by ``end``
    lines), else None."""
    matches = list(_TARGET_RE.finditer(code))
    if not matches:
        return None
    last = matches[-1]
    tail = code[last.start() :].rstrip()
    ends = _END_LINES_RE.search(tail)
    suffix = ends.group().strip() if ends else ""
    tail = tail[: ends.start()] if ends else tail
    end = _SORRY_END_RE.search(tail)
    if end is None:
        return None
    statement = tail[: end.start()].rstrip()
    prelude = re.sub(
        r"/--(?:(?!-/).)*-/\s*$", "", code[: last.start()], flags=re.S
    )  # its docstring
    return Target(prelude.rstrip(), last.group(1), statement, suffix)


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


def mark_goals(code: str) -> tuple[str, list[int]]:
    """Every ``sorry`` replaced by ``(extract_goal; sorry)``, and the (1-based) line of each."""
    lines = [code[: m.start()].count("\n") + 1 for m in _SORRY_RE.finditer(code)]
    return _SORRY_RE.sub("(extract_goal; sorry)", code), lines


def extracted_goals(result: CheckResult, prefix: str, lines: list[int]) -> list[str | None]:
    """For the k-th ``sorry`` (at ``lines[k]``), its ``extract_goal`` theorem renamed
    ``{prefix}_goal_{k+1}`` as a stub, or None if Lean printed none for it."""
    by_line: dict[int, list[str]] = {}
    for d in sorted(result.diagnostics, key=lambda d: (d.line, d.column)):
        m = _EXTRACTED_RE.match(d.message.strip()) if d.severity == "information" else None
        if m:
            by_line.setdefault(d.line, []).append(m.group(2))
    goals: list[str | None] = []
    for k, line in enumerate(lines, 1):
        pending = by_line.get(line, [])
        goals.append(
            f"theorem {prefix}_goal_{k}{pending.pop(0)}:= by\n  sorry" if pending else None
        )
    return goals


def close_goals(skeleton: str, names: list[str | None]) -> str:
    """``skeleton`` with its k-th ``sorry`` closed by the proven goal ``names[k]`` (None: kept)."""
    it = iter(names)

    def repl(m: re.Match[str]) -> str:
        name = next(it, None)
        if name is None:
            return m.group()
        leftover = "(first | assumption | rfl | (intros; assumption) | simp_all)"
        return f"(first | (apply {name} <;> {leftover}) | solve_by_elim [{name}])"

    return _SORRY_RE.sub(repl, skeleton)


def split_skeleton(skeleton: str, target: Target) -> tuple[str, str]:
    """(auxiliary code the model put above the target, the target theorem with its proof)."""
    main = next(
        (m for m in reversed(list(_TARGET_RE.finditer(skeleton))) if m.group(1) == target.name),
        None,
    )
    return (skeleton[: main.start()], skeleton[main.start() :]) if main else ("", skeleton)


_SECTION_RE = re.compile(r"(?m)^[ \t]*section[ \t]+(\S+)[ \t]*$")
_SCOPE_LINE_RE = re.compile(r"(?m)^[ \t]*(namespace|end)[ \t]+(\S+)[ \t]*(?:\n|$)")


def strip_namespaces(code: str) -> str:
    """``code`` without ``namespace X`` and ``end X`` lines (``end`` of a named section kept)."""
    sections = set(_SECTION_RE.findall(code))
    return _SCOPE_LINE_RE.sub(
        lambda m: m.group() if m.group(1) == "end" and m.group(2) in sections else "", code
    )


def isolate_goal(code: str, k: int) -> str:
    """``code`` without its namespace lines, inside ``namespace Goal_k``."""
    return f"namespace Goal_{k}\n\n{strip_namespaces(code).strip()}\n\nend Goal_{k}"


def assemble(skeleton: str, target: Target, solved: list[str | None], prefix: str) -> str:
    """Code above the target in the skeleton, then the solved goals' code (isolated, see
    :func:`isolate_goal`), then the target with its ``sorry``s closed, then ``#print axioms``."""
    head, body = split_skeleton(strip_namespaces(skeleton), target)
    names = [f"Goal_{k}.{prefix}_goal_{k}" if code else None for k, code in enumerate(solved, 1)]
    goals = "\n\n".join(isolate_goal(code, k) for k, code in enumerate(solved, 1) if code)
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
