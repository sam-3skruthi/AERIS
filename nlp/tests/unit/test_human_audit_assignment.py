"""The 960-turn audit partition must match docs/HUMAN_AUDIT_PROTOCOL.md section 2 exactly."""

import collections
import csv
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "scripts/human_audit_assign.py"
PER_CELL = 20


def partition():  # type: ignore[no-untyped-def]
    sys.path.insert(0, str(ROOT / "scripts"))
    from human_audit_assign import partition as fn

    return fn


def test_every_cell_splits_into_five_shared_and_fifteen_single() -> None:
    fn = partition()
    for cell in range(48):
        sets = collections.Counter(fn(cell, i) for i in range(PER_CELL))
        assert sets["shared"] == 5
        assert sets["A"] + sets["B"] == 15
        assert sets["A"] == (8 if cell % 2 == 0 else 7)


def test_the_two_sets_come_out_equal_over_48_cells() -> None:
    fn = partition()
    sets = collections.Counter(fn(cell, i) for cell in range(48) for i in range(PER_CELL))
    assert sets == {"A": 360, "B": 360, "shared": 240}


def test_generated_sheets_are_blind_reproducible_and_correctly_owned(tmp_path: Path) -> None:
    out = tmp_path / "assignment"
    run = subprocess.run(
        [sys.executable, str(SCRIPT), "--out", str(out)],
        cwd=ROOT, capture_output=True, text=True,
    )  # fmt: skip
    assert run.returncode == 0, run.stderr
    rows = list(csv.DictReader((out / "assignment.csv").open()))
    assert len(rows) == 960
    assert collections.Counter(r["set"] for r in rows) == {"A": 360, "B": 360, "shared": 240}
    repeats = [r for r in rows if r["repeat_id"]]
    assert len(repeats) == 96
    assert all(r["repeat_owner"] in r["annotators"].split(";") for r in repeats)

    for annotator in ("annotator_1", "annotator_2"):
        sheet = list(csv.DictReader((out / f"{annotator}.csv").open()))
        key = list(csv.DictReader((out / f"{annotator}_key_PRIVATE.csv").open()))
        mine = [r for r in rows if annotator in r["annotators"].split(";")]
        owned = [r for r in repeats if r["repeat_owner"] == annotator]
        assert len(sheet) == len(key) == len(mine) + len(owned)
        # blind: an annotator sees only an opaque id, the history and the utterance
        assert all(not row[k] for row in sheet for k in row if k.startswith(("Q", "independent")))
        forbidden = {"gold_operation", "gold_validation", "example_id", "dialogue_id"}
        assert not forbidden & set(sheet[0])
        # a repeat must not be recognisable: one id space, no marker on the sheet
        ids = [r["item_id"] for r in sheet]
        assert ids == sorted(ids) and len(set(ids)) == len(ids)
        assert all(re.fullmatch(r"A[12]-\d{3}", i) for i in ids)
        assert [k["item_id"] for k in key] == ids
        assert sum(k["showing"] == "repeat" for k in key) == len(owned)
        # the repeat shows the same utterance as its first showing
        by_example: dict[str, list[str]] = {}
        text = {row["item_id"]: row["utterance"] for row in sheet}
        for k in key:
            by_example.setdefault(k["example_id"], []).append(text[k["item_id"]])
        assert all(len(set(v)) == 1 for v in by_example.values())

    second = tmp_path / "again"
    assert (
        subprocess.run(
            [sys.executable, str(SCRIPT), "--out", str(second)], cwd=ROOT, capture_output=True
        ).returncode
        == 0
    )
    assert (second / "annotator_1.csv").read_bytes() == (out / "annotator_1.csv").read_bytes()
    # refuses to overwrite an existing assignment
    assert (
        subprocess.run(
            [sys.executable, str(SCRIPT), "--out", str(out)], cwd=ROOT, capture_output=True
        ).returncode
        == 1
    )
