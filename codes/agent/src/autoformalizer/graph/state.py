"""Graph states and the runtime dependencies shared by all nodes."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from pydantic import BaseModel, Field

from autoformalizer.config import Settings
from autoformalizer.ingest.segment import Document, Unit
from autoformalizer.lean.checker import CheckResult, LeanChecker, LeanMessage
from autoformalizer.llm.models import LLM

Status = Literal["pending", "accepted", "failed", "skipped"]


@dataclass(frozen=True)
class Deps:
    llm: LLM
    lean: LeanChecker
    settings: Settings


class Analysis(BaseModel):
    formalize: bool = True
    name: str = ""
    """Suggested Lean name for the main declaration."""
    uses: list[str] = Field(default_factory=list)
    """Ids of earlier units this one relies on."""
    search: list[str] = Field(default_factory=list)
    """Terms to look up in Mathlib."""
    notes: str = ""


class Judgement(BaseModel):
    faithful: bool | None = None
    """``None`` when the judge gave no usable verdict."""
    score: float | None = None
    critique: str = ""


class EarlierUnit(BaseModel):
    """A unit processed before the current one, as seen by the current one."""

    id: str
    name: str
    summary: str
    status: Status
    lean: str = ""


class UnitState(BaseModel):
    unit: Unit
    macros: str = ""
    earlier: list[EarlierUnit] = Field(default_factory=list)
    ref_ids: list[str] = Field(default_factory=list)
    """Ids of earlier units referenced with ``\\ref``."""
    context: list[str] = Field(default_factory=list)
    """Lean code of all accepted earlier units, in order: what the draft is checked after."""
    analysis: Analysis | None = None
    hits: list[str] = Field(default_factory=list)
    dep_code: str = ""
    failed_deps: list[str] = Field(default_factory=list)
    draft: str = ""
    check: CheckResult | None = None
    repairs: int = 0
    redrafts: int = 0
    attempts: int = 0
    judge: Judgement | None = None
    best: str = ""
    """Last draft that compiled but was judged unfaithful: the fallback if redrafting fails."""
    best_check: CheckResult | None = None
    best_judge: Judgement | None = None
    errors: list[str] = Field(default_factory=list)
    status: Status = "pending"
    reason: str = ""


class UnitResult(BaseModel):
    unit_id: str
    name: str
    kind: str
    status: Status
    lean: str = ""
    """Accepted code, or the last draft when the unit failed."""
    attempts: int = 0
    redrafts: int = 0
    errors: list[str] = Field(default_factory=list)
    judge: Judgement | None = None
    sorries: int = 0
    proved: bool = False
    reason: str = ""


class ProveState(BaseModel):
    unit: Unit
    statement: str
    context: list[str] = Field(default_factory=list)
    draft: str = ""
    check: CheckResult | None = None
    attempts: int = 0
    proved: bool = False
    errors: list[str] = Field(default_factory=list)


class DocState(BaseModel):
    source: str
    """Path of the main ``.tex`` file, or ``<snippet>``."""
    text: str | None = None
    """LaTeX given directly instead of a file."""
    document: Document | None = None
    order: list[str] = Field(default_factory=list)
    results: dict[str, UnitResult] = Field(default_factory=dict)
    prove_queue: list[str] | None = None
    lean_file: str = ""
    final: CheckResult | None = None


CHECKPOINT_TYPES = [
    (cls.__module__, cls.__name__)
    for cls in (
        Analysis,
        CheckResult,
        DocState,
        Document,
        EarlierUnit,
        Judgement,
        LeanMessage,
        ProveState,
        Unit,
        UnitResult,
        UnitState,
    )
]
"""Our types that LangGraph may deserialize from checkpoints."""
