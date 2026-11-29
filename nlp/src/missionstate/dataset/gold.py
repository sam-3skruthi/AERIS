"""Gold-transition conventions of the dataset (independent of ``context/``).

The scenario step is the source of truth for the *intended* transition
(DEC-037). Where a convention is needed to spell that intent out in canonical
terms (dense re-ranking, temporal phrase ↔ window pairs, fresh ids), it is
defined **here**, from schema-level helpers only. ``context/`` implements the
same conventions independently and is *measured* against this gold, never
consulted to produce it.
"""

from dataclasses import dataclass

from missionstate.schema.enums import TaskRole, TaskStatus
from missionstate.schema.ids import (
    CONSTRAINT_PREFIX,
    DEPENDENCY_PREFIX,
    TASK_PREFIX,
    TEMPORAL_PREFIX,
    next_id,
)
from missionstate.schema.mission_state import MissionState
from missionstate.schema.update import TaskChange, TimeWindow

LAST = -1  # sentinel rank: "lowest priority"


def known_ids(state: MissionState, extra: tuple[str, ...] = ()) -> set[str]:
    ids = {t.task_id for t in state.tasks} | {c.constraint_id for c in state.constraints}
    ids |= {e.entity_id for e in state.spatial_entities}
    ids |= {w.temporal_id for w in state.temporal_constraints}
    ids |= {d.dependency_id for d in state.dependencies} | {r.resource_id for r in state.resources}
    return ids | set(extra)


def next_task_id(state: MissionState, extra: tuple[str, ...] = ()) -> str:
    return next_id(TASK_PREFIX, known_ids(state, extra))


def next_constraint_id(state: MissionState) -> str:
    return next_id(CONSTRAINT_PREFIX, known_ids(state))


def next_temporal_id(state: MissionState, extra: tuple[str, ...] = ()) -> str:
    return next_id(TEMPORAL_PREFIX, known_ids(state, extra))


def next_dependency_id(state: MissionState) -> str:
    return next_id(DEPENDENCY_PREFIX, known_ids(state))


def literal_rank_change(state: MissionState, task_id: str, rank: int) -> tuple[TaskChange, ...]:
    """Convention G6 (DEC-045): a numeric level is a literal label; nothing else moves."""
    current = next((t.priority for t in state.tasks if t.task_id == task_id), None)
    return () if current == rank else (TaskChange(task_id=task_id, priority=rank),)


def rerank_changes(
    state: MissionState, task_id: str, rank: int, *, new_task: bool = False
) -> tuple[TaskChange, ...]:
    """Explicit ``TaskChange``s placing ``task_id`` at ``rank`` (``LAST`` = end) among the
    active primary ranked tasks, renumbered densely 1..n (dataset convention G1).

    ``new_task``: the task is created in the same turn; its own rank is carried
    by ``NewTask.priority``, so only the *other* tasks' shifts are returned.
    """
    ranked = sorted(
        (
            t
            for t in state.tasks
            if t.status is TaskStatus.ACTIVE and t.role is TaskRole.PRIMARY and t.priority
        ),
        key=lambda t: t.priority or 0,
    )
    order = [t.task_id for t in ranked if t.task_id != task_id]
    index = len(order) if rank == LAST else min(rank - 1, len(order))
    order.insert(index, task_id)
    current = {t.task_id: t.priority for t in ranked}
    changes = []
    for i, tid in enumerate(order, start=1):
        if tid == task_id and new_task:
            continue
        if current.get(tid) != i:
            changes.append(TaskChange(task_id=tid, priority=i))
    return tuple(changes)


def rank_of_new(state: MissionState, rank: int) -> int:
    if rank == LAST:
        n = sum(
            1
            for t in state.tasks
            if t.status is TaskStatus.ACTIVE and t.role is TaskRole.PRIMARY and t.priority
        )
        return n + 1
    return rank


@dataclass(frozen=True)
class TemporalPair:
    """A surface temporal phrase and the window it denotes (dataset convention G2)."""

    phrase: str
    window: TimeWindow


TEMPORAL_PAIRS: tuple[TemporalPair, ...] = (
    TemporalPair("for 30 seconds", TimeWindow(duration_s=30)),
    TemporalPair("for 5 minutes", TimeWindow(duration_s=300)),
    TemporalPair("for 10 minutes", TimeWindow(duration_s=600)),
    TemporalPair("at 10:00 for 20 minutes", TimeWindow(start_s=36000, duration_s=1200)),
    TemporalPair("from 09:00 to 09:30", TimeWindow(start_s=32400, end_s=34200)),
    TemporalPair("from 12:00 to 13:00", TimeWindow(start_s=43200, end_s=46800)),
    TemporalPair("by 11:00", TimeWindow(end_s=39600)),
    TemporalPair("within 20 minutes", TimeWindow(end_s=1200)),
)

PRIORITY_RANKS: dict[str, int] = {"top": 1, "second": 2, "lowest": LAST}
LITERAL_LEVELS: dict[str, int] = {"level2": 2, "level3": 3}
