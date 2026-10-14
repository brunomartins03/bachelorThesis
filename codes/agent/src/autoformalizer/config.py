"""Settings: defaults, overridden by a YAML file, overridden by ``AF_*`` env vars."""

from __future__ import annotations

from pathlib import Path
from typing import Any, Literal

import yaml
from pydantic import BaseModel, Field
from pydantic_settings import BaseSettings, SettingsConfigDict

Role = Literal["planner", "formalizer", "repairer", "judge", "prover"]
ROLES: tuple[Role, ...] = ("planner", "formalizer", "repairer", "judge", "prover")


class ModelSpec(BaseModel):
    """One chat model, as understood by ``langchain.chat_models.init_chat_model``."""

    provider: str = "ollama"
    model: str = "qwen3:8b"
    base_url: str | None = "http://localhost:11434"
    api_key_env: str | None = None
    temperature: float = 0.2
    max_tokens: int | None = None
    extra: dict[str, Any] = Field(
        default_factory=lambda: {"reasoning": False, "num_ctx": 16384, "num_predict": 4096}
    )


class ModelsConfig(BaseModel):
    default: ModelSpec = Field(default_factory=ModelSpec)
    planner: ModelSpec | None = None
    formalizer: ModelSpec | None = None
    repairer: ModelSpec | None = None
    judge: ModelSpec | None = None
    prover: ModelSpec | None = None

    def for_role(self, role: Role) -> ModelSpec:
        spec: ModelSpec | None = getattr(self, role)
        return spec or self.default


class LeanConfig(BaseModel):
    url: str = "http://127.0.0.1:8765"
    timeout: float = 120.0
    header: str = "import Mathlib\nset_option autoImplicit false"
    """Header of the assembled file; must match the service's ``LEAN_HEADER``."""


class Budgets(BaseModel):
    repairs: int = 3
    """Repair attempts after a draft fails to compile."""
    redrafts: int = 1
    """New drafts after the judge rejects a compiling draft."""
    proof_attempts: int = 2
    """Attempts (including repairs) per unit in the proving stage."""
    context_chars: int = 6000
    """Max characters of dependency Lean code put into a prompt."""
    prose_chars: int = 1500
    """Max characters of prose preceding a unit put into a prompt."""
    search_hits: int = 8
    """Mathlib names per search term put into a prompt."""


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="AF_", env_nested_delimiter="__")

    models: ModelsConfig = Field(default_factory=ModelsConfig)
    lean: LeanConfig = Field(default_factory=LeanConfig)
    budgets: Budgets = Field(default_factory=Budgets)
    judge: bool = True
    prove: bool = True
    output_dir: Path = Path("/mnt/sda4/runs/autoformalizer")


def load_settings(path: Path | None = None, **overrides: Any) -> Settings:
    """Load settings from an optional YAML file; env vars and ``overrides`` win."""
    data: dict[str, Any] = {}
    if path is not None:
        data = yaml.safe_load(path.read_text()) or {}
    # Init kwargs beat env vars in pydantic-settings, so apply env on top manually.
    from_env = Settings().model_dump(exclude_unset=True)
    return Settings(**_merge(_merge(data, from_env), overrides))


def _merge(base: dict[str, Any], top: dict[str, Any]) -> dict[str, Any]:
    out = dict(base)
    for k, v in top.items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = _merge(out[k], v)
        else:
            out[k] = v
    return out
