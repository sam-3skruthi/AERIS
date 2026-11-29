"""Priority language -> explicit, literal rank changes.

The engine never re-ranks (DEC-013); the *normalizer* expands "top priority"
into the explicit ``TaskChange``s the operator implied. Semantics: the ranked
list of active primary tasks is an ordering; the target is removed and
re-inserted at the requested position, and the list is renumbered densely
(1..n). Unranked tasks stay unranked.

Backups and ranking (corrected 2026-11-28; the earlier wording "backups are never ranked here"
described ``rerank``'s internals and read as a contract it is not). Three cases, and they differ:

* A backup task is never part of the ordering that gets renumbered: ``rerank`` builds that
  ordering from active **primary** tasks only, so re-ranking one task never shuffles backups.
* An **existing** backup task that the operator explicitly ranks IS given that rank, by being
  inserted into the ordering. Benchmark gold does exactly this on two turns
  ("Make sector alpha the top priority", `D00505.t04` and `D01051.t04`), so the behaviour is
  deliberate and must not be removed to fit the old sentence.
* Creating a **new** task as a backup and ranking it in one instruction is refused as unsupported
  (``context/resolver.py``), because the two statements conflict and gold never does it.

Assumption (DEC-024, refined by DEC-045): ordinal words (top/highest/first -> 1,
second/secondary -> 2, third -> 3, lowest/last -> end, higher/lower -> +-1) are
*positions* and trigger dense re-ranking; a numeric level ("priority 2",
"level 3") is a *literal label*: the task gets exactly that number and nothing
else moves, so ties are representable (DEC-013) and judged by policy.
"""

import re
from dataclasses import dataclass

from missionstate.context.vocabulary import UnsupportedError, normalize_text
from missionstate.schema.enums import TaskRole, TaskStatus
from missionstate.schema.mission_state import MissionState
from missionstate.schema.update import TaskChange

_WORDS = {
    "top": 1, "highest": 1, "first": 1, "main": 1, "number one": 1, "most important": 1,
    "utmost": 1, "primary": 1, "max": 1, "maximum": 1,
    "second": 2, "secondary": 2, "next": 2, "second highest": 2,
    "third": 3, "fourth": 4, "fifth": 5,
}  # fmt: skip
_ORDINAL_ABS = {"bottom", "lowest", "last", "least important", "minimum", "min"}
_RELATIVE = {
    "higher": -1,
    "up": -1,
    "more important": -1,
    "lower": 1,
    "down": 1,
    "less important": 1,
}


@dataclass(frozen=True)
class PriorityDirective:
    """``rank`` = absolute position (1 = top); ``LAST`` = end; ``delta`` = relative move."""

    rank: int | None = None
    last: bool = False
    delta: int = 0
    literal: bool = False  # numeric level: assign the label as-is, no re-ranking


def parse_priority(phrase: str) -> PriorityDirective:
    t = normalize_text(phrase)
    t = re.sub(r"\b(priority|target|task|the|as|to|it|make|set)\b", " ", t)
    t = re.sub(r"\s+", " ", t).strip()
    m = re.fullmatch(r"(?:rank|level|#|p)?\s*(\d+)", t)
    if m:
        n = int(m.group(1))
        if n < 1:
            raise UnsupportedError("priority", phrase)
        return PriorityDirective(rank=n, literal=True)
    if t in _WORDS:
        return PriorityDirective(rank=_WORDS[t])
    if t in _ORDINAL_ABS:
        return PriorityDirective(last=True)
    if t in _RELATIVE:
        return PriorityDirective(delta=_RELATIVE[t])
    raise UnsupportedError("priority", phrase)


def rerank(
    state: MissionState,
    task_id: str,
    directive: PriorityDirective,
    *,
    pending_new: tuple[str, ...] = (),
) -> tuple[TaskChange, ...]:
    """Explicit changes that place ``task_id`` at the directed position.

    ``pending_new`` lists task ids created in the same turn (not yet in the
    state); they are treated as unranked members of the ordering.
    """
    if directive.literal:
        assert directive.rank is not None
        current_rank = next((t.priority for t in state.tasks if t.task_id == task_id), None)
        if current_rank == directive.rank and task_id not in pending_new:
            return ()
        return (TaskChange(task_id=task_id, priority=directive.rank),)
    ranked = sorted(
        (
            t.task_id
            for t in state.tasks
            if t.status is TaskStatus.ACTIVE
            and t.role is TaskRole.PRIMARY
            and t.priority is not None
        ),
        key=lambda tid: next(t.priority or 0 for t in state.tasks if t.task_id == tid),
    )
    current = {tid: i + 1 for i, tid in enumerate(ranked)}
    others = [tid for tid in ranked if tid != task_id]

    if directive.delta:
        pos = current.get(task_id)
        if pos is None:
            raise UnsupportedError("priority", "relative change of an unranked task")
        index = max(0, min(len(others), pos - 1 + directive.delta))
    elif directive.last:
        index = len(others)
    else:
        assert directive.rank is not None
        index = min(directive.rank - 1, len(others))
    new_order = [*others[:index], task_id, *others[index:]]

    changes: list[TaskChange] = []
    for i, tid in enumerate(new_order, start=1):
        old = current.get(tid)
        if old != i:
            changes.append(TaskChange(task_id=tid, priority=i))
    if task_id in pending_new and not any(c.task_id == task_id for c in changes):
        changes.append(TaskChange(task_id=task_id, priority=new_order.index(task_id) + 1))
    return tuple(changes)


def rank_of_new_task(state: MissionState, directive: PriorityDirective) -> int:
    """Rank a task created in this turn would receive (before others are shifted)."""
    if directive.last:
        ranked = [
            t
            for t in state.tasks
            if t.status is TaskStatus.ACTIVE
            and t.role is TaskRole.PRIMARY
            and t.priority is not None
        ]
        return len(ranked) + 1
    if directive.rank is not None:
        return directive.rank
    raise UnsupportedError("priority", "relative priority for a new task")
