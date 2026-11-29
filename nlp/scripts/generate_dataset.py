"""Generate a (pilot) dataset deterministically.

    uv run python scripts/generate_dataset.py --seed 20260920 --dialogues 44 \
        --out data/processed/pilot

Writes dialogues.jsonl, one JSONL per split under splits/, and manifest.json.
``--schedule weighted`` uses the frozen scaling schedule (final dataset).
"""

import argparse
import json
import sys
from pathlib import Path

from missionstate.dataset import generate, manifest, write_dialogues, write_manifest
from missionstate.dataset.allocation import dry_run, dry_run_markdown
from missionstate.dataset.generator import FAMILIES, GenerationStats
from missionstate.dataset.scaling import weighted_schedule


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--dialogues", type=int, default=44)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument(
        "--schedule",
        choices=("uniform", "weighted"),
        default="uniform",
        help="uniform: one dialogue per family per round (pilot); "
        "weighted: scaling.SCALING_WEIGHTS (final dataset, FINAL_DATASET_PROTOCOL.md)",
    )
    args = ap.parse_args()

    schedule = FAMILIES if args.schedule == "uniform" else weighted_schedule()
    # capacity guard (DEC-050/051): the allocation dry run must PASS or WARN, never FAIL
    d = dry_run(args.seed, args.dialogues, schedule)
    if not d.ok:
        print(dry_run_markdown(d))
        sys.exit(f"allocation guard: {len(d.failed)} pool(s) cannot supply their dialogues")
    for p in d.warned:
        print(f"allocation WARN {p.pool}: required {p.required}, available {p.available}")
    stats = GenerationStats()
    records = generate(args.seed, args.dialogues, schedule=schedule, stats=stats)
    print(
        f"duplicate pressure: {stats.retries} re-seeds over {stats.dialogues} dialogues "
        f"(rate {stats.retry_rate:.3f}); attempts used: {dict(sorted(stats.attempts.items()))}"
    )
    write_dialogues(records, args.out / "dialogues.jsonl")
    for split in ("train", "dev", "test"):
        write_dialogues(
            [r for r in records if r.split.value == split], args.out / "splits" / f"{split}.jsonl"
        )
    m = manifest(records, args.seed, schedule=schedule)
    write_manifest(m, args.out / "manifest.json")
    (args.out / "allocation_trace.json").write_text(
        json.dumps({"master_seed": args.seed, "grants": stats.trace}, indent=1), encoding="utf-8"
    )
    print(f"wrote {m.dialogues} dialogues / {m.turns} turns to {args.out} (seed {args.seed})")


if __name__ == "__main__":
    main()
