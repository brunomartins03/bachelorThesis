"""Read the extraction data: data/studies.csv, data/models.csv and data/datasets.csv.

The three files are the export of the extraction spreadsheet (one tab each):

- studies.csv: one row per full-text-assessed record. A multi-valued field holds one value
  per line of its cell; "Other: <text>" marks a value outside the codebook.
- models.csv: one row per model used by a study (study_id, name, weights, size, role, note).
- datasets.csv: one row per dataset/benchmark of a study (study_id, name, status).

Columns not read here (quotes, notes, justifications, revision log) are kept in the
spreadsheet for the reader and ignored by the analysis.
"""

from __future__ import annotations

import csv
import re
from dataclasses import dataclass, field
from pathlib import Path

from .codebook import FACETS, OTHER, TEXT_SECTIONS

STUDIES_CSV = "studies.csv"
MODELS_CSV = "models.csv"
DATASETS_CSV = "datasets.csv"

# Column of studies.csv -> key of RawStudy.bib (the labels of the bibliographic fields).
BIB_COLUMNS = {
    "title": "Title", "authors": "Authors", "year_first_version": "Year first version",
    "venue": "Venue", "venue_type": "Venue type", "peer_review_status": "Peer review status",
    "arxiv_id": "arXiv ID", "doi": "DOI",
}
QUALITY_COLUMNS = {"q1": "Q1", "q2": "Q2", "q3": "Q3"}
ARTIFACT_COLUMNS = {"artifacts_code": "Code", "artifacts_data": "Data",
                    "artifacts_models": "Models"}
REQUIRED_COLUMNS = ("study_id", "decision", "exclusion_codes", *BIB_COLUMNS)


@dataclass
class RawStudy:
    """Values as written in the CSV files, before vocabulary checks and config overrides."""

    study_id: int
    title: str = ""
    bib: dict[str, str] = field(default_factory=dict)
    decision: str = ""
    exclusion_codes: list[str] = field(default_factory=list)
    values: dict[str, list[str]] = field(default_factory=dict)  # facet key -> values
    others: dict[str, list[str]] = field(default_factory=dict)  # facet key -> "Other:" text
    text: dict[str, list[str]] = field(default_factory=dict)  # free-text fields
    datasets: list[tuple[str, str]] = field(default_factory=list)  # (name, status)
    models: list[dict[str, str]] = field(default_factory=list)  # Name, Weights, Size, Role
    quality: dict[str, str] = field(default_factory=dict)  # "Q1" -> "yes" ...
    artifacts: dict[str, str] = field(default_factory=dict)
    filled: set[str] = field(default_factory=set)  # columns with a value


def split_cell(value: str) -> list[str]:
    """One value per non-empty line of a cell."""
    return [ln.strip() for ln in (value or "").splitlines() if ln.strip()]


def split_other(value: str) -> tuple[str, str | None]:
    """'Other: foo' -> ('Other', 'foo'); anything else is returned unchanged."""
    m = re.match(r"^Other\s*:\s*(.*)$", value, flags=re.IGNORECASE)
    if m:
        return OTHER, m.group(1).strip()
    return value, None


def _read(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as fh:
        return [{(k or "").strip(): (v or "").strip() for k, v in row.items()}
                for row in csv.DictReader(fh)]


def _study_id(value: str, where: str) -> int:
    try:
        return int(value)
    except ValueError:
        raise ValueError(f"{where}: study_id {value!r} is not a number") from None


def parse_row(row: dict[str, str]) -> RawStudy:
    st = RawStudy(study_id=_study_id(row.get("study_id", ""), STUDIES_CSV))
    st.filled = {k for k, v in row.items() if v}
    st.bib = {label: row.get(col, "") for col, label in BIB_COLUMNS.items()}
    st.title = st.bib["Title"]
    st.decision = row.get("decision", "").lower()
    st.exclusion_codes = re.findall(r"E\d+", row.get("exclusion_codes", ""))

    for key, facet in FACETS.items():
        if key not in row or not facet.section:  # derived facets have no column
            continue
        raw = split_cell(row[key])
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

    for key in TEXT_SECTIONS:
        if key in row:
            st.text[key] = split_cell(row[key])
    st.quality = {q: row[c].lower() for c, q in QUALITY_COLUMNS.items() if row.get(c)}
    st.artifacts = {a: row[c] for c, a in ARTIFACT_COLUMNS.items() if row.get(c)}
    return st


def parse_dir(data_dir: Path) -> list[RawStudy]:
    """Read the three CSV files of data_dir; models and datasets are attached by study_id."""
    rows = _read(data_dir / STUDIES_CSV)
    if rows:
        missing = [c for c in REQUIRED_COLUMNS if c not in rows[0]]
        if missing:
            raise ValueError(f"{STUDIES_CSV}: missing columns {missing}")
    studies = [parse_row(r) for r in rows if any(r.values())]
    by_id = {st.study_id: st for st in studies}

    for name, attach in ((MODELS_CSV, _attach_model), (DATASETS_CSV, _attach_dataset)):
        path = data_dir / name
        if not path.exists():
            continue
        for row in _read(path):
            if not any(row.values()):
                continue
            sid = _study_id(row.get("study_id", ""), name)
            if sid not in by_id:
                raise ValueError(f"{name}: study_id {sid} is not in {STUDIES_CSV}")
            attach(by_id[sid], row)
    return sorted(studies, key=lambda s: s.study_id)


def _attach_model(st: RawStudy, row: dict[str, str]) -> None:
    st.models.append({"Name": row.get("name", ""), "Weights": row.get("weights", ""),
                      "Size": row.get("size", ""), "Role": row.get("role", ""),
                      "Note": row.get("note", "")})


def _attach_dataset(st: RawStudy, row: dict[str, str]) -> None:
    st.datasets.append((row.get("name", ""), row.get("status", "")))
