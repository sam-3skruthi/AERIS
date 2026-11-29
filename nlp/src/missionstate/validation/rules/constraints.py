"""Constraint rules: tasks vs. active constraints, and constraints vs. each other.

Symbolic only (DEC-004): "entering" a zone means *targeting* it, directly or
via a recorded ``inside`` relation.
"""

from collections.abc import Iterator

from missionstate.schema.enums import ConflictType, ConstraintStatus, TaskStatus
from missionstate.schema.ontology import ConstraintKind, SpatialRelationKind
from missionstate.schema.update import Conflict
from missionstate.validation.context import RuleContext


def _entity_and_containers(ctx: RuleContext, entity_id: str) -> set[str]:
    """``entity_id`` plus every entity it is recorded ``inside`` (transitively)."""
    result = {entity_id}
    frontier = [entity_id]
    while frontier:
        current = frontier.pop()
        for rel in ctx.candidate.spatial_relations:
            outer = None
            if rel.relation is SpatialRelationKind.INSIDE and rel.subject_id == current:
                outer = rel.object_id
            elif rel.relation is SpatialRelationKind.CONTAINS and rel.object_id == current:
                outer = rel.subject_id
            if outer is not None and outer not in result:
                result.add(outer)
                frontier.append(outer)
    return result


def avoid_zone_rule(ctx: RuleContext) -> Iterator[Conflict]:
    """An active task must not target (or lie inside) a zone under an active ``avoid_zone``.

    Bypassing requires an explicit OVERRIDE of that constraint (Q3); a plain
    ADD/MODIFY that enters the zone is a ``constraint_conflict``.
    """
    avoided = {
        c.target: c.constraint_id
        for c in ctx.candidate.constraints
        if c.kind is ConstraintKind.AVOID_ZONE
        and c.status is ConstraintStatus.ACTIVE
        and c.target is not None
    }
    if not avoided:
        return
    for task in ctx.candidate.tasks:
        if task.status is not TaskStatus.ACTIVE or task.target is None:
            continue
        for zone in _entity_and_containers(ctx, task.target) & set(avoided):
            cid = avoided[zone]
            if ctx.touches(task.task_id, cid):
                via = "" if zone == task.target else f" (via {task.target!r} inside {zone!r})"
                yield Conflict(
                    type=ConflictType.CONSTRAINT_CONFLICT,
                    subject_ids=(task.task_id, cid),
                    detail=(
                        f"task {task.task_id!r} ({task.action.value}) enters {zone!r}{via} "
                        f"while avoid_zone constraint {cid!r} is active and not overridden"
                    ),
                )


def contradictory_constraints_rule(ctx: RuleContext) -> Iterator[Conflict]:
    """Two active constraints cannot both avoid and require staying within the same zone."""
    active = [c for c in ctx.candidate.constraints if c.status is ConstraintStatus.ACTIVE]
    for a in active:
        for b in active:
            if (
                a.kind is ConstraintKind.AVOID_ZONE
                and b.kind is ConstraintKind.STAY_WITHIN
                and a.target is not None
                and a.target == b.target
                and ctx.touches(a.constraint_id, b.constraint_id)
            ):
                yield Conflict(
                    type=ConflictType.CONSTRAINT_CONFLICT,
                    subject_ids=(a.constraint_id, b.constraint_id),
                    detail=f"avoid_zone and stay_within both active for {a.target!r}",
                )


def duplicate_constraint_rule(ctx: RuleContext) -> Iterator[Conflict]:
    """Adding a constraint identical (kind + target) to an active one is a conflict, not a no-op."""
    active = [c for c in ctx.candidate.constraints if c.status is ConstraintStatus.ACTIVE]
    for i, a in enumerate(active):
        for b in active[i + 1 :]:
            if (
                a.kind is b.kind
                and a.target == b.target
                and ctx.touches(a.constraint_id, b.constraint_id)
            ):
                yield Conflict(
                    type=ConflictType.CONSTRAINT_CONFLICT,
                    subject_ids=(a.constraint_id, b.constraint_id),
                    detail=f"duplicate active {a.kind.value} constraint on {a.target!r}",
                )
