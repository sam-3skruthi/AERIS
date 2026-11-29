"""Scaling configuration: family weights, hard-set minimums, executable plan (DEC-039).

The final dataset is generated from a **weighted family schedule** (a family
listed k times yields k dialogues per round). ``plan()`` computes the exact
dialogue counts by split and family for a number of rounds, and *estimates*
turn, category and hard-set counts from the pilot's measured per-dialogue
yields. ``minimal_rounds()`` finds the smallest round count meeting every
minimum. Nothing here generates data.
"""

from collections import Counter, defaultdict
from dataclasses import dataclass, field

from missionstate.dataset.generator import FAMILIES, SPLIT_PATTERN, family_for, split_for
from missionstate.dataset.schema import DialogueRecord, HardSet, Split

# Minimum number of TEST turns per hard set for the final dataset (owner STEP 4/5).
HARD_SET_MINIMUMS: dict[HardSet, int] = {
    HardSet.COREFERENCE_AMBIGUITY: 60,
    HardSet.UNSUPPORTED: 60,
    HardSet.COMPOUND: 80,
    HardSet.LONG_CONTEXT: 80,
    HardSet.TEMPORAL: 80,
    HardSet.CONTRADICTION: 100,
    HardSet.PRIORITY: 100,
    HardSet.CLARIFICATION_CONTINUATION: 60,
    HardSet.UNSEEN_LEXICAL: 150,
    HardSet.UNSEEN_PATTERN: 150,
}

# Planned weighted schedule for scaling (family -> dialogues per round).
SCALING_WEIGHTS: dict[str, int] = {
    "basic_lifecycle": 1,
    "declaration_and_alias": 1,
    "constraint_conflict_override": 4,
    "ambiguity_clarification": 5,
    "temporal": 3,
    "reprioritization": 2,
    "dependency": 2,
    "resource": 2,
    "spatial": 2,
    "unsupported_and_noop": 5,
    "long_mixed": 4,
    "track_deliver_rtb": 2,
    "temporal_conflicts": 3,
    "priority_strict": 2,
    "spatial_contradiction": 2,
    "task_duplication": 2,
}
SCALING_ROUNDS = 30  # recomputed by scripts/plan_scaling.py (docs/DATASET_SCALING_PLAN.md)


def weighted_schedule(weights: dict[str, int] = SCALING_WEIGHTS) -> tuple[str, ...]:
    """Round-robin schedule where each family appears ``weight`` times per round."""
    out: list[str] = []
    for fam in FAMILIES:
        out += [fam] * weights.get(fam, 0)
    return tuple(out)


@dataclass(frozen=True)
class ScalingPlan:
    rounds: int
    schedule: tuple[str, ...]
    dialogues: int
    split_counts: dict[str, int]
    per_family: dict[str, dict[str, int]]  # family -> split -> dialogues (exact)
    per_family_test_dialogues: dict[str, int]
    estimated_test_hard_sets: dict[str, float]
    estimated_unique_hard_turns: float
    estimated_turns: dict[str, float]  # split -> turns
    estimated_categories: dict[str, float]  # category -> turns (all splits)
    estimated_cell_turns: dict[str, dict[str, float]] = field(default_factory=dict)  # fam->split
    shortfalls: dict[str, float] = field(default_factory=dict)

    @property
    def ok(self) -> bool:
        return not self.shortfalls


def measured_yields(records: list[DialogueRecord]) -> dict[str, Counter[str]]:
    """Per family, per-dialogue means measured on real records.

    Keys: ``hard_*`` (test hard-set memberships per test dialogue), ``__unique__``
    (test turns in >=1 hard set per test dialogue), ``__turns__`` (turns per
    dialogue, all splits), ``cat:<name>`` (category turns per dialogue, all splits).
    """
    all_family: dict[str, list[Counter[str]]] = {}
    test_family: dict[str, list[Counter[str]]] = {}
    for r in records:
        c_all: Counter[str] = Counter({"__turns__": len(r.turns)})
        for t in r.turns:
            for cat in t.annotations.categories:
                c_all[f"cat:{cat.value}"] += 1
        all_family.setdefault(r.scenario_family, []).append(c_all)
        if r.split is Split.TEST:
            c: Counter[str] = Counter()
            for t in r.turns:
                for h in t.annotations.hard_sets:
                    c[h.value] += 1
                if t.annotations.hard_sets:
                    c["__unique__"] += 1
            test_family.setdefault(r.scenario_family, []).append(c)
    out: dict[str, Counter[str]] = {}
    for fam, counters in all_family.items():
        total: Counter[str] = Counter()
        for c in counters:
            total.update(c)
        out[fam] = Counter({k: v / len(counters) for k, v in total.items()})
        tc = test_family.get(fam, [])
        if tc:
            tot: Counter[str] = Counter()
            for c in tc:
                tot.update(c)
            out[fam].update({k: v / len(tc) for k, v in tot.items()})
    return out


def plan(
    rounds: int,
    yields: dict[str, Counter[str]],
    weights: dict[str, int] = SCALING_WEIGHTS,
    minimums: dict[HardSet, int] = HARD_SET_MINIMUMS,
) -> ScalingPlan:
    schedule = weighted_schedule(weights)
    n = rounds * len(schedule)
    per_family: dict[str, Counter[str]] = {}
    split_counts: Counter[str] = Counter()
    for i in range(n):
        sp = split_for(i, schedule)
        per_family.setdefault(family_for(i, schedule), Counter())[sp.value] += 1
        split_counts[sp.value] += 1
    test_per_family = {f: c.get("test", 0) for f, c in per_family.items()}
    est: dict[str, float] = defaultdict(float)
    unique = 0.0
    turns: dict[str, float] = defaultdict(float)
    cats: dict[str, float] = defaultdict(float)
    cell_turns: dict[str, dict[str, float]] = {}
    for fam, c in per_family.items():
        y = yields.get(fam, Counter())
        k = test_per_family[fam]
        for key, val in y.items():
            if key.startswith("hard_"):
                est[key] += k * val
            elif key.startswith("cat:"):
                cats[key[4:]] += sum(c.values()) * val
        unique += k * y.get("__unique__", 0.0)
        for split_name, m in c.items():
            turns[split_name] += m * y.get("__turns__", 0.0)
            cell_turns.setdefault(fam, {})[split_name] = round(m * y.get("__turns__", 0.0), 1)
    shortfalls = {
        hs.value: minimums[hs] - est.get(hs.value, 0.0)
        for hs in minimums
        if est.get(hs.value, 0.0) < minimums[hs]
    }
    return ScalingPlan(
        rounds=rounds,
        schedule=schedule,
        dialogues=n,
        split_counts=dict(split_counts),
        per_family={f: dict(c) for f, c in sorted(per_family.items())},
        per_family_test_dialogues=test_per_family,
        estimated_test_hard_sets={k: round(v, 1) for k, v in sorted(est.items())},
        estimated_unique_hard_turns=round(unique, 1),
        estimated_turns={k: round(v, 1) for k, v in sorted(turns.items())},
        estimated_categories={k: round(v, 1) for k, v in sorted(cats.items())},
        estimated_cell_turns={f: cell_turns[f] for f in sorted(cell_turns)},
        shortfalls={k: round(v, 1) for k, v in shortfalls.items()},
    )


def minimal_rounds(
    yields: dict[str, Counter[str]],
    weights: dict[str, int] = SCALING_WEIGHTS,
    minimums: dict[HardSet, int] = HARD_SET_MINIMUMS,
    limit: int = 200,
) -> int:
    """Smallest number of rounds whose plan meets every minimum (0 if none within limit)."""
    for r in range(1, limit + 1):
        if plan(r, yields, weights, minimums).ok:
            return r
    return 0


# --- human-audit math (DEC-047) ------------------------------------------------------
#
# The audit is stratified by SCENARIO FAMILY x SPLIT, not by schedule slot: a
# family listed k times in the weighted schedule is still ONE audit cell (its k
# slots produce dialogues of the same family). So the sample size is
# |FAMILIES| x |splits| x per_cell, independent of S.

AUDIT_TURNS_PER_CELL = 20


def audit_sample_size(
    families: tuple[str, ...] = FAMILIES,
    splits: tuple[Split, ...] = tuple(Split),
    per_cell: int = AUDIT_TURNS_PER_CELL,
) -> int:
    """Planned audit turns = families x splits x per_cell (20 per cell by default)."""
    return len(set(families)) * len(set(splits)) * per_cell


def audit_cell_shortfalls(p: ScalingPlan, per_cell: int = AUDIT_TURNS_PER_CELL) -> dict[str, float]:
    """Cells whose *estimated* turn count is below ``per_cell`` (must be empty for the
    final dataset; the validator re-checks on real records)."""
    out: dict[str, float] = {}
    for fam, by_split in p.estimated_cell_turns.items():
        for split in Split:
            n = by_split.get(split.value, 0.0)
            if n < per_cell:
                out[f"{fam}/{split.value}"] = n
    return out


def split_math(rounds: int, schedule: tuple[str, ...] = FAMILIES) -> dict[str, int]:
    """Exact dialogue-level split counts for ``rounds`` rounds of ``schedule``."""
    counts: Counter[str] = Counter()
    for i in range(rounds * len(schedule)):
        counts[split_for(i, schedule).value] += 1
    return dict(counts)


def plan_markdown(p: ScalingPlan, minimums: dict[HardSet, int] = HARD_SET_MINIMUMS) -> str:
    lines = [
        "# Scaling plan (executable estimate)",
        "",
        f"- rounds: {p.rounds}; schedule length: {len(p.schedule)}; dialogues: **{p.dialogues}**",
        f"- split (exact, dialogue-level): {p.split_counts}",
        f"- estimated turns by split: {p.estimated_turns} "
        f"(total {round(sum(p.estimated_turns.values()))})",
        f"- estimated unique test turns in >=1 hard set: {p.estimated_unique_hard_turns}",
        f"- minimums met: **{'yes' if p.ok else 'NO'}** {p.shortfalls or ''}",
        "",
        "## Family distribution (exact dialogues)",
        "",
        "| family | train | dev | test |",
        "|---|---|---|---|",
    ]
    for fam, c in p.per_family.items():
        lines.append(f"| {fam} | {c.get('train', 0)} | {c.get('dev', 0)} | {c.get('test', 0)} |")
    lines += [
        "",
        "## Hard sets: estimated test memberships vs minimums",
        "",
        "| hard set | minimum | estimate |",
        "|---|---|---|",
    ]
    for hs in minimums:
        est = p.estimated_test_hard_sets.get(hs.value, 0.0)
        lines.append(f"| {hs.value} | {minimums[hs]} | {est} |")
    families = tuple(sorted(set(p.schedule)))
    short = audit_cell_shortfalls(p)
    lines += [
        "",
        "## Human-audit math (DEC-047)",
        "",
        f"- audit cells = scenario families x splits = {len(families)} x 3 "
        f"(schedule length S = {len(p.schedule)} is NOT the family count)",
        f"- planned audit turns = {len(families)} x 3 x {AUDIT_TURNS_PER_CELL} = "
        f"**{audit_sample_size(families)}**; self-consistency repeats = "
        f"{-(-audit_sample_size(families) // 10)} (10 %)",
        f"- estimated turns per smallest cell: "
        f"{min(v for d in p.estimated_cell_turns.values() for v in d.values()):.1f}; "
        f"cells below {AUDIT_TURNS_PER_CELL}: {short or 'none'}",
    ]
    lines += ["", "## Categories (estimated turns, all splits)", ""]
    lines += [f"- {k}: {v}" for k, v in p.estimated_categories.items()]
    lines += [
        "",
        "Dialogue counts and splits are exact; turn, category and hard-set numbers are "
        "estimates from the pilot's measured per-dialogue yields.",
    ]
    return "\n".join(lines) + "\n"


__all__ = [
    "AUDIT_TURNS_PER_CELL",
    "HARD_SET_MINIMUMS",
    "SCALING_ROUNDS",
    "SCALING_WEIGHTS",
    "SPLIT_PATTERN",
    "ScalingPlan",
    "audit_cell_shortfalls",
    "audit_sample_size",
    "measured_yields",
    "minimal_rounds",
    "plan",
    "plan_markdown",
    "split_math",
    "weighted_schedule",
]
