"""LaTeX tables of the mapping study (booktabs + tabularx, as in the rest of the thesis).

Each file holds only the tabular body, without the table float, caption or label, so the
chapter keeps its own captions and the build can overwrite these files freely:

    \\begin{table}[htbp]
        \\centering
        \\caption{...}
        \\label{tab:...}
        \\input{editaveis/mapping_tables/studies_overview}
    \\end{table}

Studies are referred to as S<ID> (the study_id of studies.csv).

The exception is `search_records`, which can run over several pages: it holds the head,
foot and rows of an xltabular (package xltabular), and the appendix writes the environment,
its column specification (six columns, see search_records) and the caption. The file is
read with the TeX primitive \\@@input: \\input is not expandable, so the \\toprule that opens
the file would be taken as the start of a cell ("Misplaced \\noalign"):

    \\begin{xltabular}{\\textwidth}{r X l c l p{2.3cm}}
        \\caption{...}\\label{...}\\\\
        \\csname @@input\\endcsname editaveis/mapping_tables/search_records.tex
    \\end{xltabular}
"""

from __future__ import annotations

from pathlib import Path

from .codebook import FACETS
from .data import MappingData, Study
from .prisma import EXCLUSION_LABELS
from .search import DB_SHORT, load_records, outcome, search_file

PREFIX = "S"

_ESC = {"\\": r"\textbackslash{}", "&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#",
        "_": r"\_", "{": r"\{", "}": r"\}", "~": r"\textasciitilde{}", "^": r"\^{}"}


def tex(s: object) -> str:
    return "".join(_ESC.get(ch, ch) for ch in str(s))


def sid(st: Study | int) -> str:
    return f"{PREFIX}{st.id if isinstance(st, Study) else st}"


def ids(id_list: list[int]) -> str:
    return ", ".join(sid(i) for i in sorted(id_list)) if id_list else "---"


def study_ref(st: Study) -> str:
    # A plain space, not "~": in the dvips build a linked citation cannot break, so the
    # line must be free to break between the name and the citation.
    return f"{tex(st.short)} \\cite{{{st.cite}}}" if st.cite else tex(st.short)


def _tabularx(colspec: str, header: list[str], rows: list[list[str]],
              size: str = r"\small") -> str:
    # Ragged-right X columns: justified narrow cells with long citations spread badly.
    colspec = colspec.replace("X", r">{\raggedright\arraybackslash}X")
    lines = [size, f"\\begin{{tabularx}}{{\\textwidth}}{{{colspec}}}", r"\toprule",
             " & ".join(f"\\textbf{{{h}}}" for h in header) + r" \\", r"\midrule"]
    lines += [" & ".join(r) + r" \\" for r in rows]
    lines += [r"\bottomrule", r"\end{tabularx}", ""]
    return "\n".join(lines)


def _join(facet: str, st: Study, short: bool = False) -> str:
    f = FACETS[facet]
    vals = list(dict.fromkeys(st.get(facet)))
    return ", ".join(tex(f.short(v) if short else f.label(v)) for v in vals) or "---"


# -- per-study tables (PRISMA-ScR items 18 and 20) ----------------------------------------


def studies_overview(d: MappingData) -> str:
    # Venue type is left out: it is in the venues table and Figure mapping_years, and the
    # citations in the Study column cannot break across lines in the dvips build.
    rows = [[sid(st), study_ref(st), str(st.year or "?"), tex(st.venue_short),
             _join("paper_type", st)] for st in d.included]
    return _tabularx(r"l X c >{\raggedright\arraybackslash}p{2.1cm} "
                     r">{\raggedright\arraybackslash}p{1.6cm}",
                     ["ID", "Study", "Year", "Venue", "Paper type"],
                     rows, size=r"\footnotesize")


def studies_classification(d: MappingData) -> str:
    rows = [[sid(st), _join("ai_strategy", st, True), _join("granularity_level", st, True),
             _join("target_formal_system", st, True), _join("evaluation_types", st, True),
             _join("human_in_the_loop", st, True)] for st in d.included]
    return _tabularx("l X X l X l",
                     ["ID", "AI strategy", "Granularity", "System", "Evaluation", "HITL"],
                     rows, size=r"\footnotesize")


def abbreviations(d: MappingData) -> str:
    """One paragraph with the abbreviations used by studies_classification."""
    parts = []
    for key in ("ai_strategy", "granularity_level", "target_formal_system",
                "evaluation_types", "human_in_the_loop"):
        f = FACETS[key]
        items = [f"{tex(f.short(v))} = {tex(f.label(v))}" for v in f.values if v in f.abbrev]
        parts.append(f"\\textit{{{tex(f.title)}}}: " + "; ".join(items))
    return "\\footnotesize\n" + ". ".join(parts) + ".\n"


# -- per-facet frequency tables (Petersen et al. 2015, Appendix B) ------------------------


def facet_table(d: MappingData, facet: str, keep_zeros: bool = True) -> str:
    counts = d.counts(facet, keep_zeros=keep_zeros)
    n = len(d.included)
    rows = [[tex(FACETS[facet].label(v)), str(len(i)),
             f"{100 * len(i) / n:.0f}\\%" if n else "---", ids(i)] for v, i in counts.items()]
    if facet == "ai_strategy":
        h = d.hybrid()
        rows.append([r"\textit{Hybrid (2 or more strategies)}", str(len(h)),
                     f"{100 * len(h) / n:.0f}\\%" if n else "---", ids(h)])
    return _tabularx("l r r X", [tex(FACETS[facet].title), "n", "\\%", "Studies"], rows)


def facet_tables_combined(d: MappingData) -> str:
    """All facets in one table, one block per facet (for an appendix)."""
    n = len(d.included)
    rows: list[list[str]] = []
    for key, f in FACETS.items():
        counts = d.counts(key, keep_zeros=False)
        if not counts:
            continue
        rows.append([f"\\multicolumn{{4}}{{l}}{{\\textbf{{{tex(f.title)}}}}}"])
        for v, i in counts.items():
            rows.append([r"\quad " + tex(f.label(v)), str(len(i)),
                         f"{100 * len(i) / n:.0f}\\%" if n else "---", ids(i)])
    body = [r"\footnotesize", r"\begin{tabularx}{\textwidth}{l r r X}", r"\toprule",
            r"\textbf{Facet / value} & \textbf{n} & \textbf{\%} & \textbf{Studies} \\",
            r"\midrule"]
    body += [" & ".join(r) + r" \\" for r in rows]
    body += [r"\bottomrule", r"\end{tabularx}", ""]
    return "\n".join(body)


# -- other tables ---------------------------------------------------------------------------


def venues(d: MappingData) -> str:
    """Venues ranked by number of studies (Petersen et al. 2015, Table 4)."""
    by_venue: dict[tuple[str, str], list[int]] = {}
    for st in d.included:
        key = (st.venue_short, _join("venue_type", st))
        by_venue.setdefault(key, []).append(st.id)
    order = sorted(by_venue.items(), key=lambda kv: (-len(kv[1]), kv[0][0].lower()))
    rows = [[tex(v), t, str(len(i)), ids(i)] for (v, t), i in order]
    return _tabularx("l l r X", ["Venue", "Type", "n", "Studies"], rows)


def datasets(d: MappingData) -> str:
    k = d.config["analysis"].get("dataset_min_studies", 2)
    usage = {n: u for n, u in d.dataset_usage().items() if len(set(u["I"] + u["E"])) >= k}
    order = sorted(usage, key=lambda n: (-len(set(usage[n]["I"] + usage[n]["E"])), n.lower()))
    rows = [[tex(n), str(len(set(usage[n]["I"] + usage[n]["E"]))), ids(usage[n]["I"]),
             ids(usage[n]["E"])] for n in order]
    return _tabularx("l r l X", ["Dataset / benchmark", "n", "Introduced by", "Used by"],
                     rows)


def quality(d: MappingData) -> str:
    items = d.config["analysis"].get("quality_items", ["Q1", "Q2"])
    rows = [[sid(st), study_ref(st)] + [tex(st.quality.get(q, "?")) for q in items]
            for st in d.included]
    totals = []
    for q in items:
        answers = [st.quality.get(q, "?") for st in d.included]
        totals.append(", ".join(f"{a}: {answers.count(a)}" for a in sorted(set(answers))))
    # the totals row goes after a rule, with "Total" spanning the ID and Study columns
    rows.append([r"\midrule \multicolumn{2}{l}{\textit{Total}}"] + totals)
    colspec = "l X " + " ".join("c" * len(items))
    return _tabularx(colspec, ["ID", "Study"] + items, rows)


def models(d: MappingData) -> str:
    """Model families ranked by the number of studies that use them (any role)."""
    usage = d.model_usage()
    order = sorted(usage, key=lambda k: (-len(usage[k]), k[0].lower()))
    rows = [[tex(f), tex(a), str(len(usage[(f, a)])), ids(usage[(f, a)])] for f, a in order]
    return _tabularx("l l r X", ["Model family", "Weights", "n", "Studies"], rows)


def related_work(d: MappingData) -> str:
    rows = [[sid(st), study_ref(st), tex(st.venue_short), str(st.year or "?"),
             ", ".join(st.exclusion_codes)]
            for st in d.excluded if st.exclusion_codes[:1] == ["E4"]]
    return _tabularx("l X l c l", ["ID", "Secondary study", "Venue", "Year", "Codes"], rows,
                     size=r"\footnotesize")


def fulltext_exclusions(d: MappingData) -> str:
    rows = []
    for st in d.excluded:
        code = st.exclusion_codes[0] if st.exclusion_codes else "?"
        rows.append([sid(st), study_ref(st), ", ".join(st.exclusion_codes),
                     tex(EXCLUSION_LABELS.get(code, ""))])
    for ex in d.extra_exclusions:
        ref = tex(ex["reference"])
        if ex.get("cite"):
            ref += f"~\\cite{{{ex['cite']}}}"
        codes = ex.get("codes", [])
        rows.append(["---", ref, ", ".join(codes),
                     tex(EXCLUSION_LABELS.get(codes[0] if codes else "", ""))])
    return _tabularx("l X l l", ["ID", "Study", "Codes", "Main reason"], rows)


def search_records(d: MappingData) -> str:
    """Records screened on title and abstract, after duplicate removal, with their outcome.

    Head, foot and rows of a six-column xltabular: No., Title, First author, Year,
    Databases, Outcome. The title of a record that matches a row of studies.csv is the title of
    that row (the database exports write some titles in capitals).
    """
    header = " & ".join(f"\\textbf{{{h}}}" for h in
                        ["No.", "Title", "First author", "Year", "Databases", "Outcome"])
    lines = [r"\toprule", header + r" \\", r"\midrule", r"\endfirsthead",
             r"\multicolumn{6}{l}{\textit{(continued)}} \\", r"\toprule",
             header + r" \\", r"\midrule", r"\endhead",
             r"\midrule", r"\multicolumn{6}{r}{\textit{(continued on next page)}} \\",
             r"\endfoot", r"\bottomrule", r"\endlastfoot"]
    for i, r in enumerate(load_records(d), start=1):
        title = r.study.title if r.study is not None else r.title
        dbs = ", ".join(DB_SHORT.get(db, db) for db in r.databases)
        lines.append(" & ".join([str(i), tex(title), tex(r.first_author or "---"),
                                 str(r.year or "?"), tex(dbs), tex(outcome(r))]) + r" \\")
    return "\n".join(lines) + "\n"


TABLES = {
    "studies_overview": studies_overview,
    "studies_classification": studies_classification,
    "classification_abbreviations": abbreviations,
    "venues": venues,
    "datasets": datasets,
    "quality": quality,
    "models": models,
    "related_work": related_work,
    "fulltext_exclusions": fulltext_exclusions,
    "facets_all": facet_tables_combined,
}
FACET_TABLES = ("ai_strategy", "feedback_signals", "granularity_level", "scope",
                "input_domain", "target_formal_system", "evaluation_types",
                "human_in_the_loop", "model_access", "paper_type", "research_type",
                "research_method",
                "venue_type")


def write_all(d: MappingData, out_dir: Path) -> list[Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    written = []
    header = ("% Generated by codes/mapping_analysis (mapping-analysis build). "
              "Do not edit by hand.\n")
    jobs = dict(TABLES)
    for key in FACET_TABLES:
        jobs[f"facet_{key}"] = lambda dd, k=key: facet_table(dd, k)
    if search_file(d) is not None:
        jobs["search_records"] = search_records
    elif "search_results" in d.config:
        d.warnings.append(f"{d.config['search_results']} not found: search_records not "
                          f"written.")
    for name, make in jobs.items():
        path = out_dir / f"{name}.tex"
        path.write_text(header + make(d), encoding="utf-8")
        written.append(path)
    return written
