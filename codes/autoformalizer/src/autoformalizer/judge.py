"""Automatic faithfulness judges (plan §4): CriticLeanGPT and a two-call back-translation judge.

The CriticLean prompt is the template used to train CriticLeanGPT (``m-a-p/CriticLeanInstruct``
@ f395f906). That template is for competition problems ("problem + answer"); here the
Mathematical_Text is the entity's LaTeX statement and the "Prove that the answer is" line is
omitted.
"""

from __future__ import annotations

import json
import re
from typing import Any

from langchain_core.language_models import BaseChatModel
from langchain_core.messages import HumanMessage

CRITIC_TEMPLATE = """\
Role: Lean & Formal Verification Expert

Input:
- Mathematical_Text: A math problem and its answer (no proof).
- Lean4Code: A Lean 4 theorem statement formalizing the problem. Proof is intentionally omitted \
(e.g., sorry).

Goal:
Determine if the Lean theorem statement is an exact and faithful formalization of the \
mathematical problem.
**Do not evaluate or consider the answer or the proof. Your sole task is to verify the \
correctness of the formalization.**

Evaluation Stages (All required):

1. Math Assertion Analysis
   Identify all structurally and semantically relevant components of the mathematical problem, \
including variables, types, quantifiers, constraints, logic structure, conclusion, and so on. The \
analysis should be based on the actual content of the text.

2. Lean Statement Analysis (ignore proof part)
   Extract all structurally and semantically relevant components from the Lean statement, \
including variables, types, conditions, quantifiers, constraints, the final claim, and so on. The \
analysis should reflect the actual content present in the Lean code.

3. Comparative Verification
   Check for exact correspondence between the math and Lean statements; you may refer to aspects \
like:
   - Semantic alignment, logic structure, and quantifier correctness.
   - Preservation of constraints and boundary assumptions.
   - Accurate typing and use of variables.
   - Syntactic validity and proper Lean usage (free from errors).
   - Use of symbols and constructs without semantic drift.
   - No missing elements, no unjustified additions, and no automatic corrections or completions.

4. Final Judgement
   Based solely on the above analysis, judge whether the Lean statement is a correct and exact \
formalization of the mathematical problem.

5. Accuracy Confirmation
   If correct: clearly confirm why all elements match.
   If incorrect: list all mismatches and explain how each one affects correctness.

Note: While the analysis may be broad and open to interpreting all relevant features, the final \
judgment must be based only on what is explicitly and formally expressed in the Lean statement.
**Do not consider or assess any part of the proof. Your judgment should be entirely about the \
accuracy of the statement formalization.**

Output Format:
Return exactly one JSON object:
```json
{{
    "reasons": "Your detailed CoT analysis:
1. Math Assertion Analysis: [...]
2. Lean Statement Analysis (Proof Ignored): [...]
3. Comparative Verification: [...]
4. Conclusion: [...]
5. Accuracy Confirmation: [...match confirmation or list of discrepancies...]",
    "is_assistant_correct": "[Correct/Incorrect]"
}}
```

Input Data:
— Start of Mathematical_Text —
{math}
— End of Mathematical_Text —
— Start of Lean4Code —
import Mathlib

{lean}
— End of Lean4Code —"""

INFORMALIZE = (
    "Translate this Lean 4 declaration into precise mathematical English. Do not add or remove "
    "hypotheses. Lean:\n```lean\n{lean}\n```"
)

COMPARE = (
    "Statement A (original LaTeX):\n{latex}\n\nStatement B (from Lean):\n{english}\n\n"
    "Are A and B mathematically equivalent (same objects, same hypotheses, same conclusion, same "
    'quantifiers)? Answer JSON: {{"equivalent": true|false, "issue": "<missing hypothesis | '
    'extra hypothesis | weaker conclusion | wrong object | other>"}}'
)

_VERDICT_RE = re.compile(r'"is_assistant_correct"\s*:\s*"\[?(Correct|Incorrect)\]?"', re.I)
_EQUIV_RE = re.compile(r'\{[^{}]*"equivalent"[^{}]*\}', re.S)


def critic_prompt(latex: str, lean: str) -> str:
    return CRITIC_TEMPLATE.format(math=latex.strip(), lean=lean.strip())


def parse_critic(text: str) -> bool | None:
    """The last verdict in the answer (after any thinking); None if there is none."""
    verdicts = _VERDICT_RE.findall(text)
    return verdicts[-1].lower() == "correct" if verdicts else None


def parse_equivalence(text: str) -> dict[str, Any] | None:
    """The last ``{"equivalent": ..., "issue": ...}`` object in the answer; None if unparsable."""
    for blob in reversed(_EQUIV_RE.findall(text)):
        try:
            obj = json.loads(blob)
        except json.JSONDecodeError:
            continue
        if isinstance(obj.get("equivalent"), bool):
            return {"equivalent": obj["equivalent"], "issue": obj.get("issue")}
    return None


def critic(llm: BaseChatModel, latex: str, lean: str) -> dict[str, Any]:
    message = llm.invoke([HumanMessage(critic_prompt(latex, lean))])
    return {
        "critic_ok": parse_critic(message.text),
        "critic_raw": message.text,
        "critic_usage": dict(getattr(message, "usage_metadata", None) or {}),
    }


def back_translate(llm: BaseChatModel, latex: str, lean: str) -> dict[str, Any]:
    english = llm.invoke([HumanMessage(INFORMALIZE.format(lean=lean.strip()))])
    verdict = llm.invoke(
        [HumanMessage(COMPARE.format(latex=latex.strip(), english=english.text.strip()))]
    )
    parsed = parse_equivalence(verdict.text)
    return {
        "backtrans_ok": parsed["equivalent"] if parsed else None,
        "backtrans_issue": parsed["issue"] if parsed else None,
        "backtrans_english": english.text,
        "backtrans_raw": verdict.text,
        "backtrans_usage": [
            dict(getattr(m, "usage_metadata", None) or {}) for m in (english, verdict)
        ],
    }
