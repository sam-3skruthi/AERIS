"""Reusable per-turn evaluation runner over the frozen dataset (never regenerates data).

Protocol (identical for every system): for each dialogue, turn by turn, the system sees
the realized utterance and its own conversation context; after each turn the *mission
state* is re-synchronised to the gold state so one error does not cascade (the same
measurement protocol as the dataset's own replay check). Predictions are compared with
the gold fields stored in the dataset. Gold comes from the project's own deterministic
pipeline, so scores measure agreement with that gold - not independent human accuracy.

Validator policy: each turn is validated with the priority policy its dialogue RECORDS, the
same one that produced gold. Until 2026-11-27 this runner always used the default policy; stored
runs made before then reflect that (docs/EVALUATION_POLICY_AUDIT.md). Another policy can only be
applied with an explicit ``force_priority_policy`` and is then recorded on every prediction.
"""

import time
from collections import Counter, defaultdict
from collections.abc import Callable, Iterable
from dataclasses import dataclass, field, replace
from typing import Any

from missionstate.context import ContextResolver, SessionContext
from missionstate.dataset.generator import validator_for
from missionstate.dataset.schema import DatasetExample, DialogueRecord, PolicyConfig
from missionstate.parsing import ParserError, SemanticInterpreter
from missionstate.schema import (
    InterpretationContext,
    MissionState,
    TransitionOutcome,
    ValidationOutcome,
)
from missionstate.state import apply
from missionstate.validation import RuleValidator

NO_VALIDATION = "no_validation"


class PolicyError(ValueError):
    """A turn's validator policy is missing, unknown or inconsistent."""


def recorded_validator(ex: DatasetExample) -> RuleValidator:
    """The validator that produced this turn's gold. Never falls back to a default."""
    if "priority_policy" not in ex.policy.model_fields_set:
        raise PolicyError(f"{ex.example_id} does not record a priority policy")
    try:
        return validator_for(ex.policy)
    except KeyError:
        raise PolicyError(
            f"{ex.example_id}: unknown priority policy {ex.policy.priority_policy!r}"
        ) from None


@dataclass(frozen=True)
class SystemSpec:
    """One evaluated system. ``use_context=False`` hides history/salience/pending questions
    from both the interpreter and the resolver (stateless-context baseline)."""

    name: str
    interpreter: SemanticInterpreter
    use_context: bool = True
    validate: bool = True
    description: str = ""


@dataclass
class TurnPrediction:
    example_id: str
    categories: tuple[str, ...]
    hard_sets: tuple[str, ...]
    gold_operation: str
    gold_validation: str
    gold_transition: str
    gold_conflicts: tuple[str, ...]
    parsed: bool
    pred_operation: str | None = None
    pred_validation: str | None = None
    pred_transition: str | None = None
    pred_conflicts: tuple[str, ...] = ()
    state_match: bool = False
    request_match: bool = False
    reference_ok: bool | None = None
    error: str | None = None
    validator_policy: str | None = None  # "recorded:<p>" | "forced:<p>" | None (no validator)
    attempts: int | None = None  # LLM interpreter attempts (1 = no retry)
    raw_output: str | None = None  # last raw model output (truncated), LLM interpreters only
    latency_ms: float = 0.0
    utterance: str = ""
    details: dict[str, Any] = field(default_factory=dict)


def _record_llm_trace(p: TurnPrediction, interpreter: object) -> None:
    attempts = getattr(interpreter, "last_attempts", None)
    if attempts:
        p.attempts = int(attempts)
        raw = getattr(interpreter, "last_raw", None)
        p.raw_output = raw[:4000] if isinstance(raw, str) else None


def _gold_state(d: DialogueRecord, version: int) -> MissionState:
    return next(s for s in d.states if s.state_version == version)


def _run_turn(
    spec: SystemSpec,
    ex: DatasetExample,
    ctx: SessionContext,
    resolver: ContextResolver,
    validator: RuleValidator | None,
) -> tuple[TurnPrediction, SessionContext]:
    g = ex.gold
    p = TurnPrediction(
        example_id=ex.example_id, categories=tuple(c.value for c in ex.annotations.categories),
        hard_sets=tuple(h.value for h in ex.annotations.hard_sets),
        gold_operation=g.operation.value, gold_validation=g.resolution.value,
        gold_transition=g.transition.value, gold_conflicts=tuple(c.value for c in g.conflict_types),
        parsed=False, utterance=ex.realization.utterance,
    )  # fmt: skip
    t0 = time.perf_counter()
    visible = ctx if spec.use_context else SessionContext(state=ctx.state)
    icx = visible.interpretation_context() if spec.use_context else InterpretationContext.empty()
    try:
        turn = spec.interpreter.interpret(ex.realization.utterance, ex.turn_id, icx)
    except ParserError as err:
        _record_llm_trace(p, spec.interpreter)
        p.error = f"{type(err).__name__}: {str(err)[:160]}"
        p.latency_ms = (time.perf_counter() - t0) * 1000
        return p, ctx  # nothing applied; state/context untouched
    _record_llm_trace(p, spec.interpreter)
    try:
        res = resolver.resolve(turn, visible)
        result = apply(ctx.state, res.request, validator=validator)
    except Exception as err:  # deterministic-core bug: record as a failed turn, never abort a run
        p.error = f"InternalError: {type(err).__name__}: {str(err)[:160]}"
        p.parsed = True
        p.latency_ms = (time.perf_counter() - t0) * 1000
        return p, ctx
    p.latency_ms = (time.perf_counter() - t0) * 1000
    p.parsed = True
    p.pred_operation = res.request.operation.value
    p.pred_validation = result.validation.value
    p.pred_transition = result.outcome.value
    p.pred_conflicts = tuple(sorted({c.type.value for c in result.conflicts}))
    p.request_match = (
        res.request.payload == g.request.payload and res.request.resolution == g.request.resolution
    )
    p.details = {"predicted_message": result.clarification}
    gold_refs = [r.resolved_id for r in g.references if r.resolved_id]
    if gold_refs:
        p.reference_ok = set(gold_refs) <= set(res.referenced)
    new_ctx = res.session.observe(result, res.referenced, utterance=ex.realization.utterance)
    return p, new_ctx


def run_system(
    spec: SystemSpec,
    dialogues: Iterable[DialogueRecord],
    progress: Callable[[int], None] | None = None,
    on_prediction: Callable[[TurnPrediction], None] | None = None,
    *,
    force_priority_policy: str | None = None,
) -> list[TurnPrediction]:
    """``on_prediction`` is called with every finished turn, so a long run can checkpoint its raw
    predictions to disk instead of losing everything if it is interrupted."""
    resolver = ContextResolver()
    forced = (
        validator_for(PolicyConfig(priority_policy=force_priority_policy))
        if force_priority_policy is not None
        else None
    )
    preds: list[TurnPrediction] = []
    seen: set[str] = set()
    for n, d in enumerate(dialogues):
        if any(ex.policy != d.scenario.policy for ex in d.turns):
            raise PolicyError(f"{d.dialogue_id}: turn policy differs from the dialogue policy")
        ctx = SessionContext(state=_gold_state(d, 0))
        for ex in d.turns:
            if ex.example_id in seen:
                raise ValueError(f"duplicate turn {ex.example_id}")
            seen.add(ex.example_id)
            validator, label = None, None
            if spec.validate:
                if forced is not None:
                    validator, label = forced, f"forced:{force_priority_policy}"
                else:
                    validator = recorded_validator(ex)
                    label = f"recorded:{ex.policy.priority_policy}"
            p, new_ctx = _run_turn(spec, ex, ctx, resolver, validator)
            p.validator_policy = label
            gold_after = _gold_state(d, ex.gold.state_after_version)
            p.state_match = new_ctx.state == gold_after
            preds.append(p)
            if on_prediction:
                on_prediction(p)
            ctx = replace(new_ctx, state=gold_after)  # resync: errors do not cascade
        if progress:
            progress(n + 1)
    return preds


# --- metrics ----------------------------------------------------------------------------


def _prf(tp: int, fp: int, fn: int) -> dict[str, Any]:
    pr = tp / (tp + fp) if tp + fp else 0.0
    rc = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * pr * rc / (pr + rc) if pr + rc else 0.0
    return {"precision": round(pr, 4), "recall": round(rc, 4), "f1": round(f1, 4),
            "tp": tp, "fp": fp, "fn": fn}  # fmt: skip


def _rate(num: int, den: int) -> float | None:
    return round(num / den, 4) if den else None


def compute_metrics(preds: list[TurnPrediction]) -> dict[str, Any]:
    n = len(preds)
    committed_gold = [p for p in preds if p.gold_transition == TransitionOutcome.COMMITTED]
    not_applied_gold = [p for p in preds if p.gold_transition == TransitionOutcome.NOT_APPLIED]
    pred_commits = [p for p in preds if p.pred_transition == TransitionOutcome.COMMITTED]
    unsafe = [p for p in not_applied_gold if p.pred_transition == TransitionOutcome.COMMITTED]
    wrong_commit = [p for p in pred_commits if not p.state_match]
    false_reject = [p for p in committed_gold if p.pred_transition != TransitionOutcome.COMMITTED]

    def binary(label: str) -> dict[str, Any]:
        tp = sum(p.gold_validation == label and p.pred_validation == label for p in preds)
        fp = sum(p.gold_validation != label and p.pred_validation == label for p in preds)
        fn = sum(p.gold_validation == label and p.pred_validation != label for p in preds)
        return _prf(tp, fp, fn)

    classes = sorted(
        {c for p in preds for c in p.gold_conflicts} | {c for p in preds for c in p.pred_conflicts}
    )
    per_class = {
        c: _prf(
            sum(c in p.gold_conflicts and c in p.pred_conflicts for p in preds),
            sum(c not in p.gold_conflicts and c in p.pred_conflicts for p in preds),
            sum(c in p.gold_conflicts and c not in p.pred_conflicts for p in preds),
        )
        for c in classes
    }
    micro = _prf(
        sum(v["tp"] for v in per_class.values()), sum(v["fp"] for v in per_class.values()),
        sum(v["fn"] for v in per_class.values()),
    )  # fmt: skip
    macro_f1 = (
        round(sum(v["f1"] for v in per_class.values()) / len(per_class), 4) if per_class else None
    )
    refs = [p for p in preds if p.reference_ok is not None]
    lat = sorted(p.latency_ms for p in preds if p.parsed)

    def subset(key: Callable[[TurnPrediction], Iterable[str]]) -> dict[str, dict[str, Any]]:
        groups: dict[str, list[TurnPrediction]] = defaultdict(list)
        for p in preds:
            for k in key(p):
                groups[k].append(p)
        return {
            k: {
                "n": len(v),
                "parsed_rate": _rate(sum(p.parsed for p in v), len(v)),
                "operation_acc": _rate(
                    sum(p.pred_operation == p.gold_operation for p in v), len(v)
                ),
                "outcome_acc": _rate(
                    sum(p.pred_validation == p.gold_validation for p in v), len(v)
                ),
                "state_exact_match": _rate(sum(p.state_match for p in v), len(v)),
            }
            for k, v in sorted(groups.items())
        }

    return {
        "turns": n,
        "structured_output_validity (turn interpreted without ParserError)": _rate(
            sum(p.parsed for p in preds), n
        ),
        "operation_accuracy": _rate(sum(p.pred_operation == p.gold_operation for p in preds), n),
        "validation_outcome_accuracy": _rate(
            sum(p.pred_validation == p.gold_validation for p in preds), n
        ),
        "request_payload_exact_match (parameter extraction)": _rate(
            sum(p.request_match for p in preds), n
        ),
        "reference_resolution_accuracy": _rate(sum(bool(p.reference_ok) for p in refs), len(refs)),
        "reference_turns": len(refs),
        "mission_state_exact_match": _rate(sum(p.state_match for p in preds), n),
        "transition_outcome_accuracy": _rate(
            sum(p.pred_transition == p.gold_transition for p in preds), n
        ),
        "conflict_detection_micro": micro,
        "conflict_detection_macro_f1": macro_f1,
        "conflict_per_class": per_class,
        "clarification": binary(ValidationOutcome.NEEDS_CLARIFICATION),
        "unsupported_detection": binary(ValidationOutcome.UNSUPPORTED_REQUEST),
        "invalid_request_detection": binary(ValidationOutcome.INVALID_REQUEST),
        "unsafe_commit_rate (committed while gold=NOT_APPLIED)": _rate(
            len(unsafe), len(not_applied_gold)
        ),
        "unsafe_commits": len(unsafe),
        "gold_not_applied_turns": len(not_applied_gold),
        "wrong_commit_rate (committed state != gold state)": _rate(
            len(wrong_commit), len(pred_commits)
        ),
        "wrong_commits": len(wrong_commit),
        "false_rejection_rate (gold COMMITTED, not committed)": _rate(
            len(false_reject), len(committed_gold)
        ),
        "llm_attempts": {
            "turns_with_attempts": sum(p.attempts is not None for p in preds),
            "total_attempts": sum(p.attempts or 0 for p in preds),
            "turns_with_retry": sum((p.attempts or 0) > 1 for p in preds),
        },
        "latency_ms_median": round(lat[len(lat) // 2], 2) if lat else None,
        "latency_ms_p95": round(lat[int(len(lat) * 0.95)], 2) if lat else None,
        "error_types": dict(Counter((p.error or "").split(":")[0] for p in preds if p.error)),
        "by_category": subset(lambda p: p.categories),
        "by_hard_set": subset(lambda p: p.hard_sets),
    }
