"""The ``mission-state/v1`` contract - the NLP phase's output boundary.

This is the only Phase 1 artefact later phases may depend on. It is typed,
versioned, immutable, closed (no unknown fields) and independently testable.
See ``spec/FUTURE_MODULE_INTERFACES.md`` for field rationale and invariants,
and ``docs/DECISIONS.md`` DEC-001/004/007/009.

Nothing here performs inference or state mutation. Only the deterministic
engine (``missionstate.state``, not yet implemented) may construct states with
``state_version >= 1``; parsing/baseline components never construct or mutate
``MissionState`` (architecture rule, enforced by test).
"""

from typing import Any, Literal

from pydantic import AwareDatetime, BaseModel, ConfigDict, Field, model_validator

from missionstate.schema.enums import ConstraintStatus, TaskRole, TaskStatus
from missionstate.schema.ontology import (
    ConstraintKind,
    ResourceKind,
    SpatialKind,
    SpatialRelationKind,
    TaskAction,
)

MISSION_STATE_SCHEMA_VERSION: Literal["mission-state/v1"] = "mission-state/v1"

# Extension-point values are restricted to JSON primitives (contract invariant I6).
Primitive = str | int | float | bool | None


class _ContractModel(BaseModel):
    """Frozen, closed-schema base for every contract model."""

    model_config = ConfigDict(frozen=True, extra="forbid", str_strip_whitespace=True)


class SpatialEntity(_ContractModel):
    """A named, symbolic spatial referent (zone, route, ...). No coordinates."""

    entity_id: str = Field(min_length=1)
    kind: SpatialKind
    name: str = Field(min_length=1)
    aliases: tuple[str, ...] = ()
    attributes: dict[str, Primitive] = Field(
        default_factory=dict, description="versioned extension point; primitive values only"
    )


class SpatialRelation(_ContractModel):
    """A symbolic relation between two spatial entities."""

    subject_id: str = Field(min_length=1)
    relation: SpatialRelationKind
    object_id: str = Field(min_length=1)

    @model_validator(mode="after")
    def _not_reflexive(self) -> "SpatialRelation":
        if self.subject_id == self.object_id:
            msg = f"spatial relation {self.relation} relates {self.subject_id!r} to itself"
            raise ValueError(msg)
        return self


class Task(_ContractModel):
    """A mission task.

    ``priority`` is a rank: 1 = highest; ``None`` = unranked. Equal ranks are
    representable (operator intent is recorded faithfully, DEC-013); tie
    handling is validation/policy logic, not a contract invariant. Backups
    (``role=backup``) are the only representation of fallbacks (DEC-009 R6).
    ``REMOVE`` sets ``status=cancelled``; the task persists for audit and is
    never reactivated (DEC-009 R7).
    """

    task_id: str = Field(min_length=1)
    action: TaskAction
    target: str | None = Field(default=None, description="entity_id of a SpatialEntity")
    priority: int | None = Field(default=None, ge=1)
    status: TaskStatus = TaskStatus.ACTIVE
    role: TaskRole = TaskRole.PRIMARY
    parameters: dict[str, Primitive] = Field(
        default_factory=dict, description="versioned extension point; primitive values only"
    )


class Constraint(_ContractModel):
    """A restriction on mission execution. ``status=overridden`` records an explicit OVERRIDE."""

    constraint_id: str = Field(min_length=1)
    kind: ConstraintKind
    target: str | None = Field(default=None, description="entity_id of a SpatialEntity")
    status: ConstraintStatus = ConstraintStatus.ACTIVE
    parameters: dict[str, Primitive] = Field(
        default_factory=dict, description="versioned extension point; primitive values only"
    )


class TemporalConstraint(_ContractModel):
    """A time window attached to a task or constraint (DEC-009 R3).

    Mission time origin is ``t = 0`` at mission start. Relative reasoning never
    depends on wall-clock time. Exactly one anchor system is used:

    * relative: ``start_s`` and/or ``end_s`` (seconds from mission start)
    * absolute: ``absolute_start`` and/or ``absolute_end`` (timezone-aware)

    ``duration_s`` is a length, usable with either anchor system or alone
    (an unanchored bound). The terminating boundary is described by at most
    one of ``end_s`` / ``absolute_end`` / ``duration_s``.
    """

    temporal_id: str = Field(min_length=1)
    subject_id: str = Field(min_length=1, description="task_id or constraint_id")
    start_s: int | None = Field(default=None, ge=0)
    end_s: int | None = Field(default=None, ge=0)
    duration_s: int | None = Field(default=None, ge=1)
    absolute_start: AwareDatetime | None = None
    absolute_end: AwareDatetime | None = None

    @model_validator(mode="after")
    def _window_is_well_formed(self) -> "TemporalConstraint":
        tid = self.temporal_id
        relative = self.start_s is not None or self.end_s is not None
        absolute = self.absolute_start is not None or self.absolute_end is not None
        if not (relative or absolute or self.duration_s is not None):
            raise ValueError(f"temporal {tid!r}: no bounds given")
        if relative and absolute:
            raise ValueError(f"temporal {tid!r}: relative and absolute anchors cannot be mixed")
        if self.duration_s is not None and (
            self.end_s is not None or self.absolute_end is not None
        ):
            raise ValueError(f"temporal {tid!r}: duration_s excludes end_s/absolute_end")
        if self.start_s is not None and self.end_s is not None and self.end_s < self.start_s:
            raise ValueError(f"temporal {tid!r}: end_s < start_s")
        if (
            self.absolute_start is not None
            and self.absolute_end is not None
            and self.absolute_end < self.absolute_start
        ):
            raise ValueError(f"temporal {tid!r}: absolute_end < absolute_start")
        return self


class Dependency(_ContractModel):
    """``successor`` may start only after ``predecessor``."""

    dependency_id: str = Field(min_length=1)
    predecessor_task_id: str = Field(min_length=1)
    successor_task_id: str = Field(min_length=1)

    @model_validator(mode="after")
    def _not_self_referential(self) -> "Dependency":
        if self.predecessor_task_id == self.successor_task_id:
            raise ValueError(f"dependency {self.dependency_id!r} references itself")
        return self


class Resource(_ContractModel):
    """A symbolic resource. ``assigned_task_ids`` = operator-stated assignments, not allocation."""

    resource_id: str = Field(min_length=1)
    kind: ResourceKind
    name: str = Field(min_length=1)
    capabilities: tuple[str, ...] = ()
    assigned_task_ids: tuple[str, ...] = ()


class StateMetadata(_ContractModel):
    """Informational provenance pointers. Consumers may ignore this block entirely."""

    source_turn_id: int | None = Field(default=None, ge=1)
    previous_state_version: int | None = Field(default=None, ge=0)


class MissionState(_ContractModel):
    """Versioned, immutable mission state (``mission-state/v1``)."""

    schema_version: Literal["mission-state/v1"] = MISSION_STATE_SCHEMA_VERSION
    mission_id: str = Field(min_length=1)
    state_version: int = Field(ge=0, description="0 = empty initial state")
    objective: str | None = Field(
        default=None, description="informational only, never authoritative"
    )
    tasks: tuple[Task, ...] = ()
    constraints: tuple[Constraint, ...] = ()
    spatial_entities: tuple[SpatialEntity, ...] = ()
    spatial_relations: tuple[SpatialRelation, ...] = ()
    temporal_constraints: tuple[TemporalConstraint, ...] = ()
    dependencies: tuple[Dependency, ...] = ()
    resources: tuple[Resource, ...] = ()
    metadata: StateMetadata = Field(default_factory=StateMetadata)

    @classmethod
    def empty(cls, mission_id: str) -> "MissionState":
        """The initial state of a new mission session (version 0, nothing defined)."""
        return cls(mission_id=mission_id, state_version=0)

    # --- invariants -------------------------------------------------------

    def _all_ids(self) -> list[tuple[str, str]]:
        return (
            [("task_id", t.task_id) for t in self.tasks]
            + [("constraint_id", c.constraint_id) for c in self.constraints]
            + [("entity_id", e.entity_id) for e in self.spatial_entities]
            + [("temporal_id", w.temporal_id) for w in self.temporal_constraints]
            + [("dependency_id", d.dependency_id) for d in self.dependencies]
            + [("resource_id", r.resource_id) for r in self.resources]
        )

    @model_validator(mode="after")
    def _ids_are_globally_unique(self) -> "MissionState":
        """I3: every id is unique across ALL id-bearing lists (DEC-009 R1)."""
        seen: dict[str, str] = {}
        for label, ident in self._all_ids():
            if ident in seen:
                raise ValueError(f"duplicate id {ident!r} ({seen[ident]} and {label})")
            seen[ident] = label
        return self

    @model_validator(mode="after")
    def _references_resolve(self) -> "MissionState":
        """I4: every reference points at an existing object of the right kind."""
        entity_ids = {e.entity_id for e in self.spatial_entities}
        task_ids = {t.task_id for t in self.tasks}
        constraint_ids = {c.constraint_id for c in self.constraints}
        problems: list[str] = []

        for t in self.tasks:
            if t.target is not None and t.target not in entity_ids:
                problems.append(f"task {t.task_id!r} targets unknown entity {t.target!r}")
        for c in self.constraints:
            if c.target is not None and c.target not in entity_ids:
                problems.append(
                    f"constraint {c.constraint_id!r} targets unknown entity {c.target!r}"
                )
        for rel in self.spatial_relations:
            for eid in (rel.subject_id, rel.object_id):
                if eid not in entity_ids:
                    problems.append(f"spatial relation references unknown entity {eid!r}")
        for w in self.temporal_constraints:
            if w.subject_id not in task_ids | constraint_ids:
                problems.append(
                    f"temporal {w.temporal_id!r} references unknown subject {w.subject_id!r}"
                )
        for d in self.dependencies:
            for tid in (d.predecessor_task_id, d.successor_task_id):
                if tid not in task_ids:
                    problems.append(
                        f"dependency {d.dependency_id!r} references unknown task {tid!r}"
                    )
        for r in self.resources:
            for tid in r.assigned_task_ids:
                if tid not in task_ids:
                    problems.append(f"resource {r.resource_id!r} assigned to unknown task {tid!r}")

        if problems:
            raise ValueError("; ".join(problems))
        return self


def mission_state_json_schema() -> dict[str, Any]:
    """JSON Schema for the contract, as committed under ``spec/schemas/``."""
    return MissionState.model_json_schema()
