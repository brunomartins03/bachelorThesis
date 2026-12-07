"""Records of the database search, read from the screening spreadsheet.

The spreadsheet (`search_results` in config.toml, normally mapping/temp/search_results.xlsx)
holds one tab per database export, a "General" tab with all of them, a "No Duplicates" tab
and a "Filtered" tab. The "Filtered" tab is the deduplicated list of records screened on
title and abstract, one row per record, with every database that returned it in "Source".
The screening decision is the fill colour of the row:

- green (theme colour 7): passed screening, full text sought;
- red (theme colour 5): excluded at screening, E5 if published before the start of the date
  range, E1 otherwise;
- yellow (theme colour 6): proceedings front matter, excluded at screening as E1;
- a record without authors is proceedings front matter whatever its colour, and is E1
  (decision of 2026-12-03: CICM 2020 is red and outside the date range, but coded E1);
- purple (RGB FF9900FF): full text not accessible at first.

A green or purple record whose title matches a results file takes the outcome of that file
(included, or excluded at full text with its codes): this is how Wu et al. 2022 and Sorg et
al. 2026, purple in the spreadsheet but retrieved later, get their final outcome.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

from .data import MappingData, Study

SHEET = "Filtered"
FIRST_YEAR = 2022  # start of the date range (methodology, inclusion criterion on dates)

PASSED, SCREENED_OUT, FRONT_MATTER = 7, 5, 6  # theme colour indices of the row fills
NOT_RETRIEVED = "FF9900FF"

# Database names as written in the spreadsheet -> names used in the thesis tables.
DATABASES = {"Scopus": "Scopus", "Web of Science": "Web of Science", "ACM": "ACM DL",
             "IEEE": "IEEE Xplore"}
DB_SHORT = {"Scopus": "Scopus", "Web of Science": "WoS", "ACM DL": "ACM",
            "IEEE Xplore": "IEEE"}


@dataclass
class Record:
    title: str
    authors: str
    year: int | None
    databases: list[str]
    stage: str  # "screening", "not retrieved", "full text", "?"
    codes: list[str]
    study: Study | None = None

    @property
    def first_author(self) -> str:
        # The results file wins: Scopus splits "Joshua Ong Jun Leang" into "Ong J.; Leang J."
        if self.study is not None and self.study.authors:
            return first_author_surname(self.study.authors)
        return first_author_surname(self.authors)


def _norm(title: str) -> str:
    return re.sub(r"[^a-z0-9]", "", title.lower())


def first_author_surname(authors: str) -> str:
    """Surname of the first author, for the export formats of the four databases.

    "Szegedy C.", "Sun J,Zheng C", "L. Doan; T. Nguyen", "Sorg, S; Li, WD", "Zhang L.; ...".
    """
    if not authors or not authors.strip():
        return ""
    first = authors.split(";")[0].strip()
    if "," in first:
        first = first.split(",")[0].strip()
    tokens = [t for t in first.split() if t]
    names = [t for t in tokens
             if not t.endswith(".") and not (t.isupper() and len(t) <= 3)]
    return names[-1] if names else tokens[-1]


def _fill(cell) -> tuple[str, object]:
    colour = cell.fill.fgColor
    return colour.type, colour.theme if colour.type == "theme" else colour.rgb


def _match(title: str, studies: list[Study]) -> Study | None:
    key = _norm(title)
    for st in studies:
        other = _norm(st.title)
        n = min(len(key), len(other), 60)
        if n >= 20 and key[:n] == other[:n]:
            return st
    return None


def load_records(d: MappingData) -> list[Record]:
    """The screened records, with their outcome; inconsistencies go to d.warnings."""
    from openpyxl import load_workbook

    path = d.path("search_results")
    ws = load_workbook(path)[d.config.get("search_sheet", SHEET)]
    rows = ws.iter_rows()
    header = [c.value for c in next(rows)]
    col = {name: header.index(name) for name in
           ("Authors", "Title", "Publication Year", "Source")}
    studies = [st for st in d.included + d.excluded + d.borderline if st.source == "database"]

    records: list[Record] = []
    for row in rows:
        title = row[col["Title"]].value
        if not title:
            continue
        year = row[col["Publication Year"]].value
        dbs = [DATABASES.get(s.strip(), s.strip())
               for s in str(row[col["Source"]].value or "").split(",") if s.strip()]
        rec = Record(title=" ".join(str(title).split()),
                     authors=str(row[col["Authors"]].value or ""),
                     year=int(year) if year else None, databases=dbs, stage="?", codes=[])
        kind, value = _fill(row[col["Title"]])
        st = _match(rec.title, studies)
        front_matter = not rec.authors.strip()
        if front_matter or (kind == "theme" and value == FRONT_MATTER):
            rec.stage, rec.codes = "screening", ["E1"]
        elif kind == "theme" and value == SCREENED_OUT:
            rec.stage = "screening"
            rec.codes = ["E5"] if rec.year and rec.year < FIRST_YEAR else ["E1"]
        elif st is not None:
            rec.stage, rec.study = "full text", st
            rec.codes = list(st.exclusion_codes) if st.decision == "exclude" else []
        elif kind == "rgb" and value == NOT_RETRIEVED:
            rec.stage = "not retrieved"
        else:
            d.warnings.append(f"{path.name}: '{rec.title}' passed screening but no results "
                              f"file matches its title.")
        records.append(rec)

    _check(d, records, studies, path.name)
    return records


def _check(d: MappingData, records: list[Record], studies: list[Study], name: str) -> None:
    """Compare the spreadsheet with the results files and the [prisma] counts."""
    matched = [r.study.id for r in records if r.study is not None]
    for st in studies:
        if matched.count(st.id) != 1:
            d.warnings.append(f"{name}: {st.ref()} matches {matched.count(st.id)} screened "
                              f"records (expected 1).")
    prisma = d.config.get("prisma", {})
    expected = prisma.get("screening_excluded_by_code", {})
    found: dict[str, int] = {}
    for r in records:
        if r.stage == "screening":
            found[r.codes[0]] = found.get(r.codes[0], 0) + 1
    if expected and found != expected:
        d.warnings.append(f"{name}: screening exclusions {found} differ from [prisma] "
                          f"screening_excluded_by_code {expected}.")
    n_not = sum(r.stage == "not retrieved" for r in records)
    if "reports_not_retrieved" in prisma and n_not != prisma["reports_not_retrieved"]:
        d.warnings.append(f"{name}: {n_not} records not retrieved, [prisma] says "
                          f"{prisma['reports_not_retrieved']}.")
    if "records_screened" in prisma and len(records) != prisma["records_screened"]:
        d.warnings.append(f"{name}: {len(records)} screened records, [prisma] says "
                          f"{prisma['records_screened']}.")


def outcome(r: Record) -> str:
    if r.stage == "full text" and r.study is not None:
        sid = f"S{r.study.id}"
        if r.study.decision == "include":
            return f"Included ({sid})"
        return f"Full text, {', '.join(r.codes)} ({sid})"
    if r.stage == "screening":
        return f"Screening, {', '.join(r.codes)}"
    if r.stage == "not retrieved":
        return "Not retrieved"
    return "?"


def search_file(d: MappingData) -> Path | None:
    if "search_results" not in d.config:
        return None
    path = d.path("search_results")
    return path if path.exists() else None
