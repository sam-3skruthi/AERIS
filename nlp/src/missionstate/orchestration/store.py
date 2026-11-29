"""SQLite persistence for sessions (stdlib only; no extra infrastructure).

Stored per session: metadata, every ``TurnRecord`` (JSON) and every committed state version (JSON).
Restoring does NOT call the language model again: it deterministically replays the stored
``TurnSemantic`` of each interpreted turn through the resolver and engine, rebuilding the exact
``SessionContext`` (salience, pending clarification, bindings), then cross-checks the rebuilt states
against the stored snapshots. Any mismatch raises ``CorruptSessionError`` instead of silently
serving a different state.
"""

import json
import sqlite3
import threading
from collections.abc import Iterable
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path

from missionstate.orchestration.models import TurnRecord
from missionstate.schema.mission_state import MissionState

SCHEMA = """
CREATE TABLE IF NOT EXISTS sessions (
  session_id TEXT PRIMARY KEY, created_utc TEXT NOT NULL, interpreter TEXT NOT NULL,
  strict_salience INTEGER NOT NULL DEFAULT 0);
CREATE TABLE IF NOT EXISTS turns (
  session_id TEXT NOT NULL, turn_id INTEGER NOT NULL, record_json TEXT NOT NULL,
  PRIMARY KEY (session_id, turn_id));
CREATE TABLE IF NOT EXISTS session_rosters (
  session_id TEXT PRIMARY KEY, roster_json TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS idempotency (
  session_id TEXT NOT NULL, key TEXT NOT NULL, request_sha256 TEXT NOT NULL,
  turn_id INTEGER NOT NULL, PRIMARY KEY (session_id, key));
CREATE TABLE IF NOT EXISTS states (
  session_id TEXT NOT NULL, version INTEGER NOT NULL, state_json TEXT NOT NULL,
  PRIMARY KEY (session_id, version));
"""


class CorruptSessionError(RuntimeError):
    """Stored history does not reproduce the stored states."""


@dataclass(frozen=True)
class StoredSession:
    session_id: str
    created_utc: str
    interpreter: str
    strict_salience: bool
    records: tuple[TurnRecord, ...]
    states: tuple[MissionState, ...]  # index = state_version
    uav_roster: tuple[str, ...] | None = None  # None: no roster (including older databases)
    idempotency: tuple[tuple[str, tuple[str, int]], ...] = ()  # (key, (request hash, turn))


class SessionStore:
    def __init__(self, path: str | Path = ":memory:") -> None:
        if str(path) != ":memory:":
            Path(path).expanduser().parent.mkdir(parents=True, exist_ok=True)
        self._db = sqlite3.connect(str(path), check_same_thread=False)
        self._lock = threading.Lock()
        with self._lock:
            self._db.executescript(SCHEMA)
            cols = {r[1] for r in self._db.execute("PRAGMA table_info(sessions)")}
            if "strict_salience" not in cols:  # databases written before strict mode existed
                self._db.execute(
                    "ALTER TABLE sessions ADD COLUMN strict_salience INTEGER NOT NULL DEFAULT 0"
                )
            self._db.commit()

    def create_session(
        self,
        session_id: str,
        interpreter: str,
        initial: MissionState,
        strict_salience: bool = False,
        *,
        uav_roster: tuple[str, ...] | None = None,
    ) -> None:
        with self._lock, self._db:
            self._db.execute(
                "INSERT INTO sessions (session_id, created_utc, interpreter, strict_salience) "
                "VALUES (?,?,?,?)",
                (session_id, datetime.now(UTC).isoformat(), interpreter, int(strict_salience)),
            )
            if uav_roster is not None:
                self._db.execute(
                    "INSERT INTO session_rosters VALUES (?,?)",
                    (session_id, json.dumps(list(uav_roster))),
                )
            self._db.execute(
                "INSERT INTO states VALUES (?,?,?)",
                (session_id, initial.state_version, initial.model_dump_json()),
            )

    def append_turn(
        self,
        record: TurnRecord,
        committed_state: MissionState | None,
        idempotency: tuple[str, str] | None = None,
    ) -> None:
        """Atomically store the turn, its new state version and its idempotency key."""
        with self._lock, self._db:
            self._db.execute(
                "INSERT INTO turns VALUES (?,?,?)",
                (record.session_id, record.turn_id, record.model_dump_json()),
            )
            if idempotency is not None:
                self._db.execute(
                    "INSERT INTO idempotency VALUES (?,?,?,?)",
                    (record.session_id, idempotency[0], idempotency[1], record.turn_id),
                )
            if committed_state is not None:
                self._db.execute(
                    "INSERT OR REPLACE INTO states VALUES (?,?,?)",
                    (record.session_id, committed_state.state_version,
                     committed_state.model_dump_json()),
                )  # fmt: skip

    def session_ids(self) -> list[str]:
        with self._lock:
            rows = self._db.execute(
                "SELECT session_id FROM sessions ORDER BY created_utc"
            ).fetchall()
        return [r[0] for r in rows]

    def exists(self, session_id: str) -> bool:
        with self._lock:
            return (
                self._db.execute(
                    "SELECT 1 FROM sessions WHERE session_id=?", (session_id,)
                ).fetchone()
                is not None
            )

    def load(self, session_id: str) -> StoredSession | None:
        with self._lock:
            meta = self._db.execute(
                "SELECT created_utc, interpreter, strict_salience FROM sessions WHERE session_id=?",
                (session_id,),
            ).fetchone()
            if meta is None:
                return None
            turns = self._db.execute(
                "SELECT record_json FROM turns WHERE session_id=? ORDER BY turn_id", (session_id,)
            ).fetchall()
            states = self._db.execute(
                "SELECT state_json FROM states WHERE session_id=? ORDER BY version", (session_id,)
            ).fetchall()
            roster = self._db.execute(
                "SELECT roster_json FROM session_rosters WHERE session_id=?", (session_id,)
            ).fetchone()
            keys = self._db.execute(
                "SELECT key, request_sha256, turn_id FROM idempotency WHERE session_id=?",
                (session_id,),
            ).fetchall()
        return StoredSession(
            session_id, meta[0], meta[1], bool(meta[2]),
            tuple(TurnRecord.model_validate(json.loads(t[0])) for t in turns),
            tuple(MissionState.model_validate(json.loads(s[0])) for s in states),
            None if roster is None else tuple(json.loads(roster[0])),
            tuple((k, (h, t)) for k, h, t in keys),
        )  # fmt: skip

    def close(self) -> None:
        with self._lock:
            self._db.close()


def versions_ok(states: Iterable[MissionState]) -> bool:
    return [s.state_version for s in states] == list(range(len(list(states))))
