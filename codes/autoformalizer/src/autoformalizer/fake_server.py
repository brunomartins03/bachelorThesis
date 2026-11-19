"""A fake OpenAI-compatible chat server with canned answers.

It stands in for an API provider or a local model server (vLLM, llama.cpp, Ollama's ``/v1``, ...),
so the ``openai`` provider path -- HTTP included -- can be exercised without a real model::

    python -m autoformalizer.fake_server --port 8765 &
    autoformalizer formalize --provider openai --model fake \\
        --base-url http://127.0.0.1:8765/v1 --api-key dummy 'There are infinitely many primes.'
"""

from __future__ import annotations

import argparse
import itertools
import json
import threading
from collections.abc import Iterator, Sequence
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any

from autoformalizer.llm import DEFAULT_FAKE_RESPONSE


def make_server(
    responses: Sequence[str] = (DEFAULT_FAKE_RESPONSE,), host: str = "127.0.0.1", port: int = 0
) -> ThreadingHTTPServer:
    """A server answering ``POST /v1/chat/completions`` with ``responses`` in a cycle.

    Received request bodies are kept in ``server.requests`` (a list) for inspection.
    """
    cycle: Iterator[str] = itertools.cycle(responses)
    lock = threading.Lock()
    received: list[dict[str, Any]] = []

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self) -> None:
            self._reply({"object": "list", "data": [{"id": "fake", "object": "model"}]})

        def do_POST(self) -> None:
            body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))))
            with lock:
                received.append(body)
                content = next(cycle)
            self._reply(
                {
                    "id": f"chatcmpl-fake-{len(received)}",
                    "object": "chat.completion",
                    "created": 0,
                    "model": body.get("model", "fake"),
                    "choices": [
                        {
                            "index": 0,
                            "finish_reason": "stop",
                            "message": {"role": "assistant", "content": content},
                        }
                    ],
                    "usage": {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0},
                }
            )

        def _reply(self, payload: dict[str, Any]) -> None:
            data = json.dumps(payload).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def log_message(self, format: str, *args: Any) -> None:
            pass

    server = ThreadingHTTPServer((host, port), Handler)
    server.requests = received  # type: ignore[attr-defined]
    return server


def main(argv: Sequence[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--response", action="append", help="canned answer (repeatable; cycled)")
    args = parser.parse_args(argv)
    server = make_server(args.response or [DEFAULT_FAKE_RESPONSE], args.host, args.port)
    print(f"fake OpenAI-compatible server on http://{args.host}:{server.server_port}/v1")
    server.serve_forever()


if __name__ == "__main__":
    main()
