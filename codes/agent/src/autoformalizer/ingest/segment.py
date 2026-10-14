"""Splitting a LaTeX document into units (theorem-like environments)."""

from __future__ import annotations

import re
from pathlib import Path

from pydantic import BaseModel, Field

from autoformalizer.ingest.resolve import FILE_MARK, resolve, split_preamble

# Prefixes of environment names or \newtheorem titles (English and Portuguese).
# Order matters: "exer" before "ex", "def" is the only "d".
_KIND_PREFIXES: tuple[tuple[str, tuple[str, ...]], ...] = (
    ("definition", ("def", "dfn")),
    ("theorem", ("thm", "theo", "teo")),
    ("lemma", ("lem",)),
    ("proposition", ("prop",)),
    ("corollary", ("cor",)),
    ("conjecture", ("conj",)),
    ("claim", ("claim", "afirm")),
    ("fact", ("fact", "fato")),
    ("axiom", ("ax",)),
    ("assumption", ("assum", "hyp", "hip")),
    ("remark", ("rem", "obs")),
    ("exercise", ("exer",)),
    ("example", ("ex",)),
    ("notation", ("not",)),
    ("question", ("ques", "pergunta")),
    ("problem", ("prob",)),
)
DEFAULT_ENVS = (  # noqa: SIM905
    "theorem thm lemma lem proposition prop corollary cor definition defn def dfn "
    "remark rem example ex conjecture claim notation fact axiom assumption hypothesis "
    "exercise problem observation question teorema lema proposicao corolario definicao "
    "observacao exemplo"
).split()
SKIPPED_KINDS = frozenset({"remark", "example", "exercise", "notation", "question", "problem"})

_NEWTHEOREM = re.compile(r"\\newtheorem\*?\{([^}]+)\}(?:\[[^\]]*\])?\{([^}]*)\}")
_DECLARETHEOREM = re.compile(r"\\declaretheorem(?:\[([^\]]*)\])?\{([^}]+)\}")
_MACRO_LINE = re.compile(
    r"^\s*\\(newcommand|renewcommand|providecommand|DeclareMathOperator|def|let"
    r"|DeclarePairedDelimiter)\b.*$",
    re.MULTILINE,
)
_BEGIN = re.compile(r"\\begin\{([A-Za-z]+\*?)\}")
_LABEL = re.compile(r"\\label\{([^}]*)\}")
_REF = re.compile(r"\\(?:[cC]ref|autoref|eqref|nameref|vref|ref)\*?\{([^}]*)\}")
_HEADING = re.compile(r"\\(chapter|section|subsection)\*?(?:\[[^\]]*\])?\{")
_TITLE = re.compile(r"\\title(?:\[[^\]]*\])?\{")
_LEVELS = ("chapter", "section", "subsection")
_FILE_MARK = re.compile(re.escape(FILE_MARK) + r"\{([^}]*)\}")


class Unit(BaseModel):
    id: str
    kind: str
    env: str
    label: str | None = None
    title: str | None = None
    body: str
    proof: str | None = None
    section: list[str] = Field(default_factory=list)
    source: str = ""
    prose: str = ""
    """Text between the previous unit and this one."""
    refs: list[str] = Field(default_factory=list)

    @property
    def name(self) -> str:
        return f"{self.kind.capitalize()} {self.label or self.id}"

    @property
    def skipped(self) -> bool:
        return self.kind in SKIPPED_KINDS


class Document(BaseModel):
    source: str
    title: str | None = None
    macros: str = ""
    units: list[Unit] = Field(default_factory=list)


def classify(env: str, title: str | None = None) -> str:
    for text in (title, env):
        if not text:
            continue
        low = _deaccent(text.lower().rstrip("*"))
        for kind, prefixes in _KIND_PREFIXES:
            if low.startswith(prefixes):
                return kind
    return "other"


_ACCENTS = str.maketrans("áàâãéêíóôõúçÁÀÂÃÉÊÍÓÔÕÚÇ", "aaaaeeiooouc" + "AAAAEEIOOOUC")


def _deaccent(text: str) -> str:
    return text.translate(_ACCENTS)


def theorem_envs(preamble: str) -> dict[str, str]:
    """Environment name to unit kind, for defaults plus ``\\newtheorem`` declarations."""
    envs = {name: classify(name) for name in DEFAULT_ENVS}
    for name, title in _NEWTHEOREM.findall(preamble):
        envs[name.strip()] = classify(name.strip(), title)
    for options, name in _DECLARETHEOREM.findall(preamble):
        m = re.search(r"name\s*=\s*\{?([^,}]+)", options or "")
        envs[name.strip()] = classify(name.strip(), m.group(1) if m else None)
    return envs


def macros(preamble: str) -> str:
    return "\n".join(m.group(0).strip() for m in _MACRO_LINE.finditer(preamble))


def read_group(text: str, i: int, open_: str = "{", close: str = "}") -> tuple[str, int]:
    """Read a balanced group starting at ``text[i] == open_``; return (inside, end index)."""
    assert text[i] == open_
    depth = 0
    for j in range(i, len(text)):
        c = text[j]
        if c == open_ and (j == 0 or text[j - 1] != "\\"):
            depth += 1
        elif c == close and text[j - 1] != "\\":
            depth -= 1
            if depth == 0:
                return text[i + 1 : j], j + 1
    return text[i + 1 :], len(text)


def find_end(text: str, env: str, start: int) -> tuple[int, int]:
    """Span ``(end_begin, end_end)`` of the ``\\end{env}`` matching a begin before ``start``."""
    begin, end = f"\\begin{{{env}}}", f"\\end{{{env}}}"
    depth, i = 1, start
    while True:
        nb, ne = text.find(begin, i), text.find(end, i)
        if ne == -1:
            return len(text), len(text)
        if nb != -1 and nb < ne:
            depth, i = depth + 1, nb + len(begin)
            continue
        depth -= 1
        if depth == 0:
            return ne, ne + len(end)
        i = ne + len(end)


def segment_text(text: str, source: str = "<snippet>") -> Document:
    preamble, body = split_preamble(text)
    envs = theorem_envs(preamble + body)
    headings = _headings(body)
    marks = [(m.start(), m.group(1)) for m in _FILE_MARK.finditer(body)]

    units: list[Unit] = []
    pos = 0
    for m in _BEGIN.finditer(body):
        env = m.group(1)
        if m.start() < pos or env not in envs:
            continue
        i = m.end()
        title = None
        rest = body[i:].lstrip()
        if rest.startswith("["):
            j = i + (len(body[i:]) - len(rest))
            title, i = read_group(body, j, "[", "]")
        end_begin, end_end = find_end(body, env, m.end())
        raw = body[i:end_begin]
        proof, after = _proof_after(body, end_end)
        label = next(iter(_LABEL.findall(raw)), None)
        units.append(
            Unit(
                id=f"u{len(units) + 1:03d}",
                kind=envs[env],
                env=env,
                label=label,
                title=_clean(title) if title else None,
                body=_clean(_LABEL.sub("", raw)),
                proof=_clean(_LABEL.sub("", proof)) if proof is not None else None,
                section=_section_at(headings, m.start()),
                source=_source_at(marks, body, m.start(), source),
                prose=_clean(body[pos : m.start()])[-3000:],
                refs=_refs(raw + (proof or "")),
            )
        )
        pos = after

    if not units and body.strip():
        units.append(
            Unit(id="u001", kind="auto", env="", body=_clean(body), source=source, refs=_refs(body))
        )
    title_m = _TITLE.search(preamble + body)
    doc_title = None
    if title_m:
        doc_title = _clean(read_group(preamble + body, title_m.end() - 1)[0])
    return Document(source=source, title=doc_title, macros=macros(preamble), units=units)


def segment_file(path: Path) -> Document:
    return segment_text(resolve(path), source=path.name)


def _proof_after(body: str, i: int) -> tuple[str | None, int]:
    rest = body[i:]
    stripped = rest.lstrip()
    if not stripped.startswith("\\begin{proof}"):
        return None, i
    start = i + (len(rest) - len(stripped)) + len("\\begin{proof}")
    if body[start:].startswith("["):
        _, start = read_group(body, start, "[", "]")
    end_begin, end_end = find_end(body, "proof", start)
    return body[start:end_begin], end_end


def _clean(text: str) -> str:
    text = _FILE_MARK.sub("", text)
    text = re.sub(r"[ \t]+", " ", text)
    return re.sub(r"\n\s*\n+", "\n\n", text).strip()


def _refs(text: str) -> list[str]:
    out: list[str] = []
    for group in _REF.findall(text):
        for label in group.split(","):
            label = label.strip()
            if label and label not in out:
                out.append(label)
    return out


def _headings(body: str) -> list[tuple[int, int, str]]:
    out = []
    for m in _HEADING.finditer(body):
        title, _ = read_group(body, m.end() - 1)
        out.append((m.start(), _LEVELS.index(m.group(1)), _clean(title)))
    return out


def _section_at(headings: list[tuple[int, int, str]], pos: int) -> list[str]:
    path: list[str | None] = [None, None, None]
    for start, level, title in headings:
        if start > pos:
            break
        path[level] = title
        for lower in range(level + 1, len(path)):
            path[lower] = None
    return [p for p in path if p]


def _source_at(marks: list[tuple[int, str]], body: str, pos: int, default: str) -> str:
    name, since = default, 0
    for start, mark_name in marks:
        if start > pos:
            break
        name, since = mark_name, start
    return f"{name}:{body.count(chr(10), since, pos) + 1}"
