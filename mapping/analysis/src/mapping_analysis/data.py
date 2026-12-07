"""Turn the parsed results files into checked study records and count them.

Everything the figures and tables show goes through `MappingData`, so the charts, the
LaTeX tables and out/summary.md always agree with each other.
"""

from __future__ import annotations

import re
import tomllib
from collections.abc import Iterable
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from .codebook import FACETS, OTHER, derive_granularity
from .extract import RawStudy, parse_dir
from .models import classify, study_access

# Canonical dataset/benchmark names (protocol Section 7.3). A dataset row of a results file
# is matched against these names; add a name here when a new study uses it.
KNOWN_DATASETS = (
    "miniF2F", "ProofNet#", "ProofNetVerif", "ProofNet", "Lean Workbook", "FormL4", "MMA",
    "PDA", "Con-NF", "RLM25", "RLMEval", "MATH-500", "MATH", "GSM8K-Synthetic", "GSM8K",
    "GSM-Symbolic", "MultiArith", "SVAMP", "AQUA", "AIME 2024", "OlympiadBench",
    "NuminaMath-1.5", "PutnamBench", "Compfiles", "FormalMATH-Train", "FormalMATH-Lite",
    "ProverBench", "CombiBench", "IsarMathLib", "MathLibForm", "Def_Wiki", "Def_ArXiv",
    "LeanEuclid", "UniGeo", "Euclid's Elements", "FormalGeo7K-v2", "FormalGeo7K",
    "Geometry3K", "GeoQA+", "SIMQA", "Knowledge Dataset", "Reasoning Dataset",
)
DATASET_ALIASES = {"minif2f": "miniF2F", "lean-workbook": "Lean Workbook"}

VALUE_ALIASES = {
    "peer_review_status": {"not peer-reviewed": "preprint-only", "preprint": "preprint-only"},
}


@dataclass
class Study:
    id: int
    short: str
    cite: str
    venue_short: str
    source: str  # "database" or "snowballing"
    title: str
    authors: str
    year: int | None
    venue: str
    decision: str
    exclusion_codes: list[str]
    facets: dict[str, list[str]]
    others: dict[str, list[str]]
    datasets: list[tuple[str, str]]  # (canonical name, "I" introduced | "E" existing)
    models: list[tuple[str, str]]  # (family, "open" | "closed" | "not determinable")
    quality: dict[str, str]
    text: dict[str, list[str]]
    file: str

    def get(self, facet: str) -> list[str]:
        return self.facets.get(facet, [])

    def ref(self) -> str:
        return f"#{self.id} {self.short}"


@dataclass
class MappingData:
    config: dict[str, Any]
    base: Path
    included: list[Study]
    excluded: list[Study]  # excluded at full text (secondary studies included, E4)
    borderline: list[Study]  # still undecided
    extra_exclusions: list[dict[str, Any]]
    warnings: list[str] = field(default_factory=list)

    # -- paths ---------------------------------------------------------------------
    def path(self, key: str) -> Path:
        return (self.base / self.config[key]).resolve()

    # -- counting --------------------------------------------------------------------
    def counts(self, facet: str, studies: Iterable[Study] | None = None,
               keep_zeros: bool = True) -> dict[str, list[int]]:
        """Codebook value -> IDs of the studies that have it (codebook order first)."""
        studies = list(self.included if studies is None else studies)
        out: dict[str, list[int]] = {v: [] for v in FACETS[facet].values}
        for st in studies:
            for v in dict.fromkeys(st.get(facet)):
                out.setdefault(v, []).append(st.id)
        if not keep_zeros:
            out = {k: v for k, v in out.items() if v}
        return out

    def cross(self, row_facet: str, col_facet: str) -> dict[str, dict[str, list[int]]]:
        """row value -> col value -> IDs; a multi-valued study counts in every cell."""
        rows = FACETS[row_facet].values
        cols = FACETS[col_facet].values
        out = {r: {c: [] for c in cols} for r in rows}
        for st in self.included:
            for r in dict.fromkeys(st.get(row_facet)):
                for c in dict.fromkeys(st.get(col_facet)):
                    out.setdefault(r, {}).setdefault(c, []).append(st.id)
        return out

    def years(self) -> dict[int, list[int]]:
        ys: dict[int, list[int]] = {}
        for st in self.included:
            if st.year is not None:
                ys.setdefault(st.year, []).append(st.id)
        if ys:
            for y in range(min(ys), max(ys) + 1):
                ys.setdefault(y, [])
        return dict(sorted(ys.items()))

    def hybrid(self) -> list[int]:
        count_other = self.config["analysis"].get("count_other_in_hybrid", True)
        ids = []
        for st in self.included:
            vals = [v for v in st.get("ai_strategy") if count_other or v != OTHER]
            if len(set(vals)) >= 2:
                ids.append(st.id)
        return ids

    def dataset_usage(self) -> dict[str, dict[str, list[int]]]:
        """Dataset -> {"I": [ids introducing it], "E": [ids using it as existing]}."""
        out: dict[str, dict[str, list[int]]] = {}
        for st in self.included:
            for name, status in st.datasets:
                ids = out.setdefault(name, {"I": [], "E": []})[status]
                if st.id not in ids:
                    ids.append(st.id)
        return out

    def model_usage(self) -> dict[tuple[str, str], list[int]]:
        """(family, access) -> ids of the included studies that use a model of it."""
        usage: dict[tuple[str, str], list[int]] = {}
        for st in self.included:
            for pair in st.models:
                usage.setdefault(pair, []).append(st.id)
        return usage

    def by_id(self, sid: int) -> Study:
        for st in self.included + self.excluded + self.borderline:
            if st.id == sid:
                return st
        raise KeyError(sid)


# ---------------------------------------------------------------------------------------


def _normalize(facet: str, value: str) -> str | None:
    """Match a coded value to the codebook (case-insensitive); None if it is not there."""
    v = VALUE_ALIASES.get(facet, {}).get(value.strip().lower(), value.strip())
    for cand in FACETS[facet].values:
        if cand.lower() == v.lower():
            return cand
    return None


def canonical_dataset(raw_name: str, status: str) -> tuple[list[str], str | None]:
    """Map a dataset row to canonical names. Returns (names, status code) or ([], None) for
    rows that are only discussed and not used."""
    s = status.lower()
    if "not used" in s or "discussed only" in s:
        return [], None
    code = "I" if "introduced" in s else "E"
    name = re.sub(r"^Other:\s*", "", raw_name).strip()
    bare = name
    while True:  # drop parentheticals, innermost first: "Con-NF (... Con(NF) library)"
        stripped = re.sub(r"\s*\([^()]*\)", "", bare)
        if stripped == bare:
            break
        bare = stripped
    bare = bare.strip()
    lowered = DATASET_ALIASES.get(bare.lower())
    if lowered:
        return [lowered], code
    for known in KNOWN_DATASETS:
        if bare.lower() == known.lower():
            return [known], code
    if code == "E":
        # Rows such as "MMA, PDA, Lean Workbook": every known name the row mentions. A
        # name followed by "-", "#" or a word character is a different dataset
        # (miniF2F-Test, ProofNet#, MATH-500).
        found, text = [], bare
        for known in KNOWN_DATASETS:  # longest names are listed before their prefixes
            pat = rf"(?<![\w-]){re.escape(known)}(?![\w#+-])"
            if re.search(pat, text, flags=re.IGNORECASE):
                found.append(known)
                text = re.sub(pat, " ", text, flags=re.IGNORECASE)
        if found:
            return found, code
    return [bare], code


def _year(value: str) -> int | None:
    m = re.search(r"(19|20)\d{2}", value or "")
    return int(m.group(0)) if m else None


def load(config_path: Path) -> MappingData:
    config_path = config_path.resolve()
    base = config_path.parent
    config = tomllib.loads(config_path.read_text(encoding="utf-8"))
    config.setdefault("analysis", {})
    registry = {int(k): v for k, v in config.get("studies", {}).items()}
    decisions = {int(k): str(v).lower() for k, v in config.get("decisions", {}).items()}
    overrides = {int(k): v for k, v in config.get("overrides", {}).items()}

    raws = parse_dir((base / config["results_dir"]).resolve())
    warnings: list[str] = []
    seen: set[int] = set()
    included, excluded, borderline = [], [], []

    for raw in raws:
        if raw.study_id in seen:
            warnings.append(f"Study ID {raw.study_id} is used by more than one results file.")
        seen.add(raw.study_id)
        st = _build(raw, registry.get(raw.study_id, {}), warnings)
        if raw.study_id in decisions:
            st.decision = decisions[raw.study_id]
        _apply_overrides(st, overrides.get(raw.study_id, {}), warnings)
        if st.decision == "include":
            _check_included(st, raw, warnings)
            included.append(st)
        elif st.decision == "exclude":
            excluded.append(st)
        else:
            borderline.append(st)
            warnings.append(
                f"{st.ref()} is '{st.decision}': left out of all counts until a decision is "
                f"set in its results file or in [decisions] of config.toml."
            )

    data = MappingData(
        config=config,
        base=base,
        included=included,
        excluded=excluded,
        borderline=borderline,
        extra_exclusions=config.get("extra_fulltext_exclusions", []),
        warnings=warnings,
    )
    _check_corpus(data)
    return data


def _build(raw: RawStudy, reg: dict[str, Any], warnings: list[str]) -> Study:
    facets: dict[str, list[str]] = {}
    for key, vals in raw.values.items():
        norm = []
        for v in vals:
            n = _normalize(key, v)
            if n is None:
                warnings.append(
                    f"#{raw.study_id}: '{v}' is not a codebook value of {key} "
                    f"(kept as is; add it to codebook.py if it is a new category)."
                )
                n = v
            norm.append(n)
        facets[key] = norm
    for key in ("venue_type", "peer_review_status"):
        label = {"venue_type": "Venue type", "peer_review_status": "Peer review status"}[key]
        v = raw.bib.get(label, "")
        n = _normalize(key, v)
        if n is None and v:
            warnings.append(f"#{raw.study_id}: '{v}' is not a codebook value of {key}.")
        facets[key] = [n or v] if v else []

    datasets: list[tuple[str, str]] = []
    for name, status in raw.datasets:
        names, code = canonical_dataset(name, status)
        for n in names:
            if code and (n, code) not in datasets:
                datasets.append((n, code))

    models: list[tuple[str, str]] = []
    for row in raw.models:
        for pair in classify(row.get("Name", ""), row.get("Weights", "")):
            if pair not in models:
                models.append(pair)
    facets["model_access"] = [study_access(models)]

    return Study(
        id=raw.study_id,
        short=reg.get("short") or raw.title,
        cite=reg.get("cite", ""),
        venue_short=reg.get("venue") or raw.bib.get("Venue", ""),
        source=reg.get("source", "database"),
        title=raw.bib.get("Title") or raw.title,
        authors=raw.bib.get("Authors", ""),
        year=_year(raw.bib.get("Year first version", "")),
        venue=raw.bib.get("Venue", ""),
        decision=raw.decision,
        exclusion_codes=raw.exclusion_codes,
        facets=facets,
        others=raw.others,
        datasets=datasets,
        models=models,
        quality=raw.quality,
        text=raw.text,
        file=raw.path.name,
    )


def _apply_overrides(st: Study, ov: dict[str, Any], warnings: list[str]) -> None:
    for key, value in ov.items():
        if key == "year":
            st.year = int(value)
        elif key in ("venue", "venue_short", "short", "cite", "title", "decision"):
            setattr(st, key, value)
        elif key in FACETS:
            vals = value if isinstance(value, list) else [value]
            st.facets[key] = [_normalize(key, v) or v for v in vals]
        else:
            warnings.append(f"#{st.id}: unknown override '{key}' in config.toml.")


def _check_included(st: Study, raw: RawStudy, warnings: list[str]) -> None:
    for facet in FACETS.values():
        if facet.section and facet.section not in raw.sections:
            warnings.append(f"{st.ref()}: section '## {facet.section}' is missing.")
    objects = st.get("formalized_object")
    scope = (st.get("scope") or [None])[0]
    derived = derive_granularity(objects, scope)
    if st.get("granularity_level") and set(st.get("granularity_level")) != set(derived):
        warnings.append(
            f"{st.ref()}: coded granularity {st.get('granularity_level')} differs from the "
            f"Section 7.2 rule {derived} (the derived value is used)."
        )
    st.facets["granularity_level"] = derived
    if st.year is None:
        warnings.append(f"{st.ref()}: no year of first version.")
    if not st.cite:
        warnings.append(f"{st.ref()}: no BibTeX key in config.toml (tables print the name).")


def _check_corpus(data: MappingData) -> None:
    from .prisma import check_flow, compute_flow  # prisma imports this module

    data.warnings.extend(check_flow(compute_flow(data)))
    for st in data.included:
        if "preprint-only" in st.get("peer_review_status") or "preprint" in st.get("venue_type"):
            data.warnings.append(
                f"{st.ref()} is included but coded preprint-only. The methodology chapter "
                f"excludes non-peer-reviewed studies (E8): resolve its version or exclude it."
            )
    for q in data.config["analysis"].get("quality_items", []):
        missing = [st.id for st in data.included if q not in st.quality]
        if missing:
            data.warnings.append(f"Quality item {q} is missing for studies {missing}.")
