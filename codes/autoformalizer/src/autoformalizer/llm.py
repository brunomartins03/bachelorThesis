"""Model-agnostic chat-model factory.

Every backend is a LangChain ``BaseChatModel``, so the graphs never know which one they use:

* ``fake``         -- canned responses, for tests and dry runs;
* ``claude-code``  -- the local ``claude`` CLI in print mode, used as a plain LLM (no tools);
* anything else    -- delegated to :func:`langchain.chat_models.init_chat_model`, e.g.
  ``openai`` (also any OpenAI-compatible server: vLLM, llama.cpp, LM Studio, Ollama's ``/v1``,
  OpenRouter, ...), ``anthropic``, ``ollama``, ``google_genai``, ...
"""

from __future__ import annotations

import json
import subprocess
import tempfile
from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field
from typing import Any

from langchain_core.callbacks import CallbackManagerForLLMRun
from langchain_core.language_models import BaseChatModel
from langchain_core.language_models.fake_chat_models import FakeListChatModel
from langchain_core.messages import AIMessage, BaseMessage, SystemMessage
from langchain_core.outputs import ChatGeneration, ChatResult

DEFAULT_FAKE_RESPONSE = "```lean\nexample : True := trivial\n```"


@dataclass(frozen=True)
class LLMSpec:
    provider: str
    model: str | None = None
    base_url: str | None = None
    api_key: str | None = None
    temperature: float | None = None
    fake_responses: Sequence[str] = field(default_factory=tuple)
    options: Mapping[str, Any] = field(default_factory=dict)  # extra chat-model kwargs

    def label(self) -> str:
        return f"{self.provider}:{self.model}" if self.model else self.provider


class ClaudeCodeError(RuntimeError):
    pass


class ClaudeCodeChatModel(BaseChatModel):
    """Claude Code (``claude -p``) as a stateless text-in/text-out chat model.

    Tools, MCP servers, settings and session persistence are disabled, so each call is a single
    model turn. Conversations are flattened into one prompt; system messages become
    ``--system-prompt``.
    """

    model: str | None = None
    executable: str = "claude"
    timeout: float = 900.0

    @property
    def _llm_type(self) -> str:
        return "claude-code"

    def _generate(
        self,
        messages: list[BaseMessage],
        stop: list[str] | None = None,
        run_manager: CallbackManagerForLLMRun | None = None,
        **kwargs: Any,
    ) -> ChatResult:
        system = "\n\n".join(m.text for m in messages if isinstance(m, SystemMessage))
        turns = [m for m in messages if not isinstance(m, SystemMessage)]
        if len(turns) == 1:
            prompt = str(turns[0].text)
        else:
            prompt = "\n\n".join(f"[{m.type}]\n{m.text}" for m in turns)

        cmd = [
            self.executable,
            "-p",
            "--output-format",
            "json",
            "--tools",
            "",
            "--no-session-persistence",
            "--strict-mcp-config",
            "--setting-sources",
            "",
        ]
        if system:
            cmd += ["--system-prompt", system]
        if self.model:
            cmd += ["--model", self.model]

        # A neutral cwd keeps the caller's project CLAUDE.md out of the prompt.
        with tempfile.TemporaryDirectory() as cwd:
            proc = subprocess.run(
                cmd, input=prompt, capture_output=True, text=True, timeout=self.timeout, cwd=cwd
            )
        try:
            data = json.loads(proc.stdout)
        except json.JSONDecodeError as exc:
            raise ClaudeCodeError(
                f"claude exited {proc.returncode}: {proc.stderr.strip() or proc.stdout.strip()}"
            ) from exc
        if proc.returncode or data.get("is_error"):
            raise ClaudeCodeError(f"claude failed: {data.get('result') or proc.stderr.strip()}")

        usage = data.get("usage", {})
        input_tokens = (
            usage.get("input_tokens", 0)
            + usage.get("cache_read_input_tokens", 0)
            + usage.get("cache_creation_input_tokens", 0)
        )
        output_tokens = usage.get("output_tokens", 0)
        message = AIMessage(
            content=data["result"],
            usage_metadata={
                "input_tokens": input_tokens,
                "output_tokens": output_tokens,
                "total_tokens": input_tokens + output_tokens,
            },
            response_metadata={"cost_usd": data.get("total_cost_usd"), "model": self.model},
        )
        return ChatResult(generations=[ChatGeneration(message=message)])


def make_llm(spec: LLMSpec) -> BaseChatModel:
    if spec.provider == "fake":
        return FakeListChatModel(responses=list(spec.fake_responses) or [DEFAULT_FAKE_RESPONSE])
    if spec.provider == "claude-code":
        return ClaudeCodeChatModel(model=spec.model)

    from langchain.chat_models import init_chat_model

    if not spec.model:
        raise ValueError(f"provider {spec.provider!r} needs a model name")
    kwargs: dict[str, Any] = dict(spec.options)
    if spec.base_url:
        kwargs["base_url"] = spec.base_url
    if spec.api_key:
        kwargs["api_key"] = spec.api_key
    if spec.temperature is not None:
        kwargs["temperature"] = spec.temperature
    model = init_chat_model(spec.model, model_provider=spec.provider, **kwargs)
    assert isinstance(model, BaseChatModel)
    return model
