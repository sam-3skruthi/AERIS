"""FastAPI surface over the production ``MissionOrchestrator`` (no logic of its own).

Run:  MISSIONSTATE_INTERPRETER=rules|ollama|auto uvicorn missionstate.api.app:create_app --factory
"""

import os
from typing import Literal

from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel, Field

from missionstate.context.resources import UavRoster
from missionstate.orchestration import (
    CorruptSessionError,
    IdempotencyKeyReusedError,
    MissionOrchestrator,
    SessionStore,
    TurnRecord,
    UnknownSessionError,
)
from missionstate.parsing import RuleBasedInterpreter, SemanticInterpreter
from missionstate.schema import MissionState, StateDiff


def build_interpreter(kind: str | None = None) -> SemanticInterpreter:
    """``rules`` | ``ollama`` | ``auto``.

    ``ollama`` is strict: if the runtime is down, every turn fails safely (NOT_UNDERSTOOD).
    ``auto`` checks the Ollama server and model once at startup and otherwise falls back to the
    rule interpreter, labelled as such in the interpreter name (never pretending to be the LLM).
    """
    kind = (kind or os.environ.get("MISSIONSTATE_INTERPRETER", "rules")).lower()
    if kind == "rules":
        return RuleBasedInterpreter()
    if kind in ("ollama", "auto"):
        from missionstate.parsing.ollama import OllamaConfig, ollama_available, ollama_interpreter

        cfg = OllamaConfig()
        if kind == "ollama":
            return ollama_interpreter(cfg)
        if ollama_available(cfg):
            return ollama_interpreter(cfg)
        return RuleBasedInterpreter(name="rules[fallback: Ollama/model unavailable]")
    raise ValueError(f"unknown interpreter {kind!r} (expected 'rules', 'ollama' or 'auto')")


# A demonstration default, not real aircraft. Deployments set MISSIONSTATE_UAV_ROSTER.
DEFAULT_UAV_ROSTER = "UAV-1,UAV-2,UAV-3,UAV-4,UAV-5,UAV-6,UAV-7,UAV-8"


def default_uav_roster() -> UavRoster:
    """Registered UAVs for new sessions (comma-separated; empty registers none)."""
    raw = os.environ.get("MISSIONSTATE_UAV_ROSTER", DEFAULT_UAV_ROSTER)
    return UavRoster(tuple(name.strip() for name in raw.split(",") if name.strip()))


def default_db_path() -> str:
    return os.environ.get("MISSIONSTATE_DB", "var/sessions.sqlite3")


class InstructionIn(BaseModel):
    text: str = Field(max_length=5000)
    input_source: Literal["text", "voice"] = "text"
    raw_transcript: str | None = None


class SessionOut(BaseModel):
    session_id: str
    interpreter: str


class ContextOut(BaseModel):
    session_id: str
    interpreter: str
    strict_salience: bool
    state_version: int
    turns: int
    pending_question: str | None
    uav_roster: list[str] | None


def create_app(orchestrator: MissionOrchestrator | None = None) -> FastAPI:
    orch = orchestrator or MissionOrchestrator(
        build_interpreter(), store=SessionStore(default_db_path()), uav_roster=default_uav_roster()
    )
    app = FastAPI(title="MissionState-NLP", version="0.1.0")

    def _sid(session_id: str) -> str:
        try:
            orch.session(session_id)
        except UnknownSessionError:
            raise HTTPException(404, f"unknown session {session_id!r}") from None
        except CorruptSessionError as err:  # fail closed: never serve a state replay disagrees with
            raise HTTPException(409, str(err)) from None
        return session_id

    @app.get("/health")
    def health() -> dict[str, str]:
        return {"status": "ok", "interpreter": getattr(orch.interpreter, "name", "?")}

    @app.get("/sessions", response_model=list[str])
    def list_sessions() -> list[str]:
        return orch.session_ids()

    @app.post("/sessions", response_model=SessionOut)
    def create_session() -> SessionOut:
        s = orch.create_session()
        return SessionOut(session_id=s.session_id, interpreter=orch.interpreter.name)

    @app.post("/sessions/{session_id}/instructions", response_model=TurnRecord)
    def submit(
        session_id: str,
        body: InstructionIn,
        idempotency_key: str | None = Header(default=None, min_length=1, max_length=200),
    ) -> TurnRecord:
        try:
            return orch.submit(
                _sid(session_id),
                body.text,
                input_source=body.input_source,
                raw_transcript=body.raw_transcript,
                idempotency_key=idempotency_key,
            )
        except IdempotencyKeyReusedError as err:
            raise HTTPException(422, str(err)) from None

    @app.get("/sessions/{session_id}/state", response_model=MissionState)
    def state(session_id: str, version: int | None = None) -> MissionState:
        sid = _sid(session_id)
        try:
            return orch.state(sid) if version is None else orch.state_at(sid, version)
        except IndexError as err:
            raise HTTPException(404, str(err)) from None

    @app.get("/sessions/{session_id}/context", response_model=ContextOut)
    def context(session_id: str) -> ContextOut:
        s = orch.session(_sid(session_id))
        pending = s.context.pending
        return ContextOut(
            session_id=s.session_id,
            interpreter=orch.interpreter.name,
            strict_salience=s.strict_salience,
            state_version=s.state.state_version,
            turns=len(s.history),
            pending_question=pending.question if pending else None,
            uav_roster=None if s.uav_roster is None else list(s.uav_roster.names),
        )

    @app.get("/sessions/{session_id}/history", response_model=list[TurnRecord])
    def history(session_id: str) -> list[TurnRecord]:
        return list(orch.history(_sid(session_id)))

    @app.get("/sessions/{session_id}/diffs", response_model=list[StateDiff])
    def diffs(session_id: str) -> list[StateDiff]:
        return [r.diff for r in orch.history(_sid(session_id)) if r.diff and not r.diff.is_empty]

    return app
