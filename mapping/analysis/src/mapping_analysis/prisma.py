"""PRISMA-ScR flow (checklist item 17), in the two-column layout of the PRISMA 2020 flow
diagram: database search on the left, backward snowballing ("other methods") on the right.

Counts that follow from the results files are computed: the full texts assessed (one per
results file plus [[extra_fulltext_exclusions]]), the full-text exclusions by code and the
included studies. The screening-phase counts come from [prisma] in config.toml; a missing
one is printed as "n = ?" and, where possible, derived from the others.
"""

from __future__ import annotations

import textwrap
from dataclasses import dataclass

import matplotlib.pyplot as plt
from matplotlib.figure import Figure
from matplotlib.patches import FancyBboxPatch

from .data import MappingData

# Short labels of the exclusion codes (methodology, Subsubsection "Exclusion Criteria").
EXCLUSION_LABELS = {
    "E1": "not informal-to-formal mathematics",
    "E2": "informalization only",
    "E3": "unevaluated pipeline step",
    "E4": "secondary study",
    "E5": "outside the date range",
    "E6": "not in English",
    "E7": "full text unavailable",
    "E8": "not peer-reviewed",
}

TEXT = "#191919"
BOX = "#ffffff"
EDGE = "#666666"
PHASE = "#cce3fd"


@dataclass
class Flow:
    databases: dict[str, int]
    identified: int
    duplicates: int | None
    screened: int | None
    screening_excluded: int | None
    screening_reasons: dict[str, int]
    not_retrieved: int | None
    assessed_db: int
    excluded_db: dict[str, int]
    snowballing: bool
    sb_identified: int | None
    sb_screened_out: int | None
    sb_not_retrieved: int | None
    assessed_sb: int
    excluded_sb: dict[str, int]
    included: int
    related_work: int
    pending: int

    @property
    def sought(self) -> int | None:
        if self.screened is None or self.screening_excluded is None:
            return None
        return self.screened - self.screening_excluded


def _primary_code(codes: list[str]) -> str:
    return codes[0] if codes else "unknown"


def compute_flow(data: MappingData) -> Flow:
    p = data.config.get("prisma", {})
    dbs = {k: int(v) for k, v in p.get("databases", {}).items()}
    identified = sum(dbs.values())

    def tally(source: str) -> tuple[int, dict[str, int]]:
        assessed, excl = 0, {}
        for st in data.included + data.excluded + data.borderline:
            if st.source != source:
                continue
            assessed += 1
            if st.decision == "exclude":
                code = _primary_code(st.exclusion_codes)
                excl[code] = excl.get(code, 0) + 1
        for ex in data.extra_exclusions:
            if ex.get("source", "database") == source:
                assessed += 1
                code = _primary_code(ex.get("codes", []))
                excl[code] = excl.get(code, 0) + 1
        return assessed, dict(sorted(excl.items()))

    assessed_db, excluded_db = tally("database")
    assessed_sb, excluded_sb = tally("snowballing")
    dups = p.get("duplicates_removed")
    screened = p.get("records_screened")
    if screened is None and dups is not None:
        screened = identified - dups
    not_retrieved = p.get("reports_not_retrieved")
    reasons = {str(k): int(v) for k, v in p.get("screening_excluded_by_code", {}).items()}
    sc_excl = p.get("screening_excluded")
    if sc_excl is None and reasons:
        sc_excl = sum(reasons.values())
    if sc_excl is None and screened is not None:
        sc_excl = screened - assessed_db - (not_retrieved or 0)
    related = sum(1 for st in data.excluded if "E4" in st.exclusion_codes[:1])
    snowballing = bool(p.get("snowballing", True)) or assessed_sb > 0
    return Flow(
        databases=dbs, identified=identified, duplicates=dups, screened=screened,
        screening_excluded=sc_excl, screening_reasons=reasons, not_retrieved=not_retrieved,
        assessed_db=assessed_db, excluded_db=excluded_db, snowballing=snowballing,
        sb_identified=p.get("snowballing_identified"),
        sb_screened_out=p.get("snowballing_screened_out"),
        sb_not_retrieved=p.get("snowballing_not_retrieved"), assessed_sb=assessed_sb,
        excluded_sb=excluded_sb, included=len(data.included), related_work=related,
        pending=len(data.borderline),
    )


def check_flow(f: Flow) -> list[str]:
    """Arithmetic checks between the configured counts and the results files."""
    out = []
    if f.duplicates is not None and f.screened is not None \
            and f.identified - f.duplicates != f.screened:
        out.append(f"PRISMA: identified ({f.identified}) - duplicates ({f.duplicates}) != "
                   f"records screened ({f.screened}).")
    if f.sought is not None and f.not_retrieved is not None \
            and f.sought - f.not_retrieved != f.assessed_db:
        out.append(f"PRISMA: reports sought ({f.sought}) - not retrieved ({f.not_retrieved}) "
                   f"!= full texts assessed ({f.assessed_db}, one per results file plus "
                   f"[[extra_fulltext_exclusions]]).")
    return out


def _n(v: int | None) -> str:
    return "?" if v is None else str(v)


def _reasons(excl: dict[str, int], width: int) -> str:
    if not excl:
        return ""
    lines = []
    for c, n in excl.items():
        if c in EXCLUSION_LABELS:
            label = f"{c}, {EXCLUSION_LABELS[c]}"
            if c == "E4":
                label += " (kept as related work)"
        else:
            label = c  # a free-text reason without an exclusion code
        lines.append(textwrap.fill(f"{label}: {n}", width=width, subsequent_indent="  "))
    return "\n\n" + "\n".join(lines)


def prisma_flow(data: MappingData) -> Figure:
    f = compute_flow(data)
    two = f.snowballing
    fig, ax = plt.subplots(figsize=(6.3, 7.6))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis("off")

    def box(x, y, w, h, text, fill=BOX, bold=False, size=7.2, rot=0):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=1.2",
                                    facecolor=fill, edgecolor=EDGE, linewidth=0.8))
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=size,
                color=TEXT, fontweight="bold" if bold else "normal", rotation=rot,
                linespacing=1.25)

    def arrow(x1, y1, x2, y2):
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                    arrowprops={"arrowstyle": "-|>", "color": EDGE, "lw": 0.8,
                                "shrinkA": 0, "shrinkB": 0})

    # rows (y, height) shared by both columns
    ident, scr, sought, full = (81, 18), (63, 12), (47, 8), (29, 10)
    side_scr, side_full = (61, 16), (27, 14)

    def column(x, w, ex, ew, identified_text, dup, screened, excluded, reasons, sought_n,
               not_retrieved, assessed, ft_excl, wrap):
        mid = x + w / 2
        box(x, *ident[:1], w, ident[1], identified_text)
        if dup is not False:
            box(ex, ident[0] + 4, ew, 10, f"Duplicates removed\n(n = {_n(dup)})")
            arrow(x + w, ident[0] + 9, ex, ident[0] + 9)
        box(x, scr[0], w, scr[1], f"Records screened\n(title, abstract,\nkeywords)\n"
                                  f"(n = {_n(screened)})")
        box(ex, side_scr[0], ew, side_scr[1],
            f"Records excluded\n(n = {_n(excluded)})" + _reasons(reasons, wrap), size=6.6)
        arrow(mid, ident[0], mid, scr[0] + scr[1])
        arrow(x + w, scr[0] + scr[1] / 2, ex, scr[0] + scr[1] / 2)
        box(x, sought[0], w, sought[1], f"Reports sought for retrieval\n(n = {_n(sought_n)})")
        box(ex, sought[0], ew, sought[1], f"Reports not retrieved\n(n = {_n(not_retrieved)})")
        arrow(mid, scr[0], mid, sought[0] + sought[1])
        arrow(x + w, sought[0] + sought[1] / 2, ex, sought[0] + sought[1] / 2)
        box(x, full[0], w, full[1], f"Full texts assessed\nfor eligibility\n(n = {assessed})")
        box(ex, side_full[0], ew, side_full[1],
            f"Full texts excluded\n(n = {sum(ft_excl.values())})" + _reasons(ft_excl, wrap),
            size=6.6)
        arrow(mid, sought[0], mid, full[0] + full[1])
        arrow(x + w, full[0] + full[1] / 2, ex, full[0] + full[1] / 2)
        arrow(mid, full[0], mid, 17)

    box(0, ident[0], 5, ident[1], "Identification", fill=PHASE, bold=True, rot=90)
    box(0, 22, 5, 57, "Screening", fill=PHASE, bold=True, rot=90)
    box(0, 1, 5, 19, "Included", fill=PHASE, bold=True, rot=90)

    dbs = "\n".join(f"{k}: {v}" for k, v in f.databases.items())
    left_text = f"Records identified\nfrom databases\n(n = {f.identified})\n{dbs}"
    if two:
        ax.text(31, 100, "Database search", ha="center", va="bottom", fontsize=8,
                weight="bold")
        ax.text(79, 100, "Backward snowballing", ha="center", va="bottom", fontsize=8,
                weight="bold")
        column(7, 23, 32, 22, left_text, f.duplicates, f.screened, f.screening_excluded,
               f.screening_reasons, f.sought, f.not_retrieved, f.assessed_db, f.excluded_db,
               22)
        sb_sought = (None if f.sb_identified is None or f.sb_screened_out is None
                     else f.sb_identified - f.sb_screened_out)
        column(57, 21, 79.5, 20.5, f"Records identified\n(n = {_n(f.sb_identified)})", False,
               f.sb_identified, f.sb_screened_out, {}, sb_sought, f.sb_not_retrieved,
               f.assessed_sb, f.excluded_sb, 21)
        inc_x, inc_w = 7, 92.5
    else:
        column(7, 38, 52, 46, left_text, f.duplicates, f.screened, f.screening_excluded,
               f.screening_reasons, f.sought, f.not_retrieved, f.assessed_db, f.excluded_db,
               46)
        inc_x, inc_w = 7, 38

    box(inc_x, 8, inc_w, 9, f"Studies included in the map\n(n = {f.included})", bold=True,
        size=7.8)
    if f.pending:
        box(inc_x, 1, inc_w, 5.5, f"Decision pending (borderline): n = {f.pending}", size=7)
    return fig
