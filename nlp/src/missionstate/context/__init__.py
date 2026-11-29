"""Deterministic grounding: ``TurnSemantic`` -> ``UpdateRequest`` (DEC-011).

Reference/coreference resolution, entity registry, raw -> canonical
vocabulary normalization, priority and temporal language, pending
clarifications. No model inference; never constructs or mutates ``MissionState``.
"""

from missionstate.context.priority import PriorityDirective, parse_priority, rerank
from missionstate.context.references import (
    AmbiguousReferenceError,
    UnresolvedReferenceError,
    resolve_reference,
)
from missionstate.context.registry import EntityRegistry
from missionstate.context.resolver import ContextResolver, Resolution
from missionstate.context.session import PendingClarification, RefKind, SessionContext
from missionstate.context.temporal import parse_time_window
from missionstate.context.vocabulary import UnsupportedError, normalize_text

__all__ = [
    "AmbiguousReferenceError",
    "ContextResolver",
    "EntityRegistry",
    "PendingClarification",
    "PriorityDirective",
    "RefKind",
    "Resolution",
    "SessionContext",
    "UnresolvedReferenceError",
    "UnsupportedError",
    "normalize_text",
    "parse_priority",
    "parse_time_window",
    "rerank",
    "resolve_reference",
]
