"""Which words may name a UAV or sensor.

Two deterministic checks, neither of which changes the ``mission-state/v1`` contract:

1. **Shape** (always): a resource name is a designator, ``UAV-3`` / ``drone 12`` / ``sensor 2``.
   Durations, clock times, pronouns, descriptions and task wording are therefore never names.
2. **Roster** (when configured): a UAV must be one the deployment registered. The roster is
   operator configuration. Language cannot add to it; the only way a resource enters the
   mission state is still the contract's ``new_resources`` on its first stated assignment.
"""

import re
from dataclasses import dataclass, field

_IDENTIFIER = re.compile(r"(?:uav|uas|drone|quadcopter|sensor)[ -]?\d{1,4}[a-z]?", re.IGNORECASE)


def is_resource_identifier(name: str) -> bool:
    return _IDENTIFIER.fullmatch(name.strip()) is not None


def _key(name: str) -> str:
    return re.sub(r"[ -]", "", name.strip().lower())


@dataclass(frozen=True)
class UavRoster:
    """The registered UAV identifiers. ``UAV-1``, ``uav 1`` and ``UAV1`` are one identifier."""

    names: tuple[str, ...]
    _by_key: dict[str, str] = field(init=False, repr=False, compare=False)

    def __post_init__(self) -> None:
        by_key: dict[str, str] = {}
        for name in self.names:
            if not is_resource_identifier(name):
                raise ValueError(f"{name!r} is not a UAV identifier")
            if _key(name) in by_key:
                raise ValueError(f"{name!r} and {by_key[_key(name)]!r} are the same identifier")
            by_key[_key(name)] = name.strip()
        object.__setattr__(self, "_by_key", by_key)

    def lookup(self, name: str) -> str | None:
        return self._by_key.get(_key(name))

    def describe(self) -> str:
        return ", ".join(self.names) or "none"
