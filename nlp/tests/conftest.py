"""Shared fixtures. No model runtime is required by any default test."""

import pytest

from missionstate.schema import (
    Constraint,
    ConstraintKind,
    Dependency,
    MissionState,
    Resource,
    ResourceKind,
    SpatialEntity,
    SpatialKind,
    SpatialRelation,
    SpatialRelationKind,
    StateMetadata,
    Task,
    TaskAction,
    TaskRole,
    TemporalConstraint,
)


@pytest.fixture
def example_state() -> MissionState:
    """A state exercising every contract collection (running example, spec/00 §10)."""
    return MissionState(
        mission_id="M-0001",
        state_version=3,
        objective="survey priority zones",
        spatial_entities=(
            SpatialEntity(entity_id="Z-A", kind=SpatialKind.ZONE, name="Zone A"),
            SpatialEntity(entity_id="Z-C", kind=SpatialKind.ZONE, name="Zone C"),
            SpatialEntity(entity_id="Z-RED", kind=SpatialKind.ZONE, name="Zone Red"),
            SpatialEntity(
                entity_id="R-RED",
                kind=SpatialKind.ROUTE,
                name="Route Red",
                aliases=("red corridor",),
            ),
        ),
        spatial_relations=(
            SpatialRelation(
                subject_id="Z-A", relation=SpatialRelationKind.ADJACENT_TO, object_id="Z-C"
            ),
        ),
        tasks=(
            Task(
                task_id="T-1",
                action=TaskAction.SURVEY,
                target="Z-A",
                priority=2,
                role=TaskRole.BACKUP,
            ),
            Task(task_id="T-2", action=TaskAction.SURVEY, target="Z-C", priority=1),
            Task(task_id="T-3", action=TaskAction.TRAVERSE, target="R-RED", role=TaskRole.BACKUP),
        ),
        constraints=(
            Constraint(constraint_id="C-1", kind=ConstraintKind.AVOID_ZONE, target="Z-RED"),
        ),
        temporal_constraints=(
            TemporalConstraint(temporal_id="TW-1", subject_id="T-2", start_s=0, end_s=3600),
        ),
        dependencies=(
            Dependency(dependency_id="D-1", predecessor_task_id="T-2", successor_task_id="T-1"),
        ),
        resources=(
            Resource(
                resource_id="U-1",
                kind=ResourceKind.UAV,
                name="UAV-1",
                capabilities=("camera",),
                assigned_task_ids=("T-2",),
            ),
        ),
        metadata=StateMetadata(source_turn_id=3, previous_state_version=2),
    )
