"""Sessions survive a restart: history, versions, provenance and conversational context."""

from pathlib import Path

import pytest

from missionstate.orchestration import (
    CorruptSessionError,
    MissionOrchestrator,
    SessionStore,
    TurnStatus,
)
from missionstate.parsing import RuleBasedInterpreter

TURNS = [
    "Survey Zone A.",
    "Patrol Zone B.",
    "Make that the highest priority.",
    "banana",
    "Do not enter Zone Red.",
    "Enter Zone Red.",
    "Deploy the ground robots to Zone A.",
    "Cancel the survey.",
]


def boot(db: Path) -> MissionOrchestrator:
    return MissionOrchestrator(RuleBasedInterpreter(), store=SessionStore(db))


def test_restart_restores_state_history_and_context(tmp_path: Path) -> None:
    db = tmp_path / "s.db"
    a = boot(db)
    sid = a.create_session().session_id
    first = [a.submit(sid, t) for t in TURNS]
    state_before, hist_before = a.state(sid), a.history(sid)
    a.store.close()  # type: ignore[union-attr]

    b = boot(db)  # "restart": brand-new orchestrator, same database file
    assert sid in b.session_ids()
    assert b.state(sid) == state_before
    assert b.history(sid) == hist_before
    assert [r.status for r in b.history(sid)] == [r.status for r in first]
    assert b.state_at(sid, 1).state_version == 1
    assert b.state(sid).state_version == state_before.state_version
    # conversational context survives: "that one" still resolves against restored salience
    r = b.submit(sid, "Move that one to Zone A.")
    assert r.turn_id == len(TURNS) + 1 and r.status in (
        TurnStatus.COMMITTED,
        TurnStatus.NEEDS_CLARIFICATION,
    )


def test_pending_clarification_survives_restart(tmp_path: Path) -> None:
    db = tmp_path / "s.db"
    a = boot(db)
    sid = a.create_session().session_id
    a.submit(sid, "Survey Zone A and patrol Zone B.")
    assert a.submit(sid, "Move that one to Zone C.").status is TurnStatus.NEEDS_CLARIFICATION
    a.store.close()  # type: ignore[union-attr]
    b = boot(db)
    assert b.submit(sid, "The patrol.").status is TurnStatus.COMMITTED
    assert next(t for t in b.state(sid).tasks if t.task_id == "T-2").target == "Z-C"


def test_failed_turns_are_persisted_without_changing_state(tmp_path: Path) -> None:
    db = tmp_path / "s.db"
    a = boot(db)
    sid = a.create_session().session_id
    a.submit(sid, "banana")
    a.store.close()  # type: ignore[union-attr]
    b = boot(db)
    assert b.state(sid).state_version == 0
    assert b.history(sid)[0].status is TurnStatus.NOT_UNDERSTOOD


def test_tampered_store_is_detected(tmp_path: Path) -> None:
    db = tmp_path / "s.db"
    a = boot(db)
    sid = a.create_session().session_id
    a.submit(sid, "Survey Zone A.")
    store = a.store
    assert store is not None
    store._db.execute(
        "UPDATE states SET state_json = replace(state_json, 'Z-A', 'Z-X') WHERE version=1"
    )
    store._db.commit()
    store.close()
    with pytest.raises(CorruptSessionError):
        boot(db).session(sid)


def test_duplicate_session_id_rejected_across_restart(tmp_path: Path) -> None:
    db = tmp_path / "s.db"
    a = boot(db)
    a.create_session("S-fixed")
    a.store.close()  # type: ignore[union-attr]
    with pytest.raises(ValueError):
        boot(db).create_session("S-fixed")
