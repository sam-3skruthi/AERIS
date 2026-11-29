"""Human audit protocol: deterministic sampling and review sheets (DEC-047).

The human audit is a *label audit*, not a re-annotation from scratch: the
reviewer sees the structured step, the realized utterance and the gold, and
answers a fixed checklist. Sampling is stratified per (family, split) with a
fixed seed so that the sample is reproducible from the frozen dataset alone.
A fixed fraction of the sample is repeated (self-consistency subset): the
reviewer sees those turns a second time, blind, in a later position.
"""

import random
from dataclasses import dataclass, field

from missionstate.dataset.scaling import AUDIT_TURNS_PER_CELL
from missionstate.dataset.schema import DatasetExample, DialogueRecord, Split

TURNS_PER_FAMILY_SPLIT = AUDIT_TURNS_PER_CELL  # cell = (scenario family, split)
SELF_CONSISTENCY_FRACTION = 0.10

CHECKLIST: tuple[tuple[str, str], ...] = (
    ("Q1", "Does the utterance express exactly the structured step's intent (no more, no less)?"),
    ("Q2", "Is every entity/task the step refers to identifiable from the dialogue so far?"),
    ("Q3", "Is the gold operation (and atomic operation set) what a competent operator means?"),
    ("Q4", "Is the verdict correct (VALID / NEEDS_CLARIFICATION / UNSUPPORTED / INVALID)?"),
    ("Q5", "If INVALID: is every listed conflict type genuinely present, none missing?"),
    ("Q6", "If NEEDS_CLARIFICATION: are the candidates exactly the plausible referents?"),
    ("Q7", "Is the expected state diff the correct consequence of the request?"),
    ("Q8", "Are the category / hard-set labels justified by this utterance alone?"),
    ("Q9", "Is the wording natural enough for a human operator (not gibberish)?"),
)


@dataclass(frozen=True)
class AuditSample:
    seed: int
    per_cell: int
    items: tuple[DatasetExample, ...]
    repeats: tuple[DatasetExample, ...]  # self-consistency subset (shown again, blind)
    cells: dict[tuple[str, str], int] = field(default_factory=dict)  # (family, split) -> n

    @property
    def size(self) -> int:
        return len(self.items)


def sample_for_audit(
    records: list[DialogueRecord],
    seed: int = 0,
    per_cell: int = TURNS_PER_FAMILY_SPLIT,
    self_consistency: float = SELF_CONSISTENCY_FRACTION,
) -> AuditSample:
    """Stratified sample: up to ``per_cell`` turns for every (family, split), fixed seed.

    Cells smaller than ``per_cell`` are taken whole (the pilot is such a case; the
    final dataset must not be). The repeat subset is a seeded draw of
    ``ceil(self_consistency * n)`` items, shuffled into a different order.
    """
    rng = random.Random(seed)
    cells: dict[tuple[str, str], list[DatasetExample]] = {}
    for r in records:
        for t in r.turns:
            cells.setdefault((r.scenario_family, r.split.value), []).append(t)
    items: list[DatasetExample] = []
    sizes: dict[tuple[str, str], int] = {}
    for key in sorted(cells):
        pool = sorted(cells[key], key=lambda e: e.example_id)
        chosen = pool if len(pool) <= per_cell else rng.sample(pool, per_cell)
        chosen = sorted(chosen, key=lambda e: e.example_id)
        items.extend(chosen)
        sizes[key] = len(chosen)
    k = -(-int(len(items) * self_consistency * 100) // 100)  # ceil without float drift
    repeats = rng.sample(items, min(k, len(items)))
    rng.shuffle(repeats)
    return AuditSample(seed, per_cell, tuple(items), tuple(repeats), sizes)


def cells_below_minimum(sample: AuditSample, splits: tuple[Split, ...] = tuple(Split)) -> list[str]:
    wanted = {s.value for s in splits}
    return [
        f"{fam}/{sp}: {n} < {sample.per_cell}"
        for (fam, sp), n in sorted(sample.cells.items())
        if sp in wanted and n < sample.per_cell
    ]


def _row(e: DatasetExample, tag: str) -> list[str]:
    g = e.gold
    return [
        f"### {tag} `{e.example_id}` ({e.split.value}, turn {e.turn_id})",
        "",
        f"- **utterance**: {e.realization.utterance}",
        f"- **step**: {g.step}",
        f"- **gold**: op={g.operation.value} ops={[o.value for o in g.operations]} "
        f"resolution={g.resolution.value} conflicts={[c.value for c in g.conflict_types]} "
        f"transition={g.transition.value} state {g.state_before_version}->{g.state_after_version}",
        f"- **labels**: categories={[c.value for c in e.annotations.categories]} "
        f"hard_sets={[h.value for h in e.annotations.hard_sets]}",
        "- **answers** (Y/N/NA per question): "
        + " ".join(f"{q}=__" for q, _ in CHECKLIST)
        + "  **note**: ",
        "",
    ]


def review_sheet_markdown(sample: AuditSample) -> str:
    """A fill-in sheet; repeats appear after the main block under neutral ids."""
    lines = [
        "# Human audit sheet",
        "",
        f"- seed: {sample.seed}; per (family, split) cell: {sample.per_cell}; "
        f"items: {sample.size}; self-consistency repeats: {len(sample.repeats)}",
        "- Answer every question Y / N / NA. A single N makes the turn a *finding*.",
        "- Findings are fixed in the generator/templates and the dataset regenerated; "
        "labels are never edited by hand (DEC-047).",
        "",
        "## Checklist",
        "",
    ]
    lines += [f"- **{q}** {text}" for q, text in CHECKLIST]
    lines += ["", "## Cells (family / split -> sampled turns)", ""]
    lines += [f"- {fam} / {sp}: {n}" for (fam, sp), n in sorted(sample.cells.items())]
    lines += ["", "## Items", ""]
    for i, e in enumerate(sample.items, 1):
        lines += _row(e, f"A{i:03d}")
    lines += ["## Self-consistency repeats (answer blind; do not look up part A)", ""]
    for i, e in enumerate(sample.repeats, 1):
        lines += _row(e, f"R{i:03d}")
    return "\n".join(lines) + "\n"


__all__ = [
    "CHECKLIST",
    "SELF_CONSISTENCY_FRACTION",
    "TURNS_PER_FAMILY_SPLIT",
    "AuditSample",
    "cells_below_minimum",
    "review_sheet_markdown",
    "sample_for_audit",
]
