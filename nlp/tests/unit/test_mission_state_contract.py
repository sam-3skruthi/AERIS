"""Contract tests for ``mission-state/v1`` (spec/FUTURE_MODULE_INTERFACES.md §4, I1-I8)."""

import json
from datetime import UTC, datetime
from pathlib import Path

import pytest
from pydantic import ValidationError

from missionstate.schema import (
    MISSION_STATE_SCHEMA_VERSION,
    ConflictType,
    Constraint,
    ConstraintKind,
    ConstraintStatus,
    Dependency,
    MissionState,
    SpatialEntity,
    SpatialKind,
    SpatialRelation,
    SpatialRelationKind,
    Task,
    TaskAction,
    TemporalConstraint,
    TransitionOutcome,
    UpdateOperation,
    ValidationOutcome,
    canonical_vocabulary,
    mission_state_json_schema,
)

SCHEMA_FILE = (
    Path(__file__).resolve().parents[2] / "spec" / "schemas" / "mission_state_v1.schema.json"
)


def _state(**kw: object) -> MissionState:
    base: dict[str, object] = {"mission_id": "M-1", "state_version": 1}
    return MissionState.model_validate(base | kw)


# --- I1: version string ---------------------------------------------------------


def test_schema_version_is_fixed() -> None:
    assert MISSION_STATE_SCHEMA_VERSION == "mission-state/v1"
    assert MissionState.empty("M-1").schema_version == "mission-state/v1"
    with pytest.raises(ValidationError):
        MissionState.model_validate(
            {"schema_version": "mission-state/v2", "mission_id": "M", "state_version": 0}
        )


# --- I2: version counter --------------------------------------------------------


def test_empty_state_is_version_zero_and_has_nothing() -> None:
    s = MissionState.empty("M-1")
    assert s.state_version == 0
    assert s.tasks == () and s.constraints == () and s.spatial_entities == ()


def test_negative_version_rejected() -> None:
    with pytest.raises(ValidationError):
        MissionState(mission_id="M-1", state_version=-1)


# --- I3: global id uniqueness (R1) ---------------------------------------------


def test_duplicate_ids_within_a_list_rejected() -> None:
    with pytest.raises(ValidationError, match="duplicate id 'T-1'"):
        _state(
            tasks=(
                Task(task_id="T-1", action=TaskAction.SURVEY),
                Task(task_id="T-1", action=TaskAction.INSPECT),
            )
        )


def test_duplicate_ids_across_lists_rejected() -> None:
    with pytest.raises(ValidationError, match=r"duplicate id 'X-1' \(task_id and constraint_id\)"):
        _state(
            tasks=(Task(task_id="X-1", action=TaskAction.SURVEY),),
            constraints=(Constraint(constraint_id="X-1", kind=ConstraintKind.MAX_DURATION),),
        )


# --- I4: referential integrity --------------------------------------------------


def test_task_target_must_exist() -> None:
    with pytest.raises(ValidationError, match="unknown entity 'Z-X'"):
        _state(tasks=(Task(task_id="T-1", action=TaskAction.SURVEY, target="Z-X"),))


def test_dependency_tasks_must_exist() -> None:
    with pytest.raises(ValidationError, match="unknown task 'T-9'"):
        _state(
            tasks=(Task(task_id="T-1", action=TaskAction.SURVEY),),
            dependencies=(
                Dependency(dependency_id="D-1", predecessor_task_id="T-9", successor_task_id="T-1"),
            ),
        )


def test_temporal_subject_may_be_task_or_constraint(example_state: MissionState) -> None:
    ok = example_state.model_copy(
        update={
            "temporal_constraints": (
                TemporalConstraint(temporal_id="TW-2", subject_id="C-1", start_s=10),
            )
        }
    )
    assert MissionState.model_validate(ok.model_dump()).temporal_constraints[0].subject_id == "C-1"
    with pytest.raises(ValidationError, match="unknown subject"):
        MissionState.model_validate(
            example_state.model_copy(
                update={
                    "temporal_constraints": (
                        TemporalConstraint(temporal_id="TW-2", subject_id="nope", start_s=0),
                    )
                }
            ).model_dump()
        )


def test_self_dependency_and_reflexive_relation_rejected() -> None:
    with pytest.raises(ValidationError, match="references itself"):
        Dependency(dependency_id="D-1", predecessor_task_id="T-1", successor_task_id="T-1")
    with pytest.raises(ValidationError, match="to itself"):
        SpatialRelation(subject_id="Z-A", relation=SpatialRelationKind.NEAR, object_id="Z-A")


# --- priority ties are representable (DEC-013) --------------------------------


def test_priority_ties_are_representable() -> None:
    """Operator intent is recorded faithfully; tie policy is validation logic, not contract."""
    s = _state(
        tasks=(
            Task(task_id="T-1", action=TaskAction.SURVEY, priority=1),
            Task(task_id="T-2", action=TaskAction.INSPECT, priority=1),
        )
    )
    assert [t.priority for t in s.tasks] == [1, 1]


# --- I5: temporal windows (R3) -------------------------------------------------


@pytest.mark.parametrize(
    "kw",
    [
        {"start_s": 0, "end_s": 60},
        {"start_s": 0, "duration_s": 60},
        {"start_s": 5},
        {"end_s": 5},
        {"duration_s": 30},
        {
            "absolute_start": datetime(2026, 1, 1, tzinfo=UTC),
            "absolute_end": datetime(2026, 1, 2, tzinfo=UTC),
        },
        {"absolute_start": datetime(2026, 1, 1, tzinfo=UTC), "duration_s": 60},
    ],
)
def test_valid_temporal_forms(kw: dict[str, object]) -> None:
    TemporalConstraint.model_validate({"temporal_id": "TW", "subject_id": "T-1"} | kw)


@pytest.mark.parametrize(
    ("kw", "msg"),
    [
        ({}, "no bounds"),
        ({"start_s": 0, "end_s": 10, "duration_s": 5}, "duration_s excludes"),
        (
            {"absolute_end": datetime(2026, 1, 1, tzinfo=UTC), "duration_s": 5},
            "duration_s excludes",
        ),
        ({"start_s": 0, "absolute_end": datetime(2026, 1, 1, tzinfo=UTC)}, "cannot be mixed"),
        ({"start_s": 10, "end_s": 5}, "end_s < start_s"),
        (
            {
                "absolute_start": datetime(2026, 1, 2, tzinfo=UTC),
                "absolute_end": datetime(2026, 1, 1, tzinfo=UTC),
            },
            "absolute_end < absolute_start",
        ),
        ({"absolute_start": datetime(2026, 1, 1)}, "timezone"),  # naive datetime
        ({"duration_s": 0}, "greater than or equal to 1"),
    ],
)
def test_invalid_temporal_forms(kw: dict[str, object], msg: str) -> None:
    with pytest.raises(ValidationError, match=msg):
        TemporalConstraint.model_validate({"temporal_id": "TW", "subject_id": "T-1"} | kw)


# --- I6: closed schema; canonical ontology; primitive extension points ---------


def test_unknown_fields_rejected() -> None:
    with pytest.raises(ValidationError):
        MissionState(mission_id="M-1", state_version=0, altitude_m=100)  # type: ignore[call-arg]


def test_non_canonical_action_rejected() -> None:
    with pytest.raises(ValidationError):
        Task.model_validate({"task_id": "T-1", "action": "scan"})


def test_non_canonical_constraint_kind_rejected() -> None:
    with pytest.raises(ValidationError):
        Constraint.model_validate({"constraint_id": "C-1", "kind": "fallback_route"})


def test_extension_values_must_be_primitive() -> None:
    with pytest.raises(ValidationError):
        SpatialEntity(entity_id="Z", kind=SpatialKind.ZONE, name="Z", attributes={"poly": [1, 2]})  # type: ignore[dict-item]
    with pytest.raises(ValidationError):
        Task.model_validate({"task_id": "T", "action": "survey", "parameters": {"p": {"x": 1}}})


def test_constraint_status_replaces_active_flag() -> None:
    c = Constraint(
        constraint_id="C-1", kind=ConstraintKind.AVOID_ZONE, status=ConstraintStatus.OVERRIDDEN
    )
    assert c.status == "overridden"
    with pytest.raises(ValidationError):
        Constraint.model_validate({"constraint_id": "C-1", "kind": "avoid_zone", "active": True})


# --- I7: immutability ------------------------------------------------------------


def test_state_is_immutable(example_state: MissionState) -> None:
    with pytest.raises(ValidationError):
        example_state.state_version = 4  # type: ignore[misc]


# --- round trip and JSON Schema drift --------------------------------------------


def test_json_round_trip_is_lossless(example_state: MissionState) -> None:
    assert MissionState.model_validate_json(example_state.model_dump_json()) == example_state


def test_committed_json_schema_matches_models() -> None:
    """spec/schemas/mission_state_v1.schema.json must be regenerated when the models change."""
    assert SCHEMA_FILE.exists(), "run: uv run python scripts/export_schema.py"
    committed = json.loads(SCHEMA_FILE.read_text(encoding="utf-8"))
    assert committed == mission_state_json_schema()


def test_json_schema_pins_version_and_forbids_extras() -> None:
    schema = mission_state_json_schema()
    assert schema["properties"]["schema_version"]["const"] == "mission-state/v1"
    assert schema["additionalProperties"] is False
    assert schema["required"] == ["mission_id", "state_version"]
    assert set(schema["properties"]) == {
        "schema_version", "mission_id", "state_version", "objective", "tasks", "constraints",
        "spatial_entities", "spatial_relations", "temporal_constraints", "dependencies",
        "resources", "metadata",
    }  # fmt: skip


# --- vocabularies ------------------------------------------------------------------


def test_pipeline_vocabularies_are_disjoint_concepts() -> None:
    assert set(UpdateOperation) == {"ADD", "MODIFY", "REMOVE", "OVERRIDE", "CLARIFY", "NO_OP"}
    assert set(ValidationOutcome) == {
        "VALID", "NEEDS_CLARIFICATION", "UNSUPPORTED_REQUEST", "INVALID_REQUEST"
    }  # fmt: skip
    assert set(TransitionOutcome) == {"COMMITTED", "NO_CHANGE", "NOT_APPLIED"}
    assert set(ConflictType) == {
        "task_conflict", "constraint_conflict", "priority_conflict", "temporal_conflict",
        "spatial_conflict", "dependency_conflict", "resource_conflict", "reference_conflict",
    }  # fmt: skip
    # UNSUPPORTED_REQUEST is a validation outcome, never a conflict type (DEC-010).
    assert "unsupported_request" not in {c.value.lower() for c in ConflictType}


def test_canonical_vocabulary_matches_schema_enums() -> None:
    vocab = canonical_vocabulary()
    defs = mission_state_json_schema()["$defs"]
    assert vocab["task_action"] == defs["TaskAction"]["enum"]
    assert vocab["constraint_kind"] == defs["ConstraintKind"]["enum"]
    assert vocab["spatial_kind"] == defs["SpatialKind"]["enum"]
    assert vocab["spatial_relation_kind"] == defs["SpatialRelationKind"]["enum"]
    assert vocab["resource_kind"] == defs["ResourceKind"]["enum"]
