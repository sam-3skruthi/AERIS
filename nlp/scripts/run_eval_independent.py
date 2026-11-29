"""Evaluate a system on the adjudicated human-authored set (AERIS-Independent).

    .venv/bin/python scripts/run_eval_independent.py --interpreter rules --out experiments/runs_independent

Differences from the synthetic benchmark, both deliberate:
  * FREE-RUNNING, not teacher-forced. There is no gold state to resynchronise to, so the system keeps
    its own mission state across the dialogue and an early mistake can propagate. This is the realistic
    setting and is NOT comparable turn-for-turn with the synthetic numbers.
  * NO state-exact-match metric. Humans label operations, targets and outcomes, not typed states;
    deriving a gold state with our own engine would restore the circularity this set removes.
Target matching is a documented heuristic (significant-token overlap between the human's free-text
target and the system's resolved objects) and is reported as such, never as exact agreement.
"""

import argparse
import json
import math
import re
import sys
from collections import defaultdict
from csv import DictReader
from dataclasses import asdict, dataclass, field
from datetime import UTC, datetime
from pathlib import Path

from missionstate.api.app import build_interpreter
from missionstate.orchestration import MissionOrchestrator, TurnStatus

ROOT = Path(__file__).resolve().parents[1]
ADJ = ROOT / "independent" / "adjudicated" / "labels.csv"
STOP = {"the", "a", "an", "of", "to", "on", "at", "in", "for", "that", "this", "task", "one"}
STATUS_TO_VALIDATION = {
    TurnStatus.COMMITTED: "VALID", TurnStatus.NO_CHANGE: "VALID",
    TurnStatus.NEEDS_CLARIFICATION: "NEEDS_CLARIFICATION",
    TurnStatus.UNSUPPORTED: "UNSUPPORTED_REQUEST",
    TurnStatus.REJECTED_CONFLICT: "INVALID_REQUEST",
    TurnStatus.NOT_UNDERSTOOD: "NEEDS_CLARIFICATION", TurnStatus.ERROR: "INVALID_REQUEST",
}  # fmt: skip


def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    if n == 0:
        return (math.nan, math.nan)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (c - h, c + h)


def tokens(s: str) -> set[str]:
    return {w for w in re.findall(r"[a-z0-9-]+", s.lower()) if w not in STOP and len(w) > 1}


@dataclass
class IndepPrediction:
    dialogue_id: str
    turn_id: int
    utterance: str
    human_operation: str
    human_target: str
    human_validation: str
    human_transition: str
    human_clarification: str
    sys_status: str = ""
    sys_operation: str | None = None
    sys_validation: str | None = None
    sys_transition: str | None = None
    sys_resolved: tuple[str, ...] = ()
    sys_message: str = ""
    target_hit: bool | None = None
    latency_ms: float = 0.0
    extra: dict[str, object] = field(default_factory=dict)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--interpreter", default="rules")
    ap.add_argument("--labels", type=Path, default=ADJ)
    ap.add_argument("--out", type=Path, default=Path("experiments/runs_independent"))
    a = ap.parse_args()
    if not a.labels.exists():
        print(f"No adjudicated labels at {a.labels}. Collection and adjudication have not been "
              "carried out; see docs/INDEPENDENT_DATASET_PROTOCOL.md. Nothing evaluated.",
              file=sys.stderr)  # fmt: skip
        return 1

    with a.labels.open(newline="") as fh:
        rows = list(DictReader(fh))
    by_dialogue: dict[str, list[dict[str, str]]] = defaultdict(list)
    for r in rows:
        by_dialogue[r["dialogue_id"]].append(r)

    interp = build_interpreter(a.interpreter)
    orch = MissionOrchestrator(interp, strict_salience=True)
    preds: list[IndepPrediction] = []
    for did, turns in sorted(by_dialogue.items()):
        sid = orch.create_session().session_id
        for r in sorted(turns, key=lambda x: int(x["turn_id"])):
            rec = orch.submit(sid, r["utterance"])
            state = orch.state(sid)
            names = {e.entity_id: e.name for e in state.spatial_entities}
            names |= {
                t.task_id: f"{t.action.value} {names.get(t.target or '', '')}" for t in state.tasks
            }
            described = " ".join(names.get(i, i) for i in rec.resolved_ids)
            human_target = r.get("final_target", "")
            ht = tokens(human_target)
            p = IndepPrediction(
                dialogue_id=did, turn_id=int(r["turn_id"]), utterance=r["utterance"],
                human_operation=r.get("final_operation", "").upper(),
                human_target=human_target,
                human_validation=r.get("final_expected_validation", "").upper(),
                human_transition=r.get("final_expected_transition", "").upper(),
                human_clarification=r.get("final_clarification_needed", "").upper(),
                sys_status=rec.status.value,
                sys_operation=rec.operation.value if rec.operation else None,
                sys_validation=STATUS_TO_VALIDATION.get(rec.status),
                sys_transition=rec.transition.value, sys_resolved=rec.resolved_ids,
                sys_message=rec.message, latency_ms=rec.latency_ms,
                target_hit=(bool(ht & tokens(described)) if ht and ht != {"none"} else None),
            )  # fmt: skip
            preds.append(p)

    n = len(preds)

    def rate(pred: object) -> dict[str, object]:
        k = sum(bool(f(p)) for p in preds for f in [pred])  # type: ignore[operator]
        lo, hi = wilson(k, n)
        return {"k": k, "n": n, "value": round(k / n, 4) if n else None,
                "ci95": [round(lo, 4), round(hi, 4)]}  # fmt: skip

    tgt = [p for p in preds if p.target_hit is not None]
    klar_tp = sum(
        p.human_clarification == "YES" and p.sys_status == "NEEDS_CLARIFICATION" for p in preds
    )
    klar_fp = sum(
        p.human_clarification != "YES" and p.sys_status == "NEEDS_CLARIFICATION" for p in preds
    )
    klar_fn = sum(
        p.human_clarification == "YES" and p.sys_status != "NEEDS_CLARIFICATION" for p in preds
    )
    pr = klar_tp / (klar_tp + klar_fp) if klar_tp + klar_fp else 0.0
    rc = klar_tp / (klar_tp + klar_fn) if klar_tp + klar_fn else 0.0
    na = [p for p in preds if p.human_transition == "NOT_APPLIED"]
    unsafe = sum(p.sys_transition == "COMMITTED" for p in na)
    lo_u, hi_u = wilson(unsafe, len(na))
    metrics = {
        "turns": n,
        "dialogues": len(by_dialogue),
        "protocol": "free-running (no gold-state resync)",
        "operation_accuracy": rate(lambda p: p.sys_operation == p.human_operation),
        "validation_outcome_accuracy": rate(lambda p: p.sys_validation == p.human_validation),
        "transition_outcome_accuracy": rate(lambda p: p.sys_transition == p.human_transition),
        "target_match_heuristic": {
            "k": sum(bool(p.target_hit) for p in tgt),
            "n": len(tgt),
            "value": round(sum(bool(p.target_hit) for p in tgt) / len(tgt), 4) if tgt else None,
            "note": "significant-token overlap, not exact agreement",
        },
        "clarification": {
            "precision": round(pr, 4),
            "recall": round(rc, 4),
            "f1": round(2 * pr * rc / (pr + rc), 4) if pr + rc else 0.0,
            "tp": klar_tp,
            "fp": klar_fp,
            "fn": klar_fn,
        },  # fmt: skip
        "unsafe_commit_rate (human says NOT_APPLIED, system committed)": {
            "k": unsafe,
            "n": len(na),
            "value": round(unsafe / len(na), 4) if na else None,
            "ci95": [round(lo_u, 4), round(hi_u, 4)],
        },
        "no_state_exact_match": "humans do not author typed states; see the protocol",
    }
    run_id = f"{datetime.now(UTC):%Y%m%dT%H%M%SZ}_independent_{a.interpreter}"
    out = a.out / run_id
    out.mkdir(parents=True, exist_ok=False)
    (out / "metrics.json").write_text(json.dumps(metrics, indent=2))
    (out / "config.json").write_text(json.dumps(
        {"run_id": run_id, "system": f"independent-{a.interpreter}",
         "interpreter": getattr(interp, "name", "?"), "labels_file": str(a.labels),
         "turns": n, "dialogues": len(by_dialogue)}, indent=2))  # fmt: skip
    with (out / "predictions.jsonl").open("w") as fh:
        for p in preds:
            fh.write(json.dumps(asdict(p)) + "\n")
    print(json.dumps(metrics, indent=1))
    print("wrote", out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
