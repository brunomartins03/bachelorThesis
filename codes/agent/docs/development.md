# Development

## Code map

```
agent/
├── compose.yaml                     lean-service
├── docker/lean-service/
│   ├── Dockerfile                   Lean + REPL + Mathlib + names dump
│   ├── DumpNames.lean
│   └── server.py                    FastAPI, worker pool, prefix cache
├── langgraph.json                   graphs for `langgraph dev`
├── config.example.yaml
├── src/autoformalizer/
│   ├── config.py                    Settings, ModelSpec, Budgets, load_settings
│   ├── ingest/
│   │   ├── resolve.py               \input inlining, comment stripping, preamble split
│   │   ├── segment.py               Unit/Document, environment kinds, scanner
│   │   └── order.py                 \ref dependencies, topological order
│   ├── llm/
│   │   ├── models.py                build_model, LLM.ask (Jinja prompts + trace)
│   │   ├── extract.py               extract_lean, extract_json
│   │   └── trace.py                 JSONL tracer
│   ├── lean/
│   │   ├── checker.py               LeanChecker protocol, Http/Fake/Traced checkers
│   │   ├── decls.py                 regex-level declaration tools (names, headers, sorry_proofs)
│   │   └── assemble.py              final file and lake package
│   ├── graph/
│   │   ├── state.py                 Deps, states, results, CHECKPOINT_TYPES
│   │   ├── unit.py                  unit graph
│   │   ├── prove.py                 prove graph, automation tactics
│   │   └── document.py              document graph
│   ├── prompts/*.j2                 <task>.system.j2 / <task>.user.j2, _lean_rules.j2
│   ├── api.py                       formalize_file/snippet, resume, run directories
│   ├── batch.py                     arxiv_scraper batch mode
│   ├── report.py                    report.json / report.md
│   ├── studio.py                    graph factories for langgraph dev
│   └── cli.py                       argparse CLI
└── tests/
    ├── fixtures/                    snippet, small paper, Portuguese mini thesis
    ├── test_ingest.py  test_llm.py  test_decls.py  test_graph.py
    └── integration/test_live.py     marked `integration`
```

## Checks

```bash
export UV_CACHE_DIR=/mnt/sda4/uv-cache
uv run pytest                     # 29 offline tests, under 1 s
uv run pytest -m integration      # 3 live tests: Lean service + configured model (~20 s)
uv run ruff check src tests
uv run ruff format --check src tests
uv run mypy src tests             # strict
```

Offline graph tests use `FakeListChatModel` (one per role, so replies are
consumed per role) and `FakeLeanChecker(rule)`, where `rule(code) ->
CheckResult` decides each check and every call is recorded in `.calls`.

## Conventions

Same as the sibling packages (`arxiv_scraper`, `unb_scraper`):

- uv, a `src/` layout, ruff (line length 100), strict mypy, pytest
- conventional commits, small and atomic, with no co-author lines
- `PLAN.md` holds the plan, with a "departures" section kept up to date

LangGraph-specific rules:

- A node function's parameter **must be named `state`**. LangGraph's `_Node`
  protocol is keyword-typed, and mypy rejects other names.
- Nodes return partial updates (`dict`). Fields of the pydantic state have no
  reducers, so return the full new value (for example `{**state.results, uid: r}`).
- Any new pydantic type that ends up in a checkpointed state must be added to
  `CHECKPOINT_TYPES` in `graph/state.py`. Otherwise LangGraph warns now and
  will refuse to deserialize it in future versions.

## How to…

**Change a prompt.** Edit `src/autoformalizer/prompts/<task>.{system,user}.j2`.
Templates use `StrictUndefined`, so every variable they use must be passed by
the node calling `llm.ask(role, task, **values)`. Shared Lean rules live in
`_lean_rules.j2`.

**Add a model role.** Add the name to `Role` and `ROLES` and a field to
`ModelsConfig` (`config.py`). Then call `llm.ask("<role>", ...)` from a node.
`LLM.from_settings` builds one model per distinct spec.

**Add a node to the unit graph.** Write `def node(state: UnitState) -> Update`
inside `build_unit_graph`, register it in the node list, and wire it with
edges. If its loop can run more often, update `unit_recursion_limit`. Add a
fake-model test in `tests/test_graph.py` that covers every branch.

**Add an automation tactic.** Append it to `AUTOMATION` in `graph/prove.py`.
Tactics are tried in order, each replacing every `sorry`.

**Use another Lean backend** (for example a remote pool, or `lake env lean` on
files). Implement the three methods of `LeanChecker` (`check`, `search`,
`health`) and build `Deps` with it. `make_deps` in `api.py` is the only place
that chooses the checker.

**Debug a run.** Read `trace.jsonl` (see [usage](usage.md#outputs)). To replay
a single unit, build `UnitState(unit=..., context=[...])` from `report.json`
and invoke `build_unit_graph(make_deps(settings))`.
