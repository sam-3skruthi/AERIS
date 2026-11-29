"""``compute_diff`` is a pure function of two states."""

from missionstate.schema import (
    ConstraintStatus,
    MissionState,
    SpatialRelation,
    SpatialRelationKind,
    Task,
    TaskAction,
)
from missionstate.state import compute_diff, next_id


def test_identical_states_give_empty_diff(example_state: MissionState) -> None:
    d = compute_diff(example_state, example_state)
    assert d.is_empty and d.version_before == d.version_after == 3


def test_diff_reports_added_removed_changed_and_objective(example_state: MissionState) -> None:
    after = example_state.model_copy(
        update={
            "state_version": 4,
            "objective": "changed",
            "tasks": (
                *example_state.tasks[:-1],
                Task(task_id="T-4", action=TaskAction.HOLD),
            ),  # T-3 removed, T-4 added
            "constraints": (
                example_state.constraints[0].model_copy(
                    update={"status": ConstraintStatus.CANCELLED}
                ),
            ),
            "spatial_relations": (
                SpatialRelation(
                    subject_id="Z-C", relation=SpatialRelationKind.NEAR, object_id="Z-RED"
                ),
            ),
        }
    )
    d = compute_diff(example_state, after)
    assert set(d.added) == {"T-4", "relation:Z-C:near:Z-RED"}
    assert set(d.removed) == {"T-3", "relation:Z-A:adjacent_to:Z-C"}
    assert [(c.collection, c.object_id) for c in d.changed] == [("constraints", "C-1")]
    assert d.changed[0].changes[0].model_dump() == {
        "path": "status",
        "before": "active",
        "after": "cancelled",
    }
    assert d.objective is not None and d.objective.after == "changed"
    assert (d.version_before, d.version_after) == (3, 4)


def test_diff_is_deterministic(example_state: MissionState) -> None:
    after = example_state.model_copy(update={"state_version": 4, "objective": "x"})
    assert compute_diff(example_state, after) == compute_diff(example_state, after)


def test_next_id_ignores_other_prefixes_and_gaps() -> None:
    assert next_id("T", []) == "T-1"
    assert next_id("T", ["T-1", "T-7", "TW-9", "C-3", "Z-A"]) == "T-8"
    assert next_id("TW", ["T-1", "TW-9"]) == "TW-10"
