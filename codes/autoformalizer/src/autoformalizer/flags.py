from __future__ import annotations

import re

from autoformalizer.skeleton import STANDARD_AXIOMS, Checker, Target, axioms

TRIVIAL_TACTICS = ("simp", "aesop", "decide", "norm_num", "omega", "exact?")
VACUOUS_TACTICS = ("simp_all", "aesop", "omega", "linarith")

_DECL_NAME_RE = re.compile(
    r"(?m)^[ \t]*(?:@\[[^\]]*\]\s*)?(?:(?:noncomputable|private|protected|partial)\s+)*"
    r"(?:def|theorem|lemma|abbrev|structure|class|inductive|instance)\s+([^\s(:{\[]+)"
)


def closes(lean: Checker, target: Target, tactic: str, context: str = "") -> bool:
    proof = tactic.replace("; ", "\n  ")
    parts = [target.prelude, f"{target.statement} := by\n  {proof}"]
    parts += [f"#print axioms {target.name}", target.suffix]
    result = lean.check("\n\n".join(p for p in parts if p), context)
    ax = axioms(result)
    return result.compiles and ax is not None and "sorryAx" not in ax


def first_closing(
    lean: Checker, target: Target, tactics: tuple[str, ...], context: str = ""
) -> str | None:
    return next((t for t in tactics if closes(lean, target, t, context)), None)


def trivial_tactic(lean: Checker, target: Target, context: str = "") -> str | None:
    return first_closing(lean, target, TRIVIAL_TACTICS, context)


def vacuous_tactic(lean: Checker, target: Target, context: str = "") -> str | None:
    tactics = tuple(f"exfalso; {t}" for t in VACUOUS_TACTICS)
    return first_closing(lean, target, tactics, context)


def axiom_flag(ax: list[str] | None) -> bool:
    return ax is None or not set(ax) <= STANDARD_AXIOMS


def declared_names(code: str) -> list[str]:
    return [m.group(1).split(".")[-1] for m in _DECL_NAME_RE.finditer(code)]


def dep_ref_rate(code: str, dep_codes: list[str]) -> float | None:
    if not dep_codes:
        return None
    used = sum(
        any(re.search(rf"(?<![\w.']){re.escape(n)}(?![\w'])", code) for n in declared_names(d))
        for d in dep_codes
    )
    return used / len(dep_codes)
