"""Study 2 analysis: agreement, self-consistency and findings for the 960-turn benchmark audit.

    .venv/bin/python scripts/human_audit_agreement.py --assignment human_audit/assignment \
        --responses human_audit/responses --out human_audit/analysis

**Refuses to produce any number until real annotations exist.** It never invents, imputes or
simulates a response, and it never reads `gold_key.csv`: this script measures what the annotators
said and where they disagreed. Comparing their answers with the generator's gold is a separate step
that happens after adjudication.

Expected input: one CSV per annotator in ``--responses``, named like the blind sheets
(`annotator_1.csv`), with the sheet's columns filled in. The private key files written beside the
blind sheets map opaque item ids back to benchmark turns and say which showings are repeats.

Outputs: `agreement.json`, `adjudication_queue.csv` (every shared item the two annotators answered
differently, for a third person to settle) and `self_consistency.csv`.
"""

import argparse
import csv
import json
import sys
from collections import Counter
from itertools import combinations
from pathlib import Path
from typing import Any

ANNOTATORS = ("annotator_1", "annotator_2")
CHECKLIST = tuple(f"Q{i}" for i in range(1, 10))
FREE_TEXT = ("independent_operation", "independent_target", "notes")


def cohen_kappa(pairs: list[tuple[str, str]]) -> float | None:
    """Chance-corrected agreement. ``None`` when it is undefined (no data, or one label only)."""
    if not pairs:
        return None
    labels = sorted({v for pair in pairs for v in pair})
    n = len(pairs)
    observed = sum(a == b for a, b in pairs) / n
    first, second = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    expected = sum((first[v] / n) * (second[v] / n) for v in labels)
    if expected >= 1.0:
        return None  # every item carries the same label: kappa is undefined, not 1.0
    return round((observed - expected) / (1 - expected), 4)


def read_responses(path: Path) -> dict[str, dict[str, str]]:
    rows = list(csv.DictReader(path.open()))
    return {r["item_id"]: r for r in rows}


def answered(row: dict[str, str]) -> bool:
    return any((row.get(q) or "").strip() for q in CHECKLIST)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--assignment", type=Path, required=True)
    ap.add_argument("--responses", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()

    missing = [n for n in ANNOTATORS if not (a.responses / f"{n}.csv").exists()]
    if missing:
        print(
            f"No completed annotation sheets for {', '.join(missing)} in {a.responses}.\n"
            "Study 2 has not been carried out; see docs/HUMAN_AUDIT_PROTOCOL.md and\n"
            "docs/PHASE4_HUMAN_VALIDATION_READINESS.md. Nothing analysed, nothing written.",
            file=sys.stderr,
        )
        return 1

    responses = {n: read_responses(a.responses / f"{n}.csv") for n in ANNOTATORS}
    keys = {
        n: {r["item_id"]: r for r in csv.DictReader((a.assignment / f"{n}_key_PRIVATE.csv").open())}
        for n in ANNOTATORS
    }
    filled = {n: sum(answered(r) for r in responses[n].values()) for n in ANNOTATORS}
    empty = [n for n in ANNOTATORS if filled[n] == 0]
    if empty:
        print(
            f"Sheets found but no checklist answers recorded for {', '.join(empty)}.\n"
            "Nothing analysed. An empty sheet is not a result.",
            file=sys.stderr,
        )
        return 1

    # --- inter-annotator agreement on the shared items ------------------------------------
    example_of = {
        n: {item: k["example_id"] for item, k in keys[n].items() if k["showing"] == "primary"}
        for n in ANNOTATORS
    }
    first, second = ANNOTATORS
    shared = sorted(set(example_of[first].values()) & set(example_of[second].values()))
    item_for = {n: {v: k for k, v in example_of[n].items()} for n in ANNOTATORS}

    agreement: dict[str, Any] = {
        "status": "computed from real annotations",
        "items_on_each_sheet": {n: len(responses[n]) for n in ANNOTATORS},
        "items_answered": filled,
        "shared_items_expected": 240,
        "shared_items_found": len(shared),
        "per_question": {},
    }
    disagreements: list[dict[str, str]] = []
    for q in CHECKLIST:
        pairs: list[tuple[str, str]] = []
        for example in shared:
            rows = [responses[n].get(item_for[n][example]) for n in ANNOTATORS]
            if not all(rows) or not all(answered(r) for r in rows if r):  # type: ignore[arg-type]
                continue
            values = [(r.get(q) or "").strip().upper() for r in rows]  # type: ignore[union-attr]
            if not all(values):
                continue
            pairs.append((values[0], values[1]))
            if values[0] != values[1]:
                disagreements.append({
                    "example_id": example, "question": q,
                    f"{first}_answer": values[0], f"{second}_answer": values[1],
                    f"{first}_item_id": item_for[first][example],
                    f"{second}_item_id": item_for[second][example],
                    "final_answer": "", "adjudicator_id": "", "adjudication_reason": "",
                })  # fmt: skip
        agreement["per_question"][q] = {
            "n_compared": len(pairs),
            "raw_agreement": round(sum(x == y for x, y in pairs) / len(pairs), 4) if pairs else None,
            "cohen_kappa": cohen_kappa(pairs),
            "label_counts": {n: dict(Counter(p[i] for p in pairs)) for i, n in enumerate(ANNOTATORS)},
        }

    # --- intra-annotator self-consistency on the blind repeats --------------------------
    consistency: list[dict[str, str]] = []
    for n in ANNOTATORS:
        by_example: dict[str, list[str]] = {}
        for item, k in keys[n].items():
            by_example.setdefault(k["example_id"], []).append(item)
        for example, items in by_example.items():
            if len(items) < 2:
                continue
            for x, y in combinations(sorted(items), 2):
                rows = (responses[n].get(x), responses[n].get(y))
                if not all(rows) or not all(answered(r) for r in rows if r):  # type: ignore[arg-type]
                    continue
                for q in CHECKLIST:
                    first_value = (rows[0].get(q) or "").strip().upper()  # type: ignore[union-attr]
                    second_value = (rows[1].get(q) or "").strip().upper()  # type: ignore[union-attr]
                    if first_value and second_value:
                        consistency.append({
                            "annotator": n, "example_id": example, "question": q,
                            "first_showing": first_value, "second_showing": second_value,
                            "consistent": str(first_value == second_value),
                        })  # fmt: skip
    agreement["self_consistency"] = {
        n: {
            "comparisons": sum(1 for c in consistency if c["annotator"] == n),
            "consistent": sum(
                1 for c in consistency if c["annotator"] == n and c["consistent"] == "True"
            ),
        }
        for n in ANNOTATORS
    }
    agreement["adjudication_queue_size"] = len(disagreements)
    agreement["reading"] = [
        "Agreement is between the two annotators. It says nothing about whether either of them "
        "agrees with the generator's gold; that comparison comes after adjudication.",
        "A question where both annotators answered the same label throughout has an undefined "
        "kappa, reported as null rather than 1.0.",
        "240 shared items pin raw agreement to roughly +/-5 percentage points.",
    ]

    a.out.mkdir(parents=True, exist_ok=True)
    (a.out / "agreement.json").write_text(json.dumps(agreement, indent=2))
    if disagreements:
        with (a.out / "adjudication_queue.csv").open("w", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=list(disagreements[0]))
            writer.writeheader()
            writer.writerows(disagreements)
    if consistency:
        with (a.out / "self_consistency.csv").open("w", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=list(consistency[0]))
            writer.writeheader()
            writer.writerows(consistency)

    print(f"shared items compared: {agreement['shared_items_found']} of 240 expected")
    for q, v in agreement["per_question"].items():
        print(f"  {q}: n={v['n_compared']:4} raw={v['raw_agreement']} kappa={v['cohen_kappa']}")
    for n, v in agreement["self_consistency"].items():
        print(f"  {n}: {v['consistent']}/{v['comparisons']} repeat answers consistent")
    print(f"wrote {a.out}; {len(disagreements)} answers need adjudication")
    return 0


if __name__ == "__main__":
    sys.exit(main())
