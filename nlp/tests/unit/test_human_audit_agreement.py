"""Study 2's analysis must refuse without real annotations, and be right when they exist.

The responses below are FIXTURES written to exercise the arithmetic. They are not annotations and
no number from this file is a study result.
"""

import ast
import csv
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "scripts/human_audit_agreement.py"
ASSIGNMENT = ROOT / "human_audit/assignment"
CHECKLIST = [f"Q{i}" for i in range(1, 10)]


def run(responses: Path, out: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT), "--assignment", str(ASSIGNMENT),
         "--responses", str(responses), "--out", str(out)],
        cwd=ROOT, capture_output=True, text=True,
    )  # fmt: skip


def sheets(tmp_path: Path, answer) -> Path:  # type: ignore[no-untyped-def]
    """Copy the blind sheets and fill them in with ``answer(annotator, example_id, question)``."""
    responses = tmp_path / "responses"
    responses.mkdir()
    for annotator in ("annotator_1", "annotator_2"):
        key = {
            r["item_id"]: r["example_id"]
            for r in csv.DictReader((ASSIGNMENT / f"{annotator}_key_PRIVATE.csv").open())
        }
        rows = list(csv.DictReader((ASSIGNMENT / f"{annotator}.csv").open()))
        for row in rows:
            for q in CHECKLIST:
                row[q] = answer(annotator, key[row["item_id"]], q)
        with (responses / f"{annotator}.csv").open("w", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
    return responses


def test_it_refuses_when_no_sheets_have_been_returned(tmp_path: Path) -> None:
    out = tmp_path / "out"
    result = run(tmp_path / "nothing", out)
    assert result.returncode == 1
    assert "has not been carried out" in result.stderr
    assert not out.exists()


def test_it_refuses_when_the_sheets_came_back_blank(tmp_path: Path) -> None:
    out = tmp_path / "out"
    result = run(sheets(tmp_path, lambda *_: ""), out)
    assert result.returncode == 1
    assert "An empty sheet is not a result" in result.stderr
    assert not out.exists()


def test_total_agreement_and_total_disagreement_are_both_reported_honestly(tmp_path: Path) -> None:
    out = tmp_path / "agree"
    # Q1: both always say Y -> undefined kappa, not 1.0. Q2: they always differ.
    def answer(annotator: str, example: str, q: str) -> str:
        if q == "Q1":
            return "Y"
        if q == "Q2":
            return "Y" if annotator == "annotator_1" else "N"
        return "Y" if sum(map(ord, example)) % 2 == 0 else "N"

    assert run(sheets(tmp_path, answer), out).returncode == 0
    report = json.loads((out / "agreement.json").read_text())
    assert report["shared_items_found"] == 240
    q1, q2 = report["per_question"]["Q1"], report["per_question"]["Q2"]
    assert q1["n_compared"] == 240 and q1["raw_agreement"] == 1.0
    assert q1["cohen_kappa"] is None, "a single label everywhere must not be reported as kappa 1.0"
    assert q2["raw_agreement"] == 0.0
    queue = list(csv.DictReader((out / "adjudication_queue.csv").open()))
    assert len(queue) == report["adjudication_queue_size"] >= 240
    assert all(row["final_answer"] == "" for row in queue)
    assert {row["question"] for row in queue} >= {"Q2"}


def test_blind_repeats_measure_self_consistency(tmp_path: Path) -> None:
    out = tmp_path / "repeat"
    seen: dict[tuple[str, str, str], str] = {}

    def answer(annotator: str, example: str, q: str) -> str:
        # flip the answer the second time the same turn is shown to the same annotator
        key = (annotator, example, q)
        value = "N" if key in seen else "Y"
        seen[key] = value
        return value

    assert run(sheets(tmp_path, answer), out).returncode == 0
    report = json.loads((out / "agreement.json").read_text())
    for annotator in ("annotator_1", "annotator_2"):
        stats = report["self_consistency"][annotator]
        assert stats["comparisons"] > 0 and stats["consistent"] == 0
    rows = list(csv.DictReader((out / "self_consistency.csv").open()))
    assert len(rows) == sum(
        report["self_consistency"][a]["comparisons"] for a in ("annotator_1", "annotator_2")
    )


def test_the_analysis_never_reads_the_gold_key() -> None:
    """Only the prose may mention the gold key; no executable string may name it."""
    tree = ast.parse(SCRIPT.read_text())
    docstrings = {
        id(node.body[0].value)
        for node in ast.walk(tree)
        if isinstance(node, ast.Module | ast.FunctionDef | ast.ClassDef)
        and node.body
        and isinstance(node.body[0], ast.Expr)
        and isinstance(node.body[0].value, ast.Constant)
        and isinstance(node.body[0].value.value, str)
    }
    code_strings = [
        node.value
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant)
        and isinstance(node.value, str)
        and id(node) not in docstrings
    ]
    assert not [s for s in code_strings if "gold_key" in s or "annotation_workbook" in s]
