"""Split LaTeX documents (from a single fragment to a multi-file thesis) into formalizable units.

This is a pragmatic scanner, not a TeX engine: it inlines ``\\input``/``\\include``/``\\subfile``,
drops comments, collects macro definitions (handed to the LLM as context instead of being
expanded), and extracts definition- and theorem-like environments with the proof that follows
them, the section they live in, and the prose right before them.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

# Canonical kinds, recognised from the environment name or from \newtheorem's printed name.
KIND_KEYWORDS = {
    "definition": ("definition", "defn", "dfn", "def"),
    "theorem": ("theorem", "thm"),
    "lemma": ("lemma", "lem"),
    "proposition": ("proposition", "prop"),
    "corollary": ("corollary", "cor"),
    "claim": ("claim",),
    "conjecture": ("conjecture", "conj"),
    "fact": ("fact",),
    "observation": ("observation",),
}
THEOREM_LIKE = {
    "theorem",
    "lemma",
    "proposition",
    "corollary",
    "claim",
    "conjecture",
    "fact",
    "observation",
}
MACRO_COMMANDS = (
    "newcommand",
    "renewcommand",
    "providecommand",
    "DeclareMathOperator",
    "def",
    "let",
    "newenvironment",
    "DeclarePairedDelimiter",
)
SECTION_LEVELS = ("part", "chapter", "section", "subsection", "subsubsection")
CONTEXT_CHARS = 1500

_INCLUDE_RE = re.compile(r"\\(?:input|include|subfile)\s*\{([^}]+)\}")
_COMMENT_RE = re.compile(r"(?<!\\)%.*")
_COMMENT_ENV_RE = re.compile(r"\\begin\{comment\}.*?\\end\{comment\}", re.S)
_TOKEN_RE = re.compile(
    r"\\(?P<sec>part|chapter|section|subsection|subsubsection)\*?\s*(?:\[[^\]]*\])?\s*\{"
    r"|\\begin\{(?P<env>[^}]+)\}"
)
_LABEL_RE = re.compile(r"\\label\{([^}]+)\}")


@dataclass
class Unit:
    id: str
    kind: str
    latex: str
    title: str | None = None
    label: str | None = None
    proof: str | None = None
    section: str = ""
    context: str = ""
    start: int = 0  # offset of the environment in ``Document.body`` (LaTeX sources)

    @property
    def theorem_like(self) -> bool:
        return self.kind in THEOREM_LIKE


@dataclass
class Document:
    name: str
    macros: str
    units: list[Unit] = field(default_factory=list)
    body: str = ""  # comment-free text between \begin{document} and \end{document}


def strip_comments(text: str) -> str:
    text = _COMMENT_ENV_RE.sub("", text)
    return "\n".join(_COMMENT_RE.sub("", line) for line in text.splitlines())


def read_tex(path: Path, root: Path | None = None, _seen: frozenset[Path] = frozenset()) -> str:
    """Read ``path`` with comments removed and included files inlined (relative to ``root``)."""
    path = path.resolve()
    root = root or path.parent
    if path in _seen:
        return ""
    text = strip_comments(path.read_text(errors="replace"))

    def inline(match: re.Match[str]) -> str:
        name = match.group(1).strip()
        candidates = [
            root / name,
            root / f"{name}.tex",
            path.parent / name,
            path.parent / f"{name}.tex",
        ]
        for candidate in candidates:
            if candidate.is_file():
                return read_tex(candidate, root, _seen | {path})
        return ""  # missing file: drop the include rather than fail

    return _INCLUDE_RE.sub(inline, text)


def _group_end(text: str, i: int) -> int:
    """Index just past the balanced ``{...}`` or ``[...]`` group starting at ``text[i]``."""
    opener = text[i]
    closer = "}" if opener == "{" else "]"
    depth = 0
    j = i
    while j < len(text):
        c = text[j]
        if c == "\\":
            j += 2
            continue
        if c == opener:
            depth += 1
        elif c == closer:
            depth -= 1
            if depth == 0:
                return j + 1
        j += 1
    return len(text)


def _command_end(text: str, i: int) -> int:
    """Index just past a command and the (optional and mandatory) groups that follow it."""
    j = i
    while j < len(text):
        k = j
        while k < len(text) and text[k] in " \t*":
            k += 1
        if k < len(text) and text[k] in "{[":
            j = _group_end(text, k)
        elif k < len(text) and text[k] == "\\" and text[j - 1] != "}":  # \def\foo / \let\a\b
            m = re.match(r"\\[A-Za-z@]+|\\.", text[k:])
            j = k + (m.end() if m else 1)
            while j < len(text) and text[j] not in "{\n":  # \def\foo#1#2{...}
                j += 1
        else:
            return j
    return j


def extract_macros(text: str) -> str:
    pattern = re.compile(r"\\(?:" + "|".join(MACRO_COMMANDS) + r")(?![A-Za-z])")
    return "\n".join(
        text[m.start() : _command_end(text, m.end())].strip() for m in pattern.finditer(text)
    )


def _canonical_kind(*names: str) -> str | None:
    for name in names:
        lowered = name.lower().rstrip("*")
        for kind, keywords in KIND_KEYWORDS.items():
            if lowered in keywords or lowered == kind:
                return kind
    for name in names:  # printed names such as "Main Theorem"
        lowered = name.lower()
        for kind in KIND_KEYWORDS:
            if kind in lowered:
                return kind
    return None


def theorem_environments(text: str) -> dict[str, str]:
    """Map environment name -> canonical kind, from ``\\newtheorem`` and the usual defaults."""
    envs: dict[str, str] = {}
    for kind, keywords in KIND_KEYWORDS.items():
        for keyword in keywords:
            envs[keyword] = kind
            envs[keyword + "*"] = kind
    for m in re.finditer(r"\\newtheorem(\*?)\s*\{([^}]+)\}\s*(?:\[[^\]]*\])?\s*\{([^}]+)\}", text):
        if found := _canonical_kind(m.group(2), m.group(3)):
            envs[m.group(2) + m.group(1)] = found
    return envs


def _env_end(text: str, env: str, start: int) -> tuple[int, int]:
    """(body end, env end) for the environment whose body starts at ``start``, honouring nesting."""
    begin, end = f"\\begin{{{env}}}", f"\\end{{{env}}}"
    depth, i = 1, start
    while True:
        next_end = text.find(end, i)
        if next_end < 0:
            return len(text), len(text)
        next_begin = text.find(begin, i)
        if 0 <= next_begin < next_end:
            depth += 1
            i = next_begin + len(begin)
            continue
        depth -= 1
        if depth == 0:
            return next_end, next_end + len(end)
        i = next_end + len(end)


def _clean(text: str) -> str:
    return re.sub(r"\n\s*\n+", "\n\n", text).strip()


def parse_document(text: str, name: str = "document") -> Document:
    """Split LaTeX source (already inlined, see :func:`read_tex`) into units, in reading order."""
    text = strip_comments(text)
    preamble, sep, body = text.partition("\\begin{document}")
    if not sep:
        preamble, body = "", text
    body = body.split("\\end{document}")[0]
    envs = theorem_environments(preamble + body)
    doc = Document(name=name, macros=extract_macros(preamble + "\n" + body), body=body)

    sections: dict[str, str] = {}
    last_end = 0
    counter = 0
    pos = 0
    while (m := _TOKEN_RE.search(body, pos)) is not None:
        if m.group("sec"):
            level = m.group("sec")
            title_end = _group_end(body, m.end() - 1)
            sections[level] = _clean(body[m.end() : title_end - 1])
            for deeper in SECTION_LEVELS[SECTION_LEVELS.index(level) + 1 :]:
                sections.pop(deeper, None)
            pos = title_end
            continue

        env = m.group("env")
        body_start = m.end()
        body_end, env_end = _env_end(body, env, body_start)
        kind = envs.get(env)
        if kind is None:
            pos = body_start  # descend: theorem environments may sit inside other environments
            continue

        title = None
        content_start = body_start
        stripped = body[body_start:body_end].lstrip()
        if stripped.startswith("["):
            offset = body_end - body_start - len(stripped)
            title_end = _group_end(body, body_start + offset)
            title = _clean(body[body_start + offset + 1 : title_end - 1])
            content_start = title_end
        statement = body[content_start:body_end]
        label_match = _LABEL_RE.search(statement)

        proof = None
        pos = env_end
        nxt = _TOKEN_RE.search(body, env_end)
        if nxt and nxt.group("env") == "proof" and not body[env_end : nxt.start()].strip():
            proof_end, proof_env_end = _env_end(body, "proof", nxt.end())
            proof = _clean(body[nxt.end() : proof_end])
            pos = proof_env_end

        counter += 1
        doc.units.append(
            Unit(
                id=f"{kind}-{counter}",
                kind=kind,
                latex=_clean(_LABEL_RE.sub("", statement)),
                title=title,
                label=label_match.group(1) if label_match else None,
                proof=proof,
                section=" > ".join(sections[lvl] for lvl in SECTION_LEVELS if lvl in sections),
                context=_clean(body[last_end : m.start()])[-CONTEXT_CHARS:],
                start=m.start(),
            )
        )
        last_end = pos
    return doc


def load_document(path: Path) -> Document:
    return parse_document(read_tex(path), name=path.stem)


# --- Mathpix output -------------------------------------------------------------------------
# Mathpix turns a PDF into LaTeX without theorem environments: an entity is a paragraph that
# starts with its printed header ("Theorem 1.2.4 (See [2, Theorem 1.16]). ..."), a proof starts
# with "Proof." and ends with a square, and headings become ``\section*`` / ``\subsection*``.

MATHPIX_KINDS = ("definition", "lemma", "proposition", "theorem", "corollary")
# Headers that only end the previous entity.
MATHPIX_BOUNDARIES = ("remark", "example", "notation", "claim", "conjecture", "exercise")
_MP_HEADER_RE = re.compile(
    r"^(?:\\\\(?:\[0pt\])?\s*)?(?P<kind>[A-Z][a-z]+)\s+(?P<num>[1-9]\d*(?:\.\d+)+(?=\s*[.:(])|[A-Z](?=\.))"
)
_MP_PROOF_RE = re.compile(r"^(?:\\\\(?:\[0pt\])?\s*)?(?:\\textit\{)?Proof\b[^.]{0,40}\.\}?")
_MP_HEADING_RE = re.compile(r"^\\(?:chapter|section|subsection|subsubsection)\*?\{(.*)\}\s*$")
_MP_FIGURE_RE = re.compile(
    r"^\\(?:begin|end)\{(?:figure|center)\}|^\\(?:includegraphics|captionsetup)\b"
)
_MP_QED_RE = re.compile(r"\\\(\\square\\\)|\$\\square\$|\\square|□|■")


def mathpix_header(line: str) -> tuple[str, str, str | None, str] | None:
    """(kind, number, title, rest of the line) when ``line`` starts a numbered environment."""
    m = _MP_HEADER_RE.match(line)
    if not m or m.group("kind").lower() not in MATHPIX_KINDS + MATHPIX_BOUNDARIES:
        return None
    rest = line[m.end() :].lstrip()
    title = None
    if rest.startswith("("):
        end = _group_end(rest.replace("(", "[").replace(")", "]"), 0)
        title = _clean(rest[1 : end - 1])
        rest = rest[end:].lstrip()
    rest = rest.lstrip(".: ")
    # A source citation after the full stop: "Theorem 1.2.8. ([BS10], Theorem 1) Let ..." or
    # "Proposition 1.2.5. [BS10] Let ...".
    cite = re.match(r"\((?=[^()]*\[)[^()]*\)|\[[A-Za-z][^\[\]]*\]", rest)
    if title is None and cite:
        title = _clean(cite.group().strip("()") if cite.group()[0] == "(" else cite.group())
        rest = rest[cite.end() :].lstrip()
    return m.group("kind").lower(), m.group("num"), title, rest


def mathpix_lines(text: str) -> list[str]:
    """Document body lines, figure scaffolding dropped and captions unwrapped (Mathpix sometimes
    puts a statement in a caption)."""
    body = text.partition("\\begin{document}")[2] or text
    body = re.sub(r"^\\caption\{(.*)\}\s*$", r"\1", body.split("\\end{document}")[0], flags=re.M)
    return [s for s in body.splitlines() if not _MP_FIGURE_RE.match(s.strip())]


def parse_mathpix(text: str, name: str = "document") -> Document:
    """Split Mathpix LaTeX into numbered definitions/lemmas/propositions/theorems/corollaries.

    Unnumbered restatements and lettered ones with a colon (an introduction's "Theorem A:") are
    skipped; lettered results in the body ("Theorem A.") are kept. A statement
    runs to the next header, ``Proof.`` or heading; a proof runs to its closing square.
    """
    lines = mathpix_lines(text)
    doc = Document(name=name, macros="")
    section = ""
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if heading := _MP_HEADING_RE.match(line):
            section = _clean(heading.group(1))
            i += 1
            continue
        header = mathpix_header(line)
        i += 1
        if header is None or header[0] not in MATHPIX_KINDS:
            continue
        kind, number, title, rest = header
        statement = [rest]
        while i < len(lines):
            nxt = lines[i].strip()
            if _MP_HEADING_RE.match(nxt) or mathpix_header(nxt) or _MP_PROOF_RE.match(nxt):
                break
            statement.append(lines[i])
            i += 1
        proof = None
        if i < len(lines) and (m := _MP_PROOF_RE.match(lines[i].strip())):
            proof_lines: list[str] = []
            j, candidate = i, lines[i].strip()[m.end() :]
            while True:
                if q := _MP_QED_RE.search(candidate):
                    proof_lines.append(candidate[: q.start()])
                    j += 1
                    break
                proof_lines.append(candidate)
                j += 1
                if j >= len(lines):
                    break
                candidate = lines[j]
                if _MP_HEADING_RE.match(candidate.strip()) or mathpix_header(candidate.strip()):
                    break  # unterminated proof: stop before the next block
            i = j
            proof = _clean("\n".join(proof_lines))
        doc.units.append(
            Unit(
                id=f"{kind}-{number}",
                kind=kind,
                latex=_clean(re.sub(r"\\\\(\[0pt\])?\s*$", "", "\n".join(statement), flags=re.M)),
                title=title,
                label=number,
                proof=proof,
                section=section,
            )
        )
    return doc
