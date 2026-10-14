"""HTTP API over a pool of Lean REPL processes with Mathlib loaded.

Each worker keeps a cache from "chunks elaborated so far" to a REPL env id, so a
request whose context extends a cached prefix only elaborates the new chunks.
"""

from __future__ import annotations

import asyncio
import hashlib
import json
import os
import re
import signal
import time
from collections import OrderedDict
from contextlib import asynccontextmanager, suppress
from typing import Any

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

REPL_BIN = os.environ.get("REPL_BIN", "/opt/repl/.lake/build/bin/repl")
MATHLIB_DIR = os.environ.get("MATHLIB_DIR", "/opt/mathlib")
NAMES_FILE = os.environ.get("NAMES_FILE", "/opt/mathlib_names.txt")
HEADER = os.environ.get("LEAN_HEADER", "import Mathlib\nset_option autoImplicit false")
POOL_SIZE = int(os.environ.get("POOL_SIZE", "4"))
CACHE_SIZE = int(os.environ.get("ENV_CACHE_SIZE", "64"))
MAX_COMMANDS = int(os.environ.get("MAX_COMMANDS_PER_WORKER", "500"))
STARTUP_TIMEOUT = float(os.environ.get("STARTUP_TIMEOUT", "600"))


class ReplError(Exception):
    pass


def _key(chunks: tuple[str, ...]) -> str:
    h = hashlib.sha256()
    for c in chunks:
        h.update(hashlib.sha256(c.encode()).digest())
    return h.hexdigest()


def _has_error(resp: dict[str, Any]) -> bool:
    return "message" in resp or any(
        m.get("severity") == "error" for m in resp.get("messages", [])
    )


class Worker:
    def __init__(self, ident: int) -> None:
        self.ident = ident
        self.proc: asyncio.subprocess.Process | None = None
        self.base_env = 0
        self.cache: OrderedDict[str, int] = OrderedDict()
        self.commands = 0

    async def start(self) -> None:
        self.proc = await asyncio.create_subprocess_exec(
            "lake", "env", REPL_BIN,
            cwd=MATHLIB_DIR,
            stdin=asyncio.subprocess.PIPE,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.DEVNULL,
            limit=1 << 26,
            # `lake env` spawns the REPL as a child: kill the whole group on stop.
            start_new_session=True,
        )
        self.cache.clear()
        self.commands = 0
        resp = await self._send({"cmd": HEADER}, STARTUP_TIMEOUT)
        if _has_error(resp):
            raise ReplError(f"header failed: {resp}")
        self.base_env = resp["env"]

    async def stop(self) -> None:
        if self.proc and self.proc.returncode is None:
            with suppress(ProcessLookupError):
                os.killpg(self.proc.pid, signal.SIGKILL)
            await self.proc.wait()
        self.proc = None

    async def restart(self) -> None:
        await self.stop()
        await self.start()

    async def _send(self, payload: dict[str, Any], timeout: float) -> dict[str, Any]:
        assert self.proc and self.proc.stdin and self.proc.stdout
        self.proc.stdin.write((json.dumps(payload) + "\n\n").encode())
        await self.proc.stdin.drain()

        async def read() -> dict[str, Any]:
            assert self.proc and self.proc.stdout
            lines: list[bytes] = []
            while True:
                line = await self.proc.stdout.readline()
                if not line:
                    raise ReplError("REPL process exited")
                if line.strip():
                    lines.append(line)
                elif lines:
                    return json.loads(b"".join(lines))

        self.commands += 1
        return await asyncio.wait_for(read(), timeout)

    def cached_prefix(self, chunks: tuple[str, ...]) -> int:
        for n in range(len(chunks), 0, -1):
            if _key(chunks[:n]) in self.cache:
                return n
        return 0

    async def check(
        self, context: tuple[str, ...], code: str, timeout: float
    ) -> dict[str, Any]:
        n = self.cached_prefix(context)
        env = self.cache[_key(context[:n])] if n else self.base_env
        if n:
            self.cache.move_to_end(_key(context[:n]))
        for i in range(n, len(context)):
            resp = await self._send({"cmd": context[i], "env": env}, timeout)
            if _has_error(resp):
                return {"context_error": i, "response": resp}
            env = resp["env"]
            self.cache[_key(context[: i + 1])] = env
            while len(self.cache) > CACHE_SIZE:
                self.cache.popitem(last=False)
        resp = await self._send({"cmd": code, "env": env}, timeout)
        return {"context_error": None, "response": resp}


class Pool:
    def __init__(self, size: int) -> None:
        self.workers = [Worker(i) for i in range(size)]
        self.idle: list[Worker] = []
        self.cond = asyncio.Condition()

    async def start(self) -> None:
        await asyncio.gather(*(w.start() for w in self.workers))
        self.idle = list(self.workers)

    async def stop(self) -> None:
        await asyncio.gather(*(w.stop() for w in self.workers))

    async def acquire(self, context: tuple[str, ...]) -> Worker:
        async with self.cond:
            await self.cond.wait_for(lambda: bool(self.idle))
            best = max(self.idle, key=lambda w: w.cached_prefix(context))
            self.idle.remove(best)
            return best

    async def release(self, worker: Worker) -> None:
        async with self.cond:
            self.idle.append(worker)
            self.cond.notify()


class CheckRequest(BaseModel):
    code: str
    context: list[str] = Field(default_factory=list)
    timeout: float = 120.0


class CheckResponse(BaseModel):
    ok: bool
    messages: list[dict[str, Any]]
    sorries: list[dict[str, Any]]
    context_error: int | None = None
    elapsed: float


class SearchRequest(BaseModel):
    query: str
    limit: int = 20


pool = Pool(POOL_SIZE)
names: list[str] = []


@asynccontextmanager
async def lifespan(_: FastAPI):  # type: ignore[no-untyped-def]
    global names
    if os.path.exists(NAMES_FILE):
        with open(NAMES_FILE) as f:
            names = f.read().split("\n")
    await pool.start()
    yield
    await pool.stop()


app = FastAPI(title="lean-service", lifespan=lifespan)


@app.get("/health")
async def health() -> dict[str, Any]:
    return {
        "status": "ok",
        "workers": len(pool.workers),
        "idle": len(pool.idle),
        "lean": os.environ.get("LEAN_VERSION"),
        "mathlib": os.environ.get("MATHLIB_VERSION"),
        "names": len(names),
    }


@app.post("/check", response_model=CheckResponse)
async def check(req: CheckRequest) -> CheckResponse:
    context = tuple(c for c in req.context if c.strip())
    start = time.monotonic()
    worker = await pool.acquire(context)
    try:
        if worker.commands > MAX_COMMANDS:
            await worker.restart()
        try:
            out = await worker.check(context, req.code, req.timeout)
        except (asyncio.TimeoutError, ReplError, json.JSONDecodeError) as e:
            await worker.restart()
            msg = "timeout" if isinstance(e, asyncio.TimeoutError) else str(e)
            return CheckResponse(
                ok=False,
                messages=[{"severity": "error", "data": f"lean-service: {msg}"}],
                sorries=[],
                elapsed=time.monotonic() - start,
            )
    finally:
        await pool.release(worker)

    resp = out["response"]
    messages = resp.get("messages", [])
    if "message" in resp:
        messages = [*messages, {"severity": "error", "data": resp["message"]}]
    return CheckResponse(
        ok=not _has_error(resp) and out["context_error"] is None,
        messages=messages,
        sorries=resp.get("sorries", []),
        context_error=out["context_error"],
        elapsed=time.monotonic() - start,
    )


@app.post("/search")
async def search(req: SearchRequest) -> dict[str, Any]:
    terms = [t.lower() for t in re.split(r"[\s_.]+", req.query) if t]
    if not terms:
        raise HTTPException(400, "empty query")
    scored: list[tuple[int, int, str]] = []
    for name in names:
        low = name.lower()
        hits = sum(t in low for t in terms)
        if hits:
            scored.append((-hits, len(name), name))
    scored.sort()
    return {"results": [n for _, _, n in scored[: req.limit]]}
