"""``ContextResolver``: ``TurnSemantic`` + ``SessionContext`` -> ``UpdateRequest``.

Deterministic grounding (DEC-011). Never guesses: ambiguity ->
``NEEDS_CLARIFICATION`` + ``reference_conflict`` (+ pending clarification);
unmapped concepts -> ``UNSUPPORTED_REQUEST``. Never touches the engine or the
mission state; the caller applies the request and then calls
``session.observe(result)``.

Protocol per turn::

    resolution = resolver.resolve(turn, session)     # pure
    result     = state.apply(session.state, resolution.request, validator)
    session    = resolution.session.observe(result, resolution.referenced)
"""

from dataclasses import dataclass, field

from missionstate.context.negation import (
    is_conditional,
    is_negated,
    is_question,
    is_replacement,
    reverses_restriction,
)
from missionstate.context.priority import (
    PriorityDirective,
    parse_priority,
    rank_of_new_task,
    rerank,
)
from missionstate.context.references import (
    AmbiguousReferenceError,
    UnresolvedReferenceError,
    question_for,
    resolve_reference,
)
from missionstate.context.registry import EntityRegistry
from missionstate.context.resources import UavRoster, is_resource_identifier
from missionstate.context.session import PendingClarification, RefKind, SessionContext
from missionstate.context.temporal import parse_time_window
from missionstate.context.vocabulary import (
    DEPENDENCY_RELATIONS,
    ChangeVerb,
    UnsupportedError,
    canonical_action,
    canonical_constraint,
    canonical_relation,
    canonical_role,
    change_verb,
    dependency_direction,
    is_declarable_place_name,
    normalize_text,
)
from missionstate.schema.enums import (
    ConflictType,
    Intent,
    TaskRole,
    TaskStatus,
    UpdateOperation,
    ValidationOutcome,
)
from missionstate.schema.ids import CONSTRAINT_PREFIX, TASK_PREFIX, next_id, slug
from missionstate.schema.mission_state import Resource, SpatialEntity, SpatialRelation, Task
from missionstate.schema.ontology import ConstraintKind, ResourceKind, SpatialKind, TaskAction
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

_TARGET_REQUIRED = frozenset(
    {ConstraintKind.AVOID_ZONE, ConstraintKind.STAY_WITHIN, ConstraintKind.KEEP_DISTANCE}
)
_CONSTRAINT_WORDS = ("restriction", "constraint", "rule", "limit", "ban", "limitation")
NEGATION_QUESTION = (
    "Your instruction contains a negation, and I will not guess what it applies to. I can only "
    "act on a negation by adding a restriction (for example 'Do not enter Zone Red.'). Please "
    "restate it as what should be done, and send any restriction as a separate instruction."
)
CONDITION_QUESTION = (
    "I cannot represent a condition, so I will not apply part of this instruction. Send it "
    "without the condition once you want it to take effect."
)
REPLACEMENT_QUESTION = (
    "This asks to replace one thing with another. I will not apply only half of it. Please send "
    "the removal and the new instruction separately."
)
QUESTION_QUESTION = (
    "That reads as a question, so I have not changed anything. Send it as an instruction if you "
    "want it applied."
)

# Words that mean "assign" and are fully expressed by the assignment itself.
_ASSIGN_WORDS = frozenset(
    {"assign", "allocate", "put", "use", "send", "task", "dispatch", "have", "tell"}
)
_STATED = (
    "action", "target", "reference", "role", "priority", "constraint", "temporal", "relation",
    "related", "resource", "precedence",
)  # fmt: skip


def _require_applied(item: RawItem, *applied: str) -> None:
    """Refuse the item if it states anything the chosen branch would not apply."""
    ignored = []
    for name in _STATED:
        value = getattr(item, name)
        if value is not None and name not in applied:
            ignored.append(f"{name} {getattr(value, 'text', value)!r}")
    if ignored:
        _refuse_ignored(", ".join(ignored))


def _refuse_ignored(detail: str) -> None:
    raise UnsupportedError(
        "ignored detail", f"a stated detail that cannot be applied here ({detail})"
    )


def _only_restricts(payload: UpdatePayload) -> bool:
    """True if the payload changes nothing, or only adds restrictions (with their places/times)."""
    changed = {name for name, value in payload if value}
    if not changed:
        return True
    if "new_constraints" not in changed or changed - {
        "new_constraints", "new_entities", "new_temporal"
    }:  # fmt: skip
        return False
    added = {c.constraint_id for c in payload.new_constraints}
    return all(w.subject_id in added for w in payload.new_temporal)


def _no_task_question(d: "_Draft", entity_id: str) -> str:
    return f"What should be done at {d.registry.describe(entity_id)}? There is no task there yet."


@dataclass(frozen=True)
class Resolution:
    request: UpdateRequest
    session: SessionContext
    referenced: tuple[str, ...] = ()


@dataclass
class _Draft:
    """Mutable payload under construction for one turn."""

    session: SessionContext
    registry: EntityRegistry
    turn_id: int
    forced: dict[str, str]
    strict_salience: bool = False
    uav_roster: UavRoster | None = None
    new_entities: list[SpatialEntity] = field(default_factory=list)
    new_relations: list[SpatialRelation] = field(default_factory=list)
    new_tasks: list[NewTask] = field(default_factory=list)
    new_constraints: list[NewConstraint] = field(default_factory=list)
    new_temporal: list[NewTemporal] = field(default_factory=list)
    new_dependencies: list[NewDependency] = field(default_factory=list)
    new_resources: list[Resource] = field(default_factory=list)
    task_changes: list[TaskChange] = field(default_factory=list)
    temporal_changes: list[TemporalChange] = field(default_factory=list)
    remove_ids: list[str] = field(default_factory=list)
    override_ids: list[str] = field(default_factory=list)
    referenced: list[str] = field(default_factory=list)
    needs_question: str | None = None  # missing-information clarification (no conflict)

    # --- ids --------------------------------------------------------------

    def _known_ids(self) -> set[str]:
        s = self.session.state
        ids = {t.task_id for t in s.tasks} | {c.constraint_id for c in s.constraints}
        ids |= {e.entity_id for e in s.spatial_entities} | {
            w.temporal_id for w in s.temporal_constraints
        }
        ids |= {d.dependency_id for d in s.dependencies} | {r.resource_id for r in s.resources}
        ids |= {t.task_id for t in self.new_tasks if t.task_id} | {
            c.constraint_id for c in self.new_constraints if c.constraint_id
        }
        return ids

    def next_task_id(self) -> str:
        return next_id(TASK_PREFIX, self._known_ids())

    def next_constraint_id(self) -> str:
        return next_id(CONSTRAINT_PREFIX, self._known_ids())

    # --- grounding helpers ---------------------------------------------------

    def entity(self, mention: RawMention) -> str:
        """Ground a mention (DEC-027): reference first; declare only when explicitly introduced."""
        hint = (
            SpatialKind(mention.kind_hint)
            if mention.kind_hint in {k.value for k in SpatialKind}
            else None
        )
        found = self.registry.candidates(mention.text, hint)
        if len(found) == 1:
            self.referenced.append(found[0].entity_id)
            return found[0].entity_id
        if len(found) > 1:
            ids = tuple(e.entity_id for e in found)
            raise AmbiguousReferenceError(
                mention.text,
                RefKind.ENTITY,
                ids,
                question_for(mention.text, RefKind.ENTITY, ids, self.session.state, self.registry),
            )
        if not mention.declared or not is_declarable_place_name(mention.text):
            # An undeclarable name is never invented as a new place: it becomes an unresolved
            # reference, so the operator is asked instead.
            raise UnresolvedReferenceError(mention.text, RefKind.ENTITY)
        entity = self.registry.declare(mention.text, hint, mention.aliases)
        self.registry = self.registry.with_new(entity)
        self.new_entities.append(entity)
        return entity.entity_id

    def reference(self, expression: str, kind: RefKind) -> str:
        key = normalize_text(expression)
        if key in self.forced:
            ident = self.forced[key]
        else:
            ident = resolve_reference(
                expression,
                kind,
                self.session,
                self.registry,
                strict_salience=self.strict_salience,
            )
        self.session = self.session.with_reference(self.turn_id, expression, kind, ident)
        self.referenced.append(ident)
        return ident

    def task_by_entity(self, entity_id: str, expression: str) -> str:
        """The unique active task targeting an entity (used when a change names the place)."""
        tasks = [
            t
            for t in self.session.state.tasks
            if t.status is TaskStatus.ACTIVE and t.target == entity_id
        ]
        if len(tasks) == 1:
            self.referenced.append(tasks[0].task_id)
            return tasks[0].task_id
        if not tasks:
            raise UnresolvedReferenceError(expression, RefKind.TASK)
        return self.reference(expression, RefKind.TASK)  # descriptive resolution / ambiguity

    def task(self, task_id: str) -> Task | None:
        return next((t for t in self.session.state.tasks if t.task_id == task_id), None)

    def add_task_changes(self, changes: tuple[TaskChange, ...]) -> None:
        for ch in changes:
            self.task_changes = [c for c in self.task_changes if c.task_id != ch.task_id] + [ch]

    def set_priority(self, task_id: str, directive: PriorityDirective) -> None:
        pending_new = tuple(t.task_id for t in self.new_tasks if t.task_id)
        self.add_task_changes(
            rerank(self.session.state, task_id, directive, pending_new=pending_new)
        )

    def window_for(self, subject_id: str, window: TimeWindow) -> None:
        existing = [
            w for w in self.session.state.temporal_constraints if w.subject_id == subject_id
        ]
        if len(existing) == 1:
            self.temporal_changes.append(
                TemporalChange(temporal_id=existing[0].temporal_id, window=window)
            )
        else:
            self.new_temporal.append(NewTemporal(subject_id=subject_id, window=window))

    # --- assembly ----------------------------------------------------------------

    def payload(self) -> UpdatePayload:
        return UpdatePayload(
            new_entities=tuple(self.new_entities),
            new_relations=tuple(self.new_relations),
            new_tasks=tuple(self.new_tasks),
            new_constraints=tuple(self.new_constraints),
            new_temporal=tuple(self.new_temporal),
            new_dependencies=tuple(self.new_dependencies),
            new_resources=tuple(self.new_resources),
            task_changes=tuple(self.task_changes),
            temporal_changes=tuple(self.temporal_changes),
            remove_ids=tuple(self.remove_ids),
            override_ids=tuple(self.override_ids),
        )

    def operation(self, hint: UpdateOperation) -> UpdateOperation:
        """Canonical operation derived from grounded content (parser operation is a hint)."""
        p = self.payload()
        if p.override_ids:
            return UpdateOperation.OVERRIDE
        if p.creations or (p.additions and not p.changes):
            return UpdateOperation.ADD
        if p.removals:
            return UpdateOperation.REMOVE
        if p.changes or p.attachments:
            return UpdateOperation.MODIFY
        return UpdateOperation.NO_OP if hint is not UpdateOperation.CLARIFY else hint


class ContextResolver:
    """Pure, deterministic grounding. Stateless; all state lives in ``SessionContext``.

    ``strict_salience=True`` is the application mode (see ``resolve_reference``); the evaluation
    harness and the dataset gold use the default ``False``.
    """

    def __init__(
        self, *, strict_salience: bool = False, uav_roster: UavRoster | None = None
    ) -> None:
        self.strict_salience = strict_salience
        self.uav_roster = uav_roster

    def resolve(self, turn: TurnSemantic, session: SessionContext) -> Resolution:
        pending = session.pending
        if pending is not None:
            answered = self._answer(turn, pending, session)
            if answered is not None:
                return answered
            session = session.with_pending(None)  # operator moved on
        return self._resolve(turn, session, forced={})

    # --- clarification continuation -----------------------------------------------

    def _answer(
        self, turn: TurnSemantic, pending: PendingClarification, session: SessionContext
    ) -> Resolution | None:
        """Interpret ``turn`` as an answer to ``pending``; ``None`` if it is not one."""
        if (
            self.strict_salience
            and turn.intent is not Intent.ANSWER_CLARIFICATION
            and any(it.action for it in turn.items)
        ):
            # Application mode: a turn that states its own action ("Deploy the ground robots to
            # Zone A.") is a new instruction even if one of its words happens to match a pending
            # candidate; it must never be consumed as the answer to the open question.
            return None
        if not pending.candidates and turn.intent is not Intent.ANSWER_CLARIFICATION:
            # An unresolved-reference question has no candidate set to pick from. Only a turn the
            # interpreter explicitly labels as an answer may complete it; any other instruction is
            # a new request and must not be forced onto the pending one by pronoun/salience.
            return None
        registry = EntityRegistry.of(session.state)
        mentions = [turn.text] + [
            m
            for it in turn.items
            for m in (it.reference, it.target.text if it.target else None)
            if m
        ]
        chosen: str | None = None
        for m in mentions:
            try:
                ident = resolve_reference(
                    m, pending.kind, session, registry,
                    restrict_to=pending.candidates or None,
                )  # fmt: skip
            except (AmbiguousReferenceError, UnresolvedReferenceError):
                continue
            if pending.candidates and ident not in pending.candidates:
                continue
            chosen = ident
            break
        if is_negated(turn.text) or is_conditional(turn.text):
            chosen = None  # "not the patrol" must never select the patrol
        if chosen is None:
            if turn.intent is Intent.ANSWER_CLARIFICATION:
                # An explicit answer that still does not pick one: ask again.
                return self._clarify(
                    turn,
                    session,
                    pending.expression,
                    pending.kind,
                    pending.candidates,
                    pending.question,
                    pending.turn,
                )
            return None
        forced = {normalize_text(pending.expression): chosen}
        replay = TurnSemantic(**{**pending.turn.model_dump(), "turn_id": turn.turn_id})
        return self._resolve(replay, session.with_pending(None), forced=forced)

    # --- core ---------------------------------------------------------------------

    def _resolve(
        self, turn: TurnSemantic, session: SessionContext, forced: dict[str, str]
    ) -> Resolution:
        if turn.operation is UpdateOperation.NO_OP:
            return Resolution(
                UpdateRequest(turn_id=turn.turn_id, operation=UpdateOperation.NO_OP), session
            )
        if turn.operation is UpdateOperation.CLARIFY or (
            turn.needs_clarification and not turn.items
        ):
            question = turn.clarification_reason or "Could you clarify the instruction?"
            return Resolution(
                UpdateRequest(
                    turn_id=turn.turn_id,
                    operation=UpdateOperation.CLARIFY,
                    resolution=ValidationOutcome.NEEDS_CLARIFICATION,
                    clarification=question,
                ),
                session,
            )

        draft = _Draft(
            session=session,
            registry=EntityRegistry.of(session.state),
            turn_id=turn.turn_id,
            forced=forced,
            strict_salience=self.strict_salience,
            uav_roster=self.uav_roster,
        )
        try:
            for item in turn.items:
                self._item(item, turn, draft)
        except UnsupportedError as err:
            return Resolution(
                UpdateRequest(
                    turn_id=turn.turn_id,
                    operation=turn.operation,
                    resolution=ValidationOutcome.UNSUPPORTED_REQUEST,
                    unsupported_concepts=(err.raw,),
                ),
                session,
            )
        except AmbiguousReferenceError as err:
            return self._clarify(
                turn, session, err.expression, err.kind, err.candidates, err.question, turn
            )
        except ValueError as err:
            # Malformed model output that slipped past schema validation (e.g. an enum value
            # outside the ontology): never crash, never commit - report as unsupported.
            return Resolution(
                UpdateRequest(
                    turn_id=turn.turn_id,
                    operation=turn.operation,
                    resolution=ValidationOutcome.UNSUPPORTED_REQUEST,
                    unsupported_concepts=(f"malformed interpretation: {str(err)[:120]}",),
                ),
                session,
            )
        except UnresolvedReferenceError as err:
            noun = {"entity": "place", "task": "task", "constraint": "restriction"}[err.kind.value]
            question = (
                f"I can't find any {noun} matching {err.expression!r}. Which one do you mean?"
            )
            return self._clarify(turn, session, err.expression, err.kind, (), question, turn)

        if draft.needs_question is not None:
            return Resolution(
                UpdateRequest(
                    turn_id=turn.turn_id,
                    operation=turn.operation,
                    resolution=ValidationOutcome.NEEDS_CLARIFICATION,
                    clarification=draft.needs_question,
                ),
                draft.session,
            )
        # Safeguards on the operator's own words: they do not trust the interpretation, so they
        # also cover readings that silently dropped the condition or the negation.
        refusal: str | None = None
        if any(value for _, value in draft.payload()):
            if is_conditional(turn.text):
                refusal = CONDITION_QUESTION
            elif is_replacement(turn.text):
                refusal = REPLACEMENT_QUESTION
            elif is_question(turn.text):
                refusal = QUESTION_QUESTION
        if (
            refusal is None
            and is_negated(turn.text)
            and (reverses_restriction(turn.text) or not _only_restricts(draft.payload()))
        ):
            refusal = NEGATION_QUESTION
        if refusal is not None:
            return Resolution(
                UpdateRequest(
                    turn_id=turn.turn_id,
                    operation=turn.operation,
                    resolution=ValidationOutcome.NEEDS_CLARIFICATION,
                    clarification=refusal,
                ),
                session,
            )
        operation = draft.operation(turn.operation)
        request = UpdateRequest(turn_id=turn.turn_id, operation=operation, payload=draft.payload())
        return Resolution(request, draft.session, tuple(dict.fromkeys(draft.referenced)))

    def _clarify(
        self,
        turn: TurnSemantic,
        session: SessionContext,
        expression: str,
        kind: RefKind,
        candidates: tuple[str, ...],
        question: str,
        original: TurnSemantic,
    ) -> Resolution:
        conflict = Conflict(
            type=ConflictType.REFERENCE_CONFLICT,
            subject_ids=candidates,
            detail=(
                f"{expression!r} has {len(candidates)} candidate {kind.value}s"
                if candidates
                else f"{expression!r} matches no {kind.value}"
            ),
        )
        request = UpdateRequest(
            turn_id=turn.turn_id,
            operation=turn.operation,
            resolution=ValidationOutcome.NEEDS_CLARIFICATION,
            clarification=question,
            conflicts=(conflict,),
        )
        pending = PendingClarification(
            turn=original,
            expression=expression,
            kind=kind,
            candidates=candidates,
            question=question,
        )
        return Resolution(request, session.with_pending(pending))

    # --- one raw item ----------------------------------------------------------------

    def _item(self, item: RawItem, turn: TurnSemantic, d: _Draft) -> None:
        verb = change_verb(item.action) if item.action else None

        # A stated qualifier that no branch below would apply must refuse the item, never vanish.
        if (item.relation is None) != (item.related is None):
            raise UnsupportedError("incomplete ordering or relation", item.relation or "relation")
        if item.resource is not None and item.relation is not None:
            raise UnsupportedError("assignment combined with ordering", item.relation)
        if verb is ChangeVerb.REMOVE and item.temporal is not None:
            raise UnsupportedError("delayed or timed removal", f"{item.action} {item.temporal}")

        # --- overrides ------------------------------------------------------------
        # OVERRIDE needs explicit supersession language in the item itself (a `precedence`
        # phrase or an override verb); an interpreter merely labelling the turn OVERRIDE is
        # not enough, so "remove that restriction" can never become an override.
        if item.precedence is not None or verb is ChangeVerb.OVERRIDE:
            restated = verb is ChangeVerb.OVERRIDE or item.action == item.precedence
            if item.reference is not None:
                _require_applied(item, "precedence", "reference", *(["action"] if restated else []))
            elif not restated and item.action is not None:
                _require_applied(
                    item, "precedence", "target", "action", "role", "priority", "temporal"
                )
            else:
                _require_applied(item, "precedence", "target", "action")
            if item.reference is None and item.target is None:
                raise UnresolvedReferenceError("that restriction", RefKind.CONSTRAINT)
            if item.reference is not None:
                d.override_ids.append(d.reference(item.reference, RefKind.CONSTRAINT))
            else:
                assert item.target is not None
                ent = d.entity(item.target)
                d.override_ids.append(
                    d.reference(f"restriction on {d.registry.describe(ent)}", RefKind.CONSTRAINT)
                )
            if item.action and verb is None and item.target is not None:
                self._task_item(
                    item, d
                )  # e.g. "override ... ; enter Zone Red for 30 s" in one item
            return

        # --- pure entity declaration ("add a new waypoint called Alpha") ----------------
        if (
            item.action is None
            and item.target is not None
            and item.target.declared
            and not any(
                (
                    item.reference,
                    item.role,
                    item.priority,
                    item.constraint,
                    item.temporal,
                    item.relation,
                )
            )
        ):
            _require_applied(item, "target")
            d.entity(item.target)
            return

        # --- constraints -----------------------------------------------------------
        if item.constraint is not None or (item.negated and item.action and verb is None):
            action_is_restriction = item.constraint is None or (
                item.action is not None
                and normalize_text(item.action) == normalize_text(item.constraint)
            )
            _require_applied(
                item, "constraint", "target", "temporal",
                *(["action"] if action_is_restriction else []),
            )  # fmt: skip
            self._constraint_item(item, d)
            return

        # --- resources: operator-stated assignment only (DEC-023) ---------------------
        if item.resource is not None:
            self._resource_item(item, d)
            return

        # --- spatial relations / dependencies ------------------------------------
        if item.relation is not None and item.related is not None:
            self._relation_item(item, d)
            return

        # --- change verbs ------------------------------------------------------------
        if verb is not None:
            self._change_item(item, verb, turn, d)
            return

        # --- plain task action ----------------------------------------------------
        if item.action is not None:
            if item.target is None and item.reference is None:
                raise UnsupportedError("task without a target", item.action)
            if item.target is None:
                raise UnsupportedError("action on a reference", f"{item.action} {item.reference}")
            _require_applied(item, "action", "target", "role", "priority", "temporal")
            self._task_item(item, d)
            return

        # --- attribute-only items on a reference ("that one: top priority") ------------
        if item.reference is not None:
            _require_applied(item, "reference", "role", "priority", "temporal", "target")
            tid = d.reference(item.reference, RefKind.TASK)
            self._apply_attributes(item, tid, d)
            return
        raise UnsupportedError("semantic item", item.model_dump_json())

    def _task_item(self, item: RawItem, d: _Draft) -> None:
        assert item.action is not None and item.target is not None
        action = canonical_action(item.action)
        target = d.entity(item.target)
        role = TaskRole(canonical_role(item.role)) if item.role else TaskRole.PRIMARY
        priority = None
        directive = parse_priority(item.priority) if item.priority else None
        if directive is not None and role is TaskRole.BACKUP:
            raise UnsupportedError(
                "priority on a backup task", f"priority {item.priority!r} on a backup task"
            )
        if directive is not None and role is TaskRole.PRIMARY:
            priority = rank_of_new_task(d.session.state, directive)
        params = {k: v for k, v in item.extra.items()}
        task_id = d.next_task_id()
        d.new_tasks.append(
            NewTask(
                task_id=task_id,
                action=action,
                target=target,
                priority=priority,
                role=role,
                parameters=params,
            )
        )
        if directive is not None and role is TaskRole.PRIMARY:
            # shift existing ranked tasks so the new one sits at the requested position
            d.add_task_changes(
                tuple(
                    c
                    for c in rerank(d.session.state, task_id, directive, pending_new=(task_id,))
                    if c.task_id != task_id
                )
            )
        if item.temporal is not None:
            d.new_temporal.append(
                NewTemporal(subject_id=task_id, window=parse_time_window(item.temporal))
            )
        d.referenced.append(task_id)

    def _constraint_item(self, item: RawItem, d: _Draft) -> None:
        if item.constraint is not None:
            raw = item.constraint
        else:
            assert item.action is not None
            raw = item.action if is_negated(item.action) else f"do not {item.action}"
        kind = canonical_constraint(raw)
        if item.target is None and kind in _TARGET_REQUIRED:
            # A spatial restriction without a place is meaningless; committing it would
            # silently disable conflict detection later. Ask instead (never guess).
            d.needs_question = (
                f"Which place does the restriction '{raw}' apply to? "
                "Please name the zone, route or structure."
            )
            return
        target = d.entity(item.target) if item.target else None
        params: dict[str, str | int | float | bool | None] = {
            k: v for k, v in item.extra.items() if k != "kind"
        }
        window: TimeWindow | None = parse_time_window(item.temporal) if item.temporal else None
        if (
            kind is ConstraintKind.MAX_DURATION
            and window is not None
            and window.duration_s is not None
        ):
            params["max_s"] = window.duration_s
            window = None
        cid = d.next_constraint_id()
        d.new_constraints.append(
            NewConstraint(constraint_id=cid, kind=kind, target=target, parameters=params)
        )
        if window is not None:
            d.new_temporal.append(NewTemporal(subject_id=cid, window=window))
        d.referenced.append(cid)

    def _resource_item(self, item: RawItem, d: _Draft) -> None:
        """``resource`` names a UAV/sensor; ``reference``/``target`` say which task it serves.

        Creates the resource (deterministic id ``U-<SLUG>``) with the stated
        capabilities (``extra["capabilities"]``, comma-separated) and assignment.
        Re-assigning an existing resource is not representable (no ResourceChange).
        """
        assert item.resource is not None
        name = item.resource.strip()
        creates_task = (
            item.action is not None and item.target is not None and item.reference is None
        )
        assigns = (
            ["action"]
            if item.action is not None and normalize_text(item.action) in _ASSIGN_WORDS
            else []
        )
        if creates_task:
            _require_applied(
                item, "resource", "action", "target", "role", "priority", "temporal"
            )
        elif item.reference is not None:
            _require_applied(item, "resource", "reference", *assigns)
        else:
            _require_applied(item, "resource", "target", *assigns)
        if extra := sorted(set(item.extra) - {"kind", "capabilities"}):
            _refuse_ignored(", ".join(extra))
        kind = item.extra.get("kind")
        try:
            resource_kind = ResourceKind(kind) if isinstance(kind, str) else ResourceKind.UAV
        except ValueError:
            raise UnsupportedError("resource kind", str(kind)) from None
        if not is_resource_identifier(name):
            d.needs_question = (
                f"{name!r} is not a UAV or sensor identifier. Please name it like 'UAV-1'."
            )
            return
        if resource_kind is ResourceKind.UAV and d.uav_roster is not None:
            registered = d.uav_roster.lookup(name)
            if registered is None:
                d.needs_question = (
                    f"{name} is not a registered UAV. Registered: {d.uav_roster.describe()}. "
                    "Which one do you mean?"
                )
                return
            name = registered
        resource_id = "U-" + slug(name)
        if resource_id in d._known_ids():
            raise UnsupportedError("resource re-assignment", name)
        assigned: tuple[str, ...] = ()
        if item.action is not None and item.target is not None and item.reference is None:
            # "assign UAV-1 to survey Zone A": the task is created in the same request. The
            # resource's own metadata (kind, capabilities) must not leak into the task parameters.
            self._task_item(RawItem(**{**item.model_dump(), "resource": None, "extra": {}}), d)
            assigned = (str(d.new_tasks[-1].task_id),)
        elif item.reference is not None:
            assigned = (d.reference(item.reference, RefKind.TASK),)
        elif item.target is not None:
            assigned = (d.task_by_entity(d.entity(item.target), item.target.text),)
        caps = item.extra.get("capabilities")
        capabilities = (
            tuple(c.strip() for c in caps.split(",") if c.strip()) if isinstance(caps, str) else ()
        )
        d.new_resources.append(
            Resource(
                resource_id=resource_id,
                kind=resource_kind,
                name=name,
                capabilities=capabilities,
                assigned_task_ids=assigned,
            )
        )
        d.referenced.append(resource_id)

    def _relation_item(self, item: RawItem, d: _Draft) -> None:
        assert item.relation is not None and item.related is not None
        if normalize_text(item.relation) in DEPENDENCY_RELATIONS:
            if item.action is not None and item.target is not None and not item.reference:
                _require_applied(
                    item, "relation", "related", "action", "target", "role", "priority", "temporal"
                )
            else:
                _require_applied(
                    item, "relation", "related", "reference" if item.reference else "target"
                )
            direction = dependency_direction(item.relation)
            other = d.reference(item.related.text, RefKind.TASK)
            if item.action is not None and item.target is not None and not item.reference:
                # "patrol Zone B after the survey": the new task and its dependency together.
                self._task_item(item, d)
                subject: str | None = d.new_tasks[-1].task_id
            else:
                subject = (
                    d.reference(item.reference, RefKind.TASK)
                    if item.reference
                    else d.task_by_entity(d.entity(item.target), item.target.text)
                    if item.target
                    else None
                )
            if subject is None:
                raise UnresolvedReferenceError("the task", RefKind.TASK)
            pred, succ = (other, subject) if direction == "after" else (subject, other)
            d.new_dependencies.append(
                NewDependency(predecessor_task_id=pred, successor_task_id=succ)
            )
            return
        _require_applied(item, "relation", "related", "target")
        relation = canonical_relation(item.relation)
        if item.target is None:
            raise UnsupportedError("spatial relation subject", item.relation)
        subject = d.entity(item.target)
        obj = d.entity(item.related)
        d.new_relations.append(
            SpatialRelation(subject_id=subject, relation=relation, object_id=obj)
        )

    def _change_item(self, item: RawItem, verb: ChangeVerb, turn: TurnSemantic, d: _Draft) -> None:
        if verb is ChangeVerb.REPEAT:
            # Repetition semantics are undefined (DEC-029): never invent them.
            d.needs_question = (
                "I can't repeat an instruction yet. Please state what should be done again."
            )
            return

        by_reference = item.reference is not None
        if verb is ChangeVerb.REMOVE:
            # a stated role is checked against the resolved task below
            _require_applied(item, "action", "reference" if by_reference else "target", "role")
        elif verb is ChangeVerb.PRIORITIZE:
            top = item.priority is not None and parse_priority(item.priority) == PriorityDirective(
                rank=1
            )
            _require_applied(
                item, "action", "reference" if by_reference else "target",
                *(["priority"] if top else []),
            )  # fmt: skip
        else:
            _require_applied(
                item, "action", "reference", "target", "role", "priority", "temporal"
            )

        subject: str | None = None
        if item.reference is not None:
            kind = (
                RefKind.CONSTRAINT
                if any(w in normalize_text(item.reference) for w in _CONSTRAINT_WORDS)
                else RefKind.TASK
            )
            subject = d.reference(item.reference, kind)
            if kind is RefKind.CONSTRAINT:
                _require_applied(item, "action", "reference")
                if verb is ChangeVerb.REMOVE:
                    d.remove_ids.append(subject)
                    return
                raise UnsupportedError("change to a restriction", f"{item.action} {item.reference}")
        elif item.target is not None and verb is not ChangeVerb.RETARGET:
            ent = d.entity(item.target)
            try:
                subject = d.task_by_entity(ent, item.target.text)
            except UnresolvedReferenceError:
                subject = None
                if verb is ChangeVerb.KEEP and item.role is not None:
                    # "Keep Route Red as backup": a route is traversed; anything else is unclear.
                    entity = d.registry.by_id(ent)
                    if entity is not None and entity.kind is SpatialKind.ROUTE:
                        _require_applied(item, "action", "target", "role")
                        task_id = d.next_task_id()
                        d.new_tasks.append(
                            NewTask(
                                task_id=task_id,
                                action=TaskAction.TRAVERSE,
                                target=ent,
                                role=TaskRole(canonical_role(item.role)),
                            )
                        )
                        d.referenced.append(task_id)
                        return
                    d.needs_question = _no_task_question(d, ent)
                    return
                if verb is ChangeVerb.PRIORITIZE:
                    # "Prioritize Zone C" with no task on Zone C: the action is unstated and
                    # must not be inferred (DEC-028) -> ask.
                    d.needs_question = _no_task_question(d, ent)
                    return
                raise
        elif verb is ChangeVerb.RETARGET and item.reference is None:
            raise UnsupportedError("retarget without a subject", item.action or "")

        if subject is None:
            raise UnresolvedReferenceError(
                item.reference or (item.target.text if item.target else ""), RefKind.TASK
            )

        if verb is ChangeVerb.REMOVE:
            if item.role is not None:
                current = d.task(subject)
                if current is None or current.role is not TaskRole(canonical_role(item.role)):
                    _refuse_ignored(f"role {item.role!r}")
            d.remove_ids.append(subject)
            return
        if verb is ChangeVerb.RETARGET:
            if item.target is None:
                raise UnsupportedError("retarget without a destination", item.action or "")
            dest = d.entity(item.target)
            d.add_task_changes((TaskChange(task_id=subject, target=dest),))
            self._apply_attributes(item, subject, d, skip_target=True)
            return
        if verb is ChangeVerb.PRIORITIZE:
            d.set_priority(subject, PriorityDirective(rank=1))
            return
        # KEEP / SET: apply whatever attributes were stated
        self._apply_attributes(item, subject, d)

    def _apply_attributes(
        self, item: RawItem, task_id: str, d: _Draft, *, skip_target: bool = False
    ) -> None:
        stated = False
        if item.role is not None:
            role = TaskRole(canonical_role(item.role))
            current = d.task(task_id)
            if current is None or current.role is not role:
                clear: tuple[str, ...] = (
                    ("priority",)
                    if role is TaskRole.BACKUP and current and current.priority
                    else ()
                )
                d.add_task_changes((TaskChange(task_id=task_id, role=role, clear=clear),))
            stated = True
        if item.priority is not None:
            # Ranking an existing backup task stays allowed: benchmark gold does it. Asking to
            # demote and rank in one request is contradictory, so it is refused.
            if item.role and TaskRole(canonical_role(item.role)) is TaskRole.BACKUP:
                raise UnsupportedError(
                    "priority on a backup task", f"priority {item.priority!r} on a backup task"
                )
            d.set_priority(task_id, parse_priority(item.priority))
            stated = True
        if item.temporal is not None:
            d.window_for(task_id, parse_time_window(item.temporal))
            stated = True
        if item.target is not None and not skip_target and item.reference is not None:
            d.add_task_changes((TaskChange(task_id=task_id, target=d.entity(item.target)),))
            stated = True
        if item.extra:
            d.add_task_changes((TaskChange(task_id=task_id, parameters=dict(item.extra)),))
            stated = True
        if not stated and item.negated:
            d.remove_ids.append(task_id)
