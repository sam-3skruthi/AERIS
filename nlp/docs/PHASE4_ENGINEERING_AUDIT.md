# Phase 4 engineering audit (2026-11-28/29)

Scope: the limitations the Phase-3 handover left open. Only changes with a clear requirement and
regression coverage were made. Nothing was tuned against the test split.

Verification at the end of this phase: **711 tests pass**, ruff and mypy clean, acceptance
20/20 (rule interpreter), benchmark replay 7,856/7,856 request and state agreement.

## A. Natural-language understanding — unchanged, and still limited

No new language rules were added in this phase. The position is unchanged and must not be
overstated: negation and condition detection are **word lists**, not understanding. They do not
resolve scope. Mixed instructions are refused rather than decomposed. A qualifier the interpreter
drops from its reading cannot be recovered downstream, because nothing later in the pipeline ever
sees the operator's words for it.

The Phase-3 probe moved from 9 of 20 mission-changing phrases to 0 of 20. That probe was written by
the same person who wrote the code it tests, after the code existed. It is **development evidence
only** and is not independent validation of anything.

## B. Place names — the usability cost is not observed on this benchmark

Phase 3 restricted which mentions may **declare** a new place. The open question was whether this
refuses legitimate names. Measured directly over both splits:

| | dev (1,573 turns) | test (1,569 turns) |
|---|---|---|
| Gold declared mentions the rule would reject | **0** | **0** |
| Names the rule grammar would have declared, now rejected | 170 | 192 |

Not one place name that the benchmark's gold actually declares is refused. Every rejection is a
grammar mis-parse that previously became a junk entity, for example:

- `Zone L (also known as sector lima)` — the rule grammar has no alias syntax and would have
  created a place whose *name* was that whole string;
- `Field needs an inspection`, `Tower inspection`, `Depot patrol` — clause text captured by the
  grammar's fallback.

So on this benchmark the rule removes defects rather than capability, which is why development
state-exact agreement rose (772 → 776) even though refusals rose. The cost remains **real but
hypothetical here**: a genuine place called "the old mill pond" cannot be introduced by language and
would have to be declared with a designator name. That trade-off is an author decision; the evidence
says it costs nothing on the data we have.

## C. Backup priorities — the code was right, the documentation was wrong

The disagreement is resolved in favour of the code and the gold, and nothing in the benchmark was
touched. Evidence, recomputed over all 7,856 turns and pinned by a test:

- Gold assigns a priority to an **existing backup task** on exactly **two** turns, `D00505.t04` and
  `D01051.t04` ("Make sector alpha the top priority").
- Gold **never** creates a new backup task carrying a priority (0 turns).

`priority.py` said "Backups are never ranked here". That described the internals of `rerank` — which
builds its renumbering list from active *primary* tasks — but read as a contract that the code does
not implement and gold contradicts. The docstring now states the three distinct cases:

1. a backup is never part of the ordering that gets renumbered;
2. an existing backup that the operator explicitly ranks **is** given that rank;
3. creating a new backup *and* ranking it in one instruction is refused as unsupported, because the
   two statements conflict and gold never does it.

Implementation unchanged; documentation corrected; three regression tests added plus one that pins
the gold evidence so a benchmark regeneration cannot silently drift away from it.

## D. Idempotency across processes — the safety guarantee holds, the ergonomics do not

The documented deployment is one `uvicorn` process and one Streamlit process
(`scripts/run_app.sh`), so multi-process idempotency is **not required today**. What actually
happens with two processes over one SQLite file was measured rather than assumed:

| Situation | Result |
|---|---|
| Second process **restores** the session from the database (it had not served it before) | The stored idempotency keys are restored with it, so the resend returns the **first turn's record**. Correct and clean. |
| Both processes already hold the session in memory | The second process applies the turn in memory, then SQLite refuses the write (`UNIQUE constraint failed: turns.session_id, turns.turn_id`) and the call raises. **No double-apply.** The stored state, history and task list stay correct. |

The second row is safe but ugly: the caller sees a 500, and that process's cached session is now
stale and will keep failing until it re-restores. This is **not fixed** here — the requirement does
not exist under the documented deployment, and evicting the cached session on a write conflict is a
change worth making only when someone actually runs more than one process. Both behaviours are now
pinned by regression tests so a future change cannot quietly weaken them.

Unchanged limitations: keys never expire, and the UI forgets its key on page reload or session
switch.

## E. Resource identity — what the rules actually are

Stated plainly, because the Phase-2 description was spread across several documents:

- **Shape** (always, every deployment): a resource name must look like a designator —
  `uav|uas|drone|quadcopter|sensor`, optional space or hyphen, 1–4 digits, optional letter. So
  `UAV-1` and `sensor 2` are names; `5 minutes`, `this one` and `UAV-Alpha` are not. Call signs are
  deliberately excluded.
- **Roster** (when configured): a UAV must be one the deployment registered. `UAV-1`, `uav 1` and
  `UAV1` are one identifier. The roster is saved per session and reused when the session is restored.
- **Sensors have no registry.** Only the shape check applies to them. A well-formed but unknown
  sensor name is accepted. This is a real gap, not a decision: there is no `SensorRoster`.
- **The evaluation runner has no roster at all** (the benchmark records none), so in every
  experiment only the shape check was active.
- **Language cannot register a resource.** The roster is operator configuration. What language can
  do is unchanged by this phase and comes from the contract: a resource enters the mission state
  through `new_resources` on its **first stated assignment**. "Add a new UAV called UAV-9" is
  unsupported.
- **Registered is not the same as present.** The roster says which names are allowed to appear; the
  mission state lists the resources an instruction has actually assigned. A registered UAV that no
  instruction mentions does not appear in the state.
- `UAV-1` … `UAV-8` is a **demonstration configuration, not a set of real aircraft**. Deployments set
  `MISSIONSTATE_UAV_ROSTER`.

## F. Decision Trace — phrase-to-object mapping, now closed

The manuscript and three handovers recorded that the system could not show which phrase became which
object. That was an exposure gap, not a missing capability: the resolver has always kept an audit
trail of every resolved reference in `SessionContext.bindings`, and it was being thrown away at the
orchestrator boundary.

`TurnRecord` now carries `reference_bindings`: the (expression, object id) pairs decided on that
turn. The Decision Trace lists them — "the survey" → `T-1 (survey Zone A)`, "it" → `T-1` — instead of
the previous note apologising for their absence. Bindings persist and survive a restart. Tested in
both directions, including a turn that refers to nothing.

## G. Items inspected and deliberately not changed

| Item | Finding |
|---|---|
| Error messages for refused qualifier combinations | Already name the offending field, e.g. "a stated detail that cannot be applied here (temporal 'at 10:00')". Left alone. |
| Session restoration after restart | Covered by existing tests and re-exercised by the new idempotency tests; replay-mismatch still fails closed with HTTP 409. |
| Multi-turn cascade failures | Real and unchanged. On the development split, one Phase-3 unsafe commit (`D01185.t06`) is a cascade: an earlier refusal changed the dialogue context. Refusing earlier is not free. |
| Voice and microphone workflow | **Not run.** Needs a person at a microphone. |
| Live Qwen through the UI | **Not run** in the UI. The model was exercised head-less for the development evaluation. |
| Five-section dashboard usability | No first-time-user study has ever been done. The Decision Trace change above is the only UI change this phase. |

## Still open after Phase 4

Negation and condition scope; questions detected by pattern only; interpreter omissions
unrecoverable; no sensor registry; over-refusal (false rejections rise with every correction round);
multi-process idempotency ergonomics; cascade failures; no voice, live-UI or user testing.
