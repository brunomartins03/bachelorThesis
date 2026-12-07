"""Read one per-paper results file (mapping/results/<ID>_<slug>.md, format of template.md).

The parser only relies on the structure of the template: "## <Section>" headers, the value
block right under each header (a single line, a "- " list or a markdown table), and the
"**Basis:**" line that ends the value block. Evidence, quotes and justifications are ignored.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

from .codebook import FACETS, OTHER, TEXT_SECTIONS

# Lines that end the value block of a section.
_END_OF_VALUE = re.compile(r"^(\*\*Basis:|> |\*Justification:|Notes:|<!--)")


@dataclass
class RawStudy:
    """Values as written in the file, before vocabulary checks and config overrides."""

    path: Path
    study_id: int
    title: str = ""
    bib: dict[str, str] = field(default_factory=dict)
    decision: str = ""
    exclusion_codes: list[str] = field(default_factory=list)
    values: dict[str, list[str]] = field(default_factory=dict)  # facet key -> values
    others: dict[str, list[str]] = field(default_factory=dict)  # facet key -> "Other:" text
    text: dict[str, list[str]] = field(default_factory=dict)  # free-text fields
    datasets: list[tuple[str, str]] = field(default_factory=list)  # (name, status)
    models: list[dict[str, str]] = field(default_factory=list)
    quality: dict[str, str] = field(default_factory=dict)  # "Q1" -> "yes" ...
    artifacts: dict[str, str] = field(default_factory=dict)
    sections: set[str] = field(default_factory=set)


def split_sections(text: str) -> tuple[str, dict[str, list[str]]]:
    """Return the "# " title and a mapping of "## " section name -> body lines."""
    title = ""
    sections: dict[str, list[str]] = {}
    current: list[str] | None = None
    for line in text.splitlines():
        if line.startswith("# ") and not title:
            title = line[2:].strip()
        elif line.startswith("## "):
            current = sections.setdefault(line[3:].strip(), [])
        elif current is not None:
            current.append(line)
    return title, sections


def value_block(lines: list[str]) -> list[str]:
    """The lines between the header and the first evidence/justification line."""
    block: list[str] = []
    for line in lines:
        if _END_OF_VALUE.match(line.strip()):
            break
        block.append(line.rstrip())
    while block and not block[0].strip():
        block.pop(0)
    while block and not block[-1].strip():
        block.pop()
    return block


def parse_table(block: list[str]) -> list[dict[str, str]]:
    rows = [ln for ln in block if ln.strip().startswith("|")]
    if len(rows) < 2:
        return []
    header = [c.strip() for c in rows[0].strip().strip("|").split("|")]
    out = []
    for ln in rows[2:]:  # rows[1] is the |---| separator
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        out.append(dict(zip(header, cells, strict=False)))
    return out


def parse_list(block: list[str]) -> list[str]:
    """Top-level "- " items; a block without bullets is one value."""
    items = [ln[2:].strip() for ln in block if ln.startswith("- ")]
    if items:
        return items
    joined = " ".join(ln.strip() for ln in block if ln.strip())
    return [joined] if joined else []


def split_other(value: str) -> tuple[str, str | None]:
    """'Other: foo' -> ('Other', 'foo'); anything else is returned unchanged."""
    m = re.match(r"^Other\s*:\s*(.*)$", value, flags=re.IGNORECASE)
    if m:
        return OTHER, m.group(1).strip()
    return value, None


def study_id_from_path(path: Path) -> int:
    m = re.match(r"^(\d+)_", path.name)
    if not m:
        raise ValueError(f"{path.name}: the file name must start with '<StudyID>_'")
    return int(m.group(1))


def parse_file(path: Path) -> RawStudy:
    title, sections = split_sections(path.read_text(encoding="utf-8"))
    st = RawStudy(path=path, study_id=study_id_from_path(path), title=title)
    st.sections = set(sections)

    for row in parse_table(value_block(sections.get("Bibliographic data", []))):
        st.bib[row.get("Field", "")] = row.get("Value", "")

    elig = "\n".join(sections.get("Eligibility", []))
    m = re.search(r"\*\*Decision:\*\*\s*([^\n]+)", elig)
    st.decision = m.group(1).strip().lower() if m else ""
    m = re.search(r"\*\*Exclusion codes:\*\*\s*([^\n]+)", elig)
    if m:
        st.exclusion_codes = re.findall(r"E\d+", m.group(1))

    for key, facet in FACETS.items():
        if not facet.section or facet.section not in sections:
            continue
        raw = parse_list(value_block(sections[facet.section]))
        if not facet.multi:
            raw = raw[:1]
        vals, others = [], []
        for v in raw:
            base, detail = split_other(v)
            vals.append(base)
            if detail:
                others.append(detail)
        st.values[key] = vals
        if others:
            st.others[key] = others

    for key, section in TEXT_SECTIONS.items():
        if section in sections:
            st.text[key] = parse_list(value_block(sections[section]))

    for row in parse_table(value_block(sections.get("Datasets / benchmarks", []))):
        st.datasets.append((row.get("Name", ""), row.get("Status", "")))
    st.models = parse_table(value_block(sections.get("Models used", [])))
    for row in parse_table(value_block(sections.get("Quality checklist", []))):
        q = re.match(r"(Q\d+)", row.get("Question", ""))
        if q:
            st.quality[q.group(1)] = row.get("Answer", "").lower()
    for row in parse_table(value_block(sections.get("Artifacts released", []))):
        st.artifacts[row.get("Item", "")] = row.get("Value", "")
    return st


def parse_dir(results_dir: Path) -> list[RawStudy]:
    files = sorted(results_dir.glob("*.md"), key=study_id_from_path)
    return [parse_file(p) for p in files]
