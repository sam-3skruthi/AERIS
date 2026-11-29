"""Spatial rules over symbolic relations (no geometry, DEC-004)."""

from collections.abc import Iterator

from missionstate.schema.enums import ConflictType
from missionstate.schema.mission_state import SpatialRelation
from missionstate.schema.ontology import SpatialRelationKind as K
from missionstate.schema.update import Conflict
from missionstate.state.diff import relation_key
from missionstate.validation.context import RuleContext

_OPPOSITE = {
    K.NORTH_OF: K.SOUTH_OF,
    K.SOUTH_OF: K.NORTH_OF,
    K.EAST_OF: K.WEST_OF,
    K.WEST_OF: K.EAST_OF,
}
_CONTAINMENT = {K.INSIDE: K.CONTAINS, K.CONTAINS: K.INSIDE}


def _contradicts(a: SpatialRelation, b: SpatialRelation) -> bool:
    same_pair = a.subject_id == b.subject_id and a.object_id == b.object_id
    swapped = a.subject_id == b.object_id and a.object_id == b.subject_id
    if same_pair:
        # north_of(A,B) vs south_of(A,B); inside(A,B) vs contains(A,B)
        return _OPPOSITE.get(a.relation) is b.relation or _CONTAINMENT.get(a.relation) is b.relation
    if swapped:
        # north_of(A,B) vs north_of(B,A); inside(A,B) vs inside(B,A)
        return a.relation is b.relation and a.relation in (*_OPPOSITE, *_CONTAINMENT)
    return False


def contradictory_relations_rule(ctx: RuleContext) -> Iterator[Conflict]:
    """Directional and containment relations must not contradict each other."""
    rels = ctx.candidate.spatial_relations
    for i, a in enumerate(rels):
        for b in rels[i + 1 :]:
            ka, kb = relation_key(a), relation_key(b)
            if _contradicts(a, b) and ctx.touches(ka, kb):
                yield Conflict(
                    type=ConflictType.SPATIAL_CONFLICT,
                    subject_ids=(a.subject_id, a.object_id),
                    detail=f"contradictory spatial relations: {ka} vs {kb}",
                )


def containment_cycle_rule(ctx: RuleContext) -> Iterator[Conflict]:
    """``inside`` must be acyclic for cycles of length >= 3.

    Two-cycles (``A inside B`` + ``B inside A``) are already reported as
    contradictions by ``contradictory_relations_rule``.
    """
    inside: dict[str, set[str]] = {}
    keys: dict[tuple[str, str], str] = {}
    for r in ctx.candidate.spatial_relations:
        if r.relation is K.INSIDE:
            inside.setdefault(r.subject_id, set()).add(r.object_id)
            keys[(r.subject_id, r.object_id)] = relation_key(r)
        elif r.relation is K.CONTAINS:
            inside.setdefault(r.object_id, set()).add(r.subject_id)
            keys[(r.object_id, r.subject_id)] = relation_key(r)
    reported: set[frozenset[str]] = set()
    for start in sorted(inside):
        stack = [(start, [start])]
        while stack:
            node, path = stack.pop()
            for outer in sorted(inside.get(node, ())):
                if outer == start:
                    if len(path) < 3:
                        continue
                    nodes = frozenset(path)
                    edge_keys = [
                        keys[(a, b)] for a, b in zip(path, [*path[1:], start], strict=True)
                    ]
                    if nodes not in reported and ctx.touches(*edge_keys):
                        reported.add(nodes)
                        yield Conflict(
                            type=ConflictType.SPATIAL_CONFLICT,
                            subject_ids=tuple(path),
                            detail="containment cycle: " + " inside ".join((*path, start)),
                        )
                elif outer not in path:
                    stack.append((outer, [*path, outer]))
