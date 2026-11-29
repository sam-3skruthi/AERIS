"""The validator interface (DEC-015).

Data models live in ``schema/``; rules in ``validation/rules``.
"""

from typing import Protocol

from missionstate.schema.mission_state import MissionState
from missionstate.schema.update import UpdateRequest, ValidationResult


class Validator(Protocol):
    """Semantic validity/conflict assessment over ``(before, request, candidate)``.

    ``candidate`` is the structurally valid state the engine would commit. The
    validator never mutates it; it returns a structured verdict. Compatible with
    ``missionstate.state.ValidatorFn`` so it can be injected into ``apply()``.
    """

    def __call__(
        self, before: MissionState, request: UpdateRequest, candidate: MissionState
    ) -> ValidationResult: ...
