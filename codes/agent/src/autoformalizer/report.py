"""Run reports: a JSON summary and a Markdown table."""

from __future__ import annotations

from collections import Counter
from typing import Any

from autoformalizer.graph.state import DocState


def build_report(state: DocState) -> dict[str, Any]:
    results = [state.results[u] for u in state.order if u in state.results]
    statuses = Counter(r.status for r in results)
    accepted = [r for r in results if r.status == "accepted"]
    judged = [r for r in accepted if r.judge is not None and r.judge.faithful is not None]
    doc = state.document
    return {
        "source": state.source,
        "title": doc.title if doc else None,
        "units": len(state.order),
        "accepted": statuses["accepted"],
        "failed": statuses["failed"],
        "skipped": statuses["skipped"],
        "pending": len(state.order) - len(results),
        "judged_faithful": sum(1 for r in judged if r.judge and r.judge.faithful),
        "judged": len(judged),
        "proved": sum(1 for r in accepted if r.proved),
        "sorries_left": sum(r.sorries for r in accepted),
        "final_ok": state.final.ok if state.final else None,
        "final_errors": state.final.error_text() if state.final else "",
        "results": [r.model_dump() for r in results],
    }


def report_markdown(report: dict[str, Any]) -> str:
    lines = [
        f"# Autoformalization report: {report['title'] or report['source']}",
        "",
        f"- Source: `{report['source']}`",
        f"- Units: {report['units']} (accepted {report['accepted']}, failed {report['failed']}, "
        f"skipped {report['skipped']}, pending {report['pending']})",
        f"- Judge: {report['judged_faithful']}/{report['judged']} accepted units judged faithful",
        f"- Proofs: {report['proved']} units fully proved, {report['sorries_left']} sorries left",
        f"- Final file compiles: {report['final_ok']}",
        "",
        "| Unit | Kind | Status | Attempts | Faithful | Proved | Note |",
        "|---|---|---|---|---|---|---|",
    ]
    for r in report["results"]:
        judge = r["judge"]
        faithful = {None: "", True: "yes", False: "no"}[judge["faithful"] if judge else None]
        note = (r["reason"] or (judge["critique"] if judge else "")).replace("\n", " ")[:120]
        note = note.replace("|", "\\|")
        proved = "yes" if r["proved"] else ""
        lines.append(
            f"| {r['name']} | {r['kind']} | {r['status']} | {r['attempts']} | {faithful} "
            f"| {proved} | {note} |"
        )
    if report["final_errors"]:
        lines += ["", "## Final check errors", "", "```", report["final_errors"], "```"]
    return "\n".join(lines) + "\n"
