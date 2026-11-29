"""Validity and conflict assessment as pure, deterministic rules (DEC-015).

Never mutates ``MissionState``; never imports the engine. Injected into
``missionstate.state.apply`` as the validator.
"""

from missionstate.validation.context import (
    DEFAULT_CONFIG,
    PriorityPolicy,
    RuleContext,
    ValidationConfig,
    touched_ids,
)
from missionstate.validation.protocol import Validator
from missionstate.validation.rules import DEFAULT_RULES, Rule
from missionstate.validation.validator import DEFAULT_VALIDATOR, RuleValidator, validate

__all__ = [
    "DEFAULT_CONFIG",
    "DEFAULT_RULES",
    "DEFAULT_VALIDATOR",
    "PriorityPolicy",
    "Rule",
    "RuleContext",
    "RuleValidator",
    "ValidationConfig",
    "Validator",
    "touched_ids",
    "validate",
]
