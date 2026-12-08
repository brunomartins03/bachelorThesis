"""Controlled vocabulary of the extraction form (mapping-protocol.md, Section 7).

Each facet names the section of the extraction form it comes from (its column in
studies.csv is the facet key), the order in
which its values are shown, and the label used in charts and tables. A value outside the
vocabulary is kept as it is and reported as a warning, so a new category shows up in the
summary instead of being dropped. Values written as "Other: <description>" are counted as
"Other"; the description is kept for the tables.

To add a category: add it to `values` (in display order) and give it a label.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class Facet:
    key: str
    section: str  # section of the extraction form; empty for derived facets
    multi: bool
    values: tuple[str, ...]  # codebook values, in display order
    labels: dict[str, str] = field(default_factory=dict)  # codebook value -> display label
    abbrev: dict[str, str] = field(default_factory=dict)  # for the wide per-study table
    title: str = ""

    def label(self, value: str) -> str:
        return self.labels.get(value, value)

    def short(self, value: str) -> str:
        return self.abbrev.get(value, self.label(value))


OTHER = "Other"

FACETS: dict[str, Facet] = {}


def _add(f: Facet) -> None:
    FACETS[f.key] = f


_add(Facet(
    key="paper_type",
    section="Paper type",
    multi=False,
    title="Paper type",
    values=("method", "method+resource", "resource", "evaluation-only"),
    labels={
        "method": "Method",
        "method+resource": "Method + resource",
        "resource": "Resource",
        "evaluation-only": "Evaluation only",
    },
))

_add(Facet(
    key="ai_strategy",
    section="AI strategy",
    multi=True,
    title="AI strategy",
    values=(
        "prompting",
        "fine-tuning",
        "reinforcement-learning",
        "retrieval-augmented",
        "fixed-pipeline-with-feedback",
        "agentic",
        "multi-agent",
        "neuro-symbolic",
        "pre-LLM neural",
        "data-synthesis",
        OTHER,
    ),
    labels={
        "prompting": "Prompting",
        "fine-tuning": "Fine-tuning",
        "reinforcement-learning": "Reinforcement learning",
        "retrieval-augmented": "Retrieval-augmented",
        "fixed-pipeline-with-feedback": "Fixed pipeline with feedback",
        "agentic": "Agentic",
        "multi-agent": "Multi-agent",
        "neuro-symbolic": "Neuro-symbolic",
        "pre-LLM neural": "Pre-LLM neural",
        "data-synthesis": "Training-data synthesis",
        OTHER: "Other",
    },
    abbrev={
        "prompting": "PR",
        "fine-tuning": "FT",
        "reinforcement-learning": "RL",
        "retrieval-augmented": "RAG",
        "fixed-pipeline-with-feedback": "FP",
        "agentic": "AG",
        "multi-agent": "MA",
        "neuro-symbolic": "NS",
        "pre-LLM neural": "NN",
        "data-synthesis": "DS",
        OTHER: "O",
    },
))

_add(Facet(
    key="feedback_signals",
    section="Feedback signals",
    multi=True,
    title="Feedback signal",
    values=(
        "compiler/type-checker errors",
        "back-translation consistency",
        "semantic equivalence check",
        "proof search/prover result",
        "LLM critic/judge",
        "human feedback",
        "none",
    ),
    labels={
        "compiler/type-checker errors": "Compiler / type-checker errors",
        "back-translation consistency": "Back-translation consistency",
        "semantic equivalence check": "Semantic equivalence check",
        "proof search/prover result": "Prover result",
        "LLM critic/judge": "LLM critic / judge",
        "human feedback": "Human feedback",
        "none": "None",
    },
))

_add(Facet(
    key="formalized_object",
    section="Formalized object",
    multi=True,
    title="Formalized object",
    values=("expression/formula", "definition", "theorem/lemma statement", "proof", OTHER),
    labels={
        "expression/formula": "Expression / formula",
        "definition": "Definition",
        "theorem/lemma statement": "Statement",
        "proof": "Proof",
        OTHER: "Other",
    },
))

_add(Facet(
    key="scope",
    section="Scope",
    multi=False,
    title="Scope",
    values=("single item", "set of independent problems", "section/chapter", "whole document"),
    labels={
        "single item": "Single item",
        "set of independent problems": "Independent problems",
        "section/chapter": "Section / chapter",
        "whole document": "Whole document",
    },
))

# Derived from formalized_object x scope (protocol Section 7.2); never coded by hand.
_add(Facet(
    key="granularity_level",
    section="Granularity level (derived)",
    multi=True,
    title="Granularity level",
    values=("Expression", "Definition", "Statement", "Proof", "Section", "Document", OTHER),
    abbrev={
        "Expression": "Exp",
        "Definition": "Def",
        "Statement": "Stm",
        "Proof": "Prf",
        "Section": "Sec",
        "Document": "Doc",
        OTHER: "O",
    },
))

_add(Facet(
    key="input_domain",
    section="Input domain",
    multi=False,
    title="Input domain",
    values=(
        "competition math",
        "textbook/undergraduate",
        "graduate/research-level",
        "mixed",
        OTHER,
    ),
    labels={
        "competition math": "Competition",
        "textbook/undergraduate": "Textbook / undergraduate",
        "graduate/research-level": "Graduate / research",
        "mixed": "Mixed",
        OTHER: "Other",
    },
))

_add(Facet(
    key="input_format",
    section="Input format",
    multi=True,
    title="Input format",
    values=("natural language", "LaTeX", "PDF", OTHER),
    labels={"natural language": "Natural language", OTHER: "Other"},
))

_add(Facet(
    key="target_formal_system",
    section="Target formal system",
    multi=True,
    title="Target formal system",
    values=(
        "Lean 4",
        "Lean 3",
        "Isabelle/HOL",
        "Coq/Rocq",
        "Metamath",
        "HOL Light",
        "ACL2",
        OTHER,
    ),
    labels={"Coq/Rocq": "Coq / Rocq"},
    abbrev={
        "Lean 4": "L4",
        "Lean 3": "L3",
        "Isabelle/HOL": "Isa",
        "Coq/Rocq": "Coq",
        "Metamath": "MM",
        "HOL Light": "HOL",
        "ACL2": "ACL2",
        OTHER: "O",
    },
))

_add(Facet(
    key="evaluation_types",
    section="Evaluation types",
    multi=True,
    title="Evaluation type",
    values=("syntactic", "semantic-automatic", "semantic-human", "downstream"),
    labels={
        "syntactic": "Syntactic",
        "semantic-automatic": "Semantic (automatic)",
        "semantic-human": "Semantic (human)",
        "downstream": "Downstream",
    },
    abbrev={
        "syntactic": "Syn",
        "semantic-automatic": "SemA",
        "semantic-human": "SemH",
        "downstream": "Down",
    },
))

_add(Facet(
    key="human_in_the_loop",
    section="Human in the loop",
    multi=False,
    title="Human in the loop",
    values=("fully automatic", "human only in evaluation", "human assists during generation"),
    labels={
        "fully automatic": "Fully automatic",
        "human only in evaluation": "Human only in evaluation",
        "human assists during generation": "Human assists generation",
    },
    abbrev={
        "fully automatic": "Auto",
        "human only in evaluation": "H-eval",
        "human assists during generation": "H-gen",
    },
))

# Derived from the "Models used" table (models.py), not read from a section of its own.
_add(Facet(
    key="model_access",
    section="",
    multi=False,
    title="Model weights",
    values=("open-only", "closed-only", "open-and-closed", "not-determinable"),
    labels={
        "open-only": "Open weights only",
        "closed-only": "Closed models only",
        "open-and-closed": "Open and closed",
        "not-determinable": "Not determinable",
    },
))

_add(Facet(
    key="research_type",
    section="Research type",
    multi=False,
    title="Research type",
    values=(
        "validation research",
        "evaluation research",
        "solution proposal",
        "philosophical",
        "opinion",
        "experience report",
    ),
    labels={
        "validation research": "Validation research",
        "evaluation research": "Evaluation research",
        "solution proposal": "Solution proposal",
        "philosophical": "Philosophical paper",
        "opinion": "Opinion paper",
        "experience report": "Experience report",
    },
))

_add(Facet(
    key="research_method",
    section="Research method",
    multi=False,
    title="Research method",
    values=(
        "controlled experiment/benchmark evaluation",
        "case study",
        "survey",
        "simulation",
        "mathematical analysis",
        "prototyping",
        OTHER,
    ),
    labels={
        "controlled experiment/benchmark evaluation": "Controlled experiment / benchmark",
        "case study": "Case study",
        "survey": "Survey",
        "simulation": "Simulation",
        "mathematical analysis": "Mathematical analysis",
        "prototyping": "Prototyping",
        OTHER: "Other",
    },
))

# Bibliographic facets. Venue type and peer-review status come from the bibliographic table.
_add(Facet(
    key="venue_type",
    section="",
    multi=False,
    title="Venue type",
    values=("conference", "journal", "workshop", "preprint"),
    labels={
        "conference": "Conference",
        "journal": "Journal",
        "workshop": "Workshop",
        "preprint": "Preprint",
    },
))

_add(Facet(
    key="peer_review_status",
    section="",
    multi=False,
    title="Peer-review status",
    values=("peer-reviewed", "preprint-only"),
    labels={"peer-reviewed": "Peer-reviewed", "preprint-only": "Preprint only"},
))

# Columns of studies.csv read as free text (not counted against a vocabulary).
TEXT_SECTIONS = {
    "context_handling": "Context handling",
    "libraries_used": "Libraries used",
    "metrics": "Metrics",
    "headline_results": "Headline results",
    "stated_limitations": "Stated limitations",
    "stated_future_work": "Stated future work",
    "document_level_relevance": "Document-level relevance",
    "candidate_keywords": "Candidate keywords",
}

# Ordered scale of granularity levels (protocol Section 7.2) and the derivation rule.
OBJECT_TO_LEVEL = {
    "expression/formula": "Expression",
    "definition": "Definition",
    "theorem/lemma statement": "Statement",
    "proof": "Proof",
    OTHER: OTHER,
}


def derive_granularity(objects: list[str], scope: str | None) -> list[str]:
    """Protocol Section 7.2: scope decides Document/Section, otherwise the objects do."""
    if scope == "whole document":
        return ["Document"]
    if scope == "section/chapter":
        return ["Section"]
    levels = {OBJECT_TO_LEVEL.get(o, OTHER) for o in objects}
    order = FACETS["granularity_level"].values
    return [lv for lv in order if lv in levels]
