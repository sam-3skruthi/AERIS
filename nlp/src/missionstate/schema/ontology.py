"""Canonical mission ontology of ``mission-state/v1`` (DEC-009 R4 as amended, DEC-011).

These closed vocabularies are the *only* values allowed inside ``MissionState``.
They are versioned with the contract; adding a member is an additive change
recorded in ``docs/DECISIONS.md``.

The NLP interpreter is NOT restricted to this vocabulary. It emits *raw*
concepts (e.g. ``raw_action="scan"``); a deterministic normalization step in
``context/`` maps raw -> canonical (``scan -> survey``). A raw concept with no
canonical mapping must produce ``ValidationOutcome.UNSUPPORTED_REQUEST`` -
never a silent mapping to an arbitrary existing member.
"""

from enum import StrEnum


class TaskAction(StrEnum):
    """What a task does to its target."""

    SURVEY = "survey"
    INSPECT = "inspect"
    PATROL = "patrol"
    MONITOR = "monitor"
    SEARCH = "search"
    TRACK = "track"
    DELIVER = "deliver"
    HOLD = "hold"
    RETURN_TO_BASE = "return_to_base"
    TRAVERSE = "traverse"


class ConstraintKind(StrEnum):
    """Restrictions on how the mission may be executed."""

    AVOID_ZONE = "avoid_zone"
    STAY_WITHIN = "stay_within"
    ALTITUDE_LIMIT = "altitude_limit"
    SPEED_LIMIT = "speed_limit"
    NO_FLY_WINDOW = "no_fly_window"
    KEEP_DISTANCE = "keep_distance"
    MAX_DURATION = "max_duration"


class SpatialKind(StrEnum):
    """Symbolic spatial entity kinds (DEC-004). No geometry in Phase 1."""

    ZONE = "zone"
    ROUTE = "route"
    WAYPOINT = "waypoint"
    STRUCTURE = "structure"
    AREA = "area"


class SpatialRelationKind(StrEnum):
    """Symbolic relations between spatial entities."""

    NORTH_OF = "north_of"
    SOUTH_OF = "south_of"
    EAST_OF = "east_of"
    WEST_OF = "west_of"
    ADJACENT_TO = "adjacent_to"
    INSIDE = "inside"
    CONTAINS = "contains"
    NEAR = "near"


class ResourceKind(StrEnum):
    """Symbolic resource kinds. Allocation is a Phase 3 concern."""

    UAV = "uav"
    SENSOR = "sensor"
    PAYLOAD = "payload"


def canonical_vocabulary() -> dict[str, list[str]]:
    """The full canonical vocabulary, e.g. for prompts, docs and evaluation reports."""
    return {
        "task_action": [m.value for m in TaskAction],
        "constraint_kind": [m.value for m in ConstraintKind],
        "spatial_kind": [m.value for m in SpatialKind],
        "spatial_relation_kind": [m.value for m in SpatialRelationKind],
        "resource_kind": [m.value for m in ResourceKind],
    }
