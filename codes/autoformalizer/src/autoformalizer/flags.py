"""Mechanical faithfulness flags (plan §4.3): checks that need Lean or a regex, no judge.

* ``trivial_flag``: the statement closes with one of :data:`TRIVIAL_TACTICS` alone (possibly a
  weakened or trivialized statement).
* ``vacuous_flag``: ``exfalso`` and one of :data:`VACUOUS_TACTICS` closes it, i.e. the hypotheses
  before the colon are contradictory. Hypotheses after the colon are not introduced: for a goal
  ``¬ P`` that would make proving the conclusion look like vacuity. The plan's ``simp_all`` /
  ``aesop`` miss arithmetic contradictions (``n < 3``, ``5 < n``), so ``omega`` and ``linarith``
  are tried after them; the tactic is recorded, so the plan-only flag stays reportable.
* ``axiom_flag``: a proof whose ``#print axioms`` is missing or not only the standard axioms.
* ``dep_ref_rate``: the fraction of an entity's dependencies whose declared Lean names appear in
  its code.

Each tactic runs under Lean's default ``maxHeartbeats`` (deterministic, in place of the plan's
20 s wall-clock limit). A tactic counts only if the proof compiles and the target's axioms
lack ``sorryAx``: ``exact?`` may otherwise "prove" a statement with an earlier result that is a
``sorry`` stub. (Not ``uses_sorry``: a ``sorry`` helper lemma the proof does not use is fine.)
"""

from __future__ import annotations

import re

from autoformalizer.skeleton import STANDARD_AXIOMS, Checker, Target, axioms

TRIVIAL_TACTICS = ("simp", "aesop", "decide", "norm_num", "omega", "exact?")
VACUOUS_TACTICS = ("simp_all", "aesop", "omega", "linarith")  # plan §4.3: the first two

_DECL_NAME_RE = re.compile(
    r"(?m)^[ \t]*(?:@\[[^\]]*\]\s*)?(?:(?:noncomputable|private|protected|partial)\s+)*"
    r"(?:def|theorem|lemma|abbrev|structure|class|inductive|instance)\s+([^\s(:{\[]+)"
)


def closes(lean: Checker, target: Target, tactic: str, context: str = "") -> bool:
    """Whether ``tactic`` alone proves ``target`` (no ``sorry``, no ``sorryAx``)."""
    proof = tactic.replace("; ", "\n  ")
    parts = [target.prelude, f"{target.statement} := by\n  {proof}"]
    parts += [f"#print axioms {target.name}", target.suffix]
    result = lean.check("\n\n".join(p for p in parts if p), context)
    ax = axioms(result)
    return result.compiles and ax is not None and "sorryAx" not in ax


def first_closing(
    lean: Checker, target: Target, tactics: tuple[str, ...], context: str = ""
) -> str | None:
    """The first of ``tactics`` that proves ``target``, else None."""
    return next((t for t in tactics if closes(lean, target, t, context)), None)


def trivial_tactic(lean: Checker, target: Target, context: str = "") -> str | None:
    return first_closing(lean, target, TRIVIAL_TACTICS, context)


def vacuous_tactic(lean: Checker, target: Target, context: str = "") -> str | None:
    tactics = tuple(f"exfalso; {t}" for t in VACUOUS_TACTICS)
    return first_closing(lean, target, tactics, context)


def axiom_flag(ax: list[str] | None) -> bool:
    return ax is None or not set(ax) <= STANDARD_AXIOMS


def declared_names(code: str) -> list[str]:
    """Names declared in ``code``, last dotted component only (namespaces are not tracked)."""
    return [m.group(1).split(".")[-1] for m in _DECL_NAME_RE.finditer(code)]


def dep_ref_rate(code: str, dep_codes: list[str]) -> float | None:
    """Fraction of ``dep_codes`` with at least one declared name occurring in ``code``."""
    if not dep_codes:
        return None
    used = sum(
        any(re.search(rf"(?<![\w.']){re.escape(n)}(?![\w'])", code) for n in declared_names(d))
        for d in dep_codes
    )
    return used / len(dep_codes)
