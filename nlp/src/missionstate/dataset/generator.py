"""Seeded structured scenario generator (STEP 2) - gold from the step spec (DEC-037).

    family + master seed + index -> structured steps chosen against the EXPECTED state
    step.gold_request(state)     -> gold canonical UpdateRequest (independent of context/)
    state.apply + RuleValidator  -> expected TransitionResult / diff / state   (execution only)
    step.gold_turn(text)         -> gold raw TurnSemantic (what an interpreter should emit)
    template + lexicon           -> utterance (template id, pools, seed recorded)

``ContextResolver`` is never called here. Its agreement with the gold is a
*measurement* made by ``validate()``.
"""

import contextlib
import hashlib
import random
from collections import Counter
from collections.abc import Sequence
from dataclasses import dataclass, field, replace
from datetime import UTC, datetime
from typing import TYPE_CHECKING, TypeVar

from missionstate import __version__
from missionstate.dataset import realization as rz
from missionstate.dataset.gold import LITERAL_LEVELS, PRIORITY_RANKS, TEMPORAL_PAIRS, TemporalPair
from missionstate.dataset.schema import (
    Annotations,
    Category,
    DatasetExample,
    DatasetManifest,
    DialogueRecord,
    Difficulty,
    GoldEntity,
    GoldReference,
    GoldSemantics,
    HardSet,
    PolicyConfig,
    Realization,
    RealizationForm,
    Scenario,
    Split,
)
from missionstate.dataset.steps import (
    AddConstraint,
    AddTask,
    AmbiguousRetarget,
    Answer,
    AssignResource,
    DeclareEntity,
    Dependency,
    Mention,
    NoOp,
    Override,
    RelationStep,
    RemoveTask,
    Retarget,
    SetPriority,
    SetWindow,
    Step,
    TwoTasks,
    Unsupported,
)
from missionstate.dataset.world import (
    BASES,
    KIND_KEYWORDS,
    LEXICON,
    RESOURCE_NAMES,
    TARGETS,
    EntityPools,
    pools_for,
    rendered_held_words,
    word,
    word_pool,
)
from missionstate.schema.enums import Intent, TaskRole, TaskStatus, UpdateOperation
from missionstate.schema.ids import entity_id as make_entity_id
from missionstate.schema.ids import slug
from missionstate.schema.mission_state import MissionState, Task
from missionstate.schema.ontology import ConstraintKind, SpatialRelationKind, TaskAction
from missionstate.schema.transition import TransitionResult
from missionstate.schema.update import TimeWindow, atomic_operations
from missionstate.state import apply, relation_key
from missionstate.validation import PriorityPolicy, RuleValidator, ValidationConfig

GENERATOR_VERSION = f"dataset-generator/0.7 (missionstate {__version__})"

_VALIDATORS = {
    "top_only": RuleValidator(config=ValidationConfig(priority_policy=PriorityPolicy.TOP_ONLY)),
    "strict": RuleValidator(config=ValidationConfig(priority_policy=PriorityPolicy.STRICT)),
    "allow_ties": RuleValidator(config=ValidationConfig(priority_policy=PriorityPolicy.ALLOW_TIES)),
}


def validator_for(policy: PolicyConfig) -> RuleValidator:
    return _VALIDATORS[policy.priority_policy]


if TYPE_CHECKING:
    from missionstate.dataset.allocation import PickOracle

T = TypeVar("T")

FAMILIES: tuple[str, ...] = (
    "basic_lifecycle",
    "declaration_and_alias",
    "constraint_conflict_override",
    "ambiguity_clarification",
    "temporal",
    "reprioritization",
    "dependency",
    "resource",
    "spatial",
    "unsupported_and_noop",
    "long_mixed",
    "track_deliver_rtb",
    "temporal_conflicts",
    "priority_strict",
    "spatial_contradiction",
    "task_duplication",
)

# Split by ROUND (index // len(schedule)), never by content. The pattern is applied
# round by round, so with r rounds every family gets exactly the first r entries:
#   4 rounds (pilot, 4 dialogues/family): TRAIN, TEST, TRAIN, DEV -> 2/1/1 per family
#   10 rounds (10 dialogues/family):      6 TRAIN / 2 DEV / 2 TEST per family
SPLIT_PATTERN = (
    Split.TRAIN, Split.TEST, Split.TRAIN, Split.DEV, Split.TRAIN,
    Split.TRAIN, Split.TEST, Split.TRAIN, Split.DEV, Split.TRAIN,
)  # fmt: skip

PRONOUNS = ("it", "that", "that one", "this one")
ANAPHORS = (*PRONOUNS, "the other one", "the previous one")
_NOUN = {
    "survey": "survey", "inspect": "inspection", "patrol": "patrol", "monitor": "monitoring",
    "search": "search", "traverse": "flight", "hold": "hold", "track": "tracking",
    "deliver": "delivery", "return_to_base": "return",
}  # fmt: skip
_KIND_BY_POOL = {
    "zones": "zone",
    "routes": "route",
    "structures": "structure",
    "waypoints": "waypoint",
}
_ACTION_BY_SLOT = {
    "survey": TaskAction.SURVEY, "inspect": TaskAction.INSPECT, "patrol": TaskAction.PATROL,
    "monitor": TaskAction.MONITOR, "search": TaskAction.SEARCH, "traverse": TaskAction.TRAVERSE,
    "hold": TaskAction.HOLD, "track": TaskAction.TRACK, "deliver": TaskAction.DELIVER,
    "rtb": TaskAction.RETURN_TO_BASE,
}  # fmt: skip
COVERED_ACTIONS: tuple[TaskAction, ...] = tuple(_ACTION_BY_SLOT.values())  # all 10 (DEC-044)


def dialogue_seed(master_seed: int, index: int, attempt: int = 0) -> int:
    """Per-dialogue seed. ``attempt`` > 0 only when an earlier attempt produced an exact
    duplicate of another dialogue's turn (DEC-038); it is recorded in ``Scenario``."""
    tag = f"{master_seed}:{index}" if attempt == 0 else f"{master_seed}:{index}:{attempt}"
    return int(hashlib.sha256(tag.encode()).hexdigest()[:12], 16)


def family_for(index: int, schedule: tuple[str, ...] = FAMILIES) -> str:
    return schedule[index % len(schedule)]


def split_for(index: int, schedule: tuple[str, ...] = FAMILIES) -> Split:
    """Split of dialogue ``index``: a function of its round only (see ``SPLIT_PATTERN``)."""
    return SPLIT_PATTERN[(index // len(schedule)) % len(SPLIT_PATTERN)]


def distinguishing(name: str) -> str:
    return " ".join(w for w in name.lower().split() if w not in KIND_KEYWORDS)


class _StopBuildError(Exception):
    """Raised inside a builder once ``max_turns`` turns exist (capacity analysis)."""


@dataclass
class _Live:
    """Mutable per-dialogue generator state (expected state + name bookkeeping)."""

    rng: random.Random
    split: Split
    pools: EntityPools
    held_lex: bool
    held_pat: bool
    state: MissionState
    states: list[MissionState]
    turns: list[DatasetExample]
    names: dict[str, str] = field(default_factory=dict)  # entity name -> id (expected state)
    used_names: set[str] = field(default_factory=set)
    scenario_id: str = ""
    dialogue_id: str = ""
    seed: int = 0
    policy: PolicyConfig = field(default_factory=PolicyConfig)
    family: str = ""
    long: bool = False
    index: int = 0
    round: int = 0
    max_turns: int | None = None  # capacity analysis: stop the builder after n turns
    oracle: "PickOracle | None" = None  # first-turn allocation (DEC-051): decides turn-1 picks

    # --- choice points ------------------------------------------------------------------
    #
    # Every free choice of the FIRST turn goes through ``pick`` so that the allocator can
    # enumerate the first-turn space and hand out candidates without replacement. From
    # turn 2 on (or without an oracle) ``pick`` is the plain seeded rng.

    def pick(self, key: str, options: Sequence[T]) -> T:
        if self.oracle is not None and not self.turns:
            chosen: T = self.oracle.choose(key, options)
            return chosen
        return self.rng.choice(options)

    # --- lexicon ----------------------------------------------------------------

    def verb(self, slots: tuple[str, ...]) -> tuple[str, str]:
        """One pick over every (slot, surface word) pair of ``slots`` — a flat option list,
        so the first-turn space stays a product (radix independent of the slot chosen)."""
        options = [(s, w) for s in slots for w in word_pool(s, self.split, self.held_lex)]
        slot, chosen = self.pick("verb", options)
        return slot, chosen

    def w(self, slot: str) -> str:
        n = len(word_pool(slot, self.split, self.held_lex))
        chosen = word(slot, self.split, self.held_lex, self.pick(f"word:{slot}", range(n)))
        return chosen

    # --- entities (ids decided here, by the contract convention) ----------------------

    def new_mention(self, pool: str = "zones") -> Mention:
        names = [n for n in getattr(self.pools, pool) if n not in self.used_names]
        if not names:
            names = list(getattr(self.pools, pool))
        name = self.pick(f"name:{pool}", names)
        self.used_names.add(name)
        kind = _KIND_BY_POOL[pool]
        ident = make_entity_id(kind, distinguishing(name))
        alias = self.pools.aliases.get(name)
        return Mention(name, ident, kind, name not in self.names, (alias,) if alias else ())

    def known(self, name: str, *, alias: bool = False) -> Mention:
        text = self.pools.aliases.get(name, name) if alias else name
        return Mention(text, self.names[name])

    def base_mention(self) -> Mention:
        name = BASES[self.split]
        ident = make_entity_id("structure", distinguishing(name))
        return Mention(name, ident, "structure", declared=name not in self.names)

    def name_of(self, entity_id: str) -> str:
        return next((n for n, i in self.names.items() if i == entity_id), entity_id)

    # --- tasks -------------------------------------------------------------------

    def active(self) -> list[Task]:
        return [t for t in self.state.tasks if t.status is TaskStatus.ACTIVE]

    def describe_task(self, task: Task) -> str:
        place = self.name_of(task.target) if task.target else "unplaced"
        return f"the {place} {_NOUN.get(task.action.value, 'task')}"

    def window_of(self, task_id: str) -> str | None:
        ws = [w for w in self.state.temporal_constraints if w.subject_id == task_id]
        return ws[0].temporal_id if len(ws) == 1 else None

    # --- emission -------------------------------------------------------------------

    def emit(self, step: Step, *, form: RealizationForm | None = None) -> TransitionResult:
        turn_id = len(self.turns) + 1
        slots = self._slots(step)
        template = self.pick(
            "template", rz.eligible(step.step_type, self.split, self.held_pat, slots, form)
        )
        if "{priority_short}" in template.pattern and "priority" in step.lex:
            step = replace(
                step, lex={**step.lex, "priority": _short_priority(step.lex["priority"])}
            )
            slots = self._slots(step)
        if "{temporal_bare}" in template.pattern and isinstance(step, SetWindow):
            # raw gold carries the uttered form ("30 seconds", not "for 30 seconds")
            step = replace(step, temporal_phrase=slots["temporal_bare"])
        text = template.render(slots)
        # OOD lexical is decided by the RENDERED utterance, never by the drawn candidate
        # (DEC-052): a held-out word that no slot printed does not make the turn OOD.
        held_rendered = rendered_held_words(text)
        gold_turn = step.gold_turn(turn_id, text)

        # --- gold: step spec -> canonical request; the engine only EXECUTES it ----------
        before = self.state
        request = step.gold_request(before, turn_id)
        result = apply(before, request, validator=validator_for(self.policy))
        self.state = result.state_after
        if result.state_after is not before:
            self.states.append(result.state_after)
        for e in request.payload.new_entities:
            self.names[e.name] = e.entity_id

        categories = self._categories(step, turn_id, template.pool, bool(held_rendered))
        priority = {c.task_id: c.priority for c in request.payload.task_changes if c.priority}
        priority |= {
            t.task_id: t.priority for t in request.payload.new_tasks if t.task_id and t.priority
        }
        gold = GoldSemantics(
            gold_source="step",
            step=step.describe(),
            intent=step.intent,
            operation=request.operation,
            operations=atomic_operations(request),
            turn_semantic=gold_turn,
            request=request,
            entities=self._entities(step),
            references=self._references(step),
            priority=priority,
            temporal=tuple(i.temporal for i in gold_turn.items if i.temporal),
            constraints=tuple(c.kind.value for c in request.payload.new_constraints)
            + tuple(request.payload.override_ids),
            relations=tuple(relation_key(r) for r in request.payload.new_relations)
            + tuple(
                f"{d.predecessor_task_id}->{d.successor_task_id}"
                for d in request.payload.new_dependencies
            ),
            resolution=result.validation,
            conflicts=result.conflicts,
            conflict_types=tuple(c.type for c in result.conflicts),
            transition=result.outcome,
            clarification=result.clarification,
            unsupported_concepts=request.unsupported_concepts,
            state_before_version=before.state_version,
            state_after_version=result.state_after.state_version,
            diff=result.diff,
        )
        self.turns.append(
            DatasetExample(
                example_id=f"{self.dialogue_id}.t{turn_id:02d}",
                scenario_id=self.scenario_id,
                dialogue_id=self.dialogue_id,
                turn_id=turn_id,
                split=self.split,
                generation_seed=self.seed,
                policy=self.policy,
                gold=gold,
                realization=Realization(
                    utterance=text,
                    template_id=template.id,
                    form=template.form,
                    template_pool=template.pool,
                    lexicon_pool="held_out" if held_rendered else "core",
                    realization_seed=self.seed * 1000 + turn_id,
                ),
                annotations=Annotations(
                    categories=categories,
                    difficulty=_difficulty(categories),
                    hard_sets=_hard_sets(categories, self.split),
                    step_type=step.step_type,
                ),
            )
        )
        if self.max_turns is not None and len(self.turns) >= self.max_turns:
            raise _StopBuildError
        return result

    # --- annotations -----------------------------------------------------------------

    def _entities(self, step: Step) -> tuple[GoldEntity, ...]:
        out: list[GoldEntity] = []
        for item in step.items():
            for m in (item.target, item.related):
                if m is None:
                    continue
                ident = self.names.get(_title(m.text)) or self.names.get(m.text)
                if ident is None:
                    ident = next(
                        (i for n, i in self.names.items() if self.pools.aliases.get(n) == m.text),
                        None,
                    )
                out.append(
                    GoldEntity(
                        mention=m.text, entity_id=ident, kind=m.kind_hint, declared=m.declared
                    )
                )
        return tuple(out)

    def _references(self, step: Step) -> tuple[GoldReference, ...]:
        refs: list[GoldReference] = []
        if isinstance(step, AmbiguousRetarget):
            refs.append(
                GoldReference(
                    expression=step.ref, kind="task", resolved_id=None, candidates=step.candidates
                )
            )
        elif isinstance(step, Retarget | SetPriority | RemoveTask | SetWindow):
            if step.ref:
                refs.append(
                    GoldReference(expression=step.ref, kind="task", resolved_id=step.task_id)
                )
        elif isinstance(step, Override):
            refs.append(
                GoldReference(
                    expression=step.ref, kind="constraint", resolved_id=step.constraint_id
                )
            )
        elif isinstance(step, Answer) and step.completes is not None:
            refs.append(
                GoldReference(expression=step.expr, kind="task", resolved_id=step.completes.task_id)
            )
        elif isinstance(step, Dependency):
            subj, other = (
                (step.successor_id, step.predecessor_id)
                if step.after
                else (step.predecessor_id, step.successor_id)
            )
            refs.append(GoldReference(expression=step.subject_ref, kind="task", resolved_id=subj))
            refs.append(GoldReference(expression=step.other_ref, kind="task", resolved_id=other))
        elif isinstance(step, AssignResource):
            refs.append(GoldReference(expression=step.ref, kind="task", resolved_id=step.task_id))
        return tuple(refs)

    def _categories(
        self, step: Step, turn_id: int, template_pool: str, held_lex_rendered: bool
    ) -> tuple[Category, ...]:
        cats: list[Category] = list(step.categories)
        for item in step.items():
            if item.reference and item.reference.lower() in ANAPHORS:
                cats.append(Category.COREFERENCE)
            for m in (item.target, item.related):
                if m and m.text in self.pools.aliases.values():
                    cats.append(Category.ALIAS)
        if self.long and turn_id > 8:
            cats.append(Category.LONG_DIALOGUE)
        if held_lex_rendered:
            cats.append(Category.OOD_LEXICAL)
        if template_pool == "held_out":
            cats.append(Category.OOD_PATTERN)
        return tuple(dict.fromkeys(cats))

    def _slots(self, step: Step) -> dict[str, str]:
        s: dict[str, str] = dict(step.slots)
        s.update(step.lex)
        if isinstance(step, AddTask | Unsupported):
            s["target"] = step.target.text + _alias_sfx(step.target)
        if isinstance(step, AddTask):
            s["role"] = step.lex.get("role", "") if step.role is TaskRole.BACKUP else ""
            s["role_sfx"] = f" {s['role']}" if s["role"] else ""
            s["temporal"] = step.temporal_phrase or ""
            s["temporal_sfx"] = f" {step.temporal_phrase}" if step.temporal_phrase else ""
            s["priority"] = step.lex.get("priority", "") if step.rank else ""
            s["priority_short"] = _short_priority(s["priority"])
            s["noun"] = _NOUN.get(step.action.value, "task")
            s["a_noun"] = rz.with_article(s["noun"])
            s["subject"] = step.params.get("subject", "")
            s["payload"] = step.params.get("payload", "")
        if isinstance(step, DeclareEntity):
            s["kind"], s["name"] = (
                step.target.kind or "zone",
                step.target.text + _alias_sfx(step.target),
            )
            s["a_kind"] = rz.with_article(s["kind"])
        if isinstance(step, SetPriority):
            s["ref"] = step.by_place.text if step.by_place else step.ref
            s["priority_short"] = _short_priority(step.lex["priority"])
        if isinstance(step, Retarget):
            s["ref"], s["target"] = step.ref, step.target.text + _alias_sfx(step.target)
        if isinstance(step, RemoveTask):
            s["ref"] = step.ref
        if isinstance(step, AddConstraint):
            s["target"] = (step.target.text + _alias_sfx(step.target)) if step.target else ""
            s["constraint_bare"] = step.lex["constraint"].removeprefix("do not ")
            s["temporal"] = step.temporal_phrase or ""
            s["temporal_sfx"] = f" {step.temporal_phrase}" if step.temporal_phrase else ""
        if isinstance(step, Override):
            s["ref"] = step.ref
            s["verb_ing"] = {"override": "overriding", "lift": "lifting", "waive": "waiving"}[
                step.lex["verb"]
            ]
            if step.follow:
                fs = self._slots(step.follow)
                s["follow"] = f"{fs['verb']} {fs['target']}{fs['temporal_sfx']}"
        if isinstance(step, Answer):
            s["expr"] = step.expr
        if isinstance(step, Dependency):
            s["subject"], s["other"] = step.subject_ref, step.other_ref
        if isinstance(step, AssignResource):
            s["resource"], s["caps"], s["ref"] = (
                step.name,
                " and ".join(step.capabilities),
                step.ref,
            )
        if isinstance(step, RelationStep):
            s["subject"], s["obj"] = step.subject.text, step.obj.text
        if isinstance(step, SetWindow):
            s["ref"], s["temporal"] = step.ref, step.temporal_phrase
            s["temporal_bare"] = step.temporal_phrase.removeprefix("for ")
        if isinstance(step, TwoTasks):
            s["verb1"] = step.first.lex["verb"]
            s["target1"] = step.first.target.text + _alias_sfx(step.first.target)
            s["verb2"] = step.second.lex["verb"]
            s["target2"] = step.second.target.text + _alias_sfx(step.second.target)
        return s


def _alias_sfx(m: Mention) -> str:
    """An alias is introduced in the utterance when the entity is declared (DEC-027)."""
    return f" (also known as {m.aliases[0]})" if m.declared and m.aliases else ""


def _title(text: str) -> str:
    return " ".join(w.capitalize() for w in text.split())


_SHORT_PRIORITY = {
    "the top priority": "first", "the highest priority": "first", "number one": "first",
    "the main target": "first", "the secondary target": "second", "second priority": "second",
    "the next priority": "second", "the lowest priority": "last", "the last priority": "last",
}  # fmt: skip


def _short_priority(p: str) -> str:
    return _SHORT_PRIORITY.get(p, p)


_HARD_CATS = {
    Category.AMBIGUITY, Category.OVERRIDE, Category.CONFLICTING_CONSTRAINT, Category.COMPOUND,
    Category.OOD_LEXICAL, Category.OOD_PATTERN, Category.LONG_DIALOGUE, Category.CLARIFY,
}  # fmt: skip
_MEDIUM_CATS = {
    Category.MODIFY, Category.REMOVE, Category.PRIORITY_UPDATE, Category.TEMPORAL_REFERENCE,
    Category.DEPENDENCY, Category.RESOURCE, Category.SPATIAL_REFERENCE, Category.COREFERENCE,
    Category.ALIAS, Category.UNSUPPORTED,
}  # fmt: skip


def _difficulty(cats: tuple[Category, ...]) -> Difficulty:
    if set(cats) & _HARD_CATS:
        return Difficulty.HARD
    if set(cats) & _MEDIUM_CATS:
        return Difficulty.MEDIUM
    return Difficulty.EASY


_HARD_MAP = {
    Category.AMBIGUITY: HardSet.COREFERENCE_AMBIGUITY,
    Category.LONG_DIALOGUE: HardSet.LONG_CONTEXT,
    Category.OOD_LEXICAL: HardSet.UNSEEN_LEXICAL,
    Category.OOD_PATTERN: HardSet.UNSEEN_PATTERN,
    Category.COMPOUND: HardSet.COMPOUND,
    Category.CONFLICTING_CONSTRAINT: HardSet.CONTRADICTION,
    Category.TEMPORAL_REFERENCE: HardSet.TEMPORAL,
    Category.PRIORITY_UPDATE: HardSet.PRIORITY,
    Category.UNSUPPORTED: HardSet.UNSUPPORTED,
    Category.CLARIFICATION_CONTINUATION: HardSet.CLARIFICATION_CONTINUATION,
}


def _hard_sets(cats: tuple[Category, ...], split: Split) -> tuple[HardSet, ...]:
    if split is not Split.TEST:
        return ()
    return tuple(dict.fromkeys(_HARD_MAP[c] for c in cats if c in _HARD_MAP))


# --- step factories -------------------------------------------------------------------


def _add(
    live: _Live,
    pool: str = "zones",
    *,
    verb_slot: str | None = None,
    verb_word: str | None = None,
    target: Mention | None = None,
    role: bool = False,
    priority: str | None = None,
    temporal: int | None = None,  # index into TEMPORAL_PAIRS
    requires: str | None = None,
    params: dict[str, str] | None = None,
    pair: TemporalPair | None = None,
) -> AddTask:
    if verb_slot is None and pool == "routes":
        verb_slot = "traverse"
    if verb_slot is None:
        verb_slot, verb_word = live.verb(("survey", "inspect", "patrol", "monitor", "search"))
    elif verb_word is None:
        verb_word = live.w(verb_slot)
    lex = {"verb": verb_word}
    cats = [Category.SIMPLE_ADD]
    if role:
        lex["role"] = live.w("backup")
    if priority:
        lex["priority"] = live.w(priority)
        cats += [Category.PRIORITY_UPDATE, Category.COMPOUND]
    pair = pair or (TEMPORAL_PAIRS[temporal] if temporal is not None else None)
    if pair:
        cats.append(Category.TEMPORAL_REFERENCE)
    step_type = {"rtb": "AddTaskRTB", "track": "AddTaskTrack", "deliver": "AddTaskDeliver"}.get(
        verb_slot, "AddTask"
    )
    return AddTask(
        step_type,
        Intent.INSTRUCT,
        UpdateOperation.ADD,
        tuple(cats),
        lex,
        target=target or live.new_mention(pool),
        action=_ACTION_BY_SLOT[verb_slot],
        role=TaskRole.BACKUP if role else TaskRole.PRIMARY,
        rank=PRIORITY_RANKS[priority] if priority else None,
        temporal_phrase=pair.phrase if pair else None,
        window=pair.window if pair else None,
        requires=requires,
        params=params or {},
    )


def _pronoun(live: _Live) -> str:
    return live.rng.choice(PRONOUNS)


def _set_priority(
    live: _Live, task: Task, ref: str, slot: str = "top", by_place: Mention | None = None
) -> SetPriority:
    return SetPriority(
        "SetPriority",
        Intent.REVISE,
        UpdateOperation.MODIFY,
        (Category.MODIFY, Category.PRIORITY_UPDATE),
        {"verb": live.w("make"), "priority": live.w(slot)},
        task_id=task.task_id,
        rank=PRIORITY_RANKS[slot],
        ref=ref,
        by_place=by_place,
    )


def _set_level(live: _Live, task: Task, ref: str, slot: str = "level2") -> SetPriority:
    """Numeric level = literal label (DEC-045); ties are representable, policy decides."""
    return SetPriority(
        "SetPriority",
        Intent.REVISE,
        UpdateOperation.MODIFY,
        (Category.MODIFY, Category.PRIORITY_UPDATE),
        {"verb": live.w("make"), "priority": live.w(slot)},
        task_id=task.task_id,
        rank=LITERAL_LEVELS[slot],
        ref=ref,
        literal=True,
    )


def _retarget(live: _Live, task: Task, ref: str, target: Mention) -> Retarget:
    return Retarget(
        "Retarget",
        Intent.REVISE,
        UpdateOperation.MODIFY,
        (Category.MODIFY, Category.SPATIAL_REFERENCE),
        {"verb": live.w("move")},
        task_id=task.task_id,
        ref=ref,
        target=target,
    )


def _remove(live: _Live, task: Task, ref: str) -> RemoveTask:
    return RemoveTask(
        "RemoveTask",
        Intent.CANCEL,
        UpdateOperation.REMOVE,
        (Category.REMOVE,),
        {"verb": live.w("cancel")},
        task_id=task.task_id,
        ref=ref,
    )


def _constraint(live: _Live, target: Mention | None, slot: str = "avoid") -> AddConstraint:
    kind = {"avoid": ConstraintKind.AVOID_ZONE, "stay_within": ConstraintKind.STAY_WITHIN,
            "no_fly": ConstraintKind.NO_FLY_WINDOW}[slot]  # fmt: skip
    return AddConstraint(
        "AddConstraint",
        Intent.INSTRUCT,
        UpdateOperation.ADD,
        (Category.SIMPLE_ADD, Category.CONSTRAINT),
        {"constraint": live.w(slot)},
        target=target,
        kind=kind,
    )


def _override(live: _Live, constraint_id: str, follow: AddTask | None) -> Override:
    return Override(
        "Override",
        Intent.REVISE,
        UpdateOperation.OVERRIDE,
        (Category.OVERRIDE,),
        {"verb": live.w("override")},
        constraint_id=constraint_id,
        follow=follow,
    )


def _noop(live: _Live) -> NoOp:
    return NoOp(
        "NoOp", Intent.ACKNOWLEDGE, UpdateOperation.NO_OP, (Category.NO_OP,), {"ok": live.w("ok")}
    )


def _unsupported(live: _Live, target: Mention) -> Unsupported:
    return Unsupported(
        "Unsupported",
        Intent.INSTRUCT,
        UpdateOperation.ADD,
        (Category.UNSUPPORTED,),
        {"verb": live.w("unsupported")},
        target=target,
    )


def _conflicting(step: AddTask) -> AddTask:
    cats = (
        Category.CONFLICTING_CONSTRAINT,
        *(c for c in step.categories if c is not Category.SIMPLE_ADD),
    )
    return replace(step, categories=cats)


def _conflicting_step(step: Retarget) -> Retarget:
    """A modify step the scenario declares to be rejected by a conflict rule."""
    return replace(step, categories=(Category.CONFLICTING_CONSTRAINT, *step.categories))


def _active_constraint(live: _Live, target_id: str) -> str:
    return next(
        c.constraint_id
        for c in live.state.constraints
        if c.target == target_id and c.status == "active"
    )


# --- families -------------------------------------------------------------------------


def _basic_lifecycle(live: _Live) -> None:
    live.emit(_add(live, verb_slot="search"))  # search: direct here, contextual below
    live.emit(_add(live, pool="structures"))
    live.emit(_set_priority(live, live.active()[-1], _pronoun(live)))
    t0 = live.active()[0]
    live.emit(_retarget(live, t0, live.describe_task(t0), live.new_mention()))
    t1 = live.active()[-1]
    live.emit(_remove(live, t1, live.describe_task(t1)))


def _declaration_and_alias(live: _Live) -> None:
    m = live.new_mention("structures")
    live.emit(
        DeclareEntity(
            "DeclareEntity",
            Intent.INSTRUCT,
            UpdateOperation.ADD,
            (Category.ENTITY_DECLARATION,),
            target=m,
        )
    )
    live.emit(_add(live, target=live.known(m.text)))
    live.emit(_add(live, target=live.new_mention(), role=True))
    alias_name = next((n for n in live.pools.aliases if n in live.names), None)
    if alias_name is None:
        alias_name = next(iter(live.pools.aliases))
        pool = (
            "zones"
            if alias_name.startswith("Zone")
            else "routes"
            if alias_name.startswith("Route")
            else "structures"
        )
        live.used_names.add(alias_name)
        kind = _KIND_BY_POOL[pool]
        mention = Mention(
            alias_name, make_entity_id(kind, distinguishing(alias_name)), kind, True,
            (live.pools.aliases[alias_name],),
        )  # fmt: skip
        live.emit(_add(live, pool=pool, target=mention))
    task = next(t for t in live.active() if t.target == live.names[alias_name])
    live.emit(_set_priority(live, task, "", by_place=live.known(alias_name, alias=True)))


def _constraint_conflict_override(live: _Live) -> None:
    live.emit(_add(live))
    red = live.new_mention()
    live.emit(_constraint(live, red))
    cid = _active_constraint(live, red.entity_id)
    blocked = _add(live, target=live.known(red.text), verb_slot="traverse", temporal=0)
    live.emit(_conflicting(blocked), form=RealizationForm.DIRECT)
    follow = _add(live, target=live.known(red.text), verb_slot="traverse", temporal=0)
    live.emit(_override(live, cid, follow if live.rng.random() < 0.7 else None))
    if not any(t.target == red.entity_id for t in live.active()):
        live.emit(_add(live, target=live.known(red.text), verb_slot="traverse"))


def _ambiguity_clarification(live: _Live) -> None:
    """Two ambiguity/answer pairs per dialogue (yield x2 for the scarce hard sets)."""
    a, b = _add(live), _add(live, verb_slot="patrol")
    live.emit(
        TwoTasks(
            "TwoTasks",
            Intent.INSTRUCT,
            UpdateOperation.ADD,
            (Category.SIMPLE_ADD, Category.COMPOUND),
            first=a,
            second=b,
        )
    )
    t1, t2 = live.active()[-2:]
    chosen = _ambiguous_pair(live, t1, t2)
    other = t2 if chosen.task_id == t1.task_id else t1
    live.emit(_set_priority(live, other, "the other one"))
    c, d = _add(live, pool="structures"), _add(live, pool="structures", verb_slot="inspect")
    live.emit(
        TwoTasks(
            "TwoTasks",
            Intent.INSTRUCT,
            UpdateOperation.ADD,
            (Category.SIMPLE_ADD, Category.COMPOUND),
            first=c,
            second=d,
        )
    )
    t3, t4 = live.active()[-2:]
    _ambiguous_pair(live, t3, t4)


def _answer_expr(live: _Live, chosen: Task, t1: Task, t2: Task) -> str:
    """Clarification-continuation variants: by description, by place, by id, by ordinal."""
    variant = live.rng.choice(("description", "place", "id", "ordinal"))
    if variant == "place" and chosen.target:
        return live.name_of(chosen.target)
    if variant == "id":
        return chosen.task_id
    if variant == "ordinal":
        return "the first one" if chosen.task_id == t1.task_id else "the last one"
    return live.describe_task(chosen)


def _ambiguous_pair(live: _Live, t1: Task, t2: Task) -> Task:
    chosen = live.rng.choice((t1, t2))
    dest = live.new_mention()
    intended = _retarget(live, chosen, "that one", dest)
    live.emit(
        AmbiguousRetarget(
            "Retarget",
            Intent.REVISE,
            UpdateOperation.MODIFY,
            (Category.AMBIGUITY, Category.CLARIFY, Category.COREFERENCE),
            intended.lex,
            task_id=chosen.task_id,
            ref="that one",
            target=dest,
            candidates=(t1.task_id, t2.task_id),
        )
    )
    live.emit(
        Answer(
            "Answer",
            Intent.ANSWER_CLARIFICATION,
            UpdateOperation.MODIFY,
            (Category.CLARIFY, Category.CLARIFICATION_CONTINUATION, Category.COREFERENCE),
            expr=_answer_expr(live, chosen, t1, t2),
            completes=intended,
        )
    )
    return chosen


def _temporal(live: _Live) -> None:
    live.emit(_add(live, temporal=live.pick("temporal", (2, 3, 4))))
    live.emit(_add(live, pool="structures"))
    t0 = live.active()[0]
    pair = TEMPORAL_PAIRS[live.rng.choice((1, 5, 6))]
    live.emit(
        SetWindow(
            "SetWindow",
            Intent.REVISE,
            UpdateOperation.MODIFY,
            (Category.MODIFY, Category.TEMPORAL_REFERENCE),
            task_id=t0.task_id,
            ref=live.describe_task(t0),
            temporal_phrase=pair.phrase,
            window=pair.window,
            replaces=live.window_of(t0.task_id),
        )
    )
    # "it" = the most recently mentioned task (t0, DEC-024 A10): its window is replaced
    live.emit(
        SetWindow(
            "SetWindow",
            Intent.REVISE,
            UpdateOperation.MODIFY,
            (Category.MODIFY, Category.TEMPORAL_REFERENCE),
            task_id=t0.task_id,
            ref=_pronoun(live),
            temporal_phrase=TEMPORAL_PAIRS[0].phrase,
            window=TEMPORAL_PAIRS[0].window,
            replaces=live.window_of(t0.task_id),
        )
    )


def _reprioritization(live: _Live) -> None:
    live.emit(_add(live, priority="top"))
    live.emit(_add(live, pool="structures"))
    live.emit(_add(live, pool="zones", priority="top"))  # compound: ADD + re-rank others
    t1, t2, t3 = live.active()[:3]
    live.emit(_set_priority(live, t2, live.describe_task(t2), "top"))
    live.emit(_set_priority(live, t2, _pronoun(live), "second"))  # "it" = t2 (last mentioned)
    live.emit(_set_priority(live, t3, live.describe_task(t3), "lowest"))
    # a literal level equal to an existing rank: representable, VALID under TOP_ONLY (DEC-013)
    live.emit(_set_level(live, t1, live.describe_task(t1), "level2"))


def _dependency(live: _Live) -> None:
    live.emit(_add(live))
    live.emit(_add(live, pool="structures", verb_slot="inspect"))
    t1, t2 = live.active()[:2]
    rel = live.w("after")
    live.emit(
        Dependency(
            "Dependency",
            Intent.INSTRUCT,
            UpdateOperation.ADD,
            (Category.DEPENDENCY,),
            {"relation": rel},
            predecessor_id=t1.task_id,
            successor_id=t2.task_id,
            subject_ref=live.describe_task(t2),
            other_ref=live.describe_task(t1),
        )
    )
    live.emit(
        Dependency(
            "Dependency",
            Intent.INSTRUCT,
            UpdateOperation.ADD,
            (Category.DEPENDENCY, Category.CONFLICTING_CONSTRAINT),
            {"relation": rel},
            predecessor_id=t2.task_id,
            successor_id=t1.task_id,
            subject_ref=live.describe_task(t1),
            other_ref=live.describe_task(t2),
        )
    )
    rm = _remove(live, t1, live.describe_task(t1))
    live.emit(replace(rm, categories=(Category.REMOVE, Category.CONFLICTING_CONSTRAINT)))


def _resource(live: _Live) -> None:
    live.emit(_add(live, requires="thermal"))
    task = live.active()[0]
    names = RESOURCE_NAMES[live.split]
    live.emit(
        AssignResource(
            "AssignResource",
            Intent.INSTRUCT,
            UpdateOperation.ADD,
            (Category.RESOURCE,),
            resource_id="U-" + slug(names[0]),
            name=names[0],
            capabilities=("camera", "thermal"),
            task_id=task.task_id,
            ref=live.describe_task(task),
        )
    )
    live.emit(
        AssignResource(
            "AssignResource",
            Intent.INSTRUCT,
            UpdateOperation.ADD,
            (Category.RESOURCE, Category.CONFLICTING_CONSTRAINT),
            resource_id="U-" + slug(names[1]),
            name=names[1],
            capabilities=("camera",),
            task_id=task.task_id,
            ref=_pronoun(live),
        )
    )
    live.emit(_add(live, pool="structures"))


def _spatial(live: _Live) -> None:
    inner = live.new_mention()
    live.emit(_add(live, target=inner))
    outer = live.new_mention()  # drawn after turn 1: not part of the first-turn space
    live.emit(
        DeclareEntity(
            "DeclareEntity",
            Intent.INSTRUCT,
            UpdateOperation.ADD,
            (Category.ENTITY_DECLARATION,),
            target=outer,
        )
    )
    live.emit(
        RelationStep(
            "SpatialRelation",
            Intent.INSTRUCT,
            UpdateOperation.ADD,
            (Category.SPATIAL_REFERENCE,),
            {"relation": live.w("inside")},
            subject=live.known(inner.text),
            obj=live.known(outer.text),
            relation=SpatialRelationKind.INSIDE,
        )
    )
    con = _constraint(live, live.known(outer.text))
    live.emit(
        replace(con, categories=(Category.CONFLICTING_CONSTRAINT, Category.SPATIAL_REFERENCE))
    )
    live.emit(_add(live, pool="structures"))


def _unsupported_and_noop(live: _Live) -> None:
    """Two unsupported requests per dialogue (yield x2 for the scarce hard set)."""
    live.emit(_add(live))
    target = live.active()[0].target or ""
    live.emit(_unsupported(live, live.known(live.name_of(target))))
    live.emit(_noop(live))
    live.emit(_add(live, pool="structures"))
    target2 = live.active()[-1].target or ""
    live.emit(_unsupported(live, live.known(live.name_of(target2))))
    live.emit(_noop(live))


def _long_mixed(live: _Live) -> None:
    live.long = True
    live.emit(_add(live, priority="top"))
    live.emit(_add(live, pool="structures"))
    live.emit(_set_priority(live, live.active()[-1], _pronoun(live)))
    red = live.new_mention()
    live.emit(_constraint(live, red))
    cid = _active_constraint(live, red.entity_id)
    live.emit(_add(live, pool="routes", role=True))
    t = live.active()[1]
    live.emit(_retarget(live, t, live.describe_task(t), live.new_mention()))
    live.emit(_noop(live))
    live.emit(_conflicting(_add(live, target=live.known(red.text), verb_slot="traverse")))
    follow = _add(live, target=live.known(red.text), verb_slot="traverse", temporal=0)
    live.emit(_override(live, cid, follow))
    t0 = live.active()[0]
    live.emit(_remove(live, t0, live.describe_task(t0)))
    # "the other one": the most recently salient active primary task other than the one just
    # referenced (DEC-024 A10) - the task created by the override turn
    other = next(t for t in reversed(live.active()) if t.role is TaskRole.PRIMARY)
    live.emit(_set_priority(live, other, "the other one", "lowest"))
    live.emit(_add(live, pool="waypoints", verb_slot="hold"))
    live.emit(_set_priority(live, live.active()[-1], _pronoun(live), "lowest"))  # hold in context


def _track_deliver_rtb(live: _Live) -> None:
    """Covers track / deliver / return_to_base directly and in context (DEC-044)."""
    route = live.new_mention("routes")
    subject = live.pick("subject", TARGETS[live.split])
    live.emit(_add(live, target=route, verb_slot="track", params={"subject": subject}))
    wp = live.new_mention("waypoints")
    live.emit(_add(live, target=wp, verb_slot="deliver", params={"payload": "the medical kit"}))
    live.emit(_set_priority(live, live.active()[-1], _pronoun(live)))  # delivery in context
    live.emit(_add(live, target=live.base_mention(), verb_slot="rtb", temporal=6))
    t_track = live.active()[0]
    live.emit(
        _set_priority(live, t_track, live.describe_task(t_track), "second")
    )  # track in context
    rtb = live.active()[-1]
    live.emit(_remove(live, rtb, live.describe_task(rtb)))  # rtb in context (descriptive ref)


def _temporal_conflicts(live: _Live) -> None:
    """Dependency order vs. windows, and a no-fly window against a task window."""
    live.emit(_add(live, temporal=5))  # A: 12:00-13:00
    live.emit(_add(live, pool="structures", temporal=4))  # B: 09:00-09:30
    a, b = live.active()[:2]
    live.emit(
        Dependency(
            "Dependency",
            Intent.INSTRUCT,
            UpdateOperation.ADD,
            (Category.DEPENDENCY, Category.TEMPORAL_REFERENCE, Category.CONFLICTING_CONSTRAINT),
            {"relation": live.w("after")},
            predecessor_id=a.task_id,
            successor_id=b.task_id,
            subject_ref=live.describe_task(b),
            other_ref=live.describe_task(a),
        )
    )  # B after A, but B's window ends before A starts -> temporal_conflict
    nf = _constraint(live, None, "no_fly")
    pair = TEMPORAL_PAIRS[3]  # 10:00 for 20 minutes
    live.emit(replace(nf, temporal_phrase=pair.phrase, window=pair.window))
    live.emit(_add(live, pool="zones"))
    t3 = live.active()[-1]
    clash = TemporalPair("at 10:00 for 5 minutes", TimeWindow(start_s=36000, duration_s=300))
    live.emit(
        SetWindow(
            "SetWindow",
            Intent.REVISE,
            UpdateOperation.MODIFY,
            (Category.TEMPORAL_REFERENCE, Category.CONFLICTING_CONSTRAINT),
            task_id=t3.task_id,
            ref=_pronoun(live),
            temporal_phrase=clash.phrase,
            window=clash.window,
            replaces=live.window_of(t3.task_id),
        )
    )  # inside the no-fly window -> temporal_conflict


def _priority_strict(live: _Live) -> None:
    """STRICT policy (recorded per dialogue): a literal shared level is a priority_conflict."""
    live.emit(_add(live, priority="top"))
    live.emit(_add(live, pool="structures", priority="second"))
    live.emit(_add(live, pool="zones"))
    t3 = live.active()[-1]
    tie = _set_level(live, t3, _pronoun(live), "level2")  # level 2 taken -> STRICT conflict
    live.emit(replace(tie, categories=(Category.PRIORITY_UPDATE, Category.CONFLICTING_CONSTRAINT)))
    live.emit(_set_level(live, t3, live.describe_task(t3), "level3"))  # level 3 free -> VALID
    t1 = live.active()[0]
    live.emit(_set_priority(live, t1, live.describe_task(t1), "lowest"))  # ordinal: re-rank


def _spatial_contradiction(live: _Live) -> None:
    a = live.new_mention()
    live.emit(_add(live, target=a))
    b = live.new_mention()  # drawn after turn 1: not part of the first-turn space
    live.emit(_add(live, target=b, pool="zones"))
    live.emit(
        RelationStep(
            "SpatialRelation",
            Intent.INSTRUCT,
            UpdateOperation.ADD,
            (Category.SPATIAL_REFERENCE,),
            {"relation": live.w("north_of")},
            subject=live.known(a.text),
            obj=live.known(b.text),
            relation=SpatialRelationKind.NORTH_OF,
        )
    )
    live.emit(
        RelationStep(
            "SpatialRelation",
            Intent.INSTRUCT,
            UpdateOperation.ADD,
            (Category.SPATIAL_REFERENCE, Category.CONFLICTING_CONSTRAINT),
            {"relation": live.w("south_of")},
            subject=live.known(a.text),
            obj=live.known(b.text),
            relation=SpatialRelationKind.SOUTH_OF,
        )
    )
    live.emit(_remove(live, live.active()[0], live.describe_task(live.active()[0])))


def _task_duplication(live: _Live) -> None:
    """``task_conflict`` (duplicate_task_rule): two ACTIVE tasks with the same action,
    target and role. Direct: re-adding an existing task. Contextual: retargeting
    another task of the same action onto the first task's target. Contrast: the same
    action/target as BACKUP is valid (different role), so the conflict is about
    duplication, not about the target being busy."""
    verb, verb_word = live.verb(("patrol", "survey", "monitor", "inspect"))
    first = _add(live, verb_slot=verb, verb_word=verb_word)
    live.emit(first)
    live.emit(_add(live, verb_slot=verb, pool="zones"))
    b = live.active()[-1]
    # direct duplicate: same action, same target, primary again -> task_conflict
    dup = _add(live, verb_slot=verb, target=live.known(first.target.text))
    live.emit(_conflicting(dup), form=RealizationForm.DIRECT)
    # contextual duplicate: move the other task onto the first task's target
    live.emit(
        _conflicting_step(_retarget(live, b, live.describe_task(b), live.known(first.target.text)))
    )
    # contrast: same action/target as a backup role is not a duplicate
    live.emit(_add(live, verb_slot=verb, target=live.known(first.target.text), role=True))
    live.emit(_remove(live, b, live.describe_task(b)))  # b is unique by target


FAMILY_BUILDERS = {
    "basic_lifecycle": _basic_lifecycle,
    "declaration_and_alias": _declaration_and_alias,
    "constraint_conflict_override": _constraint_conflict_override,
    "ambiguity_clarification": _ambiguity_clarification,
    "temporal": _temporal,
    "reprioritization": _reprioritization,
    "dependency": _dependency,
    "resource": _resource,
    "spatial": _spatial,
    "unsupported_and_noop": _unsupported_and_noop,
    "long_mixed": _long_mixed,
    "track_deliver_rtb": _track_deliver_rtb,
    "temporal_conflicts": _temporal_conflicts,
    "priority_strict": _priority_strict,
    "spatial_contradiction": _spatial_contradiction,
    "task_duplication": _task_duplication,
}


# --- public API ---------------------------------------------------------------------


def _held_flags(rng: random.Random, split: Split) -> tuple[bool, bool]:
    """(held_lex, held_pat): the first two draws of a dialogue's rng (test only)."""
    held_lex = split is Split.TEST and rng.random() < 0.5
    held_pat = split is Split.TEST and rng.random() < 0.5
    return held_lex, held_pat


def held_flags_for(seed: int, split: Split) -> tuple[bool, bool]:
    return _held_flags(random.Random(seed), split)


def build_dialogue(
    seed: int,
    index: int,
    policy: PolicyConfig | None = None,
    schedule: tuple[str, ...] = FAMILIES,
    attempt: int = 0,
    max_turns: int | None = None,
    oracle: "PickOracle | None" = None,
    held: tuple[bool, bool] | None = None,
) -> DialogueRecord:
    """Deterministic construction from an explicit seed (what ``validate`` replays).

    ``oracle`` decides the first turn's picks (allocation, DEC-051); ``held`` overrides
    the seed-derived held-out flags (allocation tooling only); ``max_turns`` truncates
    the builder (capacity analysis only; never for datasets)."""
    rng = random.Random(seed)
    split = split_for(index, schedule)
    family = family_for(index, schedule)
    if policy is None:
        policy = PolicyConfig(
            priority_policy="strict" if family == "priority_strict" else "top_only"
        )
    held_lex, held_pat = _held_flags(rng, split)
    if held is not None:
        held_lex, held_pat = held
    dialogue_id = f"D{index:05d}"
    live = _Live(
        rng=rng,
        split=split,
        pools=pools_for(split),
        held_lex=held_lex,
        held_pat=held_pat,
        state=MissionState.empty(f"M-{dialogue_id}"),
        states=[MissionState.empty(f"M-{dialogue_id}")],
        turns=[],
        scenario_id=f"S-{family}-{seed % 10**6:06d}",
        dialogue_id=dialogue_id,
        seed=seed,
        policy=policy,
        family=family,
        index=index,
        round=index // len(schedule),
        max_turns=max_turns,
        oracle=oracle,
    )
    with contextlib.suppress(_StopBuildError):
        FAMILY_BUILDERS[family](live)
    return DialogueRecord(
        dialogue_id=dialogue_id,
        split=split,
        scenario=Scenario(
            scenario_id=live.scenario_id,
            scenario_family=family,
            generation_seed=seed,
            seed_attempt=attempt,
            policy=policy,
            schedule_index=index,
            schedule_round=index // len(schedule),
        ),
        states=tuple(live.states),
        turns=tuple(live.turns),
    )


def generate_dialogue(
    master_seed: int,
    index: int,
    policy: PolicyConfig | None = None,
    schedule: tuple[str, ...] = FAMILIES,
    attempt: int = 0,
) -> DialogueRecord:
    return build_dialogue(
        dialogue_seed(master_seed, index, attempt), index, policy, schedule, attempt
    )


def _turn_keys(rec: DialogueRecord) -> set[str]:
    keys = set()
    for t in rec.turns:
        ctx = rec.state(t.gold.state_before_version)
        ctx_sig = ctx.model_copy(update={"mission_id": "M", "metadata": rec.state(0).metadata})
        keys.add(
            f"{' '.join(t.realization.utterance.lower().split())}|"
            f"{t.gold.request.model_dump_json()}|{ctx_sig.model_dump_json()}"
        )
    return keys


class CapacityError(RuntimeError):
    """A first-turn pool is exhausted, or a dialogue still duplicated after every re-seed."""


@dataclass
class GenerationStats:
    """Duplicate pressure observed while generating (DEC-050/051)."""

    dialogues: int = 0
    attempts: Counter[int] = field(default_factory=Counter)  # attempt index -> dialogues
    retries: int = 0  # total re-seeds (later-turn duplicates only; turn 1 is allocated)
    first_turn_retries: int = 0  # must stay 0 under allocation
    exhausted: list[int] = field(default_factory=list)  # dialogue indices that never de-duplicated
    trace: list[dict[str, object]] = field(default_factory=list)  # allocation trace per attempt

    @property
    def retry_rate(self) -> float:
        return self.retries / self.dialogues if self.dialogues else 0.0


MAX_ATTEMPTS = 8  # re-seeds per dialogue before the guard fails (DEC-050)


def generate(
    master_seed: int,
    n_dialogues: int,
    policy: PolicyConfig | None = None,
    schedule: tuple[str, ...] = FAMILIES,
    max_attempts: int = MAX_ATTEMPTS,
    stats: GenerationStats | None = None,
    strict: bool = True,
) -> list[DialogueRecord]:
    """Generate ``n_dialogues`` with first turns allocated WITHOUT replacement (DEC-051):
    every dialogue's turn 1 is a distinct candidate of its shared first-turn space, so
    first-turn duplicates cannot occur. A later-turn exact duplicate (same utterance,
    request and context state as an earlier dialogue's turn) triggers a deterministic
    re-seed (new seed -> new candidate); ``strict`` raises ``CapacityError`` instead of
    ever emitting a duplicate silently. ``stats`` receives pressure + allocation trace."""
    from missionstate.dataset.allocation import FirstTurnAllocator  # cycle-free at runtime

    records: list[DialogueRecord] = []
    seen: set[str] = set()
    st = stats if stats is not None else GenerationStats()
    alloc = FirstTurnAllocator(master_seed, schedule)
    for i in range(n_dialogues):
        for attempt in range(max_attempts):
            seed = dialogue_seed(master_seed, i, attempt)
            grant = alloc.allocate(i, seed, seen)
            st.trace.append({"index": i, "attempt": attempt, **grant.trace})
            rec = build_dialogue(seed, i, policy, schedule, attempt, oracle=grant.oracle())
            keys = _turn_keys(rec)
            dup = keys & seen
            if not dup:
                break
            st.retries += 1
            if grant.key in dup:
                st.first_turn_retries += 1  # cannot happen: allocation excludes used keys
        else:
            st.exhausted.append(i)
            if strict:
                raise CapacityError(
                    f"dialogue {i} ({family_for(i, schedule)}, {split_for(i, schedule).value}) "
                    f"duplicates an earlier turn after {max_attempts} re-seeds"
                )
        st.attempts[attempt] += 1
        st.dialogues += 1
        records.append(rec)
        seen |= keys
    return records


def manifest(
    records: list[DialogueRecord],
    master_seed: int,
    notes: tuple[str, ...] = (),
    schedule: tuple[str, ...] | None = None,
) -> DatasetManifest:
    turns = [t for r in records for t in r.turns]
    cats = Counter(c.value for t in turns for c in t.annotations.categories)
    hard = Counter(h.value for t in turns for h in t.annotations.hard_sets)
    tmpl = Counter(t.realization.template_id for t in turns)
    lex_hash = hashlib.sha256(repr(sorted(LEXICON.items())).encode()).hexdigest()[:16]
    return DatasetManifest(
        generator_version=GENERATOR_VERSION,
        master_seed=master_seed,
        policy=records[0].policy if records else PolicyConfig(),
        schedule=tuple(schedule) if schedule else FAMILIES,
        dialogues=len(records),
        turns=len(turns),
        split_counts=dict(Counter(r.split.value for r in records)),
        category_counts=dict(cats),
        hard_set_counts=dict(hard),
        template_counts=dict(tmpl),
        template_registry_hash=rz.registry_hash(),
        lexicon_hash=lex_hash,
        generated_at=datetime.now(UTC).isoformat(timespec="seconds"),
        notes=notes,
    )
