"""``UpdateRequest`` - the *canonical* representation of a requested mission update.

Produced by ``context/`` (reference resolution + canonical normalization) from a
``TurnSemantic``; consumed by ``validation/`` and by the deterministic engine in
``state/``. Every id refers to ``mission-state/v1`` objects; every vocabulary
value is canonical. This is the common representation that **all** compared
systems must be normalised into before state-level evaluation (DEC-008 Q5).

Also defines ``Conflict`` / ``ValidationResult`` - the *data* of a validator's
verdict. The validator interface itself lives in ``validation/`` (schema/ holds
data and contracts only).
"""

from datetime import datetime
from typing import Literal

from pydantic import AwareDatetime, BaseModel, ConfigDict, Field, model_validator

from missionstate.schema.enums import (
    ConflictType,
    TaskRole,
    TaskStatus,
    UpdateOperation,
    ValidationOutcome,
)
from missionstate.schema.mission_state import (
    Primitive,
    Resource,
    SpatialEntity,
    SpatialRelation,
    TemporalConstraint,
)
from missionstate.schema.ontology import ConstraintKind, TaskAction


class _RequestModel(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid", str_strip_whitespace=True)


# --- additions ---------------------------------------------------------------


class NewTask(_RequestModel):
    """A task to create. ``task_id`` may be left for the engine to assign (``T-n``)."""

    task_id: str | None = Field(default=None, min_length=1)
    action: TaskAction
    target: str | None = None
    priority: int | None = Field(default=None, ge=1)
    role: TaskRole = TaskRole.PRIMARY
    parameters: dict[str, Primitive] = Field(default_factory=dict)


class NewConstraint(_RequestModel):
    """A constraint to create. ``constraint_id`` may be engine-assigned (``C-n``)."""

    constraint_id: str | None = Field(default=None, min_length=1)
    kind: ConstraintKind
    target: str | None = None
    parameters: dict[str, Primitive] = Field(default_factory=dict)


class TimeWindow(_RequestModel):
    """Bounds of a temporal constraint; same invariants as the contract (I5)."""

    start_s: int | None = Field(default=None, ge=0)
    end_s: int | None = Field(default=None, ge=0)
    duration_s: int | None = Field(default=None, ge=1)
    absolute_start: AwareDatetime | None = None
    absolute_end: AwareDatetime | None = None

    @model_validator(mode="after")
    def _well_formed(self) -> "TimeWindow":
        # Delegate to the contract model so the invariant is defined exactly once.
        TemporalConstraint(temporal_id="_", subject_id="_", **self.model_dump())
        return self

    def as_kwargs(self) -> dict[str, int | datetime | None]:
        return {
            "start_s": self.start_s,
            "end_s": self.end_s,
            "duration_s": self.duration_s,
            "absolute_start": self.absolute_start,
            "absolute_end": self.absolute_end,
        }


class NewTemporal(_RequestModel):
    """A time window to attach to an existing or newly added task/constraint."""

    temporal_id: str | None = Field(default=None, min_length=1)
    subject_id: str = Field(min_length=1)
    window: TimeWindow


class NewDependency(_RequestModel):
    dependency_id: str | None = Field(default=None, min_length=1)
    predecessor_task_id: str = Field(min_length=1)
    successor_task_id: str = Field(min_length=1)


# --- modifications -----------------------------------------------------------


class TaskChange(_RequestModel):
    """Partial update of one task. ``None`` = unchanged; ``clear`` sets a field to ``None``."""

    task_id: str = Field(min_length=1)
    action: TaskAction | None = None
    target: str | None = None
    priority: int | None = Field(default=None, ge=1)
    role: TaskRole | None = None
    status: TaskStatus | None = Field(
        default=None,
        description="only 'completed' is a MODIFY; 'cancelled' is REMOVE; 'active' never (R7)",
    )
    parameters: dict[str, Primitive] | None = Field(
        default=None, description="merged into existing"
    )
    clear: tuple[Literal["target", "priority"], ...] = ()

    @model_validator(mode="after")
    def _has_change(self) -> "TaskChange":
        fields = (self.action, self.target, self.priority, self.role, self.status, self.parameters)
        if all(v is None for v in fields) and not self.clear:
            raise ValueError(f"TaskChange for {self.task_id!r} changes nothing")
        if self.status in (TaskStatus.CANCELLED, TaskStatus.ACTIVE):
            raise ValueError("status may only be changed to 'completed' via MODIFY (R7)")
        if "target" in self.clear and self.target is not None:
            raise ValueError("target both set and cleared")
        if "priority" in self.clear and self.priority is not None:
            raise ValueError("priority both set and cleared")
        return self


class ConstraintChange(_RequestModel):
    """Partial update of one constraint (target/parameters only; status via REMOVE/OVERRIDE)."""

    constraint_id: str = Field(min_length=1)
    target: str | None = None
    parameters: dict[str, Primitive] | None = None
    clear_target: bool = False

    @model_validator(mode="after")
    def _has_change(self) -> "ConstraintChange":
        if self.target is None and self.parameters is None and not self.clear_target:
            raise ValueError(f"ConstraintChange for {self.constraint_id!r} changes nothing")
        if self.clear_target and self.target is not None:
            raise ValueError("target both set and cleared")
        return self


class TemporalChange(_RequestModel):
    """Replace the bounds of an existing time window (A9: no duplicate old window)."""

    temporal_id: str = Field(min_length=1)
    window: TimeWindow


# --- the request -------------------------------------------------------------


class UpdatePayload(_RequestModel):
    """Canonical content of a request. Which sections are allowed depends on the operation."""

    objective: str | None = None
    new_entities: tuple[SpatialEntity, ...] = ()
    new_relations: tuple[SpatialRelation, ...] = ()
    new_tasks: tuple[NewTask, ...] = ()
    new_constraints: tuple[NewConstraint, ...] = ()
    new_temporal: tuple[NewTemporal, ...] = ()
    new_dependencies: tuple[NewDependency, ...] = ()
    new_resources: tuple[Resource, ...] = ()
    task_changes: tuple[TaskChange, ...] = ()
    constraint_changes: tuple[ConstraintChange, ...] = ()
    temporal_changes: tuple[TemporalChange, ...] = ()
    remove_ids: tuple[str, ...] = Field(
        default=(),
        description="tasks/constraints -> cancelled; windows/dependencies/resources -> deleted",
    )
    remove_relations: tuple[SpatialRelation, ...] = ()
    override_ids: tuple[str, ...] = Field(default=(), description="constraint ids -> overridden")

    @property
    def additions(self) -> bool:
        return bool(
            self.new_entities or self.new_relations or self.new_tasks or self.new_constraints
            or self.new_temporal or self.new_dependencies or self.new_resources
        )  # fmt: skip

    @property
    def attachments(self) -> bool:
        """Additions that attach to existing objects (allowed alongside MODIFY)."""
        return bool(
            self.new_entities or self.new_relations or self.new_temporal or self.new_dependencies
        )

    @property
    def creations(self) -> bool:
        """Additions that create primary objects (ADD/OVERRIDE only)."""
        return bool(self.new_tasks or self.new_constraints or self.new_resources)

    @property
    def changes(self) -> bool:
        return bool(self.task_changes or self.constraint_changes or self.temporal_changes)

    @property
    def removals(self) -> bool:
        return bool(self.remove_ids or self.remove_relations)

    @property
    def is_empty(self) -> bool:
        return not (
            self.additions or self.changes or self.removals or self.override_ids
            or self.objective is not None
        )  # fmt: skip


class UpdateRequest(_RequestModel):
    """Canonical, resolved request for one turn - the engine's only input besides the state."""

    turn_id: int = Field(ge=1)
    operation: UpdateOperation
    payload: UpdatePayload = Field(default_factory=UpdatePayload)
    resolution: ValidationOutcome = Field(
        default=ValidationOutcome.VALID,
        description="verdict of context/ (resolution + normalization); VALID means fully grounded",
    )
    clarification: str | None = Field(default=None, description="question to ask the operator")
    unsupported_concepts: tuple[str, ...] = Field(
        default=(), description="raw concepts with no canonical mapping (DEC-011)"
    )
    conflicts: tuple["Conflict", ...] = Field(
        default=(),
        description="conflicts found during resolution (e.g. reference_conflict); "
        "only allowed when resolution is not VALID",
    )

    @model_validator(mode="after")
    def _consistency(self) -> "UpdateRequest":
        op, p, r = self.operation, self.payload, self.resolution
        if r is ValidationOutcome.INVALID_REQUEST:
            raise ValueError("INVALID_REQUEST is decided by validation/, not by resolution")
        if r is ValidationOutcome.NEEDS_CLARIFICATION and not self.clarification:
            raise ValueError("NEEDS_CLARIFICATION requires a clarification question")
        if r is ValidationOutcome.UNSUPPORTED_REQUEST and not self.unsupported_concepts:
            raise ValueError("UNSUPPORTED_REQUEST requires the unsupported raw concepts")
        if r is ValidationOutcome.VALID and self.conflicts:
            raise ValueError("a VALID resolution cannot carry conflicts")
        if op is UpdateOperation.CLARIFY and r is not ValidationOutcome.NEEDS_CLARIFICATION:
            raise ValueError("CLARIFY operation requires resolution NEEDS_CLARIFICATION")
        if r is not ValidationOutcome.VALID:
            return self  # payload is informational only; the engine will not apply it

        # ADD creates something (changes to existing objects may ride along: "prioritize
        # Zone C" both adds a task and demotes another). MODIFY changes only. REMOVE
        # removes only. OVERRIDE supersedes constraints and may carry the superseding
        # instruction. NO_OP is empty.
        bad = {
            UpdateOperation.ADD: p.removals or p.override_ids or not p.additions,
            UpdateOperation.MODIFY: (
                p.creations or p.removals or p.override_ids
                or not (p.changes or p.objective is not None)
            ),
            UpdateOperation.REMOVE: (
                p.additions or p.changes or p.override_ids or p.objective is not None
                or not p.removals
            ),
            UpdateOperation.OVERRIDE: p.removals or not p.override_ids,
            UpdateOperation.NO_OP: not p.is_empty,
            UpdateOperation.CLARIFY: True,  # unreachable: CLARIFY is never VALID
        }[op]  # fmt: skip
        if bad:
            raise ValueError(f"payload sections inconsistent with operation {op}")
        return self


def atomic_operations(request: "UpdateRequest") -> tuple[UpdateOperation, ...]:
    """The atomic operation kinds a request contains, in canonical order (DEC-042).

    ``UpdateRequest.operation`` is the *primary* operation; a compound turn such as
    "Add Zone C and make it first" is primary ``ADD`` with atomic set
    ``(ADD, MODIFY)``. Derived, never stored as truth; used for annotation and the
    operation-set metric.
    """
    if request.resolution is not ValidationOutcome.VALID:
        return (request.operation,)  # payload is informational for unresolved requests
    p = request.payload
    ops: list[UpdateOperation] = []
    if p.override_ids:
        ops.append(UpdateOperation.OVERRIDE)
    if p.creations or (p.additions and not p.changes):  # same rule as DEC-025
        ops.append(UpdateOperation.ADD)
    if p.changes or p.objective is not None:
        ops.append(UpdateOperation.MODIFY)
    if p.removals:
        ops.append(UpdateOperation.REMOVE)
    return tuple(ops) or (UpdateOperation.NO_OP,)


# --- validator verdict -------------------------------------------------------


class Conflict(_RequestModel):
    """Why a request is invalid against the current state."""

    type: ConflictType
    subject_ids: tuple[str, ...] = ()
    detail: str = Field(min_length=1)


class ValidationResult(_RequestModel):
    outcome: ValidationOutcome
    conflicts: tuple[Conflict, ...] = ()
    clarification: str | None = None

    @model_validator(mode="after")
    def _consistency(self) -> "ValidationResult":
        if self.outcome is ValidationOutcome.VALID and self.conflicts:
            raise ValueError("VALID result cannot carry conflicts")
        if self.outcome is ValidationOutcome.INVALID_REQUEST and not self.conflicts:
            raise ValueError("INVALID_REQUEST requires at least one conflict")
        if self.outcome is ValidationOutcome.NEEDS_CLARIFICATION and not self.clarification:
            raise ValueError("NEEDS_CLARIFICATION requires a clarification question")
        return self


VALID_RESULT = ValidationResult(outcome=ValidationOutcome.VALID)
UpdateRequest.model_rebuild()
