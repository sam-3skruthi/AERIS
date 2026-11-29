"""First-turn realization allocator: deterministic sampling WITHOUT replacement (DEC-051).

Why
---
Turn 1 of every dialogue is realized on the empty mission state, so dialogues whose
first steps are indistinguishable draw from one **shared first-turn space**. Random
draws with re-seeding (DEC-038) exhaust their retry budget once the scheduled supply
is a sizeable fraction of that space (DEC-050). This module replaces random draws
for turn 1 by allocation from a seeded permutation of the complete candidate space.

How
---
A *candidate* is a full assignment of the first step's free choices. The builder
exposes each free choice through ``_Live.pick(key, options)``; an ``ExploreOracle``
runs the first step once and records every choice key with its option count (the
**radix**). The candidate space is then the mixed-radix product; candidate ``n`` is
its digit vector. For every **pool** = (shared space, split, held-out flags) the
allocator shuffles ``range(N)`` with ``Random(f"{master_seed}:{pool}")`` and hands
out candidates in that order. Each candidate is *realized* (single-turn build) and
its exact-duplicate key checked against every key already used, so two digit
vectors that render identically (e.g. two priority words with one short form) can
never both be issued: the pool is de-duplicated on the fly. Pools are keyed by the
shared space of ``capacity.shared_groups`` and the radix is verified to be identical
for every family of the group.

Determinism: the plan is a pure function of (master seed, schedule, dialogue
seeds/attempts in order); ``replay`` reconstructs it from a frozen dataset.
"""

import hashlib
import random
from collections.abc import Callable, Iterator, Sequence
from dataclasses import dataclass
from typing import Any, Protocol

from missionstate.dataset.capacity import analytic_capacity, shared_groups
from missionstate.dataset.generator import (
    _turn_keys,  # exact-duplicate key, shared with generate()
    build_dialogue,
    dialogue_seed,
    family_for,
    held_flags_for,
    split_for,
)
from missionstate.dataset.schema import DialogueRecord, Split


class PickOracle(Protocol):
    def choose(self, key: str, options: Sequence[Any]) -> Any: ...


class _Counted:
    """Numbers repeated keys: the n-th pick of ``key`` is ``key#n``."""

    def __init__(self) -> None:
        self._seen: dict[str, int] = {}

    def tag(self, key: str) -> str:
        n = self._seen.get(key, 0)
        self._seen[key] = n + 1
        return f"{key}#{n}"


class ExploreOracle:
    """Always picks option 0 and records the radix (key -> number of options)."""

    def __init__(self) -> None:
        self.radix: dict[str, int] = {}
        self._c = _Counted()

    def choose(self, key: str, options: Sequence[Any]) -> Any:
        self.radix[self._c.tag(key)] = len(options)
        return options[0]


class PathOracle:
    """Picks the option given by ``digits`` and checks the radix still holds."""

    def __init__(self, digits: dict[str, int], radix: dict[str, int]) -> None:
        self.digits = digits
        self.radix = radix
        self._c = _Counted()

    def choose(self, key: str, options: Sequence[Any]) -> Any:
        k = self._c.tag(key)
        if k not in self.digits or len(options) != self.radix[k]:
            raise RuntimeError(f"first-turn radix changed at {k}: {len(options)} options")
        return options[self.digits[k]]


@dataclass(frozen=True)
class PoolKey:
    space: str  # shared-space id (sorted family group)
    split: str
    held_lex: bool
    held_pat: bool

    def __str__(self) -> str:
        return f"{self.space}|{self.split}|lex={int(self.held_lex)}|pat={int(self.held_pat)}"


def digits_of(ordinal: int, radix: dict[str, int]) -> dict[str, int]:
    out: dict[str, int] = {}
    for key, base in radix.items():
        ordinal, d = divmod(ordinal, base)
        out[key] = d
    return out


@dataclass
class Pool:
    key: PoolKey
    radix: dict[str, int]
    order: list[int]  # seeded permutation of range(N)
    cursor: int = 0
    issued: int = 0
    skipped: int = 0  # candidates skipped because their key was already used

    @property
    def size(self) -> int:
        n = 1
        for b in self.radix.values():
            n *= b
        return n

    @property
    def remaining(self) -> int:
        return len(self.order) - self.cursor


@dataclass(frozen=True)
class Grant:
    pool: PoolKey
    ordinal: int
    digits: dict[str, int]
    radix: dict[str, int]
    key: str  # exact-duplicate key of the realized first turn
    signature: str  # short hash for the trace

    def oracle(self) -> PathOracle:
        return PathOracle(self.digits, self.radix)

    @property
    def trace(self) -> dict[str, object]:
        return {"pool": str(self.pool), "ordinal": self.ordinal, "signature": self.signature}


class FirstTurnAllocator:
    """Hands out distinct first-turn candidates per pool, in seeded order."""

    def __init__(self, master_seed: int, schedule: tuple[str, ...]) -> None:
        self.master_seed = master_seed
        self.schedule = schedule
        self.groups = shared_groups(tuple(sorted(set(schedule))))
        self.pools: dict[PoolKey, Pool] = {}
        self.used: set[str] = set()

    # --- pools ------------------------------------------------------------------------

    def _space(self, family: str) -> str:
        return "+".join(self.groups[family])

    @staticmethod
    def explore(family: str, split: Split, held: tuple[bool, bool]) -> dict[str, int]:
        """Radix of ``family``'s first step in ``split`` under the given held-out flags."""
        ex = ExploreOracle()
        index = _index_for(family, split)
        build_dialogue(0, index, max_turns=1, oracle=ex, held=held)
        return ex.radix

    def pool_for(self, family: str, split: Split, held: tuple[bool, bool]) -> Pool:
        key = PoolKey(self._space(family), split.value, *held)
        pool = self.pools.get(key)
        if pool is None:
            radices = {f: self.explore(f, split, held) for f in self.groups[family]}
            radix = radices[family]
            for f, r in radices.items():
                if r != radix:
                    raise RuntimeError(
                        f"families {family} and {f} are grouped as one first-turn space "
                        f"but differ in radix: {radix} vs {r}"
                    )
            n = 1
            for b in radix.values():
                n *= b
            order = list(range(n))
            random.Random(f"{self.master_seed}:{key}").shuffle(order)
            pool = Pool(key, radix, order)
            self.pools[key] = pool
        return pool

    # --- allocation ---------------------------------------------------------------------

    def allocate(self, index: int, seed: int, seen: set[str]) -> Grant:
        """Next unused candidate for dialogue ``index`` built from ``seed``.

        Candidates whose realized first turn is an exact duplicate of a key in ``seen``
        (accepted dialogues) or already issued by this allocator are skipped."""
        family = family_for(index, self.schedule)
        split = split_for(index, self.schedule)
        held = held_flags_for(seed, split)
        pool = self.pool_for(family, split, held)
        while pool.cursor < len(pool.order):
            ordinal = pool.order[pool.cursor]
            pool.cursor += 1
            digits = digits_of(ordinal, pool.radix)
            rec = build_dialogue(
                seed,
                index,
                schedule=self.schedule,
                max_turns=1,
                oracle=PathOracle(digits, pool.radix),
                held=held,
            )
            key = next(iter(_turn_keys(rec)))
            if key in seen or key in self.used:
                pool.skipped += 1
                continue
            self.used.add(key)
            pool.issued += 1
            sig = hashlib.sha256(key.encode()).hexdigest()[:12]
            return Grant(pool.key, ordinal, digits, pool.radix, key, sig)
        raise _exhausted(pool)

    # --- replay (validation) -------------------------------------------------------------

    def replay(self, records: list[DialogueRecord]) -> Iterator[tuple[DialogueRecord, Grant]]:
        """Re-derive every record's grant in schedule order (attempts included) so a
        validator can rebuild the dialogue from its seed and compare."""
        seen: set[str] = set()
        for rec in sorted(records, key=lambda r: r.scenario.schedule_index):
            i = rec.scenario.schedule_index
            grant: Grant | None = None
            for attempt in range(rec.scenario.seed_attempt + 1):
                grant = self.allocate(i, dialogue_seed(self.master_seed, i, attempt), seen)
            assert grant is not None
            yield rec, grant
            seen |= _turn_keys(rec)


def _exhausted(pool: Pool) -> Exception:
    from missionstate.dataset.generator import CapacityError

    return CapacityError(
        f"first-turn pool {pool.key} exhausted: {pool.size} candidates, "
        f"{pool.issued} issued, {pool.skipped} skipped as duplicates"
    )


def _index_for(family: str, split: Split) -> int:
    """A schedule index of ``family`` in ``split`` under the uniform schedule."""
    from missionstate.dataset.generator import FAMILIES, SPLIT_PATTERN

    round_ = next(r for r in range(len(SPLIT_PATTERN)) if SPLIT_PATTERN[r] is split)
    return round_ * len(FAMILIES) + FAMILIES.index(family)


# --- enumeration and dry run ---------------------------------------------------------------


def enumerate_pool(
    family: str, split: Split, held: tuple[bool, bool], schedule: tuple[str, ...] | None = None
) -> tuple[int, int]:
    """(valid candidates, post-dedup distinct first-turn keys) by realizing every candidate."""
    radix = FirstTurnAllocator.explore(family, split, held)
    n = 1
    for b in radix.values():
        n *= b
    index = _index_for(family, split)
    keys: set[str] = set()
    for ordinal in range(n):
        rec = build_dialogue(
            0, index, max_turns=1, oracle=PathOracle(digits_of(ordinal, radix), radix), held=held
        )
        keys.add(next(iter(_turn_keys(rec))))
    return n, len(keys)


@dataclass(frozen=True)
class PoolReport:
    pool: str
    families: tuple[str, ...]
    theoretical: int  # analytic product (capacity.FIRST_STEPS)
    valid: int  # radix product actually exposed by the builder
    post_dedup: int | None  # distinct realized keys (None = not enumerated)
    required: int  # dialogues whose seed maps to this pool (attempt 0)
    allocated: int
    skipped: int
    unused: int
    warn_ratio: float

    @property
    def available(self) -> int:
        """Distinct first turns the pool can supply: post-dedup when enumerated, else the
        (upper-bound) count of valid digit vectors."""
        return self.post_dedup if self.post_dedup is not None else self.valid

    @property
    def remaining_distinct(self) -> int:
        """Distinct first turns still issuable after this allocation (available - allocated;
        skipped vectors duplicate an already-issued key, so they are not subtracted)."""
        return self.available - self.allocated

    @property
    def headroom_count(self) -> int:
        return self.available - self.required

    @property
    def headroom_ratio(self) -> float:
        return self.available / self.required if self.required else float("inf")

    @property
    def status(self) -> str:
        if self.available < self.required:
            return "FAIL"
        if self.headroom_ratio < self.warn_ratio:
            return "WARN"
        return "PASS"


@dataclass(frozen=True)
class DryRun:
    master_seed: int
    dialogues: int
    pools: tuple[PoolReport, ...]
    first_turn_duplicates: int  # by construction 0 when every pool allocated

    @property
    def failed(self) -> list[PoolReport]:
        return [p for p in self.pools if p.status == "FAIL"]

    @property
    def warned(self) -> list[PoolReport]:
        return [p for p in self.pools if p.status == "WARN"]

    @property
    def ok(self) -> bool:
        return not self.failed and self.first_turn_duplicates == 0


# Headroom policy (DEC-051): duplicates are impossible while available >= required, so
# headroom is not a collision margin. It protects two things: (1) later-turn re-seeds
# consume extra candidates (each retry burns one), and (2) diversity — when a pool is
# nearly enumerated the first turns become the full grid rather than a sample. A ratio
# of 2 keeps at least half of every space unused; with observed re-seed rates well under
# 10 % that leaves an order of magnitude of slack for retries.
WARN_HEADROOM_RATIO = 2.0


def dry_run(
    master_seed: int,
    n_dialogues: int,
    schedule: tuple[str, ...],
    enumerate_all: bool = False,
    warn_ratio: float = WARN_HEADROOM_RATIO,
    progress: Callable[[str], None] | None = None,
) -> DryRun:
    """Allocate every scheduled dialogue's first turn (attempt 0) without building the
    rest of the dialogue. Reports per pool: theoretical, valid, post-dedup (if
    ``enumerate_all``), required, allocated, skipped, unused, headroom, status."""
    alloc = FirstTurnAllocator(master_seed, schedule)
    seen: set[str] = set()
    required: dict[PoolKey, int] = {}
    failed_pools: set[PoolKey] = set()
    for i in range(n_dialogues):
        seed = dialogue_seed(master_seed, i, 0)
        fam, split = family_for(i, schedule), split_for(i, schedule)
        pool = alloc.pool_for(fam, split, held_flags_for(seed, split))
        required[pool.key] = required.get(pool.key, 0) + 1
        if pool.key in failed_pools:
            continue
        try:
            alloc.allocate(i, seed, seen)
        except Exception:  # CapacityError: pool exhausted -> FAIL, keep counting supply
            failed_pools.add(pool.key)
    reports: list[PoolReport] = []
    for key, pool in alloc.pools.items():
        fam0 = key.space.split("+")[0]
        split = Split(key.split)
        held = (key.held_lex, key.held_pat)
        post = None
        if enumerate_all:
            if progress:
                progress(f"enumerating {key} ({pool.size} candidates)")
            post = enumerate_pool(fam0, split, held)[1]
        reports.append(
            PoolReport(
                pool=str(key),
                families=tuple(key.space.split("+")),
                theoretical=analytic_capacity(fam0, split),
                valid=pool.size,
                post_dedup=post,
                required=required.get(key, 0),
                allocated=pool.issued,
                skipped=pool.skipped,
                unused=pool.size - pool.cursor,
                warn_ratio=warn_ratio,
            )
        )
    reports.sort(key=lambda r: r.pool)
    return DryRun(master_seed, n_dialogues, tuple(reports), 0)


def dry_run_markdown(d: DryRun) -> str:
    v = sum(p.valid for p in d.pools)
    dd = sum(p.available for p in d.pools)
    alloc = sum(p.allocated for p in d.pools)
    skipped = sum(p.skipped for p in d.pools)
    untouched = sum(p.unused for p in d.pools)
    lines = [
        "# Final-schedule allocation dry run (DEC-051)",
        "",
        f"- master seed: {d.master_seed}; dialogues: {d.dialogues}; pools: {len(d.pools)}",
        f"- pools FAIL (distinct < required): {len(d.failed)}; WARN (headroom ratio < "
        f"{WARN_HEADROOM_RATIO}): {len(d.warned)}; PASS: "
        f"{len(d.pools) - len(d.failed) - len(d.warned)}",
        f"- first-turn duplicates under allocation: **{d.first_turn_duplicates}** "
        "(allocation without replacement excludes every used key)",
        "",
        "Totals over all pools. Two different things are counted: DIGIT VECTORS (points of "
        "the mixed-radix candidate grid) and DISTINCT FIRST TURNS (realized keys):",
        "",
        f"- valid digit vectors V = {v} = allocated {alloc} + skipped {skipped} + untouched "
        f"{untouched}",
        f"- distinct first turns D = {dd} (exact enumeration); required = "
        f"{sum(p.required for p in d.pools)}; remaining distinct after allocation = "
        f"D - allocated = {dd - alloc}",
        "- V >= D because several digit vectors can render the same first turn (e.g. two "
        "priority words sharing one short form). A vector that renders an already-issued "
        "key is *skipped* when reached; vectors never reached are *untouched* (they include "
        "such duplicates too, so untouched is not a count of distinct first turns).",
        "",
        "| pool (space | split | held flags) | theoretical | valid V | distinct D | required | "
        "allocated | skipped | untouched | remaining distinct | headroom | ratio | status |",
        "|---|---|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for p in d.pools:
        post = str(p.post_dedup) if p.post_dedup is not None else "-"
        lines.append(
            f"| {p.pool} | {p.theoretical} | {p.valid} | {post} | {p.required} | {p.allocated} | "
            f"{p.skipped} | {p.unused} | {p.remaining_distinct} | {p.headroom_count} | "
            f"{p.headroom_ratio:.1f} | **{p.status}** |"
        )
    lines += [
        "",
        "theoretical = analytic product of the declared first-step factors (capacity.py); "
        "valid V = digit vectors the builder exposes (radix product); distinct D = distinct "
        "realized first-turn keys (exact enumeration; '-' if not enumerated, then D := V as an "
        "upper bound); required = dialogues whose seed maps to the pool (attempt 0); allocated "
        "= candidates issued (one per required dialogue); skipped = vectors realized and "
        "rejected because their key was already issued; untouched = V - allocated - skipped; "
        "remaining distinct = D - allocated; headroom = D - required; status FAIL if D < "
        f"required, WARN if D / required < {WARN_HEADROOM_RATIO}, else PASS.",
    ]
    return "\n".join(lines) + "\n"


__all__ = [
    "WARN_HEADROOM_RATIO",
    "DryRun",
    "ExploreOracle",
    "FirstTurnAllocator",
    "Grant",
    "PathOracle",
    "PickOracle",
    "Pool",
    "PoolKey",
    "PoolReport",
    "digits_of",
    "dry_run",
    "dry_run_markdown",
    "enumerate_pool",
]
