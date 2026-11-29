"""``MissionOrchestrator`` - the production text -> state pipeline.

    text -> SemanticInterpreter -> ContextResolver -> UpdateRequest
         -> RuleValidator -> state.apply -> new immutable MissionState (or unchanged)
         -> TurnRecord (history + provenance) + operator message

The interpreter (possibly an LLM) only produces a raw ``TurnSemantic``. Grounding,
validation, and every state transition are deterministic. A session is only updated
after a fully successful pipeline run, so any failure leaves state *and* context
exactly as they were (the failed turn is still recorded in the history).
"""

import hashlib
import threading
import time
import uuid
from dataclasses import dataclass, field
from typing import Literal

from missionstate.context import ContextResolver, SessionContext
from missionstate.context.resources import UavRoster
from missionstate.orchestration.models import TurnRecord, TurnStatus
from missionstate.orchestration.store import CorruptSessionError, SessionStore
from missionstate.parsing.interpreter import ParserError, SemanticInterpreter
from missionstate.parsing.rules import RuleBasedInterpreter
from missionstate.schema.enums import Intent, TransitionOutcome, UpdateOperation, ValidationOutcome
from missionstate.schema.interpretation import InterpretationContext
from missionstate.schema.mission_state import MissionState
from missionstate.schema.transition import StateDiff, TransitionResult
from missionstate.schema.turn import TurnSemantic
from missionstate.state import apply
from missionstate.validation import RuleValidator

MAX_UTTERANCE_CHARS = 1000
_ACK_PARSER = RuleBasedInterpreter()


def _is_acknowledgement(text: str) -> bool:
    """Deterministic check: does the rule grammar itself treat ``text`` as a pure NO_OP phrase?"""
    try:
        turn = _ACK_PARSER.interpret(text, 1, InterpretationContext.empty())
    except ParserError:
        return False
    return turn.operation is UpdateOperation.NO_OP


class UnknownSessionError(KeyError):
    """No session with this id."""


class IdempotencyKeyReusedError(ValueError):
    """An idempotency key was sent again with a different instruction."""


def _fingerprint(text: str, input_source: str) -> str:
    return hashlib.sha256(f"{input_source}\n{text.strip()}".encode()).hexdigest()


# Nothing was applied and the cause may be transient, so a resend must be allowed to run again.
_NOT_CACHED = frozenset({TurnStatus.ERROR, TurnStatus.NOT_UNDERSTOOD})


@dataclass
class MissionSession:
    """Per-session mutable holder; the contained ``SessionContext`` itself is immutable."""

    session_id: str
    context: SessionContext
    history: list[TurnRecord] = field(default_factory=list)
    snapshots: list[MissionState] = field(default_factory=list)  # snapshots[v] = state version v
    turn_no: int = 0
    strict_salience: bool = False
    uav_roster: UavRoster | None = None
    idempotency: dict[str, tuple[str, int]] = field(default_factory=dict)  # key -> (hash, turn)
    lock: threading.Lock = field(default_factory=threading.Lock, repr=False)

    @property
    def state(self) -> MissionState:
        return self.context.state


class MissionOrchestrator:
    def __init__(
        self,
        interpreter: SemanticInterpreter,
        validator: RuleValidator | None = None,
        resolver: ContextResolver | None = None,
        store: SessionStore | None = None,
        strict_salience: bool = True,
        uav_roster: UavRoster | None = None,
    ) -> None:
        """``strict_salience`` (application default) makes pronouns ask for clarification instead of
        reaching back to an older turn's entity; the flag is stored per session so restored
        sessions replay under the mode they were created with."""
        self.store = store
        self.interpreter = interpreter
        self.validator = validator or RuleValidator()
        self.resolver = resolver or ContextResolver(
            strict_salience=strict_salience, uav_roster=uav_roster
        )
        self.uav_roster = self.resolver.uav_roster
        self.strict_salience = self.resolver.strict_salience
        self._sessions: dict[str, MissionSession] = {}
        self._registry_lock = threading.Lock()

    # --- sessions -------------------------------------------------------------

    def create_session(self, session_id: str | None = None) -> MissionSession:
        sid = session_id or f"S-{uuid.uuid4().hex[:8]}"
        ctx = SessionContext.start(f"M-{sid}")
        session = MissionSession(
            session_id=sid, context=ctx, snapshots=[ctx.state],
            strict_salience=self.strict_salience, uav_roster=self.uav_roster,
        )  # fmt: skip
        with self._registry_lock:
            if sid in self._sessions or (self.store and self.store.exists(sid)):
                raise ValueError(f"session {sid!r} already exists")
            if self.store:
                self.store.create_session(
                    sid, self.interpreter.name, ctx.state, self.strict_salience,
                    uav_roster=None if self.uav_roster is None else self.uav_roster.names,
                )  # fmt: skip
            self._sessions[sid] = session
        return session

    def session(self, session_id: str) -> MissionSession:
        with self._registry_lock:
            found = self._sessions.get(session_id)
            if found is None and self.store is not None:
                found = self._restore(session_id)
        if found is None:
            raise UnknownSessionError(session_id)
        return found

    def _resolver_for(self, strict: bool, roster: UavRoster | None) -> ContextResolver:
        """A session is always resolved under the mode and roster it was created with."""
        if (self.resolver.strict_salience, self.resolver.uav_roster) == (strict, roster):
            return self.resolver
        return ContextResolver(strict_salience=strict, uav_roster=roster)

    def session_ids(self) -> list[str]:
        ids = list(self._sessions)
        if self.store:
            ids += [i for i in self.store.session_ids() if i not in self._sessions]
        return ids

    def _restore(self, session_id: str) -> MissionSession | None:
        """Rebuild a stored session by deterministic replay (the model is NOT called)."""
        assert self.store is not None
        stored = self.store.load(session_id)
        if stored is None:
            return None
        roster = None if stored.uav_roster is None else UavRoster(stored.uav_roster)
        ctx = SessionContext.start(stored.states[0].mission_id)
        snapshots = [ctx.state]
        for rec in stored.records:
            if rec.interpretation is None or rec.status is TurnStatus.ERROR:
                continue  # nothing was applied for this turn originally
            res = self._resolver_for(stored.strict_salience, roster).resolve(
                rec.interpretation, ctx
            )
            result = apply(ctx.state, res.request, validator=self.validator)
            ctx = res.session.observe(result, res.referenced, utterance=rec.utterance)
            if result.outcome is TransitionOutcome.COMMITTED:
                snapshots.append(result.state_after)
        if tuple(snapshots) != stored.states:
            raise CorruptSessionError(
                f"session {session_id!r}: replayed states differ from the stored snapshots"
            )
        session = MissionSession(
            session_id=session_id, context=ctx, history=list(stored.records),
            snapshots=snapshots, turn_no=len(stored.records),
            strict_salience=stored.strict_salience, uav_roster=roster,
            idempotency=dict(stored.idempotency),
        )  # fmt: skip
        self._sessions[session_id] = session
        return session

    def state(self, session_id: str) -> MissionState:
        return self.session(session_id).state

    def history(self, session_id: str) -> tuple[TurnRecord, ...]:
        return tuple(self.session(session_id).history)

    def state_at(self, session_id: str, version: int) -> MissionState:
        snaps = self.session(session_id).snapshots
        if not 0 <= version < len(snaps):
            raise IndexError(f"no state version {version}")
        return snaps[version]

    # --- one turn -----------------------------------------------------------------

    def submit(
        self,
        session_id: str,
        text: str,
        *,
        input_source: Literal["text", "voice"] = "text",
        raw_transcript: str | None = None,
        idempotency_key: str | None = None,
    ) -> TurnRecord:
        """Run one operator turn. Voice input is only a *source label*: the confirmed text
        takes exactly the same interpreter/validator/engine path as typed text.

        With ``idempotency_key``, a resend returns the first turn's record and applies nothing.
        The guarantee holds for one API process (sessions are cached in memory)."""
        s = self.session(session_id)
        with s.lock:
            if idempotency_key is None:
                return self._submit_locked(s, text, input_source, raw_transcript)
            digest = _fingerprint(text, input_source)
            if idempotency_key in s.idempotency:
                seen, turn_id = s.idempotency[idempotency_key]
                if seen != digest:
                    raise IdempotencyKeyReusedError(
                        "this idempotency key was already used for a different instruction"
                    )
                return next(r for r in s.history if r.turn_id == turn_id)
            return self._submit_locked(
                s, text, input_source, raw_transcript, (idempotency_key, digest)
            )

    def _submit_locked(
        self,
        s: MissionSession,
        text: str,
        input_source: Literal["text", "voice"] = "text",
        raw_transcript: str | None = None,
        idempotency: tuple[str, str] | None = None,
    ) -> TurnRecord:
        src = (input_source, raw_transcript)
        started = time.perf_counter()
        s.turn_no += 1
        turn_id = s.turn_no
        utterance = text.strip()
        v0 = s.state.state_version

        def fail(status: TurnStatus, message: str, error: str | None, **kw: object) -> TurnRecord:
            return self._record(
                s, started, turn_id, utterance, status=status, message=message, error=error,
                version_before=v0, version_after=v0, src=src, **kw,  # type: ignore[arg-type]
            )  # fmt: skip

        if not utterance or len(utterance) > MAX_UTTERANCE_CHARS:
            return fail(
                TurnStatus.NOT_UNDERSTOOD,
                f"Please enter an instruction of 1-{MAX_UTTERANCE_CHARS} characters. "
                "Mission state is unchanged.",
                "invalid_input_length",
            )

        try:
            turn = self.interpreter.interpret(
                utterance, turn_id, s.context.interpretation_context()
            )
        except ParserError as err:
            return fail(
                TurnStatus.NOT_UNDERSTOOD,
                "I could not safely interpret that instruction, so nothing was changed. "
                "Please rephrase it.",
                f"{type(err).__name__}: {err}",
            )
        except Exception as err:  # an adapter bug or crash: record it, never commit
            return fail(
                TurnStatus.ERROR,
                "The interpreter failed; mission state is unchanged.",
                f"{type(err).__name__}: {err}",
            )

        note: str | None = None
        if turn.operation is UpdateOperation.NO_OP and not _is_acknowledgement(utterance):
            # An interpreter (e.g. a small LLM) may answer NO_OP for an instruction it did not
            # understand. Reporting "nothing needed to change" would hide that, so only genuine
            # acknowledgements may be NO_OP; anything else becomes an explicit clarification.
            turn = TurnSemantic(
                turn_id=turn_id,
                text=utterance,
                intent=Intent.OTHER,
                operation=UpdateOperation.CLARIFY,
                needs_clarification=True,
                clarification_reason=(
                    "I could not tell what change you want. Please restate the instruction "
                    "(for example: 'Survey Zone A.')."
                ),
                confidence=turn.confidence,
            )
            note = (
                "interpreter returned NO_OP for a non-acknowledgement; downgraded to clarification"
            )

        try:
            resolution = self._resolver_for(s.strict_salience, s.uav_roster).resolve(
                turn, s.context
            )
            result = apply(s.state, resolution.request, validator=self.validator)
            new_ctx = resolution.session.observe(result, resolution.referenced, utterance=utterance)
        except Exception as err:  # deterministic-core bug: contain, never commit
            return fail(
                TurnStatus.ERROR,
                "Internal error while processing the instruction; mission state is unchanged.",
                f"{type(err).__name__}: {err}",
                interpretation=turn,
            )

        status, message = self._explain(result)
        bindings = tuple(
            (expression, ident) for tid, expression, ident in new_ctx.bindings if tid == turn_id
        )
        record = self._record(
            s, started, turn_id, utterance, status=status, message=message, error=note,
            interpretation=turn, result=result, resolved_ids=resolution.referenced,
            reference_bindings=bindings,
            version_before=result.state_before.state_version,
            version_after=result.state_after.state_version, src=src, idempotency=idempotency,
        )  # fmt: skip
        # Memory advances only after the turn is durably stored (if storing raises, nothing moved).
        s.context = new_ctx
        if result.outcome is TransitionOutcome.COMMITTED:
            s.snapshots.append(result.state_after)
        return record

    # --- helpers ------------------------------------------------------------------

    def _record(
        self,
        s: MissionSession,
        started: float,
        turn_id: int,
        utterance: str,
        *,
        status: TurnStatus,
        message: str,
        error: str | None,
        version_before: int,
        version_after: int,
        src: tuple[Literal["text", "voice"], str | None],
        interpretation: TurnSemantic | None = None,
        result: TransitionResult | None = None,
        resolved_ids: tuple[str, ...] = (),
        reference_bindings: tuple[tuple[str, str], ...] = (),
        idempotency: tuple[str, str] | None = None,
    ) -> TurnRecord:
        diff: StateDiff | None = result.diff if result else None
        rec = TurnRecord(
            session_id=s.session_id,
            turn_id=turn_id,
            utterance=utterance,
            input_source=src[0],
            raw_transcript=src[1],
            interpreter=getattr(self.interpreter, "name", type(self.interpreter).__name__),
            interpretation=interpretation,
            request=result.request if result else None,
            operation=result.request.operation if result else None,
            validation=result.validation if result else None,
            transition=result.outcome if result else TransitionOutcome.NOT_APPLIED,
            status=status,
            conflicts=result.conflicts if result else (),
            clarification=result.clarification if result else None,
            resolved_ids=resolved_ids,
            reference_bindings=reference_bindings,
            version_before=version_before,
            version_after=version_after,
            diff=diff,
            message=message,
            error=error,
            latency_ms=round((time.perf_counter() - started) * 1000, 2),
        )
        committed = (
            result.state_after if result and result.outcome is TransitionOutcome.COMMITTED else None
        )
        if status in _NOT_CACHED:
            idempotency = None
        if self.store:
            try:
                self.store.append_turn(rec, committed, idempotency)
            except Exception:
                s.turn_no -= 1  # the turn does not exist; keep ids contiguous for replay
                raise
        s.history.append(rec)
        if idempotency is not None:
            s.idempotency[idempotency[0]] = (idempotency[1], rec.turn_id)
        return rec

    @staticmethod
    def _explain(result: TransitionResult) -> tuple[TurnStatus, str]:
        v = result.validation
        if v is ValidationOutcome.NEEDS_CLARIFICATION:
            q = result.clarification or "Could you clarify the instruction?"
            return TurnStatus.NEEDS_CLARIFICATION, f"{q} Mission state is unchanged."
        if v is ValidationOutcome.UNSUPPORTED_REQUEST:
            what = ", ".join(result.request.unsupported_concepts) or "that request"
            return (
                TurnStatus.UNSUPPORTED,
                f"Not supported: {what}. It is outside the mission ontology; "
                "mission state is unchanged.",
            )
        if v is ValidationOutcome.INVALID_REQUEST:
            why = "; ".join(f"{c.type.value}: {c.detail}" for c in result.conflicts)
            return TurnStatus.REJECTED_CONFLICT, f"Rejected - {why}. Mission state is unchanged."
        if result.outcome is TransitionOutcome.NO_CHANGE:
            return TurnStatus.NO_CHANGE, "Understood; nothing needed to change."
        d = result.diff
        parts = [
            *(f"added {i}" for i in d.added),
            *(f"removed {i}" for i in d.removed),
            *(f"changed {c.object_id} ({', '.join(f.path for f in c.changes)})" for c in d.changed),
        ]
        return (
            TurnStatus.COMMITTED,
            f"Applied: {'; '.join(parts)}. Mission state is now v{d.version_after}.",
        )
