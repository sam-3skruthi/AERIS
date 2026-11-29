"""Name pools and lexicon, partitioned by split to limit leakage (DEC-033).

* Entity designators are fully disjoint between train, dev and test (three pools,
  DEC-050); each pool mixes the same designator styles so style never leaks split.
* The **lexicon** maps each semantic slot to surface words in two pools:
  ``core`` (usable in any split) and ``held_out`` (test-only; the source of the
  "unseen lexical choice" hard set). Every word is in ``context/vocabulary``
  so it is *interpretable*; it is simply never seen in training.
"""

import re
from dataclasses import dataclass

from missionstate.dataset.schema import Split


@dataclass(frozen=True)
class EntityPools:
    zones: tuple[str, ...]
    routes: tuple[str, ...]
    structures: tuple[str, ...]
    waypoints: tuple[str, ...]
    aliases: dict[str, str]  # entity name -> alias


# Three fully disjoint designator pools (DEC-050): every name, alias, moving target and
# base is unique to its split. Each pool mixes designator STYLES so that no style is
# split-specific: letter zones ("Zone A"), numbered sectors ("Sector 12"), named areas
# ("Relay Area"), colour routes ("Route Red"), named corridors/lanes ("Cedar Lane",
# "Corridor Nine"), landmark structures ("Clock Tower"), and NATO waypoints. Distinguishing
# words (name minus kind keywords, convention G3) are unique within a split across kinds.
TRAIN_POOLS = EntityPools(
    zones=(
        *(f"Zone {c}" for c in "ABCDEFGHIJ"),
        *(f"Sector {n}" for n in range(1, 7)),
        "Orchard Field", "Meadow Area", "Marsh Area", "Plaza Sector",
        "Basin Field", "Vineyard Area", "Quarry Field", "Paddock Area",
    ),
    routes=(
        "Route Red", "Route Blue", "Route Green", "Route Gold", "Route Brown", "Route Pink",
        "Copper Corridor", "Iron Corridor", "Cedar Lane", "Birch Path",
    ),
    structures=(
        "North Tower", "South Bridge", "East Depot", "West Station", "Old Mill", "Water Plant",
        "Rail Yard", "Grain Silo", "Pump House", "Clock Tower", "Fuel Depot", "Stone Bridge",
        "Timber Warehouse", "Brick Hangar", "Wind Turbine", "Signal Mast",
    ),
    waypoints=tuple(
        f"Waypoint {w}" for w in ("One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight")
    ),
    aliases={
        "Route Red": "the red corridor",
        "Route Blue": "the blue corridor",
        "North Tower": "the tower",
        "Zone A": "sector alpha",
        "Zone B": "sector bravo",
    },
)  # fmt: skip

DEV_POOLS = EntityPools(
    zones=(
        *(f"Zone {c}" for c in "KLMNOPQR"),
        *(f"Sector {n}" for n in range(21, 29)),
        "Hillside Area", "Lakeshore Field", "Terrace Sector", "Gully Area",
        "Reservoir Field", "Heath Area", "Bluff Sector", "Moor Field",
    ),
    routes=(
        "Route Amber", "Route Silver", "Route Violet", "Route Indigo", "Route Teal",
        "Route Crimson", "Ochre Corridor", "Slate Corridor", "Willow Lane", "Aspen Path",
    ),
    structures=(
        "Harbour Mast", "River Bridge", "Coastal Hangar", "Ridge Station", "Ferry Terminal",
        "Quarry Depot", "Radar Dome", "Lighthouse Tower", "Boat House", "Canal Lock",
        "Chapel Tower", "Ore Warehouse", "Dairy Barn", "Tram Depot", "Weir Station",
        "Beacon Mast",
    ),
    waypoints=tuple(
        f"Waypoint {w}"
        for w in ("Kilo", "Lima", "Mike", "November", "Oscar", "Papa", "Quebec", "Romeo")
    ),
    aliases={
        "Route Amber": "the amber corridor",
        "Harbour Mast": "the mast",
        "Zone K": "sector kilo",
        "Zone L": "sector lima",
    },
)  # fmt: skip

TEST_POOLS = EntityPools(
    zones=(
        *(f"Zone {c}" for c in "STUVWXYZ"),
        *(f"Sector {n}" for n in range(31, 39)),
        "Relay Area", "Summit Field", "Glacier Sector", "Dune Area",
        "Delta Field", "Crater Sector", "Lagoon Area", "Prairie Field",
    ),
    routes=(
        "Route Ivory", "Route Ebony", "Route Scarlet", "Route Cobalt", "Route Olive",
        "Jade Corridor", "Onyx Corridor", "Maple Lane", "Poplar Path", "Corridor Nine",
    ),
    structures=(
        "Old Quarry", "Salt Works", "Steel Mill", "Cliff Station", "Dam Tower", "Mine Depot",
        "Hilltop Hangar", "Cable Mast", "Sea Bridge", "Observatory Dome", "Customs House",
        "Tide Gate", "Reactor Building", "Airship Hangar", "Bell Tower", "Marina Terminal",
    ),
    waypoints=tuple(
        f"Waypoint {w}"
        for w in ("Sierra", "Tango", "Uniform", "Victor", "Whiskey", "Xray", "Yankee", "Zulu")
    ),
    aliases={
        "Route Ivory": "the ivory corridor",
        "Old Quarry": "the pit",
        "Zone S": "sector sierra",
        "Sector 32": "the thirty-two",
    },
)  # fmt: skip
POOLS = {Split.TRAIN: TRAIN_POOLS, Split.DEV: DEV_POOLS, Split.TEST: TEST_POOLS}
BASES = {Split.TRAIN: "Base Camp", Split.DEV: "Forward Base", Split.TEST: "Home Pad"}
TARGETS = {  # moving targets for `track`
    Split.TRAIN: ("the white van", "the convoy", "the red pickup", "the tractor", "the barge"),
    Split.DEV: ("the blue truck", "the tanker", "the minibus", "the ferry"),
    Split.TEST: ("the grey boat", "the motorcade", "the quad bike", "the cargo ship", "the bus"),
}  # fmt: skip

# Kind keywords stripped when forming an entity's distinguishing words / id (convention G3).
KIND_KEYWORDS = frozenset(
    {"zone", "sector", "region", "area", "field", "site", "route", "corridor", "path", "lane",
     "track", "waypoint", "point", "checkpoint", "tower", "building", "bridge", "structure",
     "station", "mast", "depot", "warehouse", "hangar"}
)  # fmt: skip
# Names without a kind keyword ("Old Quarry", "Salt Works"): the generator supplies the kind
# explicitly (kind_hint) - a declaration must state what kind of place it is.

RESOURCE_NAMES = {
    Split.TRAIN: ("UAV-1", "UAV-2", "UAV-3", "UAV-4"),
    Split.DEV: ("UAV-7", "UAV-8", "UAV-9", "UAV-10"),
    Split.TEST: ("UAV-11", "UAV-12", "UAV-13", "UAV-14"),
}


def pools_for(split: Split) -> EntityPools:
    return POOLS[split]


def all_names(split: Split) -> tuple[str, ...]:
    """Every surface designator a split may utter (names, aliases, base, targets)."""
    p = POOLS[split]
    return (
        *p.zones, *p.routes, *p.structures, *p.waypoints, *p.aliases.values(),
        BASES[split], *TARGETS[split],
    )  # fmt: skip


# --- lexicon: semantic slot -> (core words, held-out words) --------------------------

LEXICON: dict[str, tuple[tuple[str, ...], tuple[str, ...]]] = {
    "survey": (("survey", "scan"), ("map", "sweep")),
    "inspect": (("inspect", "check"), ("examine", "take a look at")),
    "patrol": (("patrol",), ("circle",)),
    "monitor": (("monitor", "watch"), ("observe", "keep an eye on")),
    "search": (("search",), ("look for",)),
    "traverse": (("enter", "fly to"), ("proceed to", "head to")),
    "hold": (("hold", "hover"), ("loiter",)),
    "track": (("track", "follow"), ("tail",)),
    "deliver": (("deliver", "drop off"), ("bring",)),
    "rtb": (("return to",), ("come back to",)),
    "no_fly": (("no flights", "no flying"), ("ground the swarm",)),
    "north_of": (("north of",), ("north of",)),
    "south_of": (("south of",), ("south of",)),
    "cancel": (("cancel", "drop"), ("abort", "scrap")),
    "move": (("move",), ("relocate", "redirect")),
    "make": (("make",), ("set", "mark")),
    "avoid": (("do not enter", "avoid"), ("stay out of", "keep out of")),
    "stay_within": (("stay within",), ("remain within",)),
    "override": (("override",), ("lift", "waive")),
    "top": (("the top priority", "the highest priority"), ("number one", "the main target")),
    "second": (("the secondary target", "second priority"), ("the next priority",)),
    "lowest": (("the lowest priority",), ("the last priority",)),
    "level2": (("priority 2", "priority level 2"), ("p2",)),
    "level3": (("priority 3",), ("priority level 3",)),
    "backup": (("as backup", "as a backup"), ("as the fallback", "as reserve")),
    "ok": (
        ("Okay, keep the previous plan.", "Fine, keep that plan."),
        ("Roger, no change.", "Copy, carry on."),
    ),
    "after": (("after",), ("once",)),
    "before": (("before",), ("prior to",)),
    "inside": (("inside",), ("within",)),
    "adjacent": (("adjacent to", "next to"), ("beside",)),
    "unsupported": (
        ("deploy the ground robots to", "refuel at", "land on"),
        ("evacuate", "call the police to", "paint"),
    ),
}


def lexicon_pool(split: Split, held_out: bool) -> str:
    return "held_out" if (held_out and split is Split.TEST) else "core"


# Words that exist ONLY in a held-out pool: the lexical inventory an ``ood_lexical``
# label must be grounded in (DEC-052). Longest first so "take a look at" wins over "at".
HELD_ONLY_WORDS: tuple[str, ...] = tuple(
    sorted(
        {w for _, held in LEXICON.values() for w in held}
        - {w for core, _ in LEXICON.values() for w in core},
        key=len,
        reverse=True,
    )
)
_HELD_RE = re.compile(r"\b(" + "|".join(re.escape(w) for w in HELD_ONLY_WORDS) + r")\b")


def rendered_held_words(utterance: str) -> tuple[str, ...]:
    """Held-out-only lexical items that actually occur in the rendered utterance.

    Surface grounding for ``ood_lexical`` (DEC-052): a held-out word that was drawn but
    not rendered (e.g. a template that prints the task noun instead of the verb) must
    never make a turn OOD."""
    return tuple(dict.fromkeys(_HELD_RE.findall(utterance.lower())))


def word_pool(slot: str, split: Split, held_out: bool) -> tuple[str, ...]:
    core, held = LEXICON[slot]
    return held if (held_out and split is Split.TEST and held) else core


def word(slot: str, split: Split, held_out: bool, index: int) -> str:
    pool = word_pool(slot, split, held_out)
    return pool[index % len(pool)]
