# Remaining correctness audit (2026-11-27)

Before = frozen sprint-1 source; after = phase-2 source. "Model-shaped" means a hand-written reading, which
tests the deterministic core, not a language model.

## Defect record
| area | before | after | tests |
|---|---|---|---|
| A. UAV names | any string became a UAV (**12/12** non-identifiers committed: "5 minutes", "this one", "drone banana", ...) | **0/12**; name must be a designator and, with a roster, registered | `test_phase2_correctness.py` |
| B. Conditions | "Survey Zone C if the weather is clear" committed an unconditional survey of an invented place; "Do not enter Zone D unless cleared" likewise | nothing commits | same |
| B. Replacement | "Instead of patrolling B, survey C" added C and kept the patrol | clarification | same |
| C. Qualifiers | **11/11** model-shaped readings with an ignored field committed (time window with UAV, priority on a restriction, delayed prioritise, ...) | **0/11**; any stated field the chosen branch would not apply refuses the turn | same |
| D. Backup priority | priority on a **new** backup task silently dropped | explicit unsupported. Also refused: demote-to-backup plus priority in one request | same |
| E. Idempotency | none | optional `Idempotency-Key` header | `test_idempotency.py` |

## A. UAV identity: exact semantics
- Shape: `uav|uas|drone|quadcopter|sensor`, optional space or hyphen, 1-4 digits, optional letter.
  Callsigns such as "UAV-Alpha" are therefore refused. This is a deliberate restriction.
- Roster: applies to UAVs, not sensors (no sensor registry exists). `UAV-1`, `uav 1`, `UAV1` match one entry;
  two entries that collapse to the same key are rejected at configuration time.
- App default: `UAV-1`...`UAV-8`, a **demonstration setting, not real aircraft**; set `MISSIONSTATE_UAV_ROSTER`.
  The UI sidebar shows the registered list. The roster is saved per session and used on replay.
- Creation: unchanged contract. A resource enters the state only through `new_resources` on its first stated
  assignment. Language cannot add to the roster. "Add a new UAV called UAV-9" was already unsupported.
- **Library use and the evaluation runner have no roster** (the benchmark records none), so there only the
  shape check applies: an unknown but well-formed name is accepted.

## B. Negation, conditions, replacements
Word-list safeguards, **not** negation or condition understanding. Requested examples through the rule
pipeline: "Do not enter Zone A", "Stay out of Zone B" -> restriction handling; "Don't cancel the survey",
"Do not cancel the task unless the operator confirms", "Survey A but do not enter B" -> nothing committed;
"Instead of patrolling B, survey C" -> clarification; "Keep clear of the restricted area" -> asks which
place. Mixed clauses are not split: nothing partial is committed.

**Measured limit** (`experiments/audit_phase2/post_freeze_probe.py`; 20 wordings written after the source
freeze, nothing changed afterwards; same author, so not independent): rule pipeline **changed the mission
on 9/20** (e.g. "when the fog lifts", "should the wind drop", "weather permitting", "maybe", "tomorrow",
"Should we survey Zone C?", "or Zone D", "Hold fire on surveying"). The text safeguard alone **missed 15/20**
when handed a reading that kept only "survey Zone C"; some of those (postpone, pause) are artificial for that
probe. **Do not claim negation or condition handling is solved.** Questions are committed as commands.

## C. Qualifiers: what is and is not guaranteed
Start, end, duration, deadline, resource, priority, ordering and restriction fields **present in the
reading** are applied or the turn is refused. Five time-phrase forms are checked as preserved on new tasks.
It cannot recover a qualifier the interpreter **omitted** from the reading ("tomorrow" above), and `extra`
keys on ordinary tasks are stored as task parameters without interpretation.

**Cost:** on saved readings, 18 previously correct P-LLM turns and 10 B2 turns are now refused, mostly
because the model put filler words in a field. Rule systems lose none. The rule was **not** relaxed after
seeing this, to avoid further tuning on test. Deciding which filler to tolerate needs dev-split work and a
fresh model run.

## D. Backup priority
Root cause: `_task_item` applied priority only when the role was primary. Benchmark gold **does** rank an
existing backup task ("Make sector alpha the top priority now", 2 train dialogues), so that stays allowed.
A first, broader refusal broke exactly those 2 turns (7,854/7,856) and was narrowed. `priority.py` says
"Backups are never ranked here", which disagrees with gold: a design question for the authors.

## E. Idempotency
Same key + same text and source -> the first record, nothing applied. Same key + different request -> 422.
Key and turn are written in one SQLite transaction (separate table; existing records and clients unaffected)
and survive restart. Transient `ERROR` and `NOT_UNDERSTOOD` results are not cached. 16 concurrent resends
applied once. The UI reuses the key when an unanswered instruction is sent again.
**Limits:** one API process only; keys never expire; the UI forgets the key on page reload or session switch.

## Verification
652 tests pass, ruff and mypy (`src`) clean, acceptance script 20/20 (rule interpreter), benchmark
validation 7,856/7,856. These tests were written with the fixes; they show the listed defects are closed,
not that the system is correct. **Not run:** live language model, voice, human users.

## Still open
Incomplete negation and condition detection; questions treated as commands; interpreter omissions; no sensor
registry; over-refusal above; multi-process idempotency; the Decision Trace cannot map phrases to objects.
