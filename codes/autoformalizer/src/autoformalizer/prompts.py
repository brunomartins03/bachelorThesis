"""Prompt construction and Lean-code extraction.

Prompts are self-contained (task + optional previous attempt and its errors), so stateless backends
such as ``claude -p`` behave exactly like chat APIs.
"""

from __future__ import annotations

import re
from collections.abc import Callable
from dataclasses import dataclass

SYSTEM = """\
You are an expert in Lean 4 and Mathlib who autoformalizes mathematics written in LaTeX.

Rules:
- Answer with exactly one ```lean code block and nothing after it.
- The file already starts with `import Mathlib`; never write `import` lines.
- Use Lean 4 syntax and current Mathlib names (not Lean 3 / mathlib3).
- Be faithful: keep every hypothesis and the exact conclusion; do not weaken or strengthen.
- Prefer existing Mathlib notions over re-defining them.
- Never use `axiom`; give declarations descriptive, unique names.
"""

LEVEL_INSTRUCTIONS = {
    "expression": (
        "Formalize the following standalone mathematical expression. If it is a proposition, "
        "state it as a `theorem` with proof `by sorry`. If it denotes an object (number, set, "
        "function, ...), define it with `def` (or `noncomputable def`). Bind free variables as "
        "explicit arguments with the most natural types."
    ),
    "statement": (
        "Formalize the following statement as a Lean theorem whose proof is `by sorry`. "
        "Only the statement is evaluated."
    ),
    "proof": (
        "Formalize the following statement and prove it in Lean. The result must compile without "
        "`sorry`. Use the informal proof (if given) as a guide."
    ),
    "definition": (
        "Formalize the following definition as Lean declarations (`def`, `structure`, `class`, "
        "`abbrev`, `inductive`, ...) without `sorry`. If Mathlib already has the notion, define "
        "it in terms of the Mathlib notion."
    ),
    "proof_skeleton": (
        "Write a proof skeleton for the Lean theorem below that follows the informal proof: "
        "a sequence of `have` steps, each stated precisely and closed with `by sorry`, after "
        "which the theorem's goal follows from the steps by short tactics (no `sorry` outside "
        "the `have` steps). Keep the theorem's name and statement exactly as given; the code "
        "above it is already in scope. Answer with the theorem (and any auxiliary definitions "
        "it needs) only."
    ),
    "lean_proof": (
        "Complete the following Lean file by replacing every `sorry` with a proof. Keep the "
        "`open`, `universe` and `namespace` lines and every theorem name and statement exactly as "
        "given (a checker compares them with the original). You may add auxiliary lemmas before "
        "the theorem. Answer with the complete file."
    ),
}


@dataclass
class Task:
    """One thing to formalize, at a given level, with whatever context surrounds it."""

    latex: str
    level: str  # "expression" | "statement" | "proof" | "definition"
    kind: str = ""  # LaTeX environment kind, e.g. "lemma"
    title: str | None = None
    proof: str | None = None
    macros: str = ""
    section: str = ""
    informal_context: str = ""
    lean_context: str = ""  # Lean code already in scope (earlier units of the same document)
    name: str = ""  # declaration name to use (required by the Goedel prompt)
    premises: str = ""  # retrieved Mathlib declarations, rendered (E1 S2a)
    dependencies: str = ""  # LaTeX of the entities this one depends on (E1 S3)
    lean_target: str = ""  # Lean theorem whose statement must be kept (E3 proof skeleton)

    @property
    def sorry_allowed(self) -> bool:
        return self.level in ("expression", "statement", "proof_skeleton")


MAX_LEAN_CONTEXT = 30_000
MAX_MACROS = 4_000


def _tail(text: str, limit: int) -> str:
    return text if len(text) <= limit else "-- ... (earlier code omitted)\n" + text[-limit:]


PREMISES_INTRO = (
    "Possibly relevant Mathlib declarations (found by a search; all exist in this Mathlib "
    "version; use them only if they fit):"
)
DEPENDENCIES_INTRO = "The statement refers to these earlier items of the same source:"


def _extra_blocks(task: Task) -> list[str]:
    parts = []
    if task.dependencies.strip():
        parts.append(DEPENDENCIES_INTRO + "\n" + task.dependencies.strip())
    if task.premises.strip():
        parts.append(PREMISES_INTRO + "\n" + task.premises.strip())
    return parts


def task_prompt(task: Task) -> str:
    parts = [LEVEL_INSTRUCTIONS[task.level]]
    if task.lean_context.strip():
        parts.append(
            "The following Lean code, formalized from earlier in the same document, is already in "
            "scope. Reuse its declarations and do not repeat them:\n```lean\n"
            + _tail(task.lean_context.strip(), MAX_LEAN_CONTEXT)
            + "\n```"
        )
    if task.macros.strip():
        parts.append("LaTeX macros used by the document:\n" + task.macros.strip()[:MAX_MACROS])
    if task.section:
        parts.append(f"Section: {task.section}")
    if task.informal_context.strip():
        parts.append("Text preceding the statement:\n" + task.informal_context.strip())
    parts += _extra_blocks(task)
    header = (task.kind or task.level).capitalize() + (f" ({task.title})" if task.title else "")
    parts.append(f"{header}:\n{task.latex.strip()}")
    if task.lean_target.strip():
        parts.append("Lean theorem to prove:\n```lean\n" + task.lean_target.strip() + "\n```")
    if task.proof and task.level in ("proof", "proof_skeleton", "lean_proof"):
        parts.append("Informal proof:\n" + task.proof.strip())
    return "\n\n".join(parts)


def goedel_prompt(task: Task) -> str:
    """Goedel-Formalizer-V2's model-card prompt (sent with no system message).

    The card only covers problem statements; definitions get "definition" in place of "problem
    statement" and "theorem". Dependencies / premises (E1 S2a, S3), if any, go between the
    statement and the final instruction.
    """
    extra = "".join(f"\n\n{b}\n" for b in _extra_blocks(task))
    what, decl = (
        ("definition", "definition")
        if task.level == "definition"
        else ("problem statement", "theorem")
    )
    return (
        f"Please autoformalize the following natural language {what} in Lean 4. "
        f"Use the following {decl} name: {task.name}\n"
        f"The natural language statement is: \n"
        f"{task.latex.strip()}"
        f"{extra}"
        f"Think before you provide the lean statement."
    )


def repair_prompt(
    task: Task, code: str, feedback: str, base: Callable[[Task], str] = task_prompt
) -> str:
    return (
        base(task)
        + "\n\nYour previous attempt was:\n```lean\n"
        + code.strip()
        + "\n```\n\nLean reported:\n"
        + feedback.strip()
        + "\n\nFix the problems and answer with the complete corrected code block."
    )


_BLOCK_RE = re.compile(r"```[ \t]*(\w*)[^\n]*\n(.*?)(?:```|$)", re.S)
_IMPORT_RE = re.compile(r"^\s*import\s+\S.*$\n?", re.M)


def extract_lean(text: str) -> str:
    """The last ``lean`` code block (else the last code block, else the text), minus imports."""
    blocks = _BLOCK_RE.findall(text)
    lean_blocks = [body for lang, body in blocks if lang.lower() in ("lean", "lean4")]
    code = (lean_blocks or [body for _, body in blocks] or [text])[-1]
    return _IMPORT_RE.sub("", code).strip()
