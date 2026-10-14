# autoformalizer documentation

autoformalizer turns LaTeX mathematics (a single definition, a paper or a whole
thesis) into Lean 4 + Mathlib. It is an agent graph built on LangGraph. Lean
runs in a Docker service, and the language models are interchangeable per role.

| Document | Read it to |
|---|---|
| [Getting started](getting-started.md) | install the services, run a first formalization, troubleshoot |
| [Usage and configuration](usage.md) | use the CLI, Python API, Studio and batch mode; configure models and budgets |
| [Architecture](architecture.md) | understand the graphs, state, data flow and design decisions |
| [Lean service](lean-service.md) | understand the HTTP API, environment caching and operations of the Lean container |
| [Development](development.md) | navigate the code, run the tests, extend nodes, prompts and roles |
| [Status](status.md) | see where the project was left: what works, what was verified, known limitations |
| [Roadmap](roadmap.md) | see the proposed improvements for the next release |

Other files in the repository:

- `../PLAN.md`: the original implementation plan. Section 8 records where the
  implementation departs from it.
- `../README.md`: a one-page overview.
- `../config.example.yaml`: every setting, with comments.

Version documented: `0.1.0`, branch `agent2`, as of 2026-10-14.
