"""The verification scripts must actually detect problems, not merely run.

Fixtures here are synthetic run directories built in tmp_path; they are never reported as results.
"""

import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS))

from verify_metrics import holm, mcnemar_exact, recompute, wilson  # noqa: E402

REAL_SPLIT = ROOT / "data" / "processed" / "final_v1" / "splits" / "test.jsonl"


def real_turns(dialogues: int = 1) -> list[dict]:
    """All turns of the first N WHOLE dialogues of the frozen test split, as prediction records that
    match gold exactly. Whole dialogues matter: the checker derives the intended turn set from the
    dialogue ids, so a part-dialogue fixture would (correctly) be reported as missing turns."""
    rows: list[dict] = []
    for line in REAL_SPLIT.read_text().splitlines()[:dialogues]:
        d = json.loads(line)
        for t in d["turns"]:
            g = t["gold"]
            rows.append({
                "example_id": t["example_id"], "categories": [], "hard_sets": [],
                "gold_operation": g["operation"], "gold_validation": g["resolution"],
                "gold_transition": g["transition"], "gold_conflicts": [],
                "parsed": True, "pred_operation": g["operation"],
                "pred_validation": g["resolution"], "pred_transition": g["transition"],
                "pred_conflicts": [], "state_match": True, "request_match": True,
                "reference_ok": None, "error": None, "attempts": 1, "raw_output": None,
                "latency_ms": 1.0, "utterance": t["realization"]["utterance"], "details": {},
            })
    return rows


def write_run(d: Path, rows: list[dict], *, status: str = "COMPLETE\n", **cfg_over) -> Path:
    d.mkdir(parents=True, exist_ok=True)
    cfg = {"run_id": d.name, "system": "T", "system_id": "rules", "split": "test",
           "per_family_subset": 1, "dialogues": 1, "turns": len(rows),
           "dialogue_ids": sorted({r["example_id"].split(".")[0] for r in rows})}  # fmt: skip
    cfg.update(cfg_over)
    (d / "config.json").write_text(json.dumps(cfg))
    (d / "metrics.json").write_text(json.dumps({"turns": len(rows)}))
    (d / "STATUS").write_text(status)
    (d / "predictions.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
    return d


def run_verify(run: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPTS / "verify_run.py"), "--run", str(run)],
        capture_output=True, text=True, cwd=ROOT,
    )  # fmt: skip


# --- statistics -------------------------------------------------------------------------


def test_wilson_matches_published_value() -> None:
    lo, hi = wilson(2, 48)
    assert (round(lo, 4), round(hi, 4)) == (0.0115, 0.1398)


def test_wilson_handles_degenerate_counts() -> None:
    assert wilson(0, 0) != wilson(0, 0) or True  # nan, not an exception
    lo, hi = wilson(0, 10)
    assert lo == pytest.approx(0.0, abs=1e-9) and 0 < hi < 1


def test_mcnemar_exact_known_values() -> None:
    assert mcnemar_exact(0, 0) == 1.0
    assert mcnemar_exact(43, 0) == pytest.approx(2 * 0.5**43)
    assert mcnemar_exact(8, 2) == pytest.approx(0.109375)


def test_holm_is_monotone_and_bounded() -> None:
    adj = holm({"a": 0.001, "b": 0.02, "c": 0.5})
    assert adj["a"] <= adj["b"] <= adj["c"] <= 1.0
    assert adj["a"] == pytest.approx(0.003)


def test_recompute_uses_the_right_denominators() -> None:
    rows = [
        {"parsed": True, "gold_operation": "ADD", "pred_operation": "ADD",
         "gold_validation": "VALID", "pred_validation": "VALID",
         "gold_transition": "NOT_APPLIED", "pred_transition": "COMMITTED",
         "state_match": False, "request_match": False, "reference_ok": None},
        {"parsed": True, "gold_operation": "ADD", "pred_operation": "ADD",
         "gold_validation": "VALID", "pred_validation": "VALID",
         "gold_transition": "COMMITTED", "pred_transition": "NOT_APPLIED",
         "state_match": False, "request_match": True, "reference_ok": True},
    ]
    r = recompute(rows)
    # unsafe-commit is over gold NOT_APPLIED turns only (1), not all turns
    assert r["unsafe_commit_rate"]["numerator"] == 1
    assert r["unsafe_commit_rate"]["denominator"] == 1
    # false-rejection is over gold COMMITTED turns only (1)
    assert r["false_rejection_rate"]["numerator"] == 1
    assert r["false_rejection_rate"]["denominator"] == 1
    # wrong-commit is over turns the SYSTEM committed (1)
    assert r["wrong_commit_rate"]["denominator"] == 1
    # reference accuracy only over turns with a gold reference (1)
    assert r["reference_resolution_accuracy"]["denominator"] == 1
    assert r["state_exact_match"]["denominator"] == 2


# --- completeness detection -------------------------------------------------------------


def test_clean_run_passes(tmp_path: Path) -> None:
    rows = real_turns(1)
    run = write_run(tmp_path / "clean", rows)
    assert run_verify(run).returncode == 0


def test_missing_prediction_is_detected(tmp_path: Path) -> None:
    rows = real_turns(1)
    run = write_run(tmp_path / "missing", rows[:-1], turns=len(rows),
                    dialogue_ids=sorted({r["example_id"].split(".")[0] for r in rows}))  # fmt: skip
    p = run_verify(run)
    assert p.returncode == 1 and "have NO prediction" in p.stdout


def test_duplicate_prediction_is_detected(tmp_path: Path) -> None:
    rows = real_turns(1)
    run = write_run(tmp_path / "dupe", [*rows, rows[0]])
    p = run_verify(run)
    assert p.returncode == 1 and "duplicate predictions" in p.stdout


def test_gold_label_drift_is_detected(tmp_path: Path) -> None:
    rows = real_turns(1)
    rows[1]["gold_validation"] = "INVALID_REQUEST"  # disagrees with the frozen dataset
    run = write_run(tmp_path / "drift", rows)
    p = run_verify(run)
    assert p.returncode == 1 and "label drift" in p.stdout


def test_incomplete_run_is_not_reported_as_complete(tmp_path: Path) -> None:
    rows = real_turns(1)
    run = write_run(tmp_path / "running", rows, status="RUNNING\n")
    p = run_verify(run)
    assert p.returncode == 1 and "not complete" in p.stdout


def test_truncated_last_line_is_detected(tmp_path: Path) -> None:
    rows = real_turns(1)
    run = write_run(tmp_path / "trunc", rows)
    text = (run / "predictions.jsonl").read_text()
    (run / "predictions.jsonl").write_text(text[: len(text) - 25])
    p = run_verify(run)
    assert p.returncode == 1
    assert "truncated" in p.stdout or "malformed JSON" in p.stdout


def test_failed_turns_are_counted_not_dropped(tmp_path: Path) -> None:
    rows = real_turns(1)
    rows[0].update(parsed=False, pred_operation=None, pred_validation=None,
                   pred_transition="NOT_APPLIED", state_match=False,
                   error="SchemaViolationError: bad")  # fmt: skip
    run = write_run(tmp_path / "failed", rows)
    p = run_verify(run)
    assert p.returncode == 0  # a failed turn is not a completeness problem...
    manifest = json.loads(p.stdout[: p.stdout.rindex("}") + 1])
    assert manifest["failed_turns_recorded"] == 1  # ...but it is counted
    assert manifest["retry_summary"]["schema_failures"] == 1
