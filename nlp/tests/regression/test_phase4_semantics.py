"""Phase 4: backup-task ranking semantics, and what idempotency guarantees across processes."""

import tempfile
from pathlib import Path

import pytest

from missionstate.dataset import read_dialogues
from missionstate.orchestration import MissionOrchestrator, SessionStore, TurnStatus
from missionstate.parsing import RuleBasedInterpreter
from missionstate.schema import TaskRole

SPLITS = Path(__file__).resolve().parents[2] / "data/processed/final_v1/splits"


def mission(store: SessionStore | None = None) -> tuple[MissionOrchestrator, str]:
    o = MissionOrchestrator(RuleBasedInterpreter(), store=store)
    sid = o.create_session().session_id
    assert o.submit(sid, "Survey Zone A.").status is TurnStatus.COMMITTED
    return o, sid


# --- A. backup ranking: three cases that must stay distinct ----------------------------------


def test_an_existing_backup_task_can_be_ranked() -> None:
    """Benchmark gold does this; the code must keep doing it (docs/PHASE4_ENGINEERING_AUDIT.md)."""
    o, sid = mission()
    assert o.submit(sid, "Patrol Zone B as backup.").status is TurnStatus.COMMITTED
    backup = o.state(sid).tasks[-1]
    assert backup.role is TaskRole.BACKUP and backup.priority is None
    rec = o.submit(sid, "Make Zone B the top priority.")
    assert rec.status is TurnStatus.COMMITTED, rec.message
    ranked = next(t for t in o.state(sid).tasks if t.task_id == backup.task_id)
    assert ranked.priority == 1 and ranked.role is TaskRole.BACKUP


def test_creating_a_new_backup_task_with_a_priority_is_refused() -> None:
    o, sid = mission()
    before = o.state(sid)
    rec = o.submit(sid, "Watch Zone C as backup, top priority.")
    assert rec.status is TurnStatus.UNSUPPORTED and "backup" in rec.message
    assert o.state(sid) == before


def test_ranking_a_primary_task_never_renumbers_a_backup() -> None:
    o, sid = mission()
    o.submit(sid, "Patrol Zone B as backup.")
    o.submit(sid, "Inspect Zone C.")
    backup = next(t for t in o.state(sid).tasks if t.role is TaskRole.BACKUP)
    rec = o.submit(sid, "Make the Zone C inspection the top priority.")
    assert rec.status is TurnStatus.COMMITTED, rec.message
    after = next(t for t in o.state(sid).tasks if t.task_id == backup.task_id)
    assert after.priority == backup.priority and after.role is TaskRole.BACKUP


def test_gold_ranks_an_existing_backup_on_exactly_two_turns_and_never_creates_one() -> None:
    """Pins the benchmark evidence the semantics above rest on, so a regeneration cannot drift."""
    ranked_existing, created_ranked = [], []
    for split in ("train", "dev", "test"):
        for d in read_dialogues(SPLITS / f"{split}.jsonl"):
            for ex in d.turns:
                before = d.state(ex.gold.state_before_version)
                backups = {t.task_id for t in before.tasks if t.role is TaskRole.BACKUP}
                payload = ex.gold.request.payload
                ranked_existing += [
                    ex.example_id
                    for c in payload.task_changes
                    if c.task_id in backups and c.priority is not None
                ]
                created_ranked += [
                    ex.example_id
                    for t in payload.new_tasks
                    if t.role is TaskRole.BACKUP and t.priority is not None
                ]
    assert sorted(ranked_existing) == ["D00505.t04", "D01051.t04"]
    assert created_ranked == []


# --- B. idempotency across processes ----------------------------------------------------------


@pytest.fixture
def db() -> Path:
    return Path(tempfile.mkdtemp()) / "shared.sqlite3"


def test_a_second_process_that_restores_the_session_replays_the_first_record(db: Path) -> None:
    a, sid = mission(SessionStore(db))
    first = a.submit(sid, "Patrol Zone B.", idempotency_key="k1")
    b = MissionOrchestrator(RuleBasedInterpreter(), store=SessionStore(db))
    again = b.submit(sid, "Patrol Zone B.", idempotency_key="k1")
    assert (again.turn_id, again.version_after) == (first.turn_id, first.version_after)
    fresh = MissionOrchestrator(RuleBasedInterpreter(), store=SessionStore(db))
    assert len(fresh.history(sid)) == 2 and fresh.state(sid).state_version == 2


def test_a_stale_cached_process_cannot_apply_the_turn_twice(db: Path) -> None:
    """Both processes hold the session. SQLite refuses the duplicate; stored state stays correct."""
    a, sid = mission(SessionStore(db))
    b = MissionOrchestrator(RuleBasedInterpreter(), store=SessionStore(db))
    b.session(sid)  # B caches the session before A's turn
    a.submit(sid, "Patrol Zone B.", idempotency_key="k1")
    with pytest.raises(Exception, match="UNIQUE constraint"):
        b.submit(sid, "Patrol Zone B.", idempotency_key="k1")
    fresh = MissionOrchestrator(RuleBasedInterpreter(), store=SessionStore(db))
    assert len(fresh.history(sid)) == 2 and fresh.state(sid).state_version == 2
    assert [t.action.value for t in fresh.state(sid).tasks] == ["survey", "patrol"]


# --- C. the Decision Trace can now say which phrase became which object -----------------------


def test_each_referring_phrase_is_recorded_against_the_object_it_resolved_to() -> None:
    o, sid = mission()
    o.submit(sid, "Patrol Zone B.")
    assert o.submit(sid, "Make the survey the top priority.").reference_bindings == (
        ("the survey", "T-1"),
    )
    assert o.submit(sid, "Cancel it.").reference_bindings == (("it", "T-1"),)
    assert o.submit(sid, "Inspect Zone C.").reference_bindings == ()


def test_bindings_survive_a_restart(db: Path) -> None:
    a, sid = mission(SessionStore(db))
    a.submit(sid, "Make the survey the top priority.")
    b = MissionOrchestrator(RuleBasedInterpreter(), store=SessionStore(db))
    assert b.history(sid)[-1].reference_bindings == (("the survey", "T-1"),)
