"""Compile candidate Lean code against Mathlib and report diagnostics.

Two backends with the same interface:

* :class:`LeanServer` (default) keeps one ``lean --server`` process alive. Mathlib is imported once
  (minutes on a small machine); afterwards each check only re-elaborates what changed, which takes
  well under a second for typical candidates.
* :class:`LeanChecker` runs a fresh ``lean --json`` per check: simpler and stateless, but pays the
  full ``import Mathlib`` cost every time.
"""

from __future__ import annotations

import json
import os
import queue
import re
import subprocess
import tempfile
import threading
import time
from dataclasses import dataclass, field
from functools import cached_property
from pathlib import Path
from types import TracebackType
from typing import IO, Any, Self

HEADER = "import Mathlib\n\n"
DEFAULT_WORKSPACE = Path(__file__).resolve().parents[2] / "lean_workspace"

_SORRY_RE = re.compile(r"declaration uses ['`]sorry['`]")
_AXIOM_RE = re.compile(r"^\s*(?:private\s+|protected\s+)?axiom\s", re.M)
_DECL_RE = re.compile(
    r"^\s*(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial|unsafe)\s+)*"
    r"(?:theorem|lemma|def|abbrev|instance|example|structure|class|inductive|opaque)\b",
    re.M,
)
_LSP_SEVERITY = {1: "error", 2: "warning", 3: "information", 4: "information"}


@dataclass(frozen=True)
class Diagnostic:
    severity: str  # "error" | "warning" | "information"
    line: int  # 1-based, relative to the candidate code (<= 0: inside header/context)
    column: int
    message: str


@dataclass
class CheckResult:
    diagnostics: list[Diagnostic] = field(default_factory=list)
    seconds: float = 0.0
    timed_out: bool = False

    @property
    def errors(self) -> list[Diagnostic]:
        return [d for d in self.diagnostics if d.severity == "error"]

    @property
    def compiles(self) -> bool:
        return not self.timed_out and not self.errors

    @property
    def uses_sorry(self) -> bool:
        """Whether the candidate itself uses ``sorry`` (earlier statements in the context may)."""
        return any(_SORRY_RE.search(d.message) for d in self.diagnostics if d.line >= 1)

    def feedback(self, max_chars: int = 4000) -> str:
        """Errors (else warnings) formatted for the LLM, truncated to ``max_chars``."""
        if self.timed_out:
            return "Lean timed out while checking the code (it may be too slow to elaborate)."
        shown = self.errors or [d for d in self.diagnostics if d.severity == "warning"]
        text = "\n\n".join(
            f"{d.severity} at line {d.line}, col {d.column}:\n{d.message}" for d in shown
        )
        return text[:max_chars] + ("\n... (truncated)" if len(text) > max_chars else "")

    def to_dict(self) -> dict[str, object]:
        return {
            "compiles": self.compiles,
            "uses_sorry": self.uses_sorry,
            "timed_out": self.timed_out,
            "lean_seconds": round(self.seconds, 2),
            "errors": [d.message for d in self.errors],
        }


class LeanChecker:
    """Checks ``import Mathlib`` + ``context`` + ``code`` with a fresh ``lean`` per call."""

    def __init__(self, workspace: Path = DEFAULT_WORKSPACE, timeout: float = 300.0) -> None:
        self.workspace = workspace
        self.timeout = timeout

    @cached_property
    def _env(self) -> dict[str, str]:
        out = subprocess.run(
            ["lake", "env", "printenv", "LEAN_PATH"],
            cwd=self.workspace,
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()
        return {**os.environ, "LEAN_PATH": out}

    def check(self, code: str, context: str = "") -> CheckResult:
        if _AXIOM_RE.search(code):
            return CheckResult([Diagnostic("error", 1, 0, "`axiom` declarations are not allowed.")])
        if not _DECL_RE.search(code):
            return CheckResult(
                [Diagnostic("error", 1, 0, "The code contains no Lean declaration.")]
            )

        prefix = HEADER + (context.rstrip() + "\n\n" if context.strip() else "")
        offset = prefix.count("\n")
        start = time.monotonic()
        diagnostics, timed_out = self._run(prefix + code + "\n")
        shifted = [
            Diagnostic(d.severity, d.line - offset, d.column, d.message) for d in diagnostics
        ]
        return CheckResult(shifted, time.monotonic() - start, timed_out)

    def existing(self, names: list[str]) -> set[str]:
        """The subset of ``names`` that are constants in this environment (one ``#check @n`` each).

        Raises ``TimeoutError`` if Lean times out.
        """
        if not names:
            return set()
        offset = HEADER.count("\n")
        diagnostics, timed_out = self._run(HEADER + "".join(f"#check @{n}\n" for n in names))
        if timed_out:
            raise TimeoutError("Lean timed out checking names")
        bad = {d.line - offset for d in diagnostics if d.severity == "error"}
        return {n for i, n in enumerate(names, 1) if i not in bad}

    def _run(self, text: str) -> tuple[list[Diagnostic], bool]:
        """Diagnostics (1-based absolute lines) for a whole file, and whether it timed out."""
        with tempfile.NamedTemporaryFile("w", suffix=".lean", delete=False) as f:
            f.write(text)
            path = Path(f.name)
        try:
            proc = subprocess.run(
                ["lean", "--json", str(path)],
                cwd=self.workspace,
                env=self._env,
                capture_output=True,
                text=True,
                timeout=self.timeout,
            )
        except subprocess.TimeoutExpired:
            return [], True
        finally:
            path.unlink(missing_ok=True)

        diagnostics = []
        for line in proc.stdout.splitlines():
            try:
                msg = json.loads(line)
            except json.JSONDecodeError:
                continue
            pos = msg.get("pos") or {}
            diagnostics.append(
                Diagnostic(
                    msg.get("severity", "error"),
                    pos.get("line", 0),
                    pos.get("column", 0),
                    msg.get("data", ""),
                )
            )
        if proc.returncode and not any(d.severity == "error" for d in diagnostics):
            msg = proc.stderr.strip() or f"lean exited {proc.returncode}"
            diagnostics.append(Diagnostic("error", 0, 0, msg))
        return diagnostics, False

    def close(self) -> None:
        pass

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc: type[BaseException] | None, val: BaseException | None, tb: TracebackType | None
    ) -> None:
        self.close()


class LeanServerError(RuntimeError):
    pass


class LeanServer(LeanChecker):
    """Checks through one long-lived ``lean --server`` (LSP), editing a single virtual file.

    The file's header never changes, so the server keeps Mathlib loaded and only re-elaborates
    from the first changed command onwards.
    """

    def __init__(
        self,
        workspace: Path = DEFAULT_WORKSPACE,
        timeout: float = 300.0,
        startup_timeout: float = 1800.0,
    ) -> None:
        super().__init__(workspace, timeout)
        self.startup_timeout = startup_timeout
        self._proc: subprocess.Popen[bytes] | None = None
        self._inbox: queue.Queue[dict[str, Any] | None] = queue.Queue()
        self._next_id = 0
        self._version = 0
        self._diagnostics: dict[int, list[dict[str, Any]]] = {}
        self._uri = (self.workspace / "AutoformalizerCheck.lean").as_uri()

    def start(self) -> None:
        """Start the server and import Mathlib (the slow part). Called lazily by :meth:`check`."""
        if self._proc is not None and self._proc.poll() is None:
            return
        self._inbox = queue.Queue()
        self._version = 0
        self._diagnostics = {}
        self._proc = subprocess.Popen(
            ["lean", "--server"],
            cwd=self.workspace,
            env=self._env,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
        )
        assert self._proc.stdout is not None
        threading.Thread(target=self._read, args=(self._proc.stdout,), daemon=True).start()
        self._request(
            "initialize",
            {"processId": os.getpid(), "capabilities": {}, "rootUri": self.workspace.as_uri()},
            60,
        )
        self._notify("initialized", {})
        self._version = 1
        self._notify(
            "textDocument/didOpen",
            {
                "textDocument": {
                    "uri": self._uri,
                    "languageId": "lean4",
                    "version": 1,
                    "text": HEADER,
                }
            },
        )
        self._request(
            "textDocument/waitForDiagnostics",
            {"uri": self._uri, "version": 1},
            self.startup_timeout,
        )

    def close(self) -> None:
        if self._proc is not None:
            self._proc.kill()
            self._proc.wait()
            self._proc = None

    def _run(self, text: str) -> tuple[list[Diagnostic], bool]:
        try:
            self.start()
            raw = self._elaborate(text, self.timeout)
        except TimeoutError:
            self._recover()
            return [], True
        except LeanServerError as exc:
            self.close()
            return [Diagnostic("error", 0, 0, f"Lean server failure: {exc}")], False
        return [
            Diagnostic(
                severity=_LSP_SEVERITY.get(d.get("severity", 1), "error"),
                line=d["range"]["start"]["line"] + 1,
                column=d["range"]["start"]["character"],
                message=d.get("message", ""),
            )
            for d in raw
        ], False

    def _elaborate(self, text: str, timeout: float) -> list[dict[str, Any]]:
        self._version += 1
        version = self._version
        self._notify(
            "textDocument/didChange",
            {
                "textDocument": {"uri": self._uri, "version": version},
                "contentChanges": [{"text": text}],
            },
        )
        self._request(
            "textDocument/waitForDiagnostics", {"uri": self._uri, "version": version}, timeout
        )
        return self._diagnostics.pop(version, [])

    def _recover(self) -> None:
        """After a timeout: replace the text (cancelling the elaboration), else restart."""
        try:
            self._elaborate(HEADER, 60)
        except (TimeoutError, LeanServerError):
            self.close()

    # --- JSON-RPC plumbing -------------------------------------------------------------------

    def _read(self, stream: IO[bytes]) -> None:
        while True:
            length = 0
            while line := stream.readline():
                if not line.strip():
                    break
                name, _, value = line.decode().partition(":")
                if name.lower() == "content-length":
                    length = int(value)
            if not line:
                self._inbox.put(None)  # EOF: the server died
                return
            self._inbox.put(json.loads(stream.read(length)))

    def _send(self, message: dict[str, Any]) -> None:
        assert self._proc is not None and self._proc.stdin is not None
        data = json.dumps({"jsonrpc": "2.0", **message}).encode()
        try:
            self._proc.stdin.write(b"Content-Length: %d\r\n\r\n%s" % (len(data), data))
            self._proc.stdin.flush()
        except BrokenPipeError as exc:
            raise LeanServerError("server exited") from exc

    def _notify(self, method: str, params: dict[str, Any]) -> None:
        self._send({"method": method, "params": params})

    def _request(self, method: str, params: dict[str, Any], timeout: float) -> Any:
        self._next_id += 1
        request_id = self._next_id
        self._send({"id": request_id, "method": method, "params": params})
        deadline = time.monotonic() + timeout
        while True:
            try:
                message = self._inbox.get(timeout=max(0.0, deadline - time.monotonic()))
            except queue.Empty:
                raise TimeoutError(method) from None
            if message is None:
                raise LeanServerError("server exited")
            if message.get("method") == "textDocument/publishDiagnostics":
                params = message["params"]
                self._diagnostics[params.get("version", self._version)] = params["diagnostics"]
            elif "method" in message and "id" in message:  # a request from the server
                self._send({"id": message["id"], "result": None})
            elif message.get("id") == request_id:
                if "error" in message:
                    raise LeanServerError(str(message["error"]))
                return message.get("result")
