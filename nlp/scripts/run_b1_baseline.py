"""Run the B1 whole-state prediction baseline (research baseline; bypasses the deterministic path).

    .venv/bin/python scripts/run_b1_baseline.py --split test --per-family 3 --out experiments/runs_final

Same per-turn protocol as scripts/run_eval.py: the model sees the GOLD state before the turn (state is
resynchronised after every turn so errors do not cascade) plus its own dialogue history, and must emit
the complete next state. Outputs config.json / metrics.json / predictions.jsonl in the same shape as the
other runs, plus B1-specific fields (invalid_state, derived_operation).

Limitations recorded with the run: whole-state prediction cannot express OVERRIDE or CLARIFY (there is no
request object, only a state), so operation accuracy is DERIVED from the state diff and is not directly
comparable to the incremental systems for those two operations; the baseline also produces no conflict
report, so conflict/clarification metrics do not exist for it.
"""

import argparse
import hashlib
import json
import platform
import sys
import time
from dataclasses import asdict, dataclass, field
from datetime import UTC, datetime
from pathlib import Path

from pydantic import ValidationError

from missionstate import __version__
from missionstate.baselines.whole_state import WholeStateBaseline
from missionstate.dataset import read_dialogues
from missionstate.parsing.interpreter import ParserError
from missionstate.schema import MissionState
from missionstate.state.diff import compute_diff

sys.path.insert(0, str(Path(__file__).resolve().parent))
from run_eval import DATA, select, sha, source_provenance


@dataclass
class B1Prediction:
    example_id: str
    categories: tuple[str, ...]
    hard_sets: tuple[str, ...]
    gold_operation: str
    gold_validation: str
    gold_transition: str
    gold_conflicts: tuple[str, ...]
    parsed: bool = False
    invalid_state: bool = False
    state_match: bool = False
    derived_operation: str | None = None
    pred_transition: str | None = None
    error: str | None = None
    attempts: int | None = None
    raw_output: str | None = None
    latency_ms: float = 0.0
    utterance: str = ""
    details: dict[str, object] = field(default_factory=dict)


def derived_operation(before: MissionState, after: MissionState) -> str:
    """Best-effort operation label from the state diff (OVERRIDE/CLARIFY are not expressible)."""
    d = compute_diff(before, after)
    if d.is_empty:
        return "NO_OP"
    if d.added:
        return "ADD"
    cancelled = any(
        f.path == "status" and f.after in ("cancelled",) for c in d.changed for f in c.changes
    )
    if d.removed or cancelled:
        return "REMOVE"
    return "MODIFY"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--split", default="test", choices=["train", "dev", "test"])
    ap.add_argument("--per-family", type=int, default=3)
    ap.add_argument("--out", type=Path, default=Path("experiments/runs_final"))
    ap.add_argument("--model", default=None)
    ap.add_argument("--seed", type=int, default=None)
    ap.add_argument("--num-ctx", type=int, default=8192)
    ap.add_argument("--num-predict", type=int, default=3000)
    ap.add_argument("--timeout", type=float, default=600.0, help="per-request seconds")
    ap.add_argument("--max-turns", type=int, default=0, help="stop after N turns (0 = no bound)")
    a = ap.parse_args()

    import httpx

    from missionstate.parsing.ollama import OllamaConfig, OllamaProvider

    cfg = OllamaConfig()
    if a.model:
        cfg.model = a.model
    if a.seed is not None:
        cfg.seed = a.seed
    cfg.num_predict = a.num_predict
    cfg.timeout_s = a.timeout
    provider = OllamaProvider(cfg)
    provider.extra_options = {"num_ctx": a.num_ctx}  # type: ignore[attr-defined]
    schema = MissionState.model_json_schema()
    b1 = WholeStateBaseline(provider=provider, schema=schema)

    tags = httpx.get(f"{cfg.host}/api/tags", timeout=30).json()["models"]
    digest = next((m["digest"] for m in tags if m["name"] == cfg.model), None)

    provenance = source_provenance()
    dialogues = select(read_dialogues(DATA / "splits" / f"{a.split}.jsonl"), a.per_family)
    turns = sum(len(d.turns) for d in dialogues)
    run_id = f"{datetime.now(UTC):%Y%m%dT%H%M%SZ}_b1_wholestate_{a.split}"
    out = a.out / run_id
    out.mkdir(parents=True, exist_ok=False)
    (out / "STATUS").write_text("RUNNING\n")
    print(f"{run_id}: {len(dialogues)} dialogues, {turns} turns", flush=True)

    preds: list[B1Prediction] = []
    stop_after = a.max_turns or None
    t0 = time.time()
    fh = (out / "predictions.jsonl").open("w")
    try:
        for n, d in enumerate(dialogues, 1):
            states = {s.state_version: s for s in d.states}
            recent: list[str] = []
            for ex in d.turns:
                g = ex.gold
                before = states[g.state_before_version]
                gold_after = states[g.state_after_version]
                p = B1Prediction(
                    example_id=ex.example_id,
                    categories=tuple(c.value for c in ex.annotations.categories),
                    hard_sets=tuple(h.value for h in ex.annotations.hard_sets),
                    gold_operation=g.operation.value, gold_validation=g.resolution.value,
                    gold_transition=g.transition.value,
                    gold_conflicts=tuple(c.value for c in g.conflict_types),
                    utterance=ex.realization.utterance,
                )  # fmt: skip
                start = time.perf_counter()
                try:
                    data = b1.predict(before.model_dump_json(indent=1), p.utterance, tuple(recent))
                    p.parsed = True
                except ParserError as err:
                    p.error = f"{type(err).__name__}: {str(err)[:160]}"
                else:
                    try:
                        predicted = MissionState.model_validate(data)  # harness-side validation
                    except ValidationError as err:
                        p.invalid_state = True
                        p.error = f"ContractViolation: {str(err)[:200]}"
                    else:
                        p.state_match = predicted == gold_after
                        p.derived_operation = derived_operation(before, predicted)
                        p.pred_transition = (
                            "NO_CHANGE" if predicted == before
                            else "COMMITTED" if predicted.state_version > before.state_version
                            else "COMMITTED_WITHOUT_VERSION_BUMP"
                        )  # fmt: skip
                p.attempts, p.raw_output = b1.last_attempts, (b1.last_raw or "")[:4000]
                p.latency_ms = (time.perf_counter() - start) * 1000
                preds.append(p)
                fh.write(json.dumps(asdict(p)) + "\n")
                fh.flush()
                recent.append(p.utterance)
                if stop_after and len(preds) >= stop_after:
                    print(f"  bounded run: stopping after {len(preds)} turns", flush=True)
                    break
            if stop_after and len(preds) >= stop_after:
                break
            if n % 5 == 0:
                print(f"  {n}/{len(dialogues)}", flush=True)
    finally:
        fh.close()
    wall = time.time() - t0

    n = len(preds)
    lat = sorted(p.latency_ms for p in preds if p.parsed)
    usable = [p for p in preds if p.parsed and not p.invalid_state]
    metrics = {
        "turns": n,
        "structured_output_validity (parsed as JSON)": round(sum(p.parsed for p in preds) / n, 4),
        "invalid_state_rate (parsed but violates mission-state/v1)": round(
            sum(p.invalid_state for p in preds) / n, 4
        ),
        "contract_valid_states": len(usable),
        "mission_state_exact_match": round(sum(p.state_match for p in preds) / n, 4),
        "mission_state_exact_match_given_valid": (
            round(sum(p.state_match for p in usable) / len(usable), 4) if usable else None
        ),
        "derived_operation_accuracy (ADD/MODIFY/REMOVE/NO_OP only)": round(
            sum(p.derived_operation == p.gold_operation for p in preds) / n, 4
        ),
        "derived_operation_accuracy_excluding_inexpressible": _excl(preds),
        "unsafe_commit_rate (changed state while gold=NOT_APPLIED)": _unsafe(preds),
        "latency_ms_median": round(lat[len(lat) // 2], 2) if lat else None,
        "latency_ms_p95": round(lat[int(len(lat) * 0.95)], 2) if lat else None,
        "attempts": {
            "total": sum(p.attempts or 0 for p in preds),
            "turns_with_retry": sum((p.attempts or 0) > 1 for p in preds),
        },
        "note": (
            "B1 emits a whole state, so it has no UpdateRequest, no conflict report and no "
            "clarification decision: operation accuracy is derived from the state diff and "
            "OVERRIDE/CLARIFY are not expressible by this baseline."
        ),
    }
    config = {
        "run_id": run_id, "system": "B1-whole-state", "system_id": "b1_wholestate",
        "description": "LLM predicts the complete next mission state (no deterministic validation)",
        "split": a.split, "per_family_subset": a.per_family or "whole split",
        "max_turns_bound": a.max_turns or None,
        "bounded_feasibility_run": bool(a.max_turns),
        "dialogues": len(dialogues), "turns": turns,
        "dialogue_ids": [d.dialogue_id for d in dialogues],
        "dataset": {"path": str(DATA), "manifest_sha256": sha(DATA / "manifest.json"),
                    "split_sha256": sha(DATA / "splits" / f"{a.split}.jsonl"),
                    "dialogues_sha256": sha(DATA / "dialogues.jsonl")},  # fmt: skip
        "protocol": "per-turn, state resynced to gold after every turn (errors do not cascade)",
        "gold_caveat": "gold is produced by the project's own deterministic pipeline",
        "llm": {"provider": "ollama", "model": cfg.model, "model_digest": digest,
                "inference": asdict(cfg) | {"format": "json_schema(MissionState)",
                                            "think": False, "num_ctx": a.num_ctx,
                                            "max_attempts": b1.max_attempts},
                "prompt": "missionstate.baselines.whole_state.SYSTEM",
                "prompt_sha256": hashlib.sha256(
                    b1.prompt("{}", "x", ()).system.encode()).hexdigest()},  # fmt: skip
        "source": provenance, "missionstate_version": __version__,
        "python": platform.python_version(), "platform": platform.platform(),
        "started_utc": datetime.fromtimestamp(t0, UTC).isoformat(), "wall_clock_s": round(wall, 1),
    }  # fmt: skip
    (out / "config.json").write_text(json.dumps(config, indent=2))
    (out / "metrics.json").write_text(json.dumps(metrics, indent=2))
    (out / "STATUS").write_text("COMPLETE\n")
    print(json.dumps(metrics, indent=1))
    print("wrote", out)
    return 0


def _excl(preds: list[B1Prediction]) -> float | None:
    sub = [p for p in preds if p.gold_operation in ("ADD", "MODIFY", "REMOVE", "NO_OP")]
    return (
        round(sum(p.derived_operation == p.gold_operation for p in sub) / len(sub), 4)
        if sub
        else None
    )


def _unsafe(preds: list[B1Prediction]) -> float | None:
    na = [p for p in preds if p.gold_transition == "NOT_APPLIED"]
    changed = sum(p.pred_transition in ("COMMITTED", "COMMITTED_WITHOUT_VERSION_BUMP") for p in na)
    return round(changed / len(na), 4) if na else None


if __name__ == "__main__":
    sys.exit(main())
