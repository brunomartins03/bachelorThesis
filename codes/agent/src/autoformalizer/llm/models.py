"""Per-role chat models and a small client that renders prompts and traces calls."""

from __future__ import annotations

import os
import time
from collections.abc import Mapping
from functools import cache
from pathlib import Path
from typing import Any

from jinja2 import Environment, PackageLoader, StrictUndefined
from langchain.chat_models import init_chat_model
from langchain_core.language_models import BaseChatModel
from langchain_core.messages import HumanMessage, SystemMessage

from autoformalizer.config import ROLES, ModelSpec, Role, Settings
from autoformalizer.llm.trace import Tracer


def build_model(spec: ModelSpec) -> BaseChatModel:
    kwargs: dict[str, Any] = {"temperature": spec.temperature, **spec.extra}
    if spec.base_url:
        kwargs["base_url"] = spec.base_url
    if spec.api_key_env:
        kwargs["api_key"] = os.environ[spec.api_key_env]
    if spec.max_tokens is not None:
        kwargs["max_tokens"] = spec.max_tokens
    model = init_chat_model(spec.model, model_provider=spec.provider, **kwargs)
    assert isinstance(model, BaseChatModel)
    return model


@cache
def _templates() -> Environment:
    return Environment(
        loader=PackageLoader("autoformalizer", "prompts"),
        undefined=StrictUndefined,
        keep_trailing_newline=True,
        trim_blocks=True,
        lstrip_blocks=True,
    )


def render(template: str, **values: Any) -> str:
    return _templates().get_template(template).render(**values).strip()


class LLM:
    """Chat models per role. ``ask`` renders ``<task>.system.j2`` and ``<task>.user.j2``."""

    def __init__(self, models: Mapping[Role, BaseChatModel], tracer: Tracer | None = None) -> None:
        self.models = dict(models)
        self.tracer = tracer or Tracer(None)

    @classmethod
    def from_settings(cls, settings: Settings, trace_path: Path | None = None) -> LLM:
        built: dict[str, BaseChatModel] = {}
        models: dict[Role, BaseChatModel] = {}
        for role in ROLES:
            spec = settings.models.for_role(role)
            key = spec.model_dump_json()
            if key not in built:
                built[key] = build_model(spec)
            models[role] = built[key]
        return cls(models, Tracer(trace_path))

    def ask(self, role: Role, task: str, **values: Any) -> str:
        system = render(f"{task}.system.j2", **values)
        user = render(f"{task}.user.j2", **values)
        start = time.monotonic()
        response = self.models[role].invoke([SystemMessage(system), HumanMessage(user)])
        text = response.text if isinstance(response.text, str) else str(response.content)
        self.tracer.log(
            "llm",
            role=role,
            task=task,
            system=system,
            user=user,
            response=text,
            latency=time.monotonic() - start,
            usage=getattr(response, "usage_metadata", None),
        )
        return text
