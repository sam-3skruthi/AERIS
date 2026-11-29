"""Entity registry: mention -> canonical ``entity_id``; explicit declaration -> new entity.

Reference and declaration are separate (DEC-027):

* ``candidates(mention)`` - deterministic, symbolic lookup by normalised name,
  alias, then "kind + distinguishing words". Returns every match; the caller
  decides (one -> resolved, several -> clarification, none -> unresolved).
  **Never creates.**
* ``declare(mention)`` - builds a new ``SpatialEntity`` with a deterministic id
  (``<kind prefix>-<SLUG>``) for a mention the utterance explicitly introduces.
"""

from dataclasses import dataclass, field

from missionstate.context.vocabulary import (
    SPATIAL_KINDS,
    UnsupportedError,
    normalize_text,
    spatial_kind_hint,
)
from missionstate.schema.ids import entity_id
from missionstate.schema.mission_state import MissionState, SpatialEntity
from missionstate.schema.ontology import SpatialKind

_KIND_WORDS = set(SPATIAL_KINDS)


def _significant(text: str) -> tuple[str, ...]:
    """Words of a mention minus kind keywords ("the north tower" -> ("north",))."""
    return tuple(w for w in normalize_text(text).split() if w not in _KIND_WORDS)


@dataclass(frozen=True)
class EntityRegistry:
    entities: tuple[SpatialEntity, ...]
    pending_new: tuple[SpatialEntity, ...] = field(default=())  # created earlier in this turn

    @classmethod
    def of(cls, state: MissionState) -> "EntityRegistry":
        return cls(entities=state.spatial_entities)

    def all(self) -> tuple[SpatialEntity, ...]:
        return self.entities + self.pending_new

    def with_new(self, entity: SpatialEntity) -> "EntityRegistry":
        return EntityRegistry(self.entities, (*self.pending_new, entity))

    # --- lookup -----------------------------------------------------------

    def candidates(
        self, mention: str, kind_hint: SpatialKind | None = None
    ) -> tuple[SpatialEntity, ...]:
        """Existing entities a mention may refer to. Exact name/alias first; else kind + words."""
        text = normalize_text(mention)
        exact = [
            e
            for e in self.all()
            if normalize_text(e.name) == text or any(normalize_text(a) == text for a in e.aliases)
        ]
        if exact:
            return tuple(exact)
        kind = kind_hint or spatial_kind_hint(mention)
        words = set(_significant(mention))
        if not words:
            return ()
        # "the north tower" matches "North Tower A" and "North Tower B": the mention's
        # distinguishing words are a subset of the entity's; several matches -> ambiguity.
        return tuple(
            e
            for e in self.all()
            if (kind is None or e.kind is kind) and words <= set(_significant(e.name))
        )

    def find(self, mention: str, kind_hint: SpatialKind | None = None) -> SpatialEntity | None:
        """The unique existing entity for a mention, or ``None`` (never guesses between two)."""
        found = self.candidates(mention, kind_hint)
        return found[0] if len(found) == 1 else None

    def by_id(self, entity_id: str) -> SpatialEntity | None:
        return next((e for e in self.all() if e.entity_id == entity_id), None)

    def declare(
        self, mention: str, kind_hint: SpatialKind | None = None, aliases: tuple[str, ...] = ()
    ) -> SpatialEntity:
        """A new entity for an explicitly introduced mention; its kind must be determinable."""
        kind = kind_hint or spatial_kind_hint(mention)
        words = _significant(mention)
        if kind is None or not words:
            raise UnsupportedError("spatial entity", mention)
        name = " ".join(w.capitalize() for w in normalize_text(mention).split())
        ident = entity_id(kind.value, " ".join(words))
        if self.by_id(ident) is not None:  # id taken by a differently named entity
            raise UnsupportedError("spatial entity", mention)
        return SpatialEntity(entity_id=ident, kind=kind, name=name, aliases=aliases)

    def describe(self, entity_id: str) -> str:
        e = self.by_id(entity_id)
        return e.name if e is not None else entity_id
