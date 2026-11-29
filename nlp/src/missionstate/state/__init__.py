"""Deterministic mission-state transition engine, id allocation and diffing.

No model inference. The only package allowed to construct ``MissionState``
values with ``state_version >= 1`` (DEC-012).
"""

from missionstate.schema.ids import next_id
from missionstate.state.diff import compute_diff, relation_key
from missionstate.state.engine import StructuralError, ValidatorFn, apply, no_validation

__all__ = [
    "StructuralError",
    "ValidatorFn",
    "apply",
    "compute_diff",
    "next_id",
    "no_validation",
    "relation_key",
]
