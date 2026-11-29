"""Shared, read-only context handed to every rule."""

from dataclasses import dataclass
from datetime import datetime, timedelta
from enum import StrEnum

from missionstate.schema.mission_state import (
    Constraint,
    MissionState,
    Task,
    TemporalConstraint,
)
from missionstate.schema.update import UpdateRequest
from missionstate.state.diff import compute_diff


class PriorityPolicy(StrEnum):
    """How priority ties among active primary tasks are judged (DEC-013: policy, not contract)."""

    STRICT = "strict"  # no two active primary tasks may share any rank
    TOP_ONLY = "top_only"  # only the highest rank in use must be unique
    ALLOW_TIES = "allow_ties"  # ties are never a conflict


@dataclass(frozen=True)
class ValidationConfig:
    priority_policy: PriorityPolicy = PriorityPolicy.TOP_ONLY


DEFAULT_CONFIG = ValidationConfig()


@dataclass(frozen=True)
class RuleContext:
    """Inputs of one validation run. Rules read; they never write."""

    before: MissionState
    request: UpdateRequest
    candidate: MissionState
    config: ValidationConfig
    touched: frozenset[str]
    """Ids (and relation keys) the request created, changed, removed or overrode.

    Rules report a conflict only if at least one of its subjects is touched:
    pre-existing conflicts in ``before`` are not re-reported on every later
    turn, so a mission never gets stuck behind an old issue.
    """

    def touches(self, *ids: str | None) -> bool:
        return any(i is not None and i in self.touched for i in ids)

    # --- lookups --------------------------------------------------------------

    def task(self, task_id: str) -> Task | None:
        return next((t for t in self.candidate.tasks if t.task_id == task_id), None)

    def constraint(self, constraint_id: str) -> Constraint | None:
        return next(
            (c for c in self.candidate.constraints if c.constraint_id == constraint_id), None
        )

    def windows_of(self, subject_id: str) -> list[TemporalConstraint]:
        return [w for w in self.candidate.temporal_constraints if w.subject_id == subject_id]


def touched_ids(
    before: MissionState, request: UpdateRequest, candidate: MissionState
) -> frozenset[str]:
    d = compute_diff(before, candidate)
    ids: set[str] = set(d.added) | set(d.removed) | {c.object_id for c in d.changed}
    ids |= set(request.payload.override_ids) | set(request.payload.remove_ids)
    return frozenset(ids)


# --- temporal helpers ---------------------------------------------------------------


Interval = tuple[int, int] | tuple[datetime, datetime]


def interval(w: TemporalConstraint) -> Interval | None:
    """Closed interval of a window, or ``None`` when it is unanchored (duration only)
    or open-ended in a way that cannot be compared.

    Relative windows are seconds from mission start (t = 0); a missing
    ``start_s`` means 0. Absolute windows compare only with absolute windows.
    """
    if w.absolute_start is not None or w.absolute_end is not None:
        if w.absolute_start is None or (w.absolute_end is None and w.duration_s is None):
            return None
        end = (
            w.absolute_end
            if w.absolute_end is not None
            else w.absolute_start + timedelta(seconds=w.duration_s or 0)
        )
        return (w.absolute_start, end)
    if w.start_s is None and w.end_s is None:
        return None  # duration only: unanchored bound
    start = w.start_s or 0
    if w.end_s is not None:
        return (start, w.end_s)
    if w.duration_s is not None:
        return (start, start + w.duration_s)
    return None  # start only, open-ended


def overlaps(a: Interval, b: Interval) -> bool:
    """Closed intervals overlap when neither ends before the other starts. Mixed kinds: False."""
    if isinstance(a[0], datetime) != isinstance(b[0], datetime):
        return False
    return not (a[1] < b[0] or b[1] < a[0])  # type: ignore[operator]


def ends_before(a: Interval, b: Interval) -> bool:
    """``a`` finishes strictly before ``b`` begins. Mixed kinds: False."""
    if isinstance(a[0], datetime) != isinstance(b[0], datetime):
        return False
    return a[1] < b[0]  # type: ignore[operator]
