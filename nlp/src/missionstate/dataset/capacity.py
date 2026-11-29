"""First-turn capacity analysis and generation guard (DEC-050).

A dialogue's first turn is realized on the empty mission state, so two dialogues of
the same family can only differ at turn 1 through the *first step's* free factors:
action word, target designator, role, priority form, temporal form, moving
target, realization template and lexical pool. When a (family, split) cell must
supply more dialogues than that space holds — or a sizeable fraction of it — the
deterministic re-seed (DEC-038) collides repeatedly and the exact-duplicate hard
check fails (the 1260-dialogue candidate: 161 duplicates, 117 at turn 1).

Two independent measurements are reported per (family, split):

* **analytic** — the product of the declared first-step factors
  (`FIRST_STEPS`), using the real template registry (`realization.eligible`)
  and lexicon pools for the split. It is exact for the factors listed and
  ignores nothing the builder randomizes at turn 1 (the specs are checked
  against the builders by `test_capacity_specs_match_builders`).
* **empirical** — distinct first-turn keys observed over ``n`` seeded builds,
  with the Chao1 lower bound on the total number of distinct keys and the
  Good-Turing estimate of unseen mass. If the empirical distinct count ever
  exceeds the analytic count, the spec is wrong and the test fails.

Exact duplicates are detected across ALL dialogues, not per family, so families
whose first steps are indistinguishable (same ``FirstStep`` spec) draw from ONE
shared space: e.g. every plain "AddTask on a zone" family competes for the same
first turns. Cells are therefore grouped by spec and the guard judges the
**group** supply against the shared capacity (this is why
``unsupported_and_noop`` produced 47 duplicates in the 1260 candidate although
its own supply was only 23 % of the space).

This analytic report is the *theoretical* layer. Since DEC-051 turn 1 is
allocated without replacement (``allocation.py``), so re-seed exhaustion at turn 1
cannot occur; the operative pre-generation guard is ``allocation.dry_run``, which
reports valid / post-dedup / required / allocated / unused per pool.
"""

from collections import Counter
from dataclasses import dataclass, field

from missionstate.dataset import realization as rz
from missionstate.dataset.generator import (
    FAMILIES,
    MAX_ATTEMPTS,
    SPLIT_PATTERN,
    build_dialogue,
    family_for,
    split_for,
)
from missionstate.dataset.schema import Split
from missionstate.dataset.world import LEXICON, TARGETS, pools_for

CAPACITY_MARGIN = 5.0  # capacity must be >= margin x scheduled supply, else WARN


@dataclass(frozen=True)
class FirstStep:
    """Free factors of a family's first step (what turn 1 can vary over)."""

    step_type: str
    verbs: tuple[str, ...]  # lexicon slots the action word is drawn from ("" = no verb slot)
    pool: str  # entity pool attribute for the target
    priority: str | None = None  # lexicon slot for the priority word
    temporal: int = 1  # number of temporal phrases the builder chooses among
    temporal_fixed: bool = False  # one fixed temporal phrase (slot filled, no choice)
    role: bool = False
    subjects: bool = False  # moving-target factor (TARGETS[split])
    second: tuple[str, ...] = ()  # TwoTasks: verb slots of the second task (same pool)
    fixed_slots: tuple[str, ...] = ()  # non-lexical filled slots ("requires", ...)


# Derived from each builder's first ``emit`` (generator.py); verified by a unit test.
_DEFAULT_VERBS = ("survey", "inspect", "patrol", "monitor", "search")
FIRST_STEPS: dict[str, FirstStep] = {
    "basic_lifecycle": FirstStep("AddTask", ("search",), "zones"),
    "declaration_and_alias": FirstStep("DeclareEntity", (), "structures"),
    "constraint_conflict_override": FirstStep("AddTask", _DEFAULT_VERBS, "zones"),
    "ambiguity_clarification": FirstStep("TwoTasks", _DEFAULT_VERBS, "zones", second=("patrol",)),
    "temporal": FirstStep("AddTask", _DEFAULT_VERBS, "zones", temporal=3),
    "reprioritization": FirstStep("AddTask", _DEFAULT_VERBS, "zones", priority="top"),
    "dependency": FirstStep("AddTask", _DEFAULT_VERBS, "zones"),
    "resource": FirstStep("AddTask", _DEFAULT_VERBS, "zones", fixed_slots=("requires",)),
    "spatial": FirstStep("AddTask", _DEFAULT_VERBS, "zones"),
    "unsupported_and_noop": FirstStep("AddTask", _DEFAULT_VERBS, "zones"),
    "long_mixed": FirstStep("AddTask", _DEFAULT_VERBS, "zones", priority="top"),
    "track_deliver_rtb": FirstStep("AddTaskTrack", ("track",), "routes", subjects=True),
    "temporal_conflicts": FirstStep("AddTask", _DEFAULT_VERBS, "zones", temporal_fixed=True),
    "priority_strict": FirstStep("AddTask", _DEFAULT_VERBS, "zones", priority="top"),
    "spatial_contradiction": FirstStep("AddTask", _DEFAULT_VERBS, "zones"),
    "task_duplication": FirstStep("AddTask", ("patrol", "survey", "monitor", "inspect"), "zones"),
}


def _words(slot: str, split: Split) -> int:
    core, held = LEXICON[slot]
    return len(set(core) | set(held)) if split is Split.TEST else len(set(core))


def _templates(step_type: str, split: Split, slots: dict[str, str]) -> list[rz.Template]:
    pools = (False, True) if split is Split.TEST else (False,)
    seen: dict[str, rz.Template] = {}
    for held in pools:
        for t in rz.eligible(step_type, split, held, slots):
            seen[t.id] = t
    return list(seen.values())


def analytic_capacity(family: str, split: Split) -> int:
    """Distinct first-turn realizations reachable for ``family`` in ``split``."""
    fs = FIRST_STEPS[family]
    pools = pools_for(split)
    n_targets = len(getattr(pools, fs.pool))
    n_verbs = sum(_words(v, split) for v in fs.verbs) or 1
    n_prio = _words(fs.priority, split) if fs.priority else 1
    n_subj = len(TARGETS[split]) if fs.subjects else 1
    # representative filled-slot dict mirroring ``_Live._slots`` so ``eligible`` applies
    # exactly the builder's template filter
    x = "x"
    has_t = fs.temporal > 1 or fs.temporal_fixed
    slots = {
        "verb": x if fs.verbs else "",
        "target": x,
        "role": x if fs.role else "",
        "role_sfx": x if fs.role else "",
        "temporal": x if has_t else "",
        "temporal_sfx": x if has_t else "",
        "priority": x if fs.priority else "",
        "priority_short": x if fs.priority else "",
        "noun": x,
        "a_noun": x,
        "subject": x if fs.subjects else "",
        "payload": "",
    }
    slots.update({s: x for s in fs.fixed_slots})
    if fs.step_type == "DeclareEntity":
        slots = {"name": x, "kind": x, "a_kind": x}
    if fs.step_type == "TwoTasks":
        slots = {"verb1": x, "target1": x, "verb2": x, "target2": x}
    templates = _templates(fs.step_type, split, slots)
    total = 0
    for t in templates:
        prio = 1 if ("{priority_short}" in t.pattern or not fs.priority) else n_prio
        total += n_verbs * n_targets * prio * fs.temporal * n_subj
    if fs.second:
        n_second = sum(_words(v, split) for v in fs.second)
        total *= n_second * (n_targets - 1)
    return total


@dataclass(frozen=True)
class Empirical:
    samples: int
    distinct: int
    singletons: int
    doubletons: int

    @property
    def chao1(self) -> float:
        """Lower-bound estimate of the total number of distinct first turns."""
        if self.doubletons:
            return self.distinct + self.singletons**2 / (2 * self.doubletons)
        return self.distinct + self.singletons * (self.singletons - 1) / 2

    @property
    def unseen_mass(self) -> float:
        """Good-Turing: probability the next draw is a new first turn."""
        return self.singletons / self.samples if self.samples else 1.0


def _first_key(rec: object) -> str:
    from missionstate.dataset.generator import _turn_keys  # local: private helper

    return next(iter(_turn_keys(rec)))  # type: ignore[arg-type]


def empirical_capacity(family: str, split: Split, samples: int = 400) -> Empirical:
    """Distinct first-turn keys over ``samples`` seeded single-turn builds."""
    fam_index = FAMILIES.index(family)
    round_ = next(r for r in range(len(SPLIT_PATTERN)) if SPLIT_PATTERN[r] is split)
    index = round_ * len(FAMILIES) + fam_index  # uniform schedule position in that split
    counts: Counter[str] = Counter()
    for seed in range(samples):
        rec = build_dialogue(10**9 + seed, index, max_turns=1)
        assert rec.split is split and rec.scenario_family == family
        counts[_first_key(rec)] += 1
    f = Counter(counts.values())
    return Empirical(samples, len(counts), f[1], f[2])


@dataclass(frozen=True)
class CellCapacity:
    family: str
    split: str
    supply: int  # dialogues scheduled for this family in this split
    analytic: int  # capacity of the (shared) first-turn space
    empirical: Empirical | None
    margin: float
    group: tuple[str, ...] = ()  # families sharing this first-turn space (incl. self)
    group_supply: int = 0  # their summed supply in this split

    @property
    def saturation(self) -> float:
        """Group supply / shared capacity: the quantity that drives collisions."""
        return self.group_supply / self.analytic if self.analytic else float("inf")

    @property
    def status(self) -> str:
        if self.analytic < self.group_supply:
            return "FAIL"
        if self.analytic < self.margin * self.group_supply:
            return "WARN"
        return "OK"


@dataclass(frozen=True)
class CapacityReport:
    rounds: int
    schedule: tuple[str, ...]
    cells: tuple[CellCapacity, ...]
    issues: list[str] = field(default_factory=list)

    @property
    def failed(self) -> list[CellCapacity]:
        return [c for c in self.cells if c.status == "FAIL"]

    @property
    def warned(self) -> list[CellCapacity]:
        return [c for c in self.cells if c.status == "WARN"]

    @property
    def ok(self) -> bool:
        """No shared space is over capacity. (Since DEC-051 first turns are allocated
        without replacement, so this analytic bound is the theoretical layer; the
        operative guard is ``allocation.dry_run``.)"""
        return not self.failed


def supply(rounds: int, schedule: tuple[str, ...]) -> dict[tuple[str, str], int]:
    out: Counter[tuple[str, str]] = Counter()
    for i in range(rounds * len(schedule)):
        out[(family_for(i, schedule), split_for(i, schedule).value)] += 1
    return dict(out)


def shared_groups(families: tuple[str, ...]) -> dict[str, tuple[str, ...]]:
    """family -> all families whose first step is indistinguishable from its own."""
    by_spec: dict[FirstStep, list[str]] = {}
    for fam in families:
        by_spec.setdefault(FIRST_STEPS[fam], []).append(fam)
    return {fam: tuple(by_spec[FIRST_STEPS[fam]]) for fam in families}


def capacity_report(
    rounds: int,
    schedule: tuple[str, ...],
    margin: float = CAPACITY_MARGIN,
    empirical_samples: int = 0,
) -> CapacityReport:
    """Analytic (and optionally empirical) capacity of every (family, split) cell vs
    the supply of its shared first-turn space. ``empirical_samples`` = 0 skips the
    sampled estimate."""
    sup = supply(rounds, schedule)
    fams = tuple(sorted(set(schedule)))
    groups = shared_groups(fams)
    cells: list[CellCapacity] = []
    issues: list[str] = []
    for fam in fams:
        for split in Split:
            n = sup.get((fam, split.value), 0)
            an = analytic_capacity(fam, split)
            emp = empirical_capacity(fam, split, empirical_samples) if empirical_samples else None
            if emp is not None and emp.distinct > an:
                issues.append(
                    f"{fam}/{split.value}: empirical distinct {emp.distinct} > analytic {an}"
                )
            gs = sum(sup.get((g, split.value), 0) for g in groups[fam])
            cells.append(CellCapacity(fam, split.value, n, an, emp, margin, groups[fam], gs))
    return CapacityReport(rounds, schedule, tuple(cells), issues)


def capacity_markdown(rep: CapacityReport) -> str:
    lines = [
        "# First-turn capacity analysis (DEC-050)",
        "",
        f"- rounds: {rep.rounds}; schedule length: {len(rep.schedule)}; "
        f"margin: {rep.cells[0].margin if rep.cells else CAPACITY_MARGIN}x; "
        f"re-seed attempts: {MAX_ATTEMPTS}",
        f"- cells FAIL (shared capacity < group supply): {len(rep.failed)}; "
        f"WARN (capacity < margin x group supply): {len(rep.warned)}; "
        f"spec issues: {rep.issues or 'none'}",
        "- theoretical layer only: first turns are ALLOCATED without replacement (DEC-051), "
        "so the operative guard is the allocation dry run (`DATASET_ALLOCATION_DRY_RUN.md`)",
        "",
        "| family | split | supply | shared space (group size) | group supply | capacity | "
        "saturation | empirical distinct / samples | chao1 | unseen | status |",
        "|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for c in rep.cells:
        e = c.empirical
        emp = f"{e.distinct} / {e.samples}" if e else "-"
        chao = f"{e.chao1:.0f}" if e else "-"
        um = f"{e.unseen_mass:.2f}" if e else "-"
        lines.append(
            f"| {c.family} | {c.split} | {c.supply} | {FIRST_STEPS[c.family].step_type}"
            f"{'*' if len(c.group) > 1 else ''} ({len(c.group)}) | {c.group_supply} | "
            f"{c.analytic} | {c.saturation:.2f} | {emp} | {chao} | {um} | **{c.status}** |"
        )
    groups = {c.group for c in rep.cells if len(c.group) > 1}
    lines += [
        "",
        "Shared first-turn spaces (*): " + "; ".join(", ".join(g) for g in sorted(groups)),
    ]
    lines += [
        "",
        "saturation = group supply / shared capacity (must be < 1; target < 1/margin). "
        "Empirical columns come "
        "from seeded single-turn builds: `distinct` must never exceed the analytic count "
        "(spec check); chao1 is a lower bound on the total distinct first turns; unseen is "
        "the Good-Turing probability that the next draw is a new first turn.",
    ]
    return "\n".join(lines) + "\n"


__all__ = [
    "CAPACITY_MARGIN",
    "FIRST_STEPS",
    "CapacityReport",
    "CellCapacity",
    "Empirical",
    "FirstStep",
    "analytic_capacity",
    "capacity_markdown",
    "capacity_report",
    "empirical_capacity",
    "shared_groups",
    "supply",
]
