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
    prelude: str
    name: str
    statement: str
    suffix: str = ""

    def stub(self) -> str:
        return f"{self.statement} := by\n  sorry"


def split_target(code: str) -> Target | None:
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
    prelude = re.sub(r"/--(?:(?!-/).)*-/\s*$", "", code[: last.start()], flags=re.S)
    return Target(prelude.rstrip(), last.group(1), statement, suffix)


class Checker(Protocol):
    def check(self, code: str, context: str = "") -> CheckResult: ...


class FixedTargetChecker:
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
    lines = [code[: m.start()].count("\n") + 1 for m in _SORRY_RE.finditer(code)]
    return _SORRY_RE.sub("(extract_goal; sorry)", code), lines


def extracted_goals(result: CheckResult, prefix: str, lines: list[int]) -> list[str | None]:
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
    it = iter(names)

    def repl(m: re.Match[str]) -> str:
        name = next(it, None)
        if name is None:
            return m.group()
        leftover = "(first | assumption | rfl | (intros; assumption) | simp_all)"
        return f"(first | (apply {name} <;> {leftover}) | solve_by_elim [{name}])"

    return _SORRY_RE.sub(repl, skeleton)


def split_skeleton(skeleton: str, target: Target) -> tuple[str, str]:
    main = next(
        (m for m in reversed(list(_TARGET_RE.finditer(skeleton))) if m.group(1) == target.name),
        None,
    )
    return (skeleton[: main.start()], skeleton[main.start() :]) if main else ("", skeleton)


_SECTION_RE = re.compile(r"(?m)^[ \t]*section[ \t]+(\S+)[ \t]*$")
_SCOPE_LINE_RE = re.compile(r"(?m)^[ \t]*(namespace|end)[ \t]+(\S+)[ \t]*(?:\n|$)")


def strip_namespaces(code: str) -> str:
    sections = set(_SECTION_RE.findall(code))
    return _SCOPE_LINE_RE.sub(
        lambda m: m.group() if m.group(1) == "end" and m.group(2) in sections else "", code
    )


def isolate_goal(code: str, k: int) -> str:
    return f"namespace Goal_{k}\n\n{strip_namespaces(code).strip()}\n\nend Goal_{k}"


def assemble(skeleton: str, target: Target, solved: list[str | None], prefix: str) -> str:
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
