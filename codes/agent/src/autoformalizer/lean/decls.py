"""Light-weight, regex-level views of Lean declarations (no Lean needed)."""

from __future__ import annotations

import re

_DECL = re.compile(
    r"^[ \t]*(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable)\s+)*"
    r"(theorem|lemma|def|abbrev|instance|structure|class|inductive|example)\b[ \t]*"
    r"([^\s(:{\[⦃]*)",
    re.MULTILINE,
)
_TRAILING_DOC = re.compile(r"/--(?:(?!-/).)*-/\s*$", re.DOTALL)
_LEADING_DOC = re.compile(r"^\s*/--(?:(?!-/).)*-/", re.DOTALL)


_PROOF_KINDS = frozenset({"theorem", "lemma", "example"})


def _blocks(code: str) -> tuple[str, list[tuple[str, str]]]:
    """``(preamble, [(name, block), ...])``.

    A block runs to the next declaration; a docstring belongs to the block it precedes.
    """
    matches = list(_DECL.finditer(code))
    if not matches:
        return code, []
    cuts = [m.start() for m in matches]
    for i, cut in enumerate(cuts):
        doc = _TRAILING_DOC.search(code, 0 if i == 0 else cuts[i - 1], cut)
        if doc:
            cuts[i] = doc.start()
    ends = [*cuts[1:], len(code)]
    blocks = [(m.group(2), code[cut:end]) for m, cut, end in zip(matches, cuts, ends, strict=True)]
    return code[: cuts[0]], blocks


def _kinded_blocks(code: str) -> tuple[str, list[tuple[str, str]]]:
    """Like :func:`_blocks` but with the declaration keyword instead of the name."""
    preamble, blocks = _blocks(code)
    kinds = [m.group(1) for m in _DECL.finditer(code)]
    return preamble, [(kind, block) for kind, (_, block) in zip(kinds, blocks, strict=True)]


def declared_names(code: str) -> set[str]:
    return {name for name, _ in _blocks(code)[1] if name}


def drop_redeclared(code: str, names: set[str]) -> str:
    """``code`` without the declarations whose name is in ``names`` (with their docstrings)."""
    preamble, blocks = _blocks(code)
    kept = [block for name, block in blocks if not (name and name in names)]
    return (preamble + "".join(kept)).strip()


def statements(code: str) -> list[str]:
    """Each declaration's header up to its first ``:=``, whitespace-normalized."""
    headers = (_LEADING_DOC.sub("", block).split(":=", 1)[0] for _, block in _blocks(code)[1])
    return [" ".join(h.split()) for h in headers]


def sorry_proofs(code: str) -> str:
    """``code`` with every theorem/lemma/example proof replaced by ``by sorry``.

    A proof runs from the first ``:=`` to the first later line that starts in
    column 0; such lines (``end Foo``, ``open X``, ...) are kept.
    """
    preamble, blocks = _kinded_blocks(code)
    out = [preamble]
    for kind, block in blocks:
        header, sep, proof = _split_proof(block)
        if kind not in _PROOF_KINDS or not sep:
            out.append(block)
            continue
        lines = proof.split("\n")
        rest = next((i for i, line in enumerate(lines) if i and line[:1].strip()), len(lines))
        out.append(f"{header.rstrip()} := by sorry\n" + "\n".join(lines[rest:]))
    return "".join(out).strip()


def _split_proof(block: str) -> tuple[str, str, str]:
    """``block.partition(":=")``, ignoring a ``:=`` inside a leading docstring."""
    doc = _LEADING_DOC.match(block)
    start = doc.end() if doc else 0
    header, sep, proof = block[start:].partition(":=")
    return block[:start] + header, sep, proof
