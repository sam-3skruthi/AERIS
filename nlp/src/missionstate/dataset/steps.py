"""Structured semantic steps - the units of a scenario and the SOURCE OF TRUTH.

A step fixes the operator's intent in **canonical** terms (entity ids, task
ids, actions, ranks, windows) and produces, independently of ``context/``:

* ``gold_request(state)`` - the intended canonical ``UpdateRequest`` (DEC-037);
* ``gold_turn(turn_id, text)`` - the *raw* ``TurnSemantic`` a faithful
  interpreter should emit (surface words chosen by the generator).

The generator picks steps against the expected state; the engine + validator
then *execute* the gold request to obtain the expected state. Nothing here
imports ``context/``.
"""

from dataclasses import dataclass, field

from missionstate.dataset.gold import (
    LAST,
    literal_rank_change,
    next_constraint_id,
    next_dependency_id,
    next_task_id,
    next_temporal_id,
    rank_of_new,
    rerank_changes,
)
from missionstate.dataset.schema import Category
from missionstate.schema.enums import (
    ConflictType,
    Intent,
    TaskRole,
    UpdateOperation,
    ValidationOutcome,
)
from missionstate.schema.mission_state import MissionState, Resource, SpatialEntity, SpatialRelation
from missionstate.schema.ontology import (
    ConstraintKind,
    ResourceKind,
    SpatialKind,
    SpatialRelationKind,
    TaskAction,
)
from missionstate.schema.turn import RawItem, RawMention, TurnSemantic
from missionstate.schema.update import (
    Conflict,
    NewConstraint,
    NewDependency,
    NewTask,
    NewTemporal,
    TaskChange,
    TemporalChange,
    TimeWindow,
    UpdatePayload,
    UpdateRequest,
)


@dataclass(frozen=True)
class Mention:
    """Surface mention + canonical grounding decided by the scenario."""

    text: str
    entity_id: str
    kind: str | None = None
    declared: bool = False  # True when this step introduces the entity
    aliases: tuple[str, ...] = ()

    def raw(self) -> RawMention:
        return RawMention(
            text=self.text,
            kind_hint=self.kind,
            declared=self.declared,
            aliases=self.aliases if self.declared else (),
        )

    def new_entity(self) -> SpatialEntity | None:
        if not self.declared or self.kind is None:
            return None
        name = " ".join(w.capitalize() for w in self.text.split())
        return SpatialEntity(
            entity_id=self.entity_id, kind=SpatialKind(self.kind), name=name, aliases=self.aliases
        )


@dataclass(frozen=True)
class Step:
    step_type: str
    intent: Intent
    operation: UpdateOperation
    categories: tuple[Category, ...]
    lex: dict[str, str] = field(default_factory=dict)
    slots: dict[str, str] = field(default_factory=dict)

    def items(self) -> tuple[RawItem, ...]:
        raise NotImplementedError

    def gold_request(self, state: MissionState, turn_id: int) -> UpdateRequest:
        raise NotImplementedError

    def gold_turn(self, turn_id: int, text: str) -> TurnSemantic:
        return TurnSemantic(
            turn_id=turn_id,
            text=text,
            intent=self.intent,
            operation=self.operation,
            items=self.items(),
        )

    def describe(self) -> str:
        """Human-readable structured intent for the audit chain."""
        return f"{self.step_type}"


def _entities(*mentions: Mention | None) -> tuple[SpatialEntity, ...]:
    out: list[SpatialEntity] = []
    for m in mentions:
        e = m.new_entity() if m else None
        if e is not None and all(x.entity_id != e.entity_id for x in out):
            out.append(e)
    return tuple(out)


# --- concrete steps ------------------------------------------------------------------------


@dataclass(frozen=True)
class AddTask(Step):
    target: Mention = Mention("", "")
    action: TaskAction = TaskAction.SURVEY
    role: TaskRole = TaskRole.PRIMARY
    rank: int | None = None
    temporal_phrase: str | None = None
    window: TimeWindow | None = None
    requires: str | None = None
    params: dict[str, str] = field(default_factory=dict)  # e.g. subject / payload

    def items(self) -> tuple[RawItem, ...]:
        extra: dict[str, str] = dict(self.params)
        if self.requires:
            extra["requires_capability"] = self.requires
        return (
            RawItem(
                action=self.lex["verb"],
                target=self.target.raw(),
                role=self.lex.get("role") if self.role is TaskRole.BACKUP else None,
                priority=self.lex.get("priority") if self.rank else None,
                temporal=self.temporal_phrase,
                extra=extra,
            ),
        )

    def new_task(self, state: MissionState, extra_ids: tuple[str, ...] = ()) -> NewTask:
        params: dict[str, str] = dict(self.params)
        if self.requires:
            params["requires_capability"] = self.requires
        return NewTask(
            task_id=next_task_id(state, extra_ids),
            action=self.action,
            target=self.target.entity_id,
            priority=rank_of_new(state, self.rank)
            if self.rank and self.role is TaskRole.PRIMARY
            else None,
            role=self.role,
            parameters=params,
        )

    def gold_request(self, state: MissionState, turn_id: int) -> UpdateRequest:
        task = self.new_task(state)
        assert task.task_id is not None
        changes = (
            rerank_changes(state, task.task_id, self.rank, new_task=True)
            if task.priority and self.rank
            else ()
        )
        temporal = (
            (
                NewTemporal(
                    temporal_id=next_temporal_id(state), subject_id=task.task_id, window=self.window
                ),
            )
            if self.window
            else ()
        )
        return UpdateRequest(
            turn_id=turn_id,
            operation=UpdateOperation.ADD,
            payload=UpdatePayload(
                new_entities=_entities(self.target),
                new_tasks=(task,),
                new_temporal=temporal,
                task_changes=changes,
            ),
        )

    def describe(self) -> str:
        parts = [f"ADD task {self.action.value} @ {self.target.entity_id}"]
        if self.target.declared:
            parts.append(f"(declares {self.target.entity_id})")
        if self.role is TaskRole.BACKUP:
            parts.append("role=backup")
        if self.rank:
            parts.append(f"rank={'last' if self.rank == LAST else self.rank}")
        if self.window:
            parts.append(f"window={self.window.model_dump(exclude_none=True)}")
        if self.requires:
            parts.append(f"requires={self.requires}")
        if self.params:
            parts.append(f"params={self.params}")
        return " ".join(parts)


@dataclass(frozen=True)
class DeclareEntity(Step):
    target: Mention = Mention("", "")

    def items(self) -> tuple[RawItem, ...]:
        return (RawItem(target=self.target.raw(), extra={"declaration": True}),)

    def gold_request(self, state: MissionState, turn_id: int) -> UpdateRequest:
        return UpdateRequest(
            turn_id=turn_id, operation=UpdateOperation.ADD,
            payload=UpdatePayload(new_entities=_entities(self.target)),
        )  # fmt: skip

    def describe(self) -> str:
        return f"DECLARE entity {self.target.entity_id} ({self.target.kind})"


@dataclass(frozen=True)
class SetPriority(Step):
    task_id: str = ""
    rank: int = 1
    ref: str = ""  # referring expression ("it", "the Zone A survey", ...)
    by_place: Mention | None = None
    literal: bool = False  # numeric level (DEC-045): label as-is, no re-rank

    def items(self) -> tuple[RawItem, ...]:
        if self.by_place is not None:
            return (
                RawItem(
                    action=self.lex["verb"],
                    target=self.by_place.raw(),
                    priority=self.lex["priority"],
                ),
            )
        return (
            RawItem(action=self.lex["verb"], reference=self.ref, priority=self.lex["priority"]),
        )

    def gold_request(self, state: MissionState, turn_id: int) -> UpdateRequest:
        changes = (
            literal_rank_change(state, self.task_id, self.rank)
            if self.literal
            else rerank_changes(state, self.task_id, self.rank)
        )
        if not changes:  # already in place: a valid request with no effect (NO_CHANGE)
            return UpdateRequest(turn_id=turn_id, operation=UpdateOperation.NO_OP)
        return UpdateRequest(
            turn_id=turn_id, operation=UpdateOperation.MODIFY,
            payload=UpdatePayload(task_changes=changes),
        )  # fmt: skip

    def describe(self) -> str:
        ref = self.by_place.text if self.by_place else self.ref
        rank = "last" if self.rank == LAST else self.rank
        how = "level" if self.literal else "rank"
        return f"MODIFY {self.task_id} {how}={rank} (ref {ref!r})"


@dataclass(frozen=True)
class Retarget(Step):
    task_id: str = ""
    ref: str = ""
    target: Mention = Mention("", "")

    def items(self) -> tuple[RawItem, ...]:
        return (RawItem(action=self.lex["verb"], reference=self.ref, target=self.target.raw()),)

    def gold_request(self, state: MissionState, turn_id: int) -> UpdateRequest:
        return UpdateRequest(
            turn_id=turn_id, operation=UpdateOperation.MODIFY,
            payload=UpdatePayload(
                new_entities=_entities(self.target),
                task_changes=(TaskChange(task_id=self.task_id, target=self.target.entity_id),),
            ),
        )  # fmt: skip

    def describe(self) -> str:
        return f"MODIFY {self.task_id} target -> {self.target.entity_id} (ref {self.ref!r})"


@dataclass(frozen=True)
class AmbiguousRetarget(Retarget):
    """Same surface as ``Retarget`` but the scenario declares the reference ambiguous."""

    candidates: tuple[str, ...] = ()

    def gold_request(self, state: MissionState, turn_id: int) -> UpdateRequest:
        return UpdateRequest(
            turn_id=turn_id,
            operation=UpdateOperation.MODIFY,
            resolution=ValidationOutcome.NEEDS_CLARIFICATION,
            clarification=f"Which task do you mean by {self.ref!r}?",
            conflicts=(
                Conflict(
                    type=ConflictType.REFERENCE_CONFLICT,
                    subject_ids=self.candidates,
                    detail=f"{self.ref!r} has {len(self.candidates)} candidate tasks",
                ),
            ),
        )

    def describe(self) -> str:
        return f"AMBIGUOUS ref {self.ref!r} among {self.candidates} -> NEEDS_CLARIFICATION"


@dataclass(frozen=True)
class RemoveTask(Step):
    task_id: str = ""
    ref: str = ""

    def items(self) -> tuple[RawItem, ...]:
        return (RawItem(action=self.lex["verb"], reference=self.ref),)

    def gold_request(self, state: MissionState, turn_id: int) -> UpdateRequest:
        return UpdateRequest(
            turn_id=turn_id, operation=UpdateOperation.REMOVE,
            payload=UpdatePayload(remove_ids=(self.task_id,)),
        )  # fmt: skip

    def describe(self) -> str:
        return f"REMOVE {self.task_id} (ref {self.ref!r})"


@dataclass(frozen=True)
class AddConstraint(Step):
    target: Mention | None = None
    kind: ConstraintKind = ConstraintKind.AVOID_ZONE
    temporal_phrase: str | None = None
    window: TimeWindow | None = None

    def items(self) -> tuple[RawItem, ...]:
        return (
            RawItem(
                constraint=self.lex["constraint"],
                target=self.target.raw() if self.target else None,
                temporal=self.temporal_phrase,
                negated=self.lex["constraint"].startswith("do not"),
            ),
        )

    def gold_request(self, state: MissionState, turn_id: int) -> UpdateRequest:
        cid = next_constraint_id(state)
        temporal = (
            (NewTemporal(temporal_id=next_temporal_id(state), subject_id=cid, window=self.window),)
            if self.window
            else ()
        )
        return UpdateRequest(
            turn_id=turn_id,
            operation=UpdateOperation.ADD,
            payload=UpdatePayload(
                new_entities=_entities(self.target),
                new_constraints=(
                    NewConstraint(
                        constraint_id=cid,
                        kind=self.kind,
                        target=self.target.entity_id if self.target else None,
                    ),
                ),
                new_temporal=temporal,
            ),
        )

    def describe(self) -> str:
        where = self.target.entity_id if self.target else "(global)"
        win = f" window={self.window.model_dump(exclude_none=True)}" if self.window else ""
        return f"ADD constraint {self.kind.value} @ {where}{win}"


@dataclass(frozen=True)
class Override(Step):
    constraint_id: str = ""
    ref: str = "that restriction"
    follow: AddTask | None = None

    def items(self) -> tuple[RawItem, ...]:
        first = RawItem(action=self.lex["verb"], reference=self.ref, precedence=self.lex["verb"])
        return (first, *self.follow.items()) if self.follow else (first,)

    def gold_request(self, state: MissionState, turn_id: int) -> UpdateRequest:
        payload = UpdatePayload(override_ids=(self.constraint_id,))
        if self.follow:
            task = self.follow.new_task(state)
            assert task.task_id is not None
            temporal = (
                (
                    NewTemporal(
                        temporal_id=next_temporal_id(state),
                        subject_id=task.task_id,
                        window=self.follow.window,
                    ),
                )
                if self.follow.window
                else ()
            )
            payload = UpdatePayload(
                override_ids=(self.constraint_id,), new_entities=_entities(self.follow.target),
                new_tasks=(task,), new_temporal=temporal,
            )  # fmt: skip
        return UpdateRequest(turn_id=turn_id, operation=UpdateOperation.OVERRIDE, payload=payload)

    def describe(self) -> str:
        tail = f" + {self.follow.describe()}" if self.follow else ""
        return f"OVERRIDE {self.constraint_id} (ref {self.ref!r}){tail}"


@dataclass(frozen=True)
class NoOp(Step):
    def items(self) -> tuple[RawItem, ...]:
        return ()

    def gold_request(self, state: MissionState, turn_id: int) -> UpdateRequest:
        return UpdateRequest(turn_id=turn_id, operation=UpdateOperation.NO_OP)

    def describe(self) -> str:
        return "NO_OP"


@dataclass(frozen=True)
class Answer(Step):
    """A bare answer completing a pending ``AmbiguousRetarget``; gold = the completed retarget."""

    expr: str = ""
    completes: Retarget | None = None

    def items(self) -> tuple[RawItem, ...]:
        return (RawItem(reference=self.expr),)

    def gold_request(self, state: MissionState, turn_id: int) -> UpdateRequest:
        assert self.completes is not None
        return self.completes.gold_request(state, turn_id)

    def describe(self) -> str:
        assert self.completes is not None
        return f"ANSWER {self.expr!r} -> {self.completes.describe()}"


@dataclass(frozen=True)
class Unsupported(Step):
    target: Mention = Mention("", "")

    def items(self) -> tuple[RawItem, ...]:
        return (RawItem(action=self.lex["verb"], target=self.target.raw()),)

    def gold_request(self, state: MissionState, turn_id: int) -> UpdateRequest:
        return UpdateRequest(
            turn_id=turn_id, operation=UpdateOperation.ADD,
            resolution=ValidationOutcome.UNSUPPORTED_REQUEST,
            unsupported_concepts=(self.lex["verb"],),
        )  # fmt: skip

    def describe(self) -> str:
        return f"UNSUPPORTED action {self.lex['verb']!r}"


@dataclass(frozen=True)
class Dependency(Step):
    predecessor_id: str = ""
    successor_id: str = ""
    subject_ref: str = ""
    other_ref: str = ""
    after: bool = True  # surface direction: "subject after other"

    def items(self) -> tuple[RawItem, ...]:
        return (
            RawItem(
                reference=self.subject_ref,
                relation=self.lex["relation"],
                related=RawMention(text=self.other_ref),
            ),
        )  # fmt: skip

    def gold_request(self, state: MissionState, turn_id: int) -> UpdateRequest:
        return UpdateRequest(
            turn_id=turn_id, operation=UpdateOperation.ADD,
            payload=UpdatePayload(
                new_dependencies=(
                    NewDependency(
                        dependency_id=next_dependency_id(state),
                        predecessor_task_id=self.predecessor_id,
                        successor_task_id=self.successor_id,
                    ),
                )
            ),
        )  # fmt: skip

    def describe(self) -> str:
        return f"ADD dependency {self.predecessor_id} -> {self.successor_id}"


@dataclass(frozen=True)
class AssignResource(Step):
    resource_id: str = ""
    name: str = ""
    capabilities: tuple[str, ...] = ()
    task_id: str = ""
    ref: str = ""

    def items(self) -> tuple[RawItem, ...]:
        return (
            RawItem(
                resource=self.name, reference=self.ref,
                extra={"capabilities": ",".join(self.capabilities), "kind": "uav"},
            ),
        )  # fmt: skip

    def gold_request(self, state: MissionState, turn_id: int) -> UpdateRequest:
        return UpdateRequest(
            turn_id=turn_id, operation=UpdateOperation.ADD,
            payload=UpdatePayload(
                new_resources=(
                    Resource(
                        resource_id=self.resource_id, kind=ResourceKind.UAV, name=self.name,
                        capabilities=self.capabilities, assigned_task_ids=(self.task_id,),
                    ),
                )
            ),
        )  # fmt: skip

    def describe(self) -> str:
        return f"ADD resource {self.resource_id} {self.capabilities} -> {self.task_id}"


@dataclass(frozen=True)
class RelationStep(Step):
    subject: Mention = Mention("", "")
    obj: Mention = Mention("", "")
    relation: SpatialRelationKind = SpatialRelationKind.INSIDE

    def items(self) -> tuple[RawItem, ...]:
        return (
            RawItem(
                target=self.subject.raw(), relation=self.lex["relation"], related=self.obj.raw()
            ),
        )

    def gold_request(self, state: MissionState, turn_id: int) -> UpdateRequest:
        return UpdateRequest(
            turn_id=turn_id, operation=UpdateOperation.ADD,
            payload=UpdatePayload(
                new_entities=_entities(self.subject, self.obj),
                new_relations=(
                    SpatialRelation(
                        subject_id=self.subject.entity_id,
                        relation=self.relation,
                        object_id=self.obj.entity_id,
                    ),
                ),
            ),
        )  # fmt: skip

    def describe(self) -> str:
        return f"ADD relation {self.subject.entity_id} {self.relation.value} {self.obj.entity_id}"


@dataclass(frozen=True)
class SetWindow(Step):
    task_id: str = ""
    ref: str = ""
    temporal_phrase: str = ""
    window: TimeWindow = field(default_factory=lambda: TimeWindow(duration_s=1))
    replaces: str | None = None  # existing temporal id, when the task already has one

    def items(self) -> tuple[RawItem, ...]:
        return (RawItem(reference=self.ref, temporal=self.temporal_phrase),)

    def gold_request(self, state: MissionState, turn_id: int) -> UpdateRequest:
        if self.replaces:
            payload = UpdatePayload(
                temporal_changes=(TemporalChange(temporal_id=self.replaces, window=self.window),)
            )
        else:
            payload = UpdatePayload(
                new_temporal=(
                    NewTemporal(
                        temporal_id=next_temporal_id(state),
                        subject_id=self.task_id,
                        window=self.window,
                    ),
                )
            )
        # Attaching a window creates an object (ADD, DEC-025); replacing one is a MODIFY.
        op = UpdateOperation.MODIFY if self.replaces else UpdateOperation.ADD
        return UpdateRequest(turn_id=turn_id, operation=op, payload=payload)

    def describe(self) -> str:
        how = f"replace {self.replaces}" if self.replaces else "attach"
        return f"MODIFY {self.task_id} window {how} {self.window.model_dump(exclude_none=True)}"


@dataclass(frozen=True)
class TwoTasks(Step):
    first: AddTask = None  # type: ignore[assignment]
    second: AddTask = None  # type: ignore[assignment]

    def items(self) -> tuple[RawItem, ...]:
        return (*self.first.items(), *self.second.items())

    def gold_request(self, state: MissionState, turn_id: int) -> UpdateRequest:
        t1 = self.first.new_task(state)
        assert t1.task_id is not None
        t2 = self.second.new_task(state, (t1.task_id,))
        return UpdateRequest(
            turn_id=turn_id, operation=UpdateOperation.ADD,
            payload=UpdatePayload(
                new_entities=_entities(self.first.target, self.second.target), new_tasks=(t1, t2)
            ),
        )  # fmt: skip

    def describe(self) -> str:
        return f"{self.first.describe()} ; {self.second.describe()}"
