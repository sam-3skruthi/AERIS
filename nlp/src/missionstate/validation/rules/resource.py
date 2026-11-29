"""Resource rules over symbolic resources and operator-stated assignments.

Capability requirements are expressed on tasks as
``parameters["requires_capability"]`` (a single capability name, or several
separated by commas) - the only representation the contract's primitive
extension point allows. Allocation itself is Phase 3; these rules only check
what the operator explicitly stated.
"""

from collections.abc import Iterator, Mapping

from missionstate.schema.enums import ConflictType, TaskStatus
from missionstate.schema.update import Conflict
from missionstate.validation.context import RuleContext, interval, overlaps

REQUIRES_KEY = "requires_capability"


def required_capabilities(parameters: Mapping[str, object]) -> set[str]:
    raw = parameters.get(REQUIRES_KEY)
    if not isinstance(raw, str):
        return set()
    return {p.strip() for p in raw.split(",") if p.strip()}


def capability_rule(ctx: RuleContext) -> Iterator[Conflict]:
    """An assigned resource must have every capability its task requires."""
    tasks = {t.task_id: t for t in ctx.candidate.tasks}
    for r in ctx.candidate.resources:
        for tid in r.assigned_task_ids:
            task = tasks.get(tid)
            if task is None:
                continue
            missing = required_capabilities(task.parameters) - set(r.capabilities)
            if missing and ctx.touches(r.resource_id, tid):
                yield Conflict(
                    type=ConflictType.RESOURCE_CONFLICT,
                    subject_ids=(r.resource_id, tid),
                    detail=(
                        f"resource {r.resource_id!r} lacks {sorted(missing)} "
                        f"required by task {tid!r}"
                    ),
                )


def assignment_to_inactive_task_rule(ctx: RuleContext) -> Iterator[Conflict]:
    """Assigning a resource to a cancelled/completed task is a conflict."""
    status = {t.task_id: t.status for t in ctx.candidate.tasks}
    for r in ctx.candidate.resources:
        for tid in r.assigned_task_ids:
            if status.get(tid) is not TaskStatus.ACTIVE and ctx.touches(r.resource_id, tid):
                yield Conflict(
                    type=ConflictType.RESOURCE_CONFLICT,
                    subject_ids=(r.resource_id, tid),
                    detail=(
                        f"resource {r.resource_id!r} assigned to {status[tid].value} task {tid!r}"
                    ),
                )


def double_booking_rule(ctx: RuleContext) -> Iterator[Conflict]:
    """One resource assigned to two active tasks whose windows overlap."""
    active = {t.task_id for t in ctx.candidate.tasks if t.status is TaskStatus.ACTIVE}
    for r in ctx.candidate.resources:
        assigned = [tid for tid in r.assigned_task_ids if tid in active]
        for i, a in enumerate(assigned):
            for b in assigned[i + 1 :]:
                for wa in ctx.windows_of(a):
                    for wb in ctx.windows_of(b):
                        ia, ib = interval(wa), interval(wb)
                        if ia is None or ib is None or not overlaps(ia, ib):
                            continue
                        if ctx.touches(r.resource_id, a, b, wa.temporal_id, wb.temporal_id):
                            yield Conflict(
                                type=ConflictType.RESOURCE_CONFLICT,
                                subject_ids=(r.resource_id, a, b),
                                detail=(
                                    f"resource {r.resource_id!r} is assigned to {a!r} and "
                                    f"{b!r} in overlapping windows"
                                ),
                            )
