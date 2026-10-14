"""The top-level graph over a whole document.

```
ingest ─▶ formalize_unit ⟲ (one unit per step, in dependency order)
       ─▶ prove_unit ⟲ (one accepted unit with sorries per step, optional)
       ─▶ assemble ─▶ final_check ─▶ END
```
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

from langgraph.checkpoint.base import BaseCheckpointSaver
from langgraph.graph import END, START, StateGraph
from langgraph.graph.state import CompiledStateGraph

from autoformalizer.graph.prove import build_prove_graph
from autoformalizer.graph.state import (
    Deps,
    DocState,
    EarlierUnit,
    ProveState,
    UnitResult,
    UnitState,
)
from autoformalizer.graph.unit import build_unit_graph, unit_recursion_limit
from autoformalizer.ingest.order import dependencies, topological_order
from autoformalizer.ingest.segment import segment_file, segment_text
from autoformalizer.lean.assemble import accepted_chunks, assemble_body, assemble_file

Update = dict[str, Any]
PROVABLE = frozenset(
    {"theorem", "lemma", "proposition", "corollary", "claim", "fact", "auto", "other"}
)


def build_document_graph(
    deps: Deps, checkpointer: BaseCheckpointSaver[Any] | None = None
) -> CompiledStateGraph[DocState, None, DocState, DocState]:
    settings = deps.settings
    unit_graph = build_unit_graph(deps)
    prove_graph = build_prove_graph(deps)
    unit_limit = unit_recursion_limit(deps)

    def ingest(state: DocState) -> Update:
        if state.text is not None:
            doc = segment_text(state.text, source=state.source)
        else:
            doc = segment_file(Path(state.source))
        return {"document": doc, "order": topological_order(doc.units)}

    def formalize_unit(state: DocState) -> Update:
        assert state.document is not None
        uid = next(u for u in state.order if u not in state.results)
        units = {u.id: u for u in state.document.units}
        unit = units[uid]
        done = [u for u in state.order if u in state.results]
        earlier = [
            EarlierUnit(
                id=u,
                name=state.results[u].name,
                summary=" ".join(units[u].body.split())[:200],
                status=state.results[u].status,
                lean=state.results[u].lean,
            )
            for u in done
        ]
        out = UnitState.model_validate(
            unit_graph.invoke(
                UnitState(
                    unit=unit,
                    macros=state.document.macros,
                    earlier=earlier,
                    ref_ids=[
                        d for d in dependencies(state.document.units)[uid] if d in state.results
                    ],
                    context=accepted_chunks(state.order, state.results),
                ),
                {"recursion_limit": unit_limit},
            )
        )
        result = UnitResult(
            unit_id=uid,
            name=unit.name,
            kind=unit.kind,
            status=out.status,
            lean=out.draft,
            attempts=out.attempts,
            redrafts=out.redrafts,
            errors=out.errors,
            judge=out.judge,
            sorries=out.check.sorries if out.check and out.status == "accepted" else 0,
            reason=out.reason,
        )
        return {"results": {**state.results, uid: result}}

    def after_unit(state: DocState) -> str:
        if len(state.results) < len(state.order):
            return "formalize_unit"
        return "prove_unit" if settings.prove and _prove_queue(state) else "assemble"

    def prove_unit(state: DocState) -> Update:
        assert state.document is not None
        queue = _prove_queue(state) if state.prove_queue is None else state.prove_queue
        if not queue:
            return {"prove_queue": []}
        uid, rest = queue[0], queue[1:]
        r = state.results[uid]
        position = state.order.index(uid)
        out = ProveState.model_validate(
            prove_graph.invoke(
                ProveState(
                    unit=next(u for u in state.document.units if u.id == uid),
                    statement=r.lean,
                    context=accepted_chunks(state.order[:position], state.results),
                ),
                {"recursion_limit": 4 * settings.budgets.proof_attempts + 10},
            )
        )
        update: Update = {"prove_queue": rest}
        if out.proved:
            proved = r.model_copy(update={"lean": out.draft, "sorries": 0, "proved": True})
            update["results"] = {**state.results, uid: proved}
        return update

    def after_prove(state: DocState) -> str:
        return "prove_unit" if state.prove_queue else "assemble"

    def assemble(state: DocState) -> Update:
        assert state.document is not None
        body = assemble_body(state.document, state.order, state.results)
        return {"lean_file": assemble_file(settings.lean.header, state.document.title, body)}

    def final_check(state: DocState) -> Update:
        body = state.lean_file.removeprefix(settings.lean.header)
        return {"final": deps.lean.check(body)}

    g = StateGraph(DocState)
    g.add_node("ingest", ingest)
    g.add_node("formalize_unit", formalize_unit)
    g.add_node("prove_unit", prove_unit)
    g.add_node("assemble", assemble)
    g.add_node("final_check", final_check)
    g.add_edge(START, "ingest")
    g.add_conditional_edges(
        "ingest",
        lambda state: "formalize_unit" if state.order else "assemble",
        ["formalize_unit", "assemble"],
    )
    g.add_conditional_edges(
        "formalize_unit", after_unit, ["formalize_unit", "prove_unit", "assemble"]
    )
    g.add_conditional_edges("prove_unit", after_prove, ["prove_unit", "assemble"])
    g.add_edge("assemble", "final_check")
    g.add_edge("final_check", END)
    return g.compile(checkpointer=checkpointer)


def _prove_queue(state: DocState) -> list[str]:
    return [
        u
        for u in state.order
        if u in state.results
        and state.results[u].status == "accepted"
        and state.results[u].sorries > 0
        and state.results[u].kind in PROVABLE
    ]
