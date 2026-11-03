from __future__ import annotations

from collections.abc import Iterator

import pytest

from autoformalizer.lean import Diagnostic, LeanChecker, LeanServer


class StubChecker(LeanChecker):
    """Pretends to be Lean: ``bad`` on a line is an error, ``sorry`` gives Lean's warning."""

    def __init__(self) -> None:
        super().__init__()
        self.texts: list[str] = []

    def _run(self, text: str) -> tuple[list[Diagnostic], bool]:
        self.texts.append(text)
        diagnostics = []
        for i, line in enumerate(text.splitlines(), 1):
            if "bad" in line:
                diagnostics.append(Diagnostic("error", i, 0, "unknown identifier 'bad'"))
            if "sorry" in line:
                diagnostics.append(Diagnostic("warning", i, 8, "declaration uses `sorry`"))
        return diagnostics, False


@pytest.fixture
def stub_checker() -> StubChecker:
    return StubChecker()


@pytest.fixture(scope="session")
def lean_server() -> Iterator[LeanServer]:
    with LeanServer(timeout=120) as server:
        yield server
