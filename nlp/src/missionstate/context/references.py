"""Deterministic antecedent / coreference resolution.

``resolve_reference(expression, kind, session, registry)`` returns exactly one
id or raises:

* ``AmbiguousReferenceError`` - more than one candidate remains (never guessed);
* ``UnresolvedReferenceError`` - no candidate at all.

Algorithm (in order):
1. Explicit id ("T-3") -> that object if it exists.
2. Descriptive content (entity names/aliases, action nouns, role words) filters
   the pool; a unique match resolves.
3. Modifiers: "other" excludes the object most recently referred to;
   "previous/earlier" skips the most recent salient group; "first/original"
   takes the earliest created; "last/latest" the most recent.
4. Salience: the most recent turn whose salient objects intersect the pool; a
   unique member resolves.
5. A pool of exactly one object resolves (unique in the mission).
6. Otherwise ambiguous, with the salient members (or the whole pool) as candidates.
"""

import re

from missionstate.context.registry import EntityRegistry, _significant
from missionstate.context.session import RefKind, SessionContext
from missionstate.context.vocabulary import TASK_ACTIONS, normalize_text
from missionstate.schema.enums import ConstraintStatus, TaskRole, TaskStatus
from missionstate.schema.mission_state import Constraint, MissionState, Task
from missionstate.schema.ontology import TaskAction

_ID = re.compile(r"^(T|C|TW|D|U|Z|R|W|S|A)-[A-Z0-9-]+$", re.IGNORECASE)
_PRONOUNS = {
    "it",
    "that",
    "this",
    "that one",
    "this one",
    "the one",
    "same",
    "the same",
    "them",
    "those",
    "these",
}
_OTHER = {"other", "another"}
_PREVIOUS = {"previous", "earlier", "old", "prior", "former"}
_FIRST = {"first", "original", "initial"}
_LAST = {"last", "latest", "most recent", "newest", "recent"}
_ACTION_NOUNS: dict[str, TaskAction] = {
    "inspection": TaskAction.INSPECT, "survey": TaskAction.SURVEY, "patrol": TaskAction.PATROL,
    "monitoring": TaskAction.MONITOR, "search": TaskAction.SEARCH, "tracking": TaskAction.TRACK,
    "delivery": TaskAction.DELIVER, "hold": TaskAction.HOLD, "return": TaskAction.RETURN_TO_BASE,
    "traverse": TaskAction.TRAVERSE, "transit": TaskAction.TRAVERSE, "flight": TaskAction.TRAVERSE,
    **TASK_ACTIONS,
}  # fmt: skip
_ROLE_WORDS = {"backup": TaskRole.BACKUP, "fallback": TaskRole.BACKUP, "primary": TaskRole.PRIMARY}
_CONSTRAINT_NOUNS = {"restriction", "constraint", "rule", "limit", "ban", "limitation", "order"}


class AmbiguousReferenceError(Exception):
    def __init__(
        self, expression: str, kind: RefKind, candidates: tuple[str, ...], question: str
    ) -> None:
        super().__init__(question)
        self.expression, self.kind, self.candidates, self.question = (
            expression,
            kind,
            candidates,
            question,
        )


class UnresolvedReferenceError(Exception):
    def __init__(self, expression: str, kind: RefKind) -> None:
        super().__init__(f"no {kind.value} matches {expression!r}")
        self.expression, self.kind = expression, kind


# --- descriptions (for clarification questions) ----------------------------------------


def describe(ident: str, state: MissionState, registry: EntityRegistry) -> str:
    task = next((t for t in state.tasks if t.task_id == ident), None)
    if task is not None:
        target = f" of {registry.describe(task.target)}" if task.target else ""
        role = " (backup)" if task.role is TaskRole.BACKUP else ""
        return f"the {task.action.value}{target}{role} [{ident}]"
    c = next((c for c in state.constraints if c.constraint_id == ident), None)
    if c is not None:
        target = f" on {registry.describe(c.target)}" if c.target else ""
        return f"the {c.kind.value.replace('_', ' ')} restriction{target} [{ident}]"
    return f"{registry.describe(ident)} [{ident}]"


def question_for(
    expression: str,
    kind: RefKind,
    candidates: tuple[str, ...],
    state: MissionState,
    registry: EntityRegistry,
) -> str:
    options = " or ".join(describe(c, state, registry) for c in candidates)
    return f"Which {kind.value} do you mean by {expression!r}: {options}?"


# --- pools ---------------------------------------------------------------------


def _pool(kind: RefKind, state: MissionState, registry: EntityRegistry) -> list[str]:
    if kind is RefKind.TASK:
        return [t.task_id for t in state.tasks if t.status is TaskStatus.ACTIVE]
    if kind is RefKind.CONSTRAINT:
        return [c.constraint_id for c in state.constraints if c.status is ConstraintStatus.ACTIVE]
    return [e.entity_id for e in registry.all()]


def _descriptive_filter(
    words: list[str],
    kind: RefKind,
    state: MissionState,
    registry: EntityRegistry,
    pool: list[str],
    full_text: str,
) -> list[str] | None:
    """Narrow ``pool`` by entity/action/role words; ``None`` if not descriptive."""
    text = " ".join(words)
    entity_ids = {
        e.entity_id
        for e in registry.all()
        if _phrase_in(normalize_text(e.name), full_text)
        or any(_phrase_in(normalize_text(a), full_text) for a in e.aliases)
        or _designator_match(e.name, words, full_text)
    }
    actions = {
        a
        for k, a in _ACTION_NOUNS.items()
        if re.search(rf"(?<![a-z]){re.escape(k)}(?![a-z])", text)
    }
    roles = {r for k, r in _ROLE_WORDS.items() if k in words}
    if not (entity_ids or actions or roles):
        return None
    if kind is RefKind.ENTITY:
        return [e for e in pool if e in entity_ids]
    if kind is RefKind.TASK:
        tasks: dict[str, Task] = {t.task_id: t for t in state.tasks}
        return [
            tid for tid in pool
            if (not entity_ids or tasks[tid].target in entity_ids)
            and (not actions or tasks[tid].action in actions)
            and (not roles or tasks[tid].role in roles)
        ]  # fmt: skip
    constraints: dict[str, Constraint] = {c.constraint_id: c for c in state.constraints}
    return [cid for cid in pool if not entity_ids or constraints[cid].target in entity_ids]


def _phrase_in(phrase: str, text: str) -> bool:
    return re.search(rf"(?<![a-z0-9]){re.escape(phrase)}(?![a-z0-9])", text) is not None


def _designator_match(name: str, words: list[str], full_text: str) -> bool:
    """Distinguishing words of ``name`` all appear in ``words``; single-character designators
    ("A" in "Zone A") count only together with their kind word ("zone a"), so the article
    "a" never matches Zone A."""
    sig = _significant(name)
    if not sig:
        return False
    if all(len(w) > 1 for w in sig):
        return set(sig) <= set(words)
    return _phrase_in(normalize_text(name), full_text)


def _creation_order(ident: str) -> int:
    m = re.search(r"(\d+)$", ident)
    return int(m.group(1)) if m else 0


# --- main -----------------------------------------------------------------------------


def resolve_reference(
    expression: str,
    kind: RefKind,
    session: SessionContext,
    registry: EntityRegistry,
    *,
    restrict_to: tuple[str, ...] | None = None,
    strict_salience: bool = False,
) -> str:
    """Resolve one expression to exactly one id (or raise).

    ``strict_salience`` (application mode): an anaphor may be resolved by salience only when the
    *most recent* salient turn touched one of the candidates. If that turn touched something else
    (e.g. only a constraint) and several candidates remain, ask instead of reaching back to an
    older turn. Default ``False`` keeps the dataset-gold policy (DEC-024/046).
    """
    state = session.state
    text = normalize_text(expression)
    words = text.split()
    pool = _pool(kind, state, registry)
    if restrict_to is not None:
        pool = [p for p in pool if p in restrict_to]

    # 1. explicit id
    if _ID.match(expression.strip()):
        ident = expression.strip().upper()
        if ident in pool:
            return ident
        raise UnresolvedReferenceError(expression, kind)

    # 2. descriptive content
    content = [
        w
        for w in words
        if w
        not in _PRONOUNS
        | _OTHER
        | _PREVIOUS
        | _FIRST
        | _LAST
        | _CONSTRAINT_NOUNS
        | {"one", "ones", "the", "task", "zone", "route", "target", "plan", "restriction"}
    ]
    narrowed = _descriptive_filter(content, kind, state, registry, pool, text) if content else None
    if narrowed is not None:
        if len(narrowed) == 1:
            return narrowed[0]
        if not narrowed:
            raise UnresolvedReferenceError(expression, kind)
        pool = narrowed
    elif content:
        # Content words that describe nothing known: not an anaphor, so salience must not
        # be used to guess ("Add a new tower called North Tower" is not "that one").
        raise UnresolvedReferenceError(expression, kind)

    # 3. modifiers
    if _OTHER & set(words):
        last = session.last_ref(kind)
        pool = [p for p in pool if p != last]
    if _FIRST & set(words) and pool:
        return min(pool, key=_creation_order)
    if _LAST & set(words) and pool:
        return max(pool, key=_creation_order)
    groups = [tuple(i for i in g if i in pool) for g in session.salience]
    groups = [g for g in groups if g]
    if _PREVIOUS & set(words):
        groups = groups[1:]
        if not groups:
            raise UnresolvedReferenceError(expression, kind)

    # 4. salience
    if strict_salience and len(pool) > 1 and not (_FIRST | _LAST) & set(words):
        newest_turn = session.salience[0] if session.salience else ()
        if not any(i in pool for i in newest_turn):
            raise AmbiguousReferenceError(
                expression,
                kind,
                tuple(pool),
                question_for(expression, kind, tuple(pool), state, registry),
            )
    if groups:
        newest = groups[0]
        if len(newest) == 1:
            return newest[0]
        candidates = newest
    else:
        candidates = tuple(pool)

    # 5. unique in mission
    if len(pool) == 1:
        return pool[0]
    if not pool:
        raise UnresolvedReferenceError(expression, kind)

    # 6. ambiguous
    raise AmbiguousReferenceError(
        expression, kind, candidates, question_for(expression, kind, candidates, state, registry)
    )
