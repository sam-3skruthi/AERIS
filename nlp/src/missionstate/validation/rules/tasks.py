"""Task and priority rules."""

from collections import defaultdict
from collections.abc import Iterator

from missionstate.schema.enums import ConflictType, TaskRole, TaskStatus
from missionstate.schema.update import Conflict
from missionstate.validation.context import PriorityPolicy, RuleContext


def duplicate_task_rule(ctx: RuleContext) -> Iterator[Conflict]:
    """Two active tasks with the same action, target and role duplicate each other."""
    active = [t for t in ctx.candidate.tasks if t.status is TaskStatus.ACTIVE]
    for i, a in enumerate(active):
        for b in active[i + 1 :]:
            if (
                a.action is b.action
                and a.target == b.target
                and a.role is b.role
                and ctx.touches(a.task_id, b.task_id)
            ):
                yield Conflict(
                    type=ConflictType.TASK_CONFLICT,
                    subject_ids=(a.task_id, b.task_id),
                    detail=(
                        f"tasks {a.task_id!r} and {b.task_id!r} both {a.action.value} "
                        f"{a.target!r} as {a.role.value}"
                    ),
                )


def priority_policy_rule(ctx: RuleContext) -> Iterator[Conflict]:
    """Priority ties among active primary tasks, judged by the configured policy (DEC-013)."""
    policy = ctx.config.priority_policy
    if policy is PriorityPolicy.ALLOW_TIES:
        return
    by_rank: dict[int, list[str]] = defaultdict(list)
    for t in ctx.candidate.tasks:
        if t.status is TaskStatus.ACTIVE and t.role is TaskRole.PRIMARY and t.priority is not None:
            by_rank[t.priority].append(t.task_id)
    if not by_rank:
        return
    ranks = [min(by_rank)] if policy is PriorityPolicy.TOP_ONLY else sorted(by_rank)
    for rank in ranks:
        ids = by_rank[rank]
        if len(ids) > 1 and ctx.touches(*ids):
            yield Conflict(
                type=ConflictType.PRIORITY_CONFLICT,
                subject_ids=tuple(ids),
                detail=(
                    f"active primary tasks {ids} share priority rank {rank} ({policy.value} policy)"
                ),
            )
