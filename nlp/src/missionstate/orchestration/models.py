"""Serializable records of one operator turn (history + provenance + operator response)."""

from datetime import UTC, datetime
from enum import StrEnum
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

from missionstate.schema.enums import TransitionOutcome, UpdateOperation, ValidationOutcome
from missionstate.schema.transition import StateDiff
from missionstate.schema.turn import TurnSemantic
from missionstate.schema.update import Conflict, UpdateRequest


class TurnStatus(StrEnum):
    """Operator-facing summary of what happened to a turn (derived, never authoritative)."""

    COMMITTED = "COMMITTED"
    NO_CHANGE = "NO_CHANGE"
    NEEDS_CLARIFICATION = "NEEDS_CLARIFICATION"
    REJECTED_CONFLICT = "REJECTED_CONFLICT"
    UNSUPPORTED = "UNSUPPORTED"
    NOT_UNDERSTOOD = "NOT_UNDERSTOOD"  # the interpreter produced no valid interpretation
    ERROR = "ERROR"  # unexpected internal failure; state untouched


class TurnRecord(BaseModel):
    """Everything known about one turn. Immutable once appended to the history."""

    model_config = ConfigDict(frozen=True, extra="forbid")

    session_id: str
    turn_id: int = Field(ge=1)
    utterance: str
    input_source: Literal["text", "voice"] = "text"
    raw_transcript: str | None = Field(
        default=None, description="unedited speech-to-text output when input_source=voice"
    )
    timestamp: datetime = Field(default_factory=lambda: datetime.now(UTC))
    interpreter: str
    interpretation: TurnSemantic | None = None
    request: UpdateRequest | None = None
    operation: UpdateOperation | None = None
    validation: ValidationOutcome | None = None
    transition: TransitionOutcome = TransitionOutcome.NOT_APPLIED
    status: TurnStatus
    conflicts: tuple[Conflict, ...] = ()
    clarification: str | None = None
    resolved_ids: tuple[str, ...] = ()
    reference_bindings: tuple[tuple[str, str], ...] = Field(
        default=(),
        description="(referring expression, resolved object id) decided on this turn; the "
        "resolver's own audit trail, so the operator can see which phrase became which object",
    )
    version_before: int = Field(ge=0)
    version_after: int = Field(ge=0)
    diff: StateDiff | None = None
    message: str
    error: str | None = None
    latency_ms: float = 0.0
