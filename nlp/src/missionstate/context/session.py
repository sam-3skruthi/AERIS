"""Session context: what the resolver knows beyond the mission state.

* ``state`` — the current committed ``MissionState``.
* ``salience`` — per turn (newest first), the ids created/changed/referenced in
  that turn. Antecedent resolution prefers the most recent salient objects.
* ``last_referenced`` — per reference kind, the object most recently referred
  to ("the other one" = a salient object that is not this one).
* ``last_committed`` — the last request that changed the state ("do that again").
* ``pending`` — an open clarification the next turn may answer (audit B3).

Immutable: every update returns a new ``SessionContext``.
"""

from dataclasses import dataclass, field, replace
from enum import StrEnum

from missionstate.schema.enums import TransitionOutcome
from missionstate.schema.interpretation import InterpretationContext, KnownEntity
from missionstate.schema.mission_state import MissionState
from missionstate.schema.transition import TransitionResult
from missionstate.schema.turn import TurnSemantic
from missionstate.schema.update import UpdateRequest


class RefKind(StrEnum):
    TASK = "task"
    ENTITY = "entity"
    CONSTRAINT = "constraint"


@dataclass(frozen=True)
class PendingClarification:
    turn: TurnSemantic
    expression: str
    kind: RefKind
    candidates: tuple[str, ...]
    question: str


@dataclass(frozen=True)
class SessionContext:
    state: MissionState
    salience: tuple[tuple[str, ...], ...] = ()
    last_referenced: tuple[tuple[RefKind, str], ...] = ()
    last_committed: UpdateRequest | None = None
    pending: PendingClarification | None = None
    utterances: tuple[str, ...] = ()
    bindings: tuple[tuple[int, str, str], ...] = field(default=())
    """(turn_id, expression, resolved id) — audit trail of every resolved reference."""

    @classmethod
    def start(cls, mission_id: str) -> "SessionContext":
        return cls(state=MissionState.empty(mission_id))

    def interpretation_context(self) -> InterpretationContext:
        """Surface knowledge an interpreter may see (names, recent text, open question); no ids."""
        return InterpretationContext(
            known_entities=tuple(
                KnownEntity(name=e.name, kind=e.kind.value, aliases=e.aliases)
                for e in self.state.spatial_entities
            ),
            recent_utterances=self.utterances[-5:],
            pending_question=self.pending.question if self.pending else None,
        )

    def last_ref(self, kind: RefKind) -> str | None:
        return next((i for k, i in self.last_referenced if k is kind), None)

    def with_reference(
        self, turn_id: int, expression: str, kind: RefKind, ident: str
    ) -> "SessionContext":
        others = tuple((k, i) for k, i in self.last_referenced if k is not kind)
        return replace(
            self,
            last_referenced=((kind, ident), *others),
            bindings=(*self.bindings, (turn_id, expression, ident)),
        )

    def with_pending(self, pending: PendingClarification | None) -> "SessionContext":
        return replace(self, pending=pending)

    def observe(
        self,
        result: TransitionResult,
        referenced: tuple[str, ...] = (),
        utterance: str | None = None,
    ) -> "SessionContext":
        """Record the engine's result for a turn: new state, salience, last committed request."""
        # Salience (DEC-024 A10, refined DEC-046): objects the turn explicitly mentioned or
        # created outrank objects changed only as a side effect (e.g. tasks shifted by a
        # re-rank). The side-effect group is used only when nothing was mentioned.
        mentioned: list[str] = list(referenced)
        mentioned += [i for i in result.diff.added if not i.startswith("relation:")]
        mentioned += list(result.request.payload.override_ids)
        mentioned += list(result.request.payload.remove_ids)
        side_effects = [c.object_id for c in result.diff.changed]
        touched = mentioned if mentioned else side_effects
        seen: list[str] = []
        for i in touched:
            if i not in seen:
                seen.append(i)
        return replace(
            self,
            utterances=(*self.utterances, utterance) if utterance else self.utterances,
            state=result.state_after,
            salience=(tuple(seen), *self.salience) if seen else self.salience,
            last_committed=(
                result.request
                if result.outcome is TransitionOutcome.COMMITTED
                else self.last_committed
            ),
        )
