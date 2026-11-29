"""Dependency rules: cycles and dependencies on non-active tasks."""

from collections import defaultdict
from collections.abc import Iterator

from missionstate.schema.enums import ConflictType, TaskStatus
from missionstate.schema.update import Conflict
from missionstate.validation.context import RuleContext


def dependency_cycle_rule(ctx: RuleContext) -> Iterator[Conflict]:
    """The dependency graph must be acyclic."""
    graph: dict[str, list[str]] = defaultdict(list)
    dep_ids: dict[tuple[str, str], str] = {}
    for d in ctx.candidate.dependencies:
        graph[d.predecessor_task_id].append(d.successor_task_id)
        dep_ids[(d.predecessor_task_id, d.successor_task_id)] = d.dependency_id

    seen_cycles: list[tuple[str, ...]] = []
    for start in sorted(graph):
        cycle = _find_cycle(graph, start)
        if cycle is None:
            continue
        canonical = tuple(sorted(cycle))
        if canonical in seen_cycles:
            continue
        seen_cycles.append(canonical)
        edges = tuple(dep_ids[(a, b)] for a, b in zip(cycle, cycle[1:] + cycle[:1], strict=True))
        if ctx.touches(*edges, *cycle):
            yield Conflict(
                type=ConflictType.DEPENDENCY_CONFLICT,
                subject_ids=edges,
                detail="dependency cycle: " + " -> ".join((*cycle, cycle[0])),
            )


def _find_cycle(graph: dict[str, list[str]], start: str) -> list[str] | None:
    """Return the node sequence of a cycle reachable from ``start`` that passes through it."""
    stack: list[tuple[str, list[str]]] = [(start, [start])]
    visited: set[str] = set()
    while stack:
        node, path = stack.pop()
        for nxt in graph.get(node, []):
            if nxt == start:
                return path
            if nxt not in visited:
                visited.add(nxt)
                stack.append((nxt, [*path, nxt]))
    return None


def dependency_on_inactive_task_rule(ctx: RuleContext) -> Iterator[Conflict]:
    """A dependency whose predecessor or successor is cancelled/completed is dangling.

    Fires when the dependency is new or when the task's status just changed
    (e.g. ``REMOVE`` of a task others depend on), so the operator is told.
    """
    status = {t.task_id: t.status for t in ctx.candidate.tasks}
    for d in ctx.candidate.dependencies:
        for tid in (d.predecessor_task_id, d.successor_task_id):
            if status.get(tid, TaskStatus.ACTIVE) is TaskStatus.ACTIVE:
                continue
            if ctx.touches(d.dependency_id, tid):
                yield Conflict(
                    type=ConflictType.DEPENDENCY_CONFLICT,
                    subject_ids=(d.dependency_id, tid),
                    detail=(
                        f"dependency {d.dependency_id!r} involves task {tid!r} "
                        f"which is {status[tid].value}"
                    ),
                )
