"""The evaluation runner must apply each dialogue's recorded validator policy, or fail loudly."""

from pathlib import Path

import pytest

from missionstate.dataset import read_dialogues
from missionstate.dataset.generator import validator_for
from missionstate.evaluation.runner import (
    PolicyError,
    SystemSpec,
    recorded_validator,
    run_system,
)
from missionstate.parsing import RuleBasedInterpreter
from missionstate.state import apply

SPLIT = Path(__file__).resolve().parents[2] / "data/processed/final_v1/splits/test.jsonl"


def _spec(**kw: object) -> SystemSpec:
    return SystemSpec("t", RuleBasedInterpreter(), **kw)  # type: ignore[arg-type]


@pytest.fixture(scope="module")
def dialogues():  # type: ignore[no-untyped-def]
    return list(read_dialogues(SPLIT))


def _example(dialogues, priority_policy: str):  # type: ignore[no-untyped-def]
    d = next(d for d in dialogues if d.scenario.policy.priority_policy == priority_policy)
    return d.turns[0]


@pytest.mark.parametrize(("name", "expected"), [("strict", "strict"), ("top_only", "top_only")])
def test_recorded_validator_follows_the_dialogue(dialogues, name: str, expected: str) -> None:  # type: ignore[no-untyped-def]
    assert recorded_validator(_example(dialogues, name)).config.priority_policy.value == expected


def test_unknown_or_unrecorded_policy_is_an_error(dialogues) -> None:  # type: ignore[no-untyped-def]
    ex = _example(dialogues, "top_only")
    bad = ex.policy.model_copy(update={"priority_policy": "x"})
    unknown = ex.model_copy(update={"policy": bad})
    with pytest.raises(PolicyError, match="unknown"):
        recorded_validator(unknown)
    # a policy block that never states priority_policy must not fall back to the field default
    unstated = ex.model_copy(update={"policy": type(ex.policy)()})
    with pytest.raises(PolicyError, match="does not record"):
        recorded_validator(unstated)


def test_gold_requests_reproduce_gold_only_under_the_recorded_policy(dialogues) -> None:  # type: ignore[no-untyped-def]
    """No interpreter involved: execute each gold request and compare with the gold verdict."""
    recorded_bad, default_bad = [], []
    for d in dialogues:
        for ex in d.turns:
            before = d.state(ex.gold.state_before_version)
            for bad, validator in (
                (recorded_bad, recorded_validator(ex)),
                (default_bad, validator_for(type(ex.policy)(priority_policy="top_only"))),
            ):
                r = apply(before, ex.gold.request, validator=validator)
                if (r.validation, r.outcome) != (ex.gold.resolution, ex.gold.transition):
                    bad.append(ex.example_id)
    strict = {d.dialogue_id for d in dialogues if d.scenario.policy.priority_policy == "strict"}
    assert recorded_bad == []
    assert default_bad and {i.split(".")[0] for i in default_bad} <= strict


def test_runner_changes_only_strict_dialogues_and_records_the_policy(dialogues) -> None:  # type: ignore[no-untyped-def]
    recorded = run_system(_spec(), dialogues)
    forced = run_system(_spec(), dialogues, force_priority_policy="top_only")
    strict = {d.dialogue_id for d in dialogues if d.scenario.policy.priority_policy == "strict"}
    assert len(strict) == 12 and sum(i.example_id.split(".")[0] in strict for i in recorded) == 72
    ids = [p.example_id for p in recorded]
    assert len(ids) == len(set(ids)) == sum(len(d.turns) for d in dialogues)
    keys = ("parsed", "pred_validation", "pred_transition", "pred_conflicts", "state_match")
    for a, b in zip(recorded, forced, strict=True):
        if a.example_id.split(".")[0] not in strict:
            assert [getattr(a, k) for k in keys] == [getattr(b, k) for k in keys]
        assert b.validator_policy == "forced:top_only"
    assert {p.validator_policy for p in recorded} == {"recorded:strict", "recorded:top_only"}


def test_duplicate_dialogues_are_rejected(dialogues) -> None:  # type: ignore[no-untyped-def]
    with pytest.raises(ValueError, match="duplicate"):
        run_system(_spec(), [dialogues[0], dialogues[0]])

