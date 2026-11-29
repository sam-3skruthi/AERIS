"""Pure diff of two ``MissionState`` values."""

from collections.abc import Iterable

from pydantic import BaseModel, JsonValue

from missionstate.schema.mission_state import MissionState, SpatialRelation
from missionstate.schema.transition import FieldChange, ObjectChange, StateDiff

# collection attribute -> id attribute
_COLLECTIONS: tuple[tuple[str, str], ...] = (
    ("tasks", "task_id"),
    ("constraints", "constraint_id"),
    ("spatial_entities", "entity_id"),
    ("temporal_constraints", "temporal_id"),
    ("dependencies", "dependency_id"),
    ("resources", "resource_id"),
)


def relation_key(rel: SpatialRelation) -> str:
    return f"relation:{rel.subject_id}:{rel.relation.value}:{rel.object_id}"


def _indexed(state: MissionState, collection: str, id_attr: str) -> dict[str, BaseModel]:
    return {getattr(obj, id_attr): obj for obj in getattr(state, collection)}


def _field_changes(before: BaseModel, after: BaseModel) -> Iterable[FieldChange]:
    b: dict[str, JsonValue] = before.model_dump(mode="json")
    a: dict[str, JsonValue] = after.model_dump(mode="json")
    for key in b:
        if b[key] != a[key]:
            yield FieldChange(path=key, before=b[key], after=a[key])


def compute_diff(before: MissionState, after: MissionState) -> StateDiff:
    added: list[str] = []
    removed: list[str] = []
    changed: list[ObjectChange] = []

    for collection, id_attr in _COLLECTIONS:
        b, a = _indexed(before, collection, id_attr), _indexed(after, collection, id_attr)
        added.extend(i for i in a if i not in b)
        removed.extend(i for i in b if i not in a)
        for i in b:
            if i in a and b[i] != a[i]:
                changes = tuple(_field_changes(b[i], a[i]))
                changed.append(ObjectChange(object_id=i, collection=collection, changes=changes))

    b_rel = {relation_key(r) for r in before.spatial_relations}
    a_rel = {relation_key(r) for r in after.spatial_relations}
    added.extend(sorted(a_rel - b_rel))
    removed.extend(sorted(b_rel - a_rel))

    objective = None
    if before.objective != after.objective:
        objective = FieldChange(path="objective", before=before.objective, after=after.objective)

    return StateDiff(
        version_before=before.state_version,
        version_after=after.state_version,
        added=tuple(added),
        removed=tuple(removed),
        changed=tuple(changed),
        objective=objective,
    )
