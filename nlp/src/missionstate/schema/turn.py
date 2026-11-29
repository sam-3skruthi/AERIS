"""``TurnSemantic`` - the *raw* semantic interpretation of one operator turn.

This is the output contract of ``parsing/`` (model inference) and the input of
``context/`` (resolution + canonical normalization). It is deliberately
**open-vocabulary** (DEC-011): every ``raw_*`` field is free text as the
operator phrased it, so the interpreter can represent concepts that are not
(yet) in the canonical ontology. Nothing here references mission-state ids;
grounding is the job of ``context/``.

``TurnSemantic`` is NLP-internal; it is never part of ``mission-state/v1``.
"""

from pydantic import BaseModel, ConfigDict, Field, model_validator

from missionstate.schema.enums import Intent, UpdateOperation
from missionstate.schema.mission_state import Primitive


class _RawModel(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid", str_strip_whitespace=True)


class RawMention(_RawModel):
    """A surface mention of an entity, e.g. ``"the north tower"`` with hint ``"structure"``."""

    text: str = Field(min_length=1, description="verbatim or lightly normalised surface form")
    kind_hint: str | None = Field(default=None, description="interpreter's guess: zone, route, ...")
    aliases: tuple[str, ...] = Field(
        default=(), description="aliases the utterance introduces for a DECLARED entity"
    )
    declared: bool = Field(
        default=False,
        description=(
            "True only when the utterance explicitly INTRODUCES a new entity "
            "('add a new waypoint called Alpha'); a plain mention is a reference (DEC-027)"
        ),
    )


class RawItem(_RawModel):
    """One semantic unit of the turn (a task, constraint, change, reference, ...).

    All fields are raw strings; ``None`` means "not expressed". ``negated`` marks
    explicit negation/cancellation ("do not", "no longer"). ``precedence`` holds
    explicit supersession language ("override", "instead of the earlier").
    """

    action: str | None = Field(default=None, description='raw verb phrase, e.g. "scan"')
    target: RawMention | None = None
    reference: str | None = Field(
        default=None, description='anaphoric/definite expression, e.g. "that one"'
    )
    role: str | None = Field(default=None, description='"backup", "primary", ...')
    priority: str | None = Field(default=None, description='"top priority", "secondary", "2"')
    constraint: str | None = Field(default=None, description='raw restriction, e.g. "do not enter"')
    temporal: str | None = Field(default=None, description='"for 30 seconds", "10:00-11:00"')
    relation: str | None = Field(default=None, description='"after", "before", "north of"')
    related: RawMention | None = Field(default=None, description="other side of `relation`")
    resource: str | None = Field(default=None, description='"the thermal drone", "UAV-2"')
    negated: bool = False
    precedence: str | None = Field(default=None, description='"override", "instead", ...')
    extra: dict[str, Primitive] = Field(default_factory=dict)

    @model_validator(mode="after")
    def _not_empty(self) -> "RawItem":
        expressed = (
            self.action, self.target, self.reference, self.role, self.priority,
            self.constraint, self.temporal, self.relation, self.related, self.resource,
            self.precedence,
        )  # fmt: skip
        if all(v is None for v in expressed) and not self.negated and not self.extra:
            raise ValueError("RawItem expresses nothing")
        return self


class TurnSemantic(_RawModel):
    """Raw interpretation of one turn. Produced by any interpreter (LLM, transformer, rules)."""

    turn_id: int = Field(ge=1)
    text: str = Field(min_length=1)
    intent: Intent
    operation: UpdateOperation
    items: tuple[RawItem, ...] = ()
    confidence: float = Field(ge=0.0, le=1.0, default=1.0)
    needs_clarification: bool = False
    clarification_reason: str | None = None

    @model_validator(mode="after")
    def _consistency(self) -> "TurnSemantic":
        if self.operation in (UpdateOperation.NO_OP, UpdateOperation.CLARIFY) and self.items:
            raise ValueError(f"{self.operation} turn must not carry semantic items")
        if (
            self.operation not in (UpdateOperation.NO_OP, UpdateOperation.CLARIFY)
            and not self.items
        ):
            raise ValueError(f"{self.operation} turn must carry at least one semantic item")
        if self.clarification_reason is not None and not self.needs_clarification:
            raise ValueError("clarification_reason given but needs_clarification is False")
        if self.operation is UpdateOperation.CLARIFY and not self.needs_clarification:
            raise ValueError("CLARIFY operation requires needs_clarification=True")
        return self
