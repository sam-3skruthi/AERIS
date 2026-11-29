"""``RuleBasedInterpreter`` - a documented surface grammar (baseline B0 candidate).

Segments an utterance into clauses and labels each with **raw** fields. It
does NOT normalise vocabulary (that is ``context/``): it only recognises
*where* the verb, target, reference, role, priority, temporal and precedence
phrases are. The lexicon below is a surface lexicon for segmentation - not the
canonical ontology and not the raw->canonical table.

Grammar (per clause; clauses split on ``;``, ``, then``, `` and then``, `` and ``
when both sides start with a verb):

    NO_OP      := ok | okay | fine | roger | understood | copy | no change |
                  keep (that|the previous|the current) plan
    AGAIN      := do (that|it) again | repeat that | again
    ANSWER     := <bare reference or noun phrase>   (only while a question is pending)
    OVERRIDE   := (override|lift|waive|ignore|disregard|suspend) REF_OR_TARGET
    CONSTRAINT := (do not|don't|never) enter TARGET |
                  (avoid|stay out of|keep out of|stay within|...) TARGET [TEMPORAL]
    CANCEL     := (cancel|drop|abort|remove|stop|scrap|skip) REF_OR_TARGET
    MOVE       := (move|relocate|redirect|shift|send) REF_OR_TARGET to TARGET [TEMPORAL]
    KEEP       := keep REF_OR_TARGET [active] [, but] [only] [as (a|the)? ROLE]
    SET        := (make|set|mark|treat) REF_OR_TARGET [as|the]? PRIORITY | prioritize TARGET
    DECLARE    := add (a )?new KIND called NAME | new KIND NAME
    TASK       := VERB TARGET [ROLE] [PRIORITY] [TEMPORAL]
    REF        := it | that | this | that one | this one | the other one | the previous one |
                  the first one | the last one | T-<n> | C-<n> |
                  the <words> (inspection|survey|patrol|task|restriction|...)
    TARGET     := [the] KIND NAME | NAME KIND | NAME   (NAME = designator token(s))
    ROLE       := backup | fallback | primary | secondary route | reserve | alternate
    PRIORITY   := (top|highest|first|second|secondary|third|lowest|last) priority |
                  priority <n> | (higher|lower) priority
    TEMPORAL   := for <n> UNIT [only] | <n> UNIT only | at HH:MM | from HH:MM to HH:MM |
                  HH:MM-HH:MM | by HH:MM | in <n> UNIT | within <n> UNIT | after <n> UNIT

Declaration rule (DEC-027): a target is ``declared`` only when introduced by
DECLARE, or when it is a bare proper-name form (kind keyword + designator with
no leading article, e.g. "Zone A", "Route Red") that is not among the known
entities. Definite descriptions ("the north tower") are always references.

Anything the grammar does not match raises ``UnparseableUtteranceError``.
Confidence is 1.0 for a full match, 0.6 when a clause was matched only by
the generic TASK fallback with an unknown verb.
"""

import re
from dataclasses import dataclass

from missionstate.parsing.interpreter import UnparseableUtteranceError
from missionstate.schema.enums import Intent, UpdateOperation
from missionstate.schema.interpretation import InterpretationContext
from missionstate.schema.turn import RawItem, RawMention, TurnSemantic

KIND_WORDS = {
    "zone": "zone", "sector": "zone", "region": "zone",
    "area": "area", "field": "area", "site": "area",
    "route": "route", "corridor": "route", "path": "route", "lane": "route",
    "waypoint": "waypoint", "checkpoint": "waypoint", "point": "waypoint",
    "tower": "structure", "building": "structure", "bridge": "structure", "station": "structure",
    "mast": "structure", "depot": "structure", "warehouse": "structure", "hangar": "structure",
    "structure": "structure",
}  # fmt: skip
TASK_VERBS = (
    "take a look at", "keep an eye on", "return to base", "fly along", "look for", "look at",
    "drop off", "go to", "fly to", "proceed to", "head to", "go home", "come back",
    "survey", "scan", "map", "sweep", "inspect", "check", "examine", "patrol", "circle",
    "monitor", "watch", "observe", "search", "find", "track", "follow", "tail", "deliver",
    "bring", "hold", "hover", "wait", "loiter", "return", "rtb", "traverse", "take", "use",
    "fly", "enter", "cross", "transit",
)  # fmt: skip
CANCEL_VERBS = ("cancel", "drop", "abort", "remove", "stop", "scrap", "skip", "delete", "forget")
MOVE_VERBS = ("move", "relocate", "redirect", "shift", "send")
SET_VERBS = ("make", "set", "mark", "treat")
OVERRIDE_VERBS = ("override", "lift", "waive", "ignore", "disregard", "suspend")
CONSTRAINT_PHRASES = (
    "do not enter", "don't enter", "never enter", "avoid", "stay out of", "keep out of",
    "steer clear of", "stay within", "stay inside", "remain within", "remain in", "keep within",
    "do not leave", "keep away from", "stay away from", "keep clear of", "keep distance from",
    "no flights", "no flying", "ground the swarm",
)  # fmt: skip
NO_OP_PHRASES = (
    "ok", "okay", "fine", "roger", "understood", "copy", "no change", "keep that plan",
    "keep the previous plan", "keep the current plan", "keep the plan", "carry on",
)  # fmt: skip
AGAIN_PHRASES = ("do that again", "do it again", "repeat that", "again")
ROLE_RE = (
    r"(?:as (?:a |the )?)?"
    r"(?P<role>backup|fallback|primary|secondary route|reserve|alternate|alternative)"
)
PRIORITY_RE = (
    r"(?P<priority>(?:the )?(?:top|highest|first|second|secondary|third|lowest|last|higher|lower)"
    r"(?: priority| target)?|priority \d+)"
)
UNIT = r"(?:s|secs?|seconds?|m|mins?|minutes?|h|hrs?|hours?)"
CLOCK = r"\d{1,2}:\d{2}"
TEMPORAL_RE = (
    rf"(?P<temporal>(?:only )?for \d+ ?{UNIT}(?: only)?|\d+ ?{UNIT} only|"
    rf"(?:from |between )?{CLOCK} ?(?:to|and|-|until|till) ?{CLOCK}|"
    rf"at {CLOCK}(?: for \d+ ?{UNIT})?|"
    rf"(?:by|before|until|till|no later than) {CLOCK}|"
    rf"(?:in|after|within) \d+ ?{UNIT}(?: for \d+ ?{UNIT})?)"
)
REF_RE = (
    r"(?P<reference>it|that|this|that one|this one|the one|the other one|the previous one|"
    r"(?:that|this) (?:task|restriction|constraint|rule|limit|ban|inspection|survey|patrol|"
    r"search|delivery|flight|monitoring)|"
    r"the earlier one|the first one|the last one|the original one|[TC]-\d+|"
    r"the (?:[a-z]+ ){0,4}(?:inspection|survey|patrol|task|restriction|constraint|rule|limit|ban|"
    r"monitoring|search|delivery|flight|fallback|backup))"
)
_SPLIT = re.compile(r"\s*;\s*|\s*,\s*then\s+|\s+and then\s+")


@dataclass(frozen=True)
class RuleBasedInterpreter:
    name: str = "rules"

    def interpret(self, text: str, turn_id: int, context: InterpretationContext) -> TurnSemantic:
        clauses = [c for c in _SPLIT.split(text.strip()) if c]
        clauses = [sub for c in clauses for sub in _split_and(c)]
        if not clauses:
            raise UnparseableUtteranceError("empty utterance")
        known = {_norm(e.name) for e in context.known_entities} | {
            _norm(a) for e in context.known_entities for a in e.aliases
        }
        items: list[RawItem] = []
        ops: list[UpdateOperation] = []
        intents: list[Intent] = []
        confidence = 1.0
        for clause in clauses:
            c = _clean(_ACK.sub("", _clean(clause)))
            if _norm(c) in NO_OP_PHRASES or not c:
                ops.append(UpdateOperation.NO_OP)
                intents.append(Intent.ACKNOWLEDGE)
                continue
            if _norm(c) in AGAIN_PHRASES:
                items.append(RawItem(action="do that again"))
                ops.append(UpdateOperation.ADD)
                intents.append(Intent.INSTRUCT)
                continue
            try:
                item, op, intent, conf = _clause(c, known)
            except UnparseableUtteranceError:
                if context.pending_question is None or len(clauses) != 1:
                    raise
                # ANSWER := a bare reference / noun phrase while a question is open
                item, op, intent, conf = (
                    RawItem(reference=c),
                    UpdateOperation.MODIFY,
                    Intent.ANSWER_CLARIFICATION,
                    1.0,
                )
            items.append(item)
            ops.append(op)
            intents.append(intent)
            confidence = min(confidence, conf)
        if all(o is UpdateOperation.NO_OP for o in ops):
            return TurnSemantic(
                turn_id=turn_id,
                text=text,
                intent=Intent.ACKNOWLEDGE,
                operation=UpdateOperation.NO_OP,
            )
        operation = _dominant(ops)
        intent = _dominant_intent(intents, operation)
        if context.pending_question and all(i.reference and not i.action for i in items):
            intent = Intent.ANSWER_CLARIFICATION
        return TurnSemantic(
            turn_id=turn_id,
            text=text,
            intent=intent,
            operation=operation,
            items=tuple(items),
            confidence=confidence,
        )


# --- helpers -----------------------------------------------------------------------------


def _norm(s: str) -> str:
    return " ".join(s.lower().split()).strip(" .!?,")


def _clean(s: str) -> str:
    """Collapse whitespace and strip end punctuation but keep the operator's casing."""
    return " ".join(s.split()).strip(" .!?,")


_ACK = re.compile(r"^(?:ok|okay|fine|roger|understood|copy|right|sure|yes)[,!.]?\s+", re.IGNORECASE)


def _split_and(clause: str) -> list[str]:
    """Split ``X and Y`` only when Y starts with a verb (so 'Zone A and Zone B' stays intact)."""
    parts = re.split(r"\s+and\s+", clause)
    out: list[str] = [parts[0]]
    for part in parts[1:]:
        if _starts_with_verb(_norm(part)):
            out.append(part)
        else:
            out[-1] = f"{out[-1]} and {part}"
    return out


def _starts_with_verb(c: str) -> bool:
    c = c.lower()
    heads = (
        TASK_VERBS + CANCEL_VERBS + MOVE_VERBS + SET_VERBS + OVERRIDE_VERBS
        + CONSTRAINT_PHRASES + ("keep", "prioritize", "prioritise", "add", "also", "then")
    )  # fmt: skip
    return any(re.match(rf"{re.escape(h)}(?![a-z])", c) for h in heads)


def _strip_leading(c: str) -> str:
    return re.sub(r"^(?:also|then|now|please|actually|instead|and)\s+", "", c, flags=re.IGNORECASE)


_CONNECTORS = frozenset(
    {"to", "after", "before", "with", "using", "via", "then", "until", "while", "from", "by",
     "not", "no", "never", "without", "but", "except", "excluding", "nor", "rather", "if",
     "unless", "instead", "provided"}
)
RESOURCE_RE = r"(?P<res>(?:uav|uas|drone|sensor|quadcopter)[ -]?[A-Za-z0-9]+(?:-[A-Za-z0-9]+)*)"
_ASSIGN_VERBS = ("assign", "allocate", "task", "use", "send", "dispatch", "have", "tell")


def _mention(text: str, known: set[str], *, declared: bool = False) -> RawMention:
    words = _norm(text).split()
    if not words or _CONNECTORS.intersection(words):
        # Never ground a place from a phrase that still contains clause structure
        # ("UAV-1 to survey Zone A", "Zone B after the survey"): fail loudly instead.
        raise UnparseableUtteranceError(f"cannot isolate a place from {text!r}")
    hint = next((KIND_WORDS[w] for w in words if w in KIND_WORDS), None)
    bare_proper = words[0] not in ("the", "a", "an") and hint is not None and len(words) >= 2
    is_known = _norm(text) in known or _norm(re.sub(r"^(the|a|an) ", "", _norm(text))) in known
    return RawMention(
        text=text.strip(), kind_hint=hint, declared=declared or (bare_proper and not is_known)
    )


def _tail(c: str) -> tuple[str, dict[str, str]]:
    """Peel role / priority / temporal phrases off the end of a clause."""
    found: dict[str, str] = {}
    changed = True
    while changed:
        changed = False
        for key, pattern in (
            ("temporal", TEMPORAL_RE),
            ("role", ROLE_RE),
            ("priority", PRIORITY_RE),
        ):
            m = re.search(
                rf"(?:,? (?:but )?(?:only )?)?(?:as (?:a |the )?)?{pattern}$", c, re.IGNORECASE
            )
            if m and key not in found:
                found[key] = m.group(key).lower()
                c = c[: m.start()].rstrip(" ,")
                changed = True
    return c, found


def _clause(c: str, known: set[str]) -> tuple[RawItem, UpdateOperation, Intent, float]:
    c = _strip_leading(c)

    m = re.fullmatch(
        r"add (?:a )?new (?P<kind>[a-z]+) called (?P<name>.+)|new (?P<kind2>[a-z]+) (?P<name2>.+)",
        c,
        re.IGNORECASE,
    )
    if m:
        kind = (m.group("kind") or m.group("kind2")).lower()
        name = m.group("name") or m.group("name2")
        mention = RawMention(text=name.strip(), kind_hint=KIND_WORDS.get(kind, kind), declared=True)
        return (
            RawItem(target=mention, extra={"declaration": True}),
            UpdateOperation.ADD,
            Intent.INSTRUCT,
            1.0,
        )

    assigned = _assignment(c, known)
    if assigned is not None:
        return assigned, UpdateOperation.ADD, Intent.INSTRUCT, 1.0

    for verb in OVERRIDE_VERBS:
        m = re.fullmatch(rf"{verb} (?:the )?(?P<rest>.+)", c, re.IGNORECASE)
        if m:
            rest = m.group("rest")
            ref = re.fullmatch(REF_RE, rest, re.IGNORECASE)
            item = (
                RawItem(action=verb, reference=rest, precedence=verb)
                if ref or "restriction" in rest or "that" in rest
                else RawItem(action=verb, target=_mention(rest, known), precedence=verb)
            )
            return item, UpdateOperation.OVERRIDE, Intent.REVISE, 1.0

    for phrase in sorted(CONSTRAINT_PHRASES, key=len, reverse=True):
        m = re.fullmatch(rf"{re.escape(phrase)}(?: (?P<rest>.+))?", c, re.IGNORECASE)
        if m:
            rest, tail = _tail(
                m.group("rest") or "",
            )
            item = RawItem(
                constraint=phrase,
                target=_mention(rest, known) if rest else None,
                temporal=tail.get("temporal"),
                negated=phrase.startswith(("do not", "don't", "never")),
            )
            return item, UpdateOperation.ADD, Intent.INSTRUCT, 1.0

    for verb in CANCEL_VERBS:
        m = re.fullmatch(rf"{verb} (?P<rest>.+)", c, re.IGNORECASE)
        if m:
            return (
                _ref_or_target(verb, m.group("rest"), known),
                UpdateOperation.REMOVE,
                Intent.CANCEL,
                1.0,
            )

    for verb in MOVE_VERBS:
        m = re.fullmatch(rf"{verb} (?P<subject>.+?) to (?P<dest>.+)", c, re.IGNORECASE)
        if m:
            dest, tail = _tail(m.group("dest"))
            item = _ref_or_target(verb, m.group("subject"), known)
            item = _with(item, target=_mention(dest, known), **tail)
            return item, UpdateOperation.MODIFY, Intent.REVISE, 1.0

    m = re.fullmatch(r"keep (?P<rest>.+)", c, re.IGNORECASE)
    if m:
        rest, tail = _tail(re.sub(r"\bactive\b", "", m.group("rest")).strip(" ,"))
        item = _ref_or_target("keep", rest, known)
        item = _with(item, **tail)
        op = UpdateOperation.ADD if item.target and item.target.declared else UpdateOperation.MODIFY
        return item, op, Intent.REVISE, 1.0

    m = re.fullmatch(r"prioriti[sz]e (?P<rest>.+)", c, re.IGNORECASE)
    if m:
        return (
            _ref_or_target("prioritize", m.group("rest"), known),
            UpdateOperation.MODIFY,
            Intent.REVISE,
            1.0,
        )

    for verb in SET_VERBS:
        m = re.fullmatch(rf"{verb} (?P<rest>.+)", c, re.IGNORECASE)
        if m:
            rest, tail = _tail(m.group("rest"))
            if not tail:
                break
            item = _with(_ref_or_target(verb, rest, known), **tail)
            return item, UpdateOperation.MODIFY, Intent.REVISE, 1.0

    for verb in sorted(TASK_VERBS, key=len, reverse=True):
        m = re.fullmatch(rf"{re.escape(verb)}(?: (?P<rest>.+))?", c, re.IGNORECASE)
        if m:
            dep = re.fullmatch(
                r"(?P<t>.+?) (?P<rel>after|before) (?P<o>(?!\d).+)", m.group("rest") or "", re.I
            )
            if dep:
                t_rest, tail = _tail(dep.group("t"))
                item = RawItem(
                    action=verb,
                    target=_mention(t_rest, known),
                    relation=dep.group("rel").lower(),
                    related=RawMention(text=dep.group("o").strip()),
                    **tail,
                )
                return item, UpdateOperation.ADD, Intent.INSTRUCT, 1.0
            rest, tail = _tail(m.group("rest") or "")
            target = _mention(rest, known) if rest else None
            item = RawItem(action=verb, target=target, **tail)
            return item, UpdateOperation.ADD, Intent.INSTRUCT, 1.0

    # generic fallback: unknown verb phrase + the last recognisable place phrase -> low confidence
    kinds = "|".join(KIND_WORDS)
    pat = rf"\b(?:(?:the|a|an) )?(?:{kinds})\b(?: \S+)?"
    hits = list(re.finditer(pat, c, re.IGNORECASE))
    if hits and hits[-1].start() > 0:
        verb = c[: hits[-1].start()].strip().lower()
        rest, tail = _tail(c[hits[-1].start() :])
        item = RawItem(action=verb, target=_mention(rest, known), **tail)
        return item, UpdateOperation.ADD, Intent.INSTRUCT, 0.6
    raise UnparseableUtteranceError(f"no grammar rule matches {c!r}")


def _assignment(c: str, known: set[str]) -> RawItem | None:
    """``assign UAV-1 to survey Zone A`` / ``use UAV-1 to ...`` / ``have UAV-1 survey Zone A``.

    Emits one item carrying the raw ``resource`` plus either a task (action + target)
    or a reference to an existing task. Returns ``None`` when ``c`` is not an assignment.
    """
    for verb in _ASSIGN_VERBS:
        m = re.fullmatch(
            rf"{verb} {RESOURCE_RE}(?: to| for)? (?P<rest>.+)", c, re.IGNORECASE
        )
        if not m:
            continue
        name, rest = m.group("res").strip(), m.group("rest").strip()
        kind = "sensor" if name.lower().startswith("sensor") else "uav"
        extra: dict[str, str | int | float | bool | None] = {"kind": kind}
        if re.fullmatch(REF_RE, rest, re.IGNORECASE):
            return RawItem(resource=name, reference=rest, extra=extra)
        for tv in sorted(TASK_VERBS, key=len, reverse=True):
            tm = re.fullmatch(rf"{re.escape(tv)} (?P<rest>.+)", rest, re.IGNORECASE)
            if tm:
                body, tail = _tail(tm.group("rest"))
                return RawItem(
                    action=tv, target=_mention(body, known), resource=name, extra=extra, **tail
                )
        if verb in ("assign", "allocate", "task", "dispatch"):
            body, tail = _tail(rest)
            if not tail:
                # "assign UAV-1 to Zone A": assignment to the (unique) task already there
                return RawItem(resource=name, target=_mention(body, known), extra=extra)
        raise UnparseableUtteranceError(f"cannot interpret the assignment {c!r}")
    return None


def _with(item: RawItem, **fields: object) -> RawItem:
    return RawItem(**{**item.model_dump(), **fields})


def _ref_or_target(verb: str, rest: str, known: set[str]) -> RawItem:
    rest = rest.strip()
    if re.fullmatch(REF_RE, rest, re.IGNORECASE):
        return RawItem(action=verb, reference=rest)
    return RawItem(action=verb, target=_mention(rest, known))


def _dominant(ops: list[UpdateOperation]) -> UpdateOperation:
    for op in (
        UpdateOperation.OVERRIDE,
        UpdateOperation.ADD,
        UpdateOperation.REMOVE,
        UpdateOperation.MODIFY,
    ):
        if op in ops:
            return op
    return UpdateOperation.NO_OP


def _dominant_intent(intents: list[Intent], op: UpdateOperation) -> Intent:
    if op is UpdateOperation.REMOVE and Intent.CANCEL in intents:
        return Intent.CANCEL
    if op in (UpdateOperation.MODIFY, UpdateOperation.OVERRIDE):
        return Intent.REVISE
    return Intent.INSTRUCT
