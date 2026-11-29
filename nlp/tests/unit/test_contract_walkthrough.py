"""The hand-written walkthrough in spec/examples/ must obey the contract and the
outcome mapping rules (DEC-010). No engine is involved: these are gold by construction.
"""

import json
from pathlib import Path
from typing import Any

import pytest

from missionstate.schema import (
    ConflictType,
    MissionState,
    TransitionOutcome,
    UpdateOperation,
    ValidationOutcome,
)

WALKTHROUGH = (
    Path(__file__).resolve().parents[2] / "spec" / "examples" / "contract_walkthrough.json"
)


@pytest.fixture(scope="module")
def walkthrough() -> dict[str, Any]:
    data: dict[str, Any] = json.loads(WALKTHROUGH.read_text(encoding="utf-8"))
    return data


def test_walkthrough_states_are_valid_and_versions_are_consistent(
    walkthrough: dict[str, Any],
) -> None:
    prev = MissionState.model_validate(walkthrough["initial_state"])
    assert prev == MissionState.empty(walkthrough["mission_id"])

    for turn in walkthrough["turns"]:
        op = UpdateOperation(turn["interpretation"]["operation"])
        validation = ValidationOutcome(turn["validation_outcome"])
        outcome = TransitionOutcome(turn["transition_outcome"])
        for c in turn["conflicts"]:
            ConflictType(c["type"])

        # DEC-010 mapping between validation outcome, operation and transition outcome.
        if validation is ValidationOutcome.VALID:
            expected = (
                TransitionOutcome.NO_CHANGE
                if op is UpdateOperation.NO_OP
                else TransitionOutcome.COMMITTED
            )
        else:
            expected = TransitionOutcome.NOT_APPLIED
        assert outcome is expected, f"turn {turn['turn_id']}"

        if outcome is TransitionOutcome.COMMITTED:
            state = MissionState.model_validate(turn["state_after"])
            assert state.state_version == prev.state_version + 1, f"turn {turn['turn_id']}"
            assert state.metadata.previous_state_version == prev.state_version
            assert state.metadata.source_turn_id == turn["turn_id"]
            assert state.mission_id == prev.mission_id
            prev = state
        else:
            # I9: a non-committed turn leaves the state byte-identical.
            assert turn["state_after"] == "unchanged", f"turn {turn['turn_id']}"
            assert not turn["conflicts"] or validation is not ValidationOutcome.VALID


def test_walkthrough_covers_every_required_scenario(walkthrough: dict[str, Any]) -> None:
    ops = {t["interpretation"]["operation"] for t in walkthrough["turns"]}
    validations = {t["validation_outcome"] for t in walkthrough["turns"]}
    outcomes = {t["transition_outcome"] for t in walkthrough["turns"]}
    assert {"ADD", "MODIFY", "OVERRIDE", "NO_OP"} <= ops
    assert validations == set(ValidationOutcome)
    assert outcomes == set(TransitionOutcome)


def test_override_keeps_constraint_for_audit(walkthrough: dict[str, Any]) -> None:
    final = MissionState.model_validate(walkthrough["turns"][5]["state_after"])
    c1 = next(c for c in final.constraints if c.constraint_id == "C-1")
    assert c1.status == "overridden"
    window = next(w for w in final.temporal_constraints if w.subject_id == "T-4")
    assert window.duration_s == 30 and window.end_s is None
