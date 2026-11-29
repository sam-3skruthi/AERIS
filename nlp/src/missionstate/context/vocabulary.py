"""Raw -> canonical vocabulary tables (DEC-011).

These tables are *data*: versioned with the module, testable, and the only
place where natural-language concepts become canonical ontology members. A raw
concept absent from the tables is **never** mapped to an arbitrary member; the
resolver raises ``UnsupportedError`` and the turn becomes ``UNSUPPORTED_REQUEST``.

Matching is deterministic: lower-cased, whitespace-collapsed, longest phrase
first, whole-word.
"""

import re
from enum import StrEnum
from typing import TypeVar

from missionstate.context.negation import is_negated, is_prohibition, reverses_restriction
from missionstate.schema.ontology import (
    ConstraintKind,
    SpatialKind,
    SpatialRelationKind,
    TaskAction,
)

T = TypeVar("T")
_WS = re.compile(r"\s+")
_ARTICLES = ("the ", "a ", "an ")


class UnsupportedError(Exception):
    """A raw concept with no canonical mapping."""

    def __init__(self, category: str, raw: str) -> None:
        super().__init__(f"unsupported {category}: {raw!r}")
        self.category = category
        self.raw = raw


def normalize_text(text: str) -> str:
    """Lower-case, collapse whitespace, strip punctuation at the ends and leading articles."""
    t = _WS.sub(" ", text.strip().lower()).strip(" .,;:!?\"'")
    for a in _ARTICLES:
        if t.startswith(a):
            t = t[len(a) :]
    return t


class ChangeVerb(StrEnum):
    """Non-canonical verbs that express a *change* to an existing object, not a task action."""

    RETARGET = "retarget"  # move X to Y
    REMOVE = "remove"  # cancel / drop / abort X
    KEEP = "keep"  # keep X (as backup / active / as is)
    SET = "set"  # make X ... / set X ...
    PRIORITIZE = "prioritize"  # prioritize X  (=> top priority)
    REPEAT = "repeat"  # do that again
    OVERRIDE = "override"  # override / lift / waive X


# --- tables -----------------------------------------------------------------------

TASK_ACTIONS: dict[str, TaskAction] = {
    "survey": TaskAction.SURVEY, "scan": TaskAction.SURVEY, "map": TaskAction.SURVEY,
    "sweep": TaskAction.SURVEY,
    "inspect": TaskAction.INSPECT, "check": TaskAction.INSPECT, "examine": TaskAction.INSPECT,
    "look at": TaskAction.INSPECT, "take a look at": TaskAction.INSPECT,
    "patrol": TaskAction.PATROL, "circle": TaskAction.PATROL,
    "monitor": TaskAction.MONITOR, "watch": TaskAction.MONITOR, "observe": TaskAction.MONITOR,
    "keep an eye on": TaskAction.MONITOR,
    "search": TaskAction.SEARCH, "look for": TaskAction.SEARCH, "find": TaskAction.SEARCH,
    "track": TaskAction.TRACK, "follow": TaskAction.TRACK, "tail": TaskAction.TRACK,
    "deliver": TaskAction.DELIVER, "drop off": TaskAction.DELIVER, "bring": TaskAction.DELIVER,
    "hold": TaskAction.HOLD, "hover": TaskAction.HOLD, "wait": TaskAction.HOLD,
    "loiter": TaskAction.HOLD, "stay": TaskAction.HOLD,
    "return": TaskAction.RETURN_TO_BASE, "return to base": TaskAction.RETURN_TO_BASE,
    "rtb": TaskAction.RETURN_TO_BASE, "go home": TaskAction.RETURN_TO_BASE,
    "come back": TaskAction.RETURN_TO_BASE,
    "traverse": TaskAction.TRAVERSE, "fly along": TaskAction.TRAVERSE, "take": TaskAction.TRAVERSE,
    "use": TaskAction.TRAVERSE, "fly": TaskAction.TRAVERSE, "enter": TaskAction.TRAVERSE,
    "go to": TaskAction.TRAVERSE, "fly to": TaskAction.TRAVERSE, "proceed to": TaskAction.TRAVERSE,
    "head to": TaskAction.TRAVERSE, "cross": TaskAction.TRAVERSE, "transit": TaskAction.TRAVERSE,
}  # fmt: skip

CHANGE_VERBS: dict[str, ChangeVerb] = {
    "move": ChangeVerb.RETARGET, "relocate": ChangeVerb.RETARGET, "redirect": ChangeVerb.RETARGET,
    "shift": ChangeVerb.RETARGET, "switch": ChangeVerb.RETARGET, "send": ChangeVerb.RETARGET,
    "cancel": ChangeVerb.REMOVE, "drop": ChangeVerb.REMOVE, "remove": ChangeVerb.REMOVE,
    "abort": ChangeVerb.REMOVE, "stop": ChangeVerb.REMOVE, "scrap": ChangeVerb.REMOVE,
    "forget": ChangeVerb.REMOVE, "delete": ChangeVerb.REMOVE, "skip": ChangeVerb.REMOVE,
    "keep": ChangeVerb.KEEP, "maintain": ChangeVerb.KEEP, "retain": ChangeVerb.KEEP,
    "leave": ChangeVerb.KEEP,
    "make": ChangeVerb.SET, "set": ChangeVerb.SET, "mark": ChangeVerb.SET, "put": ChangeVerb.SET,
    "treat": ChangeVerb.SET,
    "prioritize": ChangeVerb.PRIORITIZE, "prioritise": ChangeVerb.PRIORITIZE,
    "focus on": ChangeVerb.PRIORITIZE,
    "repeat": ChangeVerb.REPEAT, "do again": ChangeVerb.REPEAT, "do that again": ChangeVerb.REPEAT,
    "again": ChangeVerb.REPEAT,
    "override": ChangeVerb.OVERRIDE, "lift": ChangeVerb.OVERRIDE, "waive": ChangeVerb.OVERRIDE,
    "ignore": ChangeVerb.OVERRIDE, "disregard": ChangeVerb.OVERRIDE, "suspend": ChangeVerb.OVERRIDE,
}  # fmt: skip

CONSTRAINT_KINDS: dict[str, ConstraintKind] = {
    "do not enter": ConstraintKind.AVOID_ZONE, "don't enter": ConstraintKind.AVOID_ZONE,
    "avoid": ConstraintKind.AVOID_ZONE, "stay out of": ConstraintKind.AVOID_ZONE,
    "keep out of": ConstraintKind.AVOID_ZONE, "no entry": ConstraintKind.AVOID_ZONE,
    "steer clear of": ConstraintKind.AVOID_ZONE, "never enter": ConstraintKind.AVOID_ZONE,
    "stay within": ConstraintKind.STAY_WITHIN, "stay inside": ConstraintKind.STAY_WITHIN,
    "remain in": ConstraintKind.STAY_WITHIN, "remain within": ConstraintKind.STAY_WITHIN,
    "keep within": ConstraintKind.STAY_WITHIN, "do not leave": ConstraintKind.STAY_WITHIN,
    "altitude limit": ConstraintKind.ALTITUDE_LIMIT, "max altitude": ConstraintKind.ALTITUDE_LIMIT,
    "stay below": ConstraintKind.ALTITUDE_LIMIT, "ceiling": ConstraintKind.ALTITUDE_LIMIT,
    "speed limit": ConstraintKind.SPEED_LIMIT, "max speed": ConstraintKind.SPEED_LIMIT,
    "slow down to": ConstraintKind.SPEED_LIMIT,
    "no fly window": ConstraintKind.NO_FLY_WINDOW, "no flights": ConstraintKind.NO_FLY_WINDOW,
    "no flying": ConstraintKind.NO_FLY_WINDOW, "ground the swarm": ConstraintKind.NO_FLY_WINDOW,
    "keep distance": ConstraintKind.KEEP_DISTANCE, "keep away from": ConstraintKind.KEEP_DISTANCE,
    "stay away from": ConstraintKind.KEEP_DISTANCE, "keep clear of": ConstraintKind.KEEP_DISTANCE,
    "max duration": ConstraintKind.MAX_DURATION, "no longer than": ConstraintKind.MAX_DURATION,
    "at most": ConstraintKind.MAX_DURATION, "time limit": ConstraintKind.MAX_DURATION,
}  # fmt: skip

SPATIAL_KINDS: dict[str, SpatialKind] = {
    "zone": SpatialKind.ZONE, "sector": SpatialKind.ZONE, "region": SpatialKind.ZONE,
    "area": SpatialKind.AREA, "field": SpatialKind.AREA, "site": SpatialKind.AREA,
    "route": SpatialKind.ROUTE, "corridor": SpatialKind.ROUTE, "path": SpatialKind.ROUTE,
    "lane": SpatialKind.ROUTE, "track": SpatialKind.ROUTE,
    "waypoint": SpatialKind.WAYPOINT, "point": SpatialKind.WAYPOINT,
    "checkpoint": SpatialKind.WAYPOINT,
    "tower": SpatialKind.STRUCTURE, "building": SpatialKind.STRUCTURE,
    "bridge": SpatialKind.STRUCTURE, "structure": SpatialKind.STRUCTURE,
    "station": SpatialKind.STRUCTURE, "mast": SpatialKind.STRUCTURE,
    "depot": SpatialKind.STRUCTURE, "warehouse": SpatialKind.STRUCTURE,
    "hangar": SpatialKind.STRUCTURE,
}  # fmt: skip

SPATIAL_RELATIONS: dict[str, SpatialRelationKind] = {
    "north of": SpatialRelationKind.NORTH_OF, "south of": SpatialRelationKind.SOUTH_OF,
    "east of": SpatialRelationKind.EAST_OF, "west of": SpatialRelationKind.WEST_OF,
    "adjacent to": SpatialRelationKind.ADJACENT_TO, "next to": SpatialRelationKind.ADJACENT_TO,
    "beside": SpatialRelationKind.ADJACENT_TO, "bordering": SpatialRelationKind.ADJACENT_TO,
    "inside": SpatialRelationKind.INSIDE, "within": SpatialRelationKind.INSIDE,
    "in": SpatialRelationKind.INSIDE, "part of": SpatialRelationKind.INSIDE,
    "contains": SpatialRelationKind.CONTAINS, "containing": SpatialRelationKind.CONTAINS,
    "near": SpatialRelationKind.NEAR, "close to": SpatialRelationKind.NEAR,
    "around": SpatialRelationKind.NEAR,
}  # fmt: skip

ROLES: dict[str, str] = {
    "backup": "backup", "fallback": "backup", "secondary route": "backup", "reserve": "backup",
    "alternate": "backup", "alternative": "backup", "as backup": "backup",
    "as a backup": "backup", "as the backup": "backup", "as fallback": "backup",
    "primary": "primary", "main": "primary", "active": "primary", "as primary": "primary",
}  # fmt: skip

DEPENDENCY_RELATIONS: dict[str, str] = {
    "after": "after", "once": "after", "following": "after", "when done with": "after",
    "before": "before", "prior to": "before", "ahead of": "before",
}  # fmt: skip


# --- lookup ----------------------------------------------------------------------------


def _lookup(table: dict[str, T], raw: str, category: str, *, polar: bool = False) -> T:
    """Exact normalised match, then longest whole-phrase match inside the text.

    ``polar`` tables map to something that is *done*: a partial match is refused when the words
    left over negate it, so "do not enter" can never become "enter".
    """
    text = normalize_text(raw)
    if text in table:
        return table[text]
    if polar and is_prohibition(text):
        raise UnsupportedError(category, raw)
    for phrase in sorted(table, key=len, reverse=True):
        pattern = rf"(?<![a-z]){re.escape(phrase)}(?![a-z])"
        if re.search(pattern, text):
            if polar and is_negated(re.sub(pattern, " ", text, count=1)):
                break
            return table[phrase]
    raise UnsupportedError(category, raw)


def canonical_action(raw: str) -> TaskAction:
    return _lookup(TASK_ACTIONS, raw, "action", polar=True)


def change_verb(raw: str) -> ChangeVerb | None:
    """A change verb if the raw verb expresses a change to an existing object, else ``None``.

    An exact task-action phrase ("keep an eye on") is never a change verb even
    though it contains one ("keep").
    """
    if normalize_text(raw) in TASK_ACTIONS:
        return None
    try:
        return _lookup(CHANGE_VERBS, raw, "change verb", polar=True)
    except UnsupportedError:
        return None


def canonical_constraint(raw: str) -> ConstraintKind:
    if reverses_restriction(raw):
        raise UnsupportedError("negated restriction", raw)
    return _lookup(CONSTRAINT_KINDS, raw, "constraint")


def canonical_relation(raw: str) -> SpatialRelationKind:
    return _lookup(SPATIAL_RELATIONS, raw, "spatial relation")


def canonical_role(raw: str) -> str:
    return _lookup(ROLES, raw, "role")


# A place may be DECLARED only under a designator-like name: kind words, proper-name or code
# tokens, and a closed set of ordinary modifiers ("Zone A", "Sector 33", "the north tower").
# This stops leftover clause text from becoming a new place, which is how "Survey Zone C
# tomorrow" invented a place called "Zone C tomorrow". It is a surface check, not an
# understanding of what a place is: a real place whose name contains an ordinary lower-case
# word outside this list cannot be introduced by language and must be added another way.
_DESIGNATOR_TOKEN = re.compile(r"[A-Z][A-Za-z0-9'\u2019-]*|\d+[A-Za-z]?|[A-Za-z]")
_PLACE_MODIFIERS = frozenset({
    "the", "a", "an", "north", "south", "east", "west", "northern", "southern", "eastern",
    "western", "central", "upper", "lower", "old", "new", "main", "inner", "outer", "left",
    "right", "front", "rear", "big", "little", "great", "high", "low", "far", "near",
    "first", "second", "third",
})  # fmt: skip
MAX_PLACE_NAME_WORDS = 4


def is_declarable_place_name(text: str) -> bool:
    """May this mention introduce a NEW place? Conservative; see the comment above."""
    words = text.strip().split()
    if not words or len(words) > MAX_PLACE_NAME_WORDS:
        return False
    for word in words:
        bare = word.strip(".,;:!?\"'")
        if not bare:
            return False
        if bare.lower() in SPATIAL_KINDS or bare.lower() in _PLACE_MODIFIERS:
            continue
        if not _DESIGNATOR_TOKEN.fullmatch(bare):
            return False
    return True


def spatial_kind_hint(text: str) -> SpatialKind | None:
    """Kind implied by a keyword in a mention ("the north tower" -> structure), else ``None``."""
    try:
        return _lookup(SPATIAL_KINDS, text, "spatial kind")
    except UnsupportedError:
        return None


def dependency_direction(raw: str) -> str:
    return _lookup(DEPENDENCY_RELATIONS, raw, "dependency relation")
