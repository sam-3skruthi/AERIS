"""Temporal rules over symbolic windows (mission-relative or absolute; never mixed)."""

from collections.abc import Iterator

from missionstate.schema.enums import ConflictType, ConstraintStatus, TaskStatus
from missionstate.schema.ontology import ConstraintKind
from missionstate.schema.update import Conflict
from missionstate.validation.context import RuleContext, ends_before, interval, overlaps


def overlapping_windows_rule(ctx: RuleContext) -> Iterator[Conflict]:
    """Two windows on the same subject must not overlap (a replaced window is a MODIFY, A9)."""
    windows = ctx.candidate.temporal_constraints
    for i, a in enumerate(windows):
        for b in windows[i + 1 :]:
            if a.subject_id != b.subject_id or not ctx.touches(a.temporal_id, b.temporal_id):
                continue
            ia, ib = interval(a), interval(b)
            if ia is not None and ib is not None and overlaps(ia, ib):
                yield Conflict(
                    type=ConflictType.TEMPORAL_CONFLICT,
                    subject_ids=(a.temporal_id, b.temporal_id),
                    detail=f"windows on {a.subject_id!r} overlap",
                )


def no_fly_window_rule(ctx: RuleContext) -> Iterator[Conflict]:
    """A task window must not overlap an active ``no_fly_window`` constraint's window."""
    no_fly = [
        c
        for c in ctx.candidate.constraints
        if c.kind is ConstraintKind.NO_FLY_WINDOW and c.status is ConstraintStatus.ACTIVE
    ]
    active_tasks = {t.task_id for t in ctx.candidate.tasks if t.status is TaskStatus.ACTIVE}
    for c in no_fly:
        for cw in ctx.windows_of(c.constraint_id):
            ic = interval(cw)
            if ic is None:
                continue
            for tw in ctx.candidate.temporal_constraints:
                if tw.subject_id not in active_tasks:
                    continue
                it = interval(tw)
                if it is None or not overlaps(ic, it):
                    continue
                if ctx.touches(tw.temporal_id, tw.subject_id, c.constraint_id, cw.temporal_id):
                    yield Conflict(
                        type=ConflictType.TEMPORAL_CONFLICT,
                        subject_ids=(tw.subject_id, c.constraint_id),
                        detail=(
                            f"task {tw.subject_id!r} window overlaps "
                            f"no_fly_window {c.constraint_id!r}"
                        ),
                    )


def dependency_order_vs_windows_rule(ctx: RuleContext) -> Iterator[Conflict]:
    """A successor's window may not end before its predecessor's window starts."""
    for d in ctx.candidate.dependencies:
        for pw in ctx.windows_of(d.predecessor_task_id):
            for sw in ctx.windows_of(d.successor_task_id):
                ip, is_ = interval(pw), interval(sw)
                if ip is None or is_ is None or not ends_before(is_, ip):
                    continue
                if ctx.touches(
                    d.dependency_id,
                    pw.temporal_id,
                    sw.temporal_id,
                    d.predecessor_task_id,
                    d.successor_task_id,
                ):
                    yield Conflict(
                        type=ConflictType.TEMPORAL_CONFLICT,
                        subject_ids=(d.dependency_id, sw.temporal_id, pw.temporal_id),
                        detail=(
                            f"{d.successor_task_id!r} must follow {d.predecessor_task_id!r} "
                            "but its window ends before the predecessor's starts"
                        ),
                    )


def max_duration_rule(ctx: RuleContext) -> Iterator[Conflict]:
    """A task window longer than an active ``max_duration`` constraint (``parameters.max_s``).

    The constraint applies to its ``target`` entity's tasks, or to every task
    when it has no target.
    """
    for c in ctx.candidate.constraints:
        if c.kind is not ConstraintKind.MAX_DURATION or c.status is not ConstraintStatus.ACTIVE:
            continue
        max_s = c.parameters.get("max_s")
        if not isinstance(max_s, int):
            continue
        for t in ctx.candidate.tasks:
            if t.status is not TaskStatus.ACTIVE or (c.target is not None and t.target != c.target):
                continue
            for w in ctx.windows_of(t.task_id):
                length = w.duration_s
                if length is None:
                    iv = interval(w)
                    if iv is not None and isinstance(iv[0], int) and isinstance(iv[1], int):
                        length = iv[1] - iv[0]
                if (
                    length is not None
                    and length > max_s
                    and ctx.touches(t.task_id, w.temporal_id, c.constraint_id)
                ):
                    yield Conflict(
                        type=ConflictType.TEMPORAL_CONFLICT,
                        subject_ids=(t.task_id, c.constraint_id),
                        detail=(
                            f"task {t.task_id!r} window ({length}s) exceeds max_duration {max_s}s"
                        ),
                    )
