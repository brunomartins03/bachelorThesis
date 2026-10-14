"""Processing order of units: dependencies (``\\ref`` to labels) first, else source order."""

from __future__ import annotations

import heapq

from autoformalizer.ingest.segment import Unit


def dependencies(units: list[Unit]) -> dict[str, list[str]]:
    """Unit id to the ids of the units it references (self-references dropped)."""
    by_label = {u.label: u.id for u in units if u.label}
    return {
        u.id: [by_label[r] for r in u.refs if r in by_label and by_label[r] != u.id] for u in units
    }


def topological_order(units: list[Unit]) -> list[str]:
    """Kahn's algorithm, ties broken by source position; cycles fall back to source order."""
    index = {u.id: i for i, u in enumerate(units)}
    deps = dependencies(units)
    pending = {uid: set(ds) for uid, ds in deps.items()}
    users: dict[str, list[str]] = {uid: [] for uid in deps}
    for uid, ds in deps.items():
        for d in ds:
            users[d].append(uid)

    ready = [(index[uid], uid) for uid, ds in pending.items() if not ds]
    heapq.heapify(ready)
    order: list[str] = []
    while len(order) < len(units):
        if not ready:
            # Cycle: release the earliest unit still waiting.
            uid = min((u for u in pending if u not in order), key=index.__getitem__)
            pending[uid].clear()
            heapq.heappush(ready, (index[uid], uid))
        _, uid = heapq.heappop(ready)
        if uid in order:
            continue
        order.append(uid)
        for user in users[uid]:
            pending[user].discard(uid)
            if not pending[user] and user not in order:
                heapq.heappush(ready, (index[user], user))
    return order
