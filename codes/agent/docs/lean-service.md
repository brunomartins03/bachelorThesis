# Lean service

`docker/lean-service/` builds a container with:

- elan and Lean `v4.35.0`
- `leanprover-community/repl` `v4.35.0`, built with `lake build repl`
- Mathlib `v4.35.0` with prebuilt oleans (`lake exe cache get`)
- `/opt/mathlib_names.txt`: about 507k non-internal declaration names, dumped at
  build time by `DumpNames.lean`
- `server.py`: FastAPI on port 8000, published on `127.0.0.1:8765`

The versions are build args in the `Dockerfile` (`LEAN_VERSION`,
`MATHLIB_VERSION`, `REPL_VERSION`). They must be compatible with each other.
If you change them, also change `MATHLIB_REV` and `LEAN_TOOLCHAIN` in
`src/autoformalizer/lean/assemble.py`.

## API

### `POST /check`

```json
{"code": "theorem t (n : ℕ) : n + 0 = n := by sorry",
 "context": ["def MyEven (n : ℕ) : Prop := ∃ k, n = 2 * k"],
 "timeout": 120}
```

```json
{"ok": true,
 "messages": [{"severity": "warning", "pos": {"line": 1, "column": 8},
               "endPos": {"line": 1, "column": 9}, "data": "declaration uses `sorry`"}],
 "sorries": [{"proofState": 26, "pos": {"line": 1, "column": 36},
              "endPos": {"line": 1, "column": 41}, "goal": "n : ℕ\n⊢ n + 0 = n"}],
 "context_error": null,
 "elapsed": 0.008}
```

`proofState` ids belong to the worker's REPL process and are not used by the
agent yet (see [roadmap](roadmap.md)).

- `context` holds Lean chunks elaborated *before* `code`, each as its own REPL
  command. Empty chunks are ignored.
- `ok` is true when neither the context nor the code produced an error message.
  Warnings, including `sorry`, do not count.
- `context_error`: the index of the first context chunk that failed, or `null`.
- Message positions are relative to `code`.
- On timeout or a REPL crash, the response is `ok: false` with one message,
  `lean-service: timeout` or `lean-service: <reason>`. The worker is restarted.

### `POST /search`

`{"query": "nat even add", "limit": 20}` returns `{"results": [...]}`. The query
is split on whitespace, `_` and `.`. Names are ranked by how many terms they
contain (case-insensitive substring match), then by length. This is a plain
name grep: no types, no docstrings, no semantics.

### `GET /health`

`{"status", "workers", "idle", "lean", "mathlib", "names"}`. The compose
healthcheck uses it.

## Worker pool and caching

```
uvicorn ── Pool ── Worker 0 ── `lake env repl` (process group)
                ├─ Worker 1 ── ...
                └─ Worker N-1
```

- At startup each worker runs `LEAN_HEADER` (`import Mathlib` +
  `set_option autoImplicit false`) once and remembers the resulting base env.
  That takes about 10 s and is the only Mathlib import.
- Each worker has an LRU cache, *hash of context prefix → REPL env id*, with
  `ENV_CACHE_SIZE` entries. A request reuses the longest cached prefix of its
  context, elaborates only the remaining chunks (caching each new prefix), then
  runs `code`.
- `Pool.acquire` hands the request to the idle worker with the longest cached
  prefix, so sequential runs keep hitting the same warm worker.
- **Restarts**: a worker restarts after `MAX_COMMANDS_PER_WORKER` commands (to
  bound memory), on timeout and on a crash. A restart loses its cache, so the
  next request re-elaborates its whole context once.
- Workers run in their own process group. `lake env` runs the REPL as a child,
  and killing only `lake` left an orphan holding the pipe open, which hung
  the restart.

Typical latencies: about 10–20 ms for a statement, under 100 ms for the
automation tactics. A whole small file's final check takes tens of milliseconds.

## Configuration

Environment of the container (`compose.yaml` maps the first three from the host):

| Variable | Default | Meaning |
|---|---|---|
| `LEAN_SERVICE_PORT` (host) | `8765` | Published port, bound to 127.0.0.1 |
| `LEAN_POOL_SIZE` → `POOL_SIZE` | `4` | Number of REPL workers |
| `LEAN_MEM_LIMIT` (host) | `48g` | Container memory limit |
| `ENV_CACHE_SIZE` | `64` | Cached prefixes per worker |
| `MAX_COMMANDS_PER_WORKER` | `500` | Commands before a proactive restart |
| `STARTUP_TIMEOUT` | `600` | Seconds allowed for the header import |
| `LEAN_HEADER` | `import Mathlib\nset_option autoImplicit false` | Must match the agent's `lean.header` |

Memory: about 3 GB for 4 idle workers. Mathlib oleans are memory-mapped and
shared between workers.

## Operations

```bash
docker compose up -d --build              # build and start
docker compose logs -f lean-service       # request log
docker compose restart lean-service       # drop all caches
docker compose down                       # stop

# compile a generated file standalone, outside the REPL
docker cp run/lean/Autoformalized.lean agent-lean-service-1:/tmp/A.lean
docker exec -w /opt/mathlib agent-lean-service-1 lake env lean /tmp/A.lean
```

Security: the service runs arbitrary Lean, including `#eval` and IO, as root
inside the container. It is bound to localhost and has no authentication.
Don't expose it to a network as is.
