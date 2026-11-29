"""Deterministic id allocation per the contract id convention (§3.3).

Used by the engine (unassigned ids) and by context/ (pre-assigned ids so
attachments can reference tasks created in the same turn).
"""

import re
from collections.abc import Iterable

_NUMERIC_SUFFIX = re.compile(r"^(?P<prefix>[A-Z]+)-(?P<n>\d+)$")

ENTITY_PREFIX = {
    "zone": "Z",
    "route": "R",
    "waypoint": "W",
    "structure": "S",
    "area": "A",
}
TASK_PREFIX = "T"
CONSTRAINT_PREFIX = "C"
TEMPORAL_PREFIX = "TW"
DEPENDENCY_PREFIX = "D"


def next_id(prefix: str, existing: Iterable[str]) -> str:
    """``<prefix>-<n>`` with ``n`` one above the highest numeric suffix in use for that prefix.

    Tasks and constraints persist after removal (R7), so their ids are never
    reused within a mission. Windows and dependencies are deleted on REMOVE;
    their ids are unique within a state (see docs/DECISIONS.md, open item).
    """
    highest = 0
    for ident in existing:
        m = _NUMERIC_SUFFIX.match(ident)
        if m and m.group("prefix") == prefix:
            highest = max(highest, int(m.group("n")))
    return f"{prefix}-{highest + 1}"


_NON_ID = re.compile(r"[^A-Z0-9]+")


def slug(text: str) -> str:
    """Upper-case, hyphen-separated designator ("north tower" -> "NORTH-TOWER")."""
    return _NON_ID.sub("-", text.upper()).strip("-")


def entity_id(kind: str, distinguishing_words: str) -> str:
    """Contract id for a declared entity: ``<kind prefix>-<SLUG of distinguishing words>``."""
    return f"{ENTITY_PREFIX[kind]}-{slug(distinguishing_words)}"
