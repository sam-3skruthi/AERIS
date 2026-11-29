"""``StateDiff`` and ``TransitionResult`` - the audit record of one engine step.

NLP-internal (PRD FR-08 auditability). ``TransitionResult`` carries everything
needed to explain a turn: the request, the validator's verdict, what happened
to the state, both states and the diff. Timestamps and raw text belong to the
session log, not here.
"""

from pydantic import BaseModel, ConfigDict, Field, JsonValue, model_validator

from missionstate.schema.enums import TransitionOutcome, UpdateOperation, ValidationOutcome
from missionstate.schema.mission_state import MissionState
from missionstate.schema.update import Conflict, UpdateRequest


class _ResultModel(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")


class FieldChange(_ResultModel):
    path: str = Field(min_length=1, description='e.g. "priority", "parameters.sub_target"')
    before: JsonValue
    after: JsonValue


class ObjectChange(_ResultModel):
    object_id: str = Field(min_length=1)
    collection: str = Field(min_length=1)
    changes: tuple[FieldChange, ...] = Field(min_length=1)


class StateDiff(_ResultModel):
    """Pure function of two states. Relations are keyed ``relation:<subject>:<kind>:<object>``."""

    version_before: int = Field(ge=0)
    version_after: int = Field(ge=0)
    added: tuple[str, ...] = Field(
        default=(), description="ids (or relation keys) present only after"
    )
    removed: tuple[str, ...] = Field(default=(), description="ids present only before")
    changed: tuple[ObjectChange, ...] = ()
    objective: FieldChange | None = None

    @property
    def is_empty(self) -> bool:
        return not (self.added or self.removed or self.changed or self.objective)


class TransitionResult(_ResultModel):
    request: UpdateRequest
    validation: ValidationOutcome
    conflicts: tuple[Conflict, ...] = ()
    clarification: str | None = None
    outcome: TransitionOutcome
    state_before: MissionState
    state_after: MissionState
    diff: StateDiff

    @property
    def operation(self) -> UpdateOperation:
        return self.request.operation

    @model_validator(mode="after")
    def _outcome_mapping(self) -> "TransitionResult":
        """DEC-010 mapping (refined by DEC-014), enforced on every result the engine produces.

        ``VALID`` + effective change -> ``COMMITTED``; ``VALID`` + no effective
        change (``NO_OP``, or a request whose values already hold) ->
        ``NO_CHANGE``; anything else -> ``NOT_APPLIED``.
        """
        v, o = self.validation, self.outcome
        if v is ValidationOutcome.VALID:
            no_effect = self.request.operation is UpdateOperation.NO_OP or self.diff.is_empty
            expected = TransitionOutcome.NO_CHANGE if no_effect else TransitionOutcome.COMMITTED
        else:
            expected = TransitionOutcome.NOT_APPLIED
        if o is not expected:
            raise ValueError(f"outcome {o} inconsistent with validation {v}")
        if o is TransitionOutcome.COMMITTED:
            if self.state_after.state_version != self.state_before.state_version + 1:
                raise ValueError("COMMITTED must increment state_version by exactly one")
        elif self.state_after != self.state_before or not self.diff.is_empty:
            raise ValueError(f"{o} must leave the state unchanged")
        if self.state_after.mission_id != self.state_before.mission_id:
            raise ValueError("mission_id must be preserved")
        if v is ValidationOutcome.INVALID_REQUEST and not self.conflicts:
            raise ValueError("INVALID_REQUEST requires conflicts")
        return self
