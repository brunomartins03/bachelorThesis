import json
import threading
from pathlib import Path

import pytest

from autoformalizer.fake_server import make_server
from autoformalizer.llm import ClaudeCodeChatModel, ClaudeCodeError, LLMSpec, make_llm


def test_fake_provider_cycles_responses() -> None:
    llm = make_llm(LLMSpec("fake", fake_responses=("a", "b")))
    assert [llm.invoke("x").text for _ in range(3)] == ["a", "b", "a"]


def test_openai_compatible_provider_against_fake_server() -> None:
    """The path used for API providers and local servers (vLLM, llama.cpp, Ollama /v1, ...)."""
    server = make_server(["```lean\ntheorem t : True := trivial\n```"])
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        llm = make_llm(
            LLMSpec(
                "openai",
                model="local-model",
                base_url=f"http://127.0.0.1:{server.server_port}/v1",
                api_key="dummy",
                temperature=0.0,
                options={"top_p": 0.95, "max_tokens": 64},
            )
        )
        reply = llm.invoke([("system", "be brief"), ("human", "formalize")])
    finally:
        server.shutdown()
    assert "theorem t" in reply.text
    request = server.requests[0]  # type: ignore[attr-defined]
    assert request["model"] == "local-model"
    assert (request["top_p"], request["max_completion_tokens"]) == (0.95, 64)
    assert [m["role"] for m in request["messages"]] == ["system", "user"]


def test_non_fake_provider_needs_model() -> None:
    with pytest.raises(ValueError):
        make_llm(LLMSpec("openai"))


def _fake_claude(tmp_path: Path, payload: dict[str, object], code: int = 0) -> str:
    """A stand-in ``claude`` executable that records its argv/stdin and prints ``payload``."""
    script = tmp_path / "claude"
    script.write_text(
        "#!/usr/bin/env python3\n"
        "import json, sys\n"
        f"open({str(tmp_path / 'call.json')!r}, 'w').write("
        "json.dumps({'argv': sys.argv[1:], 'stdin': sys.stdin.read()}))\n"
        f"print({json.dumps(json.dumps(payload))})\n"
        f"sys.exit({code})\n"
    )
    script.chmod(0o755)
    return str(script)


def test_claude_code_model_invocation(tmp_path: Path) -> None:
    payload = {
        "result": "```lean\nexample : True := trivial\n```",
        "is_error": False,
        "usage": {"input_tokens": 3, "cache_read_input_tokens": 2, "output_tokens": 5},
        "total_cost_usd": 0.01,
    }
    llm = ClaudeCodeChatModel(model="haiku", executable=_fake_claude(tmp_path, payload))
    reply = llm.invoke([("system", "SYS"), ("human", "PROMPT")])
    call = json.loads((tmp_path / "call.json").read_text())

    assert reply.text == payload["result"]
    assert reply.usage_metadata == {"input_tokens": 5, "output_tokens": 5, "total_tokens": 10}
    assert call["stdin"] == "PROMPT"
    argv = call["argv"]
    assert argv[argv.index("--system-prompt") + 1] == "SYS"
    assert argv[argv.index("--model") + 1] == "haiku"
    assert argv[argv.index("--tools") + 1] == ""


def test_claude_code_model_reports_errors(tmp_path: Path) -> None:
    exe = _fake_claude(tmp_path, {"result": "rate limited", "is_error": True}, code=1)
    with pytest.raises(ClaudeCodeError, match="rate limited"):
        ClaudeCodeChatModel(executable=exe).invoke("x")
