# Context / grounding layer (Task 3)

Code: `src/missionstate/context/` — `vocabulary.py` (raw→canonical tables),
`registry.py` (entity registry), `temporal.py`, `priority.py`,
`references.py` (antecedent resolution), `session.py` (session context +
pending clarification), `resolver.py` (`ContextResolver`).

## 1. Position and protocol

```
TurnSemantic (raw, from parsing/)
      │  ContextResolver.resolve(turn, session)          pure
      ▼
Resolution(request: UpdateRequest, session', referenced)
      │  state.apply(session.state, request, validator)   engine + validation
      ▼
TransitionResult
      │  session'.observe(result, referenced)            salience, last committed, state
      ▼
SessionContext (next turn)
```

`context/` never constructs or mutates `MissionState`; it never imports the
engine (boundary test). All session knowledge is in the immutable
`SessionContext`: current state, per-turn **salience** groups (ids created /
changed / referenced, newest first), **last referenced** object per kind,
**last committed** request, **pending clarification**, and an audit trail of
bindings `(turn_id, expression, id)`.

## 2. What each component does

| Component | Responsibility | Failure mode |
|---|---|---|
| `vocabulary` | raw verb / restriction / role / relation / kind → canonical member; **change verbs** (move, cancel, keep, make, prioritize, again, override) are separated from task actions | `UnsupportedError` → `UNSUPPORTED_REQUEST` |
| `registry` | `candidates()`: mention → existing entities (name, alias, kind + distinguishing-word subset), **never creates**; `declare()`: new entity with deterministic id `<kind>-<SLUG>` only for an explicitly introduced mention (`RawMention.declared`, DEC-027) | several → `NEEDS_CLARIFICATION` + `reference_conflict`; none and not declared → `NEEDS_CLARIFICATION`; unknown kind on declare → unsupported |
| `temporal` | phrase → `TimeWindow` (relative seconds, clock times, ISO absolute) | unparseable → unsupported |
| `priority` | phrase → `PriorityDirective`; `rerank()` expands it into **explicit** `TaskChange`s (insert at position, dense renumbering) | unknown phrase → unsupported |
| `references` | expression → exactly one id: explicit id → descriptive filter → modifiers (other / previous / first / last) → salience → unique-in-mission | `AmbiguousReferenceError` → `NEEDS_CLARIFICATION` + `reference_conflict` + pending; `UnresolvedReferenceError` → `NEEDS_CLARIFICATION` + empty `reference_conflict` |
| `resolver` | per raw item: override / constraint / relation-or-dependency / change verb / task action / attribute-only; assembles the payload; derives the canonical operation from grounded content | see above; missing information → `NEEDS_CLARIFICATION` without conflict |

Operation derivation (DEC-025): OVERRIDE if any override target; else ADD if
anything is created; else REMOVE if only removals; else MODIFY if changes or
attachments; else NO_OP. The parser's operation is a hint only.

## 3. Pending clarification (audit B3)

When a reference is ambiguous the resolver stores
`PendingClarification(turn, expression, kind, candidates, question)`. On the
next turn it first tries to read that turn as an **answer**: any mention or
reference in it that resolves to exactly one of the candidates (by
description "the patrol", by place "Zone A", or by id "T-2") binds the
original expression and the original turn is re-resolved with that binding.
An explicit `answer_clarification` that still does not pick one re-asks. Any
other instruction clears the pending slot (the operator moved on).

## 4. Assumptions (DEC-024) — each is a documented, revisable convention

| # | Assumption | Where |
|---|---|---|
| A1 | Bare clock times ("10:00", "10:00-11:00") are **mission-day clock offsets** (seconds since 00:00 of the mission day), not wall-clock datetimes; only full ISO-8601 with offset is absolute. Matches A9 (10:00 → 36000 s). | `temporal.py` |
| A2 | "enter / go to / fly to / cross" → `traverse`. | `vocabulary.py` |
| A3 | "keep X as backup" with no task on X: routes become a backup `traverse`; anything else asks "what should be done at X?". | `resolver._change_item` |
| A4 | ~~dominant-action inference~~ **Removed (DEC-028)**: "prioritize X" with no task on X asks "what should be done at X?". | `resolver._change_item` |
| A5 | Rank words: top/highest/first → 1; second/secondary → 2; …; lowest/last → end; "priority N" → N; higher/lower → ±1. "Top" = insert at position 1 and renumber densely; other tasks shift by one at most. | `priority.py` |
| A6 | Setting a task to `backup` clears its priority; backups are never ranked. | `resolver._apply_attributes` |
| A7 | A window stated for a task that already has exactly one window **replaces** it (A9); otherwise a new window is attached. | `resolver.window_for` |
| A8 | ~~replay~~ **Unresolved (DEC-029)**: "do that again" asks; repetition semantics are undefined. | `resolver._change_item` |
| A9 | New entities only on **declaration** (DEC-027): kind from `kind_hint` or a kind keyword; id = kind prefix + slug of the distinguishing words ("North Tower" → `S-NORTH`). Plain mentions never create. | `registry.py` |
| A10 | Salience = ids created/changed/referenced in a turn; a pronoun resolves to the newest salient group only if that group has exactly one object of the right kind. | `session.observe`, `references` |
| A11 | Reference kind is task by default; constraint when the expression contains restriction/constraint/rule/limit/ban or the turn is an OVERRIDE. | `resolver._item` |
| A12 | The parser's `operation` is a hint; the canonical operation is derived from what was grounded (DEC-025). | `resolver._Draft.operation` |

## 5. Where deterministic resolution is insufficient (honest limits)

| Case | Behaviour today | Why deterministic rules cannot do better |
|---|---|---|
| "Do that again" | `NEEDS_CLARIFICATION` (DEC-029) | repetition semantics (a second pass? a repeat count?) are a contract/dataset decision, not a resolution one |
| "Prioritize Zone C" with no Zone C task | `NEEDS_CLARIFICATION` (DEC-028) | the *action* is unstated; inferring it from the mission is guessing — kept only as a rejected/experimental alternative |
| "Also inspect the north tower" when no tower is known | `NEEDS_CLARIFICATION` + empty `reference_conflict` (DEC-027) | a definite description is a reference; whether a first mention *introduces* an entity is a judgement the interpreter must make explicitly (`declared`) |
| Pronoun after a turn that touched several objects | asks, listing the group | correct by policy (never guess), but frequent; an LLM would use discourse cues |
| Descriptive reference matching several tasks on the same entity ("the Zone A task" with survey + patrol on Zone A) | asks | no further symbolic cue |
| Negated actions with objects ("don't survey Zone A anymore") | `remove` only via change verb / `negated` on a reference; negated *action* + target maps to a constraint (`do not <verb>`) which is unsupported unless the verb is an entering verb | requires the parser to label cancellations as `negated` on a reference |
| Relative priority for a new task ("a bit more important than the patrol") | unsupported | needs comparative parsing against a named task |
| Temporal phrases beyond the grammar ("before dusk", "after the storm") | unsupported | needs world knowledge / wall-clock — deliberately out of scope (Q6) |
| Clock times across midnight, time zones | not modelled | A1 convention only |
| Entity mentions without a kind keyword or hint ("the thing over there") | unsupported | the parser must supply `kind_hint` |
| Two entities with identical names | `find` returns none → new-entity attempt fails → unsupported | needs disambiguating attributes |
| Compound "cancel X and do Y instead" | works only as separate items with a REMOVE verb and a task action; the derived operation is ADD (creation wins) | DEC-019: compound turns are a **known representation issue** to revisit during dataset/schema design; no further compound semantics will be added without a test/spec need |

## 6. Tests

`tests/unit/test_context_components.py` (46): vocabulary, registry (exact,
alias, kind+words, new entity determinism, never-guess), temporal grammar,
priority phrases and re-ranking. `tests/integration/test_context_resolution.py`
(28): all nine required utterances, aliases, pronouns, demonstratives ("that",
"that one", "the other one", "the previous one", "the first one"), explicit ids,
multiple candidates → clarification, unresolved references, clarification
continuation (by description, by place, by id, ambiguous answer, moving on),
unsupported concepts (action, temporal, priority), determinism, and purity.
