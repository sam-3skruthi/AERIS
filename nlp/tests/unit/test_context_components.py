"""Unit tests for the context sub-components: vocabulary, registry, temporal, priority."""

from datetime import UTC, datetime

import pytest

from missionstate.context import (
    EntityRegistry,
    PriorityDirective,
    UnsupportedError,
    normalize_text,
    parse_priority,
    parse_time_window,
    rerank,
)
from missionstate.context.vocabulary import (
    ChangeVerb,
    canonical_action,
    canonical_constraint,
    canonical_relation,
    canonical_role,
    change_verb,
    spatial_kind_hint,
)
from missionstate.schema import (
    ConstraintKind,
    MissionState,
    SpatialEntity,
    SpatialKind,
    SpatialRelationKind,
    Task,
    TaskAction,
    TaskRole,
)

# --- vocabulary ------------------------------------------------------------------


def test_normalize_text_strips_articles_case_and_punctuation() -> None:
    assert normalize_text("  The North   Tower.") == "north tower"
    assert normalize_text("An area") == "area"


@pytest.mark.parametrize(
    ("raw", "action"),
    [
        ("survey", TaskAction.SURVEY),
        ("scan", TaskAction.SURVEY),
        ("Inspect", TaskAction.INSPECT),
        ("take a look at", TaskAction.INSPECT),
        ("keep an eye on", TaskAction.MONITOR),
        ("enter", TaskAction.TRAVERSE),
        ("fly to", TaskAction.TRAVERSE),
        ("rtb", TaskAction.RETURN_TO_BASE),
    ],
)
def test_canonical_action_mapping(raw: str, action: TaskAction) -> None:
    assert canonical_action(raw) is action


def test_unmapped_action_is_unsupported_never_guessed() -> None:
    with pytest.raises(UnsupportedError) as e:
        canonical_action("deploy ground robots")
    assert e.value.raw == "deploy ground robots"
    with pytest.raises(UnsupportedError):
        canonical_action("teleport")


def test_change_verbs_and_constraints() -> None:
    assert change_verb("move") is ChangeVerb.RETARGET
    assert change_verb("Cancel") is ChangeVerb.REMOVE
    assert change_verb("do that again") is ChangeVerb.REPEAT
    assert change_verb("survey") is None
    assert canonical_constraint("Do not enter") is ConstraintKind.AVOID_ZONE
    assert canonical_constraint("stay within") is ConstraintKind.STAY_WITHIN
    assert canonical_constraint("no longer than") is ConstraintKind.MAX_DURATION
    with pytest.raises(UnsupportedError):
        canonical_constraint("only on Tuesdays")
    assert canonical_relation("next to") is SpatialRelationKind.ADJACENT_TO
    assert canonical_role("as a backup") == "backup"
    assert spatial_kind_hint("the north tower") is SpatialKind.STRUCTURE
    assert spatial_kind_hint("the thing") is None


# --- registry ---------------------------------------------------------------------


@pytest.fixture
def registry() -> EntityRegistry:
    return EntityRegistry(
        (
            SpatialEntity(entity_id="Z-A", kind=SpatialKind.ZONE, name="Zone A"),
            SpatialEntity(entity_id="Z-B", kind=SpatialKind.ZONE, name="Zone B"),
            SpatialEntity(
                entity_id="R-RED",
                kind=SpatialKind.ROUTE,
                name="Route Red",
                aliases=("red corridor",),
            ),
            SpatialEntity(
                entity_id="S-NORTH-TOWER", kind=SpatialKind.STRUCTURE, name="North Tower"
            ),
        )
    )


def test_registry_exact_name_case_insensitive(registry: EntityRegistry) -> None:
    assert registry.find("zone a") is not None and registry.find("ZONE A").entity_id == "Z-A"  # type: ignore[union-attr]


def test_registry_alias(registry: EntityRegistry) -> None:
    assert registry.candidates("the red corridor")[0].entity_id == "R-RED"


def test_registry_kind_plus_distinguishing_words(registry: EntityRegistry) -> None:
    assert registry.find("the north tower").entity_id == "S-NORTH-TOWER"  # type: ignore[union-attr]
    assert registry.find("north tower", SpatialKind.STRUCTURE).entity_id == "S-NORTH-TOWER"  # type: ignore[union-attr]


def test_registry_lookup_never_creates(registry: EntityRegistry) -> None:
    assert registry.candidates("Zone C") == () and registry.find("Zone C") is None
    assert len(registry.all()) == 4


def test_registry_declare_is_deterministic(registry: EntityRegistry) -> None:
    e1, e2 = registry.declare("Zone C"), registry.declare("zone c")
    assert e1 == e2 and e1.entity_id == "Z-C" and e1.name == "Zone C"
    e3 = registry.declare("the south bridge")
    assert e3.kind is SpatialKind.STRUCTURE and e3.entity_id == "S-SOUTH"


def test_registry_declare_unknown_kind_is_unsupported(registry: EntityRegistry) -> None:
    with pytest.raises(UnsupportedError):
        registry.declare("the thing over there")


def test_registry_never_guesses_between_two_matches() -> None:
    reg = EntityRegistry(
        (
            SpatialEntity(entity_id="Z-N1", kind=SpatialKind.ZONE, name="North"),
            SpatialEntity(entity_id="Z-N2", kind=SpatialKind.ZONE, name="North"),
        )
    )
    assert reg.find("north") is None and len(reg.candidates("north")) == 2


# --- temporal ---------------------------------------------------------------------


@pytest.mark.parametrize(
    ("phrase", "expected"),
    [
        ("for 30 seconds", {"duration_s": 30}),
        ("only for 5 minutes", {"duration_s": 300}),
        ("2 hours only", {"duration_s": 7200}),
        ("10:00-11:00", {"start_s": 36000, "end_s": 39600}),
        ("from 10:00 to 11:00", {"start_s": 36000, "end_s": 39600}),
        ("between 12:00 and 13:00", {"start_s": 43200, "end_s": 46800}),
        ("at 09:30", {"start_s": 34200}),
        ("at 09:30 for 10 minutes", {"start_s": 34200, "duration_s": 600}),
        ("by 12:00", {"end_s": 43200}),
        ("in 5 minutes", {"start_s": 300}),
        ("after 10 min", {"start_s": 600}),
        ("within 20 minutes", {"end_s": 1200}),
        ("in 5 minutes for 30 seconds", {"start_s": 300, "duration_s": 30}),
        (
            "from 2026-09-20T10:00:00Z to 2026-09-20T11:00:00Z",
            {
                "absolute_start": datetime(2026, 9, 20, 10, tzinfo=UTC),
                "absolute_end": datetime(2026, 9, 20, 11, tzinfo=UTC),
            },
        ),
    ],
)
def test_parse_time_window(phrase: str, expected: dict[str, object]) -> None:
    w = parse_time_window(phrase)
    dumped = {k: v for k, v in w.model_dump().items() if v is not None}
    assert dumped == expected


@pytest.mark.parametrize("phrase", ["soonish", "when the weather clears", "25:99", "for a while"])
def test_unparseable_temporal_is_unsupported(phrase: str) -> None:
    with pytest.raises(UnsupportedError):
        parse_time_window(phrase)


# --- priority -----------------------------------------------------------------------


@pytest.mark.parametrize(
    ("phrase", "directive"),
    [
        ("the highest priority", PriorityDirective(rank=1)),
        ("top priority", PriorityDirective(rank=1)),
        ("secondary", PriorityDirective(rank=2)),
        ("the secondary target", PriorityDirective(rank=2)),
        ("priority 3", PriorityDirective(rank=3, literal=True)),  # numeric = literal (DEC-045)
        ("lowest priority", PriorityDirective(last=True)),
        ("higher priority", PriorityDirective(delta=-1)),
    ],
)
def test_parse_priority(phrase: str, directive: PriorityDirective) -> None:
    assert parse_priority(phrase) == directive


def test_unknown_priority_phrase_is_unsupported() -> None:
    with pytest.raises(UnsupportedError):
        parse_priority("kind of important")


def _ranked_state() -> MissionState:
    return MissionState(
        mission_id="M",
        state_version=3,
        spatial_entities=(SpatialEntity(entity_id="Z-A", kind=SpatialKind.ZONE, name="Zone A"),),
        tasks=(
            Task(task_id="T-1", action=TaskAction.SURVEY, target="Z-A", priority=1),
            Task(task_id="T-2", action=TaskAction.PATROL, target="Z-A", priority=2),
            Task(task_id="T-3", action=TaskAction.INSPECT, target="Z-A", priority=3),
            Task(task_id="T-4", action=TaskAction.HOLD, target="Z-A", role=TaskRole.BACKUP),
        ),
    )


def test_rerank_insert_at_top_shifts_only_what_moves() -> None:
    changes = rerank(_ranked_state(), "T-3", PriorityDirective(rank=1))
    assert {(c.task_id, c.priority) for c in changes} == {("T-3", 1), ("T-1", 2), ("T-2", 3)}


def test_rerank_to_second_and_to_last_and_relative() -> None:
    s = _ranked_state()
    assert {(c.task_id, c.priority) for c in rerank(s, "T-1", PriorityDirective(rank=2))} == {
        ("T-2", 1),
        ("T-1", 2),
    }
    assert {(c.task_id, c.priority) for c in rerank(s, "T-1", PriorityDirective(last=True))} == {
        ("T-2", 1),
        ("T-3", 2),
        ("T-1", 3),
    }
    assert {(c.task_id, c.priority) for c in rerank(s, "T-3", PriorityDirective(delta=-1))} == {
        ("T-2", 3),
        ("T-3", 2),
    }


def test_rerank_is_a_no_op_when_already_in_place() -> None:
    assert rerank(_ranked_state(), "T-1", PriorityDirective(rank=1)) == ()
