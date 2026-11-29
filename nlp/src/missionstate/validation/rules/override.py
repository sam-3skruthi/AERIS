"""The OVERRIDE guard (DEC-008 Q3, DEC-016).

``OVERRIDE`` is valid only when it explicitly supersedes existing, resolved,
*active constraints* and the accompanying instruction is about those
constraints. It is never a synonym for ``MODIFY``/``ADD``: payload content
unrelated to the overridden constraints is rejected.

The complementary half of the guard - "no silent override" - is the
avoid-zone rule: a plain ADD/MODIFY that violates an active constraint is a
``constraint_conflict`` until the operator explicitly overrides it.
"""

from collections.abc import Iterator

from missionstate.schema.enums import ConflictType, ConstraintStatus, UpdateOperation
from missionstate.schema.update import Conflict
from missionstate.validation.context import RuleContext


def override_guard_rule(ctx: RuleContext) -> Iterator[Conflict]:
    if ctx.request.operation is not UpdateOperation.OVERRIDE:
        return
    p = ctx.request.payload
    before = {c.constraint_id: c for c in ctx.before.constraints}

    overridden_targets: set[str | None] = set()
    for oid in p.override_ids:
        c = before.get(oid)
        if c is None or c.status is not ConstraintStatus.ACTIVE:
            yield Conflict(
                type=ConflictType.CONSTRAINT_CONFLICT,
                subject_ids=(oid,),
                detail=f"OVERRIDE target {oid!r} is not an active constraint; nothing to supersede",
            )
            continue
        overridden_targets.add(c.target)

    if not overridden_targets or None in overridden_targets:
        return  # nothing overridable, or an untargeted (global) constraint: any content is related

    # Relatedness: every primary payload element must concern an overridden target.
    related_tasks: set[str] = set()
    for t in ctx.candidate.tasks:
        if t.target in overridden_targets:
            related_tasks.add(t.task_id)

    unrelated: list[str] = []
    for nt in p.new_tasks:
        if nt.target not in overridden_targets:
            unrelated.append(f"new task {nt.action.value} -> {nt.target!r}")
    for nc in p.new_constraints:
        if nc.target not in overridden_targets:
            unrelated.append(f"new constraint {nc.kind.value} -> {nc.target!r}")
    for ch in p.task_changes:
        task = ctx.task(ch.task_id)
        if task is None or (
            task.target not in overridden_targets and ch.target not in overridden_targets
        ):
            unrelated.append(f"change to task {ch.task_id!r}")
    for cc in p.constraint_changes:
        c = ctx.constraint(cc.constraint_id)
        if c is None or c.target not in overridden_targets:
            unrelated.append(f"change to constraint {cc.constraint_id!r}")
    for nw in p.new_temporal:
        if nw.subject_id not in related_tasks and nw.subject_id not in p.override_ids:
            unrelated.append(f"window on {nw.subject_id!r}")

    if unrelated:
        yield Conflict(
            type=ConflictType.CONSTRAINT_CONFLICT,
            subject_ids=tuple(p.override_ids),
            detail=(
                "OVERRIDE must only carry the superseding instruction; unrelated content: "
                + "; ".join(unrelated)
            ),
        )
