"""Checking Lean code: the protocol, the HTTP client and a fake for tests."""

from __future__ import annotations

from collections.abc import Callable, Sequence
from typing import Any, Protocol

import httpx
from pydantic import BaseModel, Field

from autoformalizer.llm.trace import Tracer


class LeanMessage(BaseModel):
    severity: str
    data: str
    line: int | None = None
    column: int | None = None

    def render(self) -> str:
        where = f"line {self.line}, col {self.column}: " if self.line is not None else ""
        return f"{self.severity}: {where}{self.data}"


class CheckResult(BaseModel):
    ok: bool
    messages: list[LeanMessage] = Field(default_factory=list)
    sorries: int = 0
    context_error: int | None = None
    elapsed: float = 0.0

    @property
    def errors(self) -> list[LeanMessage]:
        return [m for m in self.messages if m.severity == "error"]

    def error_text(self, limit: int = 10) -> str:
        return "\n".join(m.render() for m in self.errors[:limit])


class LeanChecker(Protocol):
    def check(self, code: str, context: Sequence[str] = ()) -> CheckResult:
        """Elaborate ``code`` after the ``context`` chunks (each already accepted)."""
        ...

    def search(self, query: str, limit: int = 10) -> list[str]:
        """Mathlib declaration names matching ``query``."""
        ...

    def health(self) -> dict[str, Any]: ...


class HttpLeanChecker:
    def __init__(self, url: str, timeout: float = 120.0) -> None:
        self.timeout = timeout
        # Extra headroom: the service may wait for a free worker before running.
        self.client = httpx.Client(base_url=url, timeout=timeout * 3 + 30)

    def check(self, code: str, context: Sequence[str] = ()) -> CheckResult:
        r = self.client.post(
            "/check", json={"code": code, "context": list(context), "timeout": self.timeout}
        )
        r.raise_for_status()
        return parse_check_response(r.json())

    def search(self, query: str, limit: int = 10) -> list[str]:
        r = self.client.post("/search", json={"query": query, "limit": limit})
        r.raise_for_status()
        return list(r.json()["results"])

    def health(self) -> dict[str, Any]:
        r = self.client.get("/health")
        r.raise_for_status()
        return dict(r.json())


def parse_check_response(data: dict[str, Any]) -> CheckResult:
    messages = []
    for m in data.get("messages", []):
        pos = m.get("pos") or {}
        messages.append(
            LeanMessage(
                severity=m.get("severity", "error"),
                data=m.get("data", ""),
                line=pos.get("line"),
                column=pos.get("column"),
            )
        )
    return CheckResult(
        ok=bool(data["ok"]),
        messages=messages,
        sorries=len(data.get("sorries", [])),
        context_error=data.get("context_error"),
        elapsed=float(data.get("elapsed", 0.0)),
    )


class FakeLeanChecker:
    """Checker for tests: ``rule(code)`` decides the result; records every call."""

    def __init__(
        self,
        rule: Callable[[str], CheckResult] | None = None,
        names: Sequence[str] = (),
    ) -> None:
        self.rule = rule or (lambda code: CheckResult(ok=True, sorries=code.count("sorry")))
        self.names = list(names)
        self.calls: list[tuple[str, tuple[str, ...]]] = []

    def check(self, code: str, context: Sequence[str] = ()) -> CheckResult:
        self.calls.append((code, tuple(context)))
        return self.rule(code)

    def search(self, query: str, limit: int = 10) -> list[str]:
        q = query.lower()
        return [n for n in self.names if q in n.lower()][:limit]

    def health(self) -> dict[str, Any]:
        return {"status": "ok", "fake": True}


class TracedChecker:
    """Wraps a checker and logs every check to a :class:`Tracer`."""

    def __init__(self, inner: LeanChecker, tracer: Tracer) -> None:
        self.inner = inner
        self.tracer = tracer

    def check(self, code: str, context: Sequence[str] = ()) -> CheckResult:
        result = self.inner.check(code, context)
        self.tracer.log(
            "lean",
            code=code,
            context_chunks=len(context),
            ok=result.ok,
            sorries=result.sorries,
            errors=result.error_text(),
            elapsed=result.elapsed,
        )
        return result

    def search(self, query: str, limit: int = 10) -> list[str]:
        return self.inner.search(query, limit)

    def health(self) -> dict[str, Any]:
        return self.inner.health()
