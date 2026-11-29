"""Entry point: run the rule set over ``(before, request, candidate)`` and return a verdict."""

from collections.abc import Sequence

from missionstate.schema.enums import ValidationOutcome
from missionstate.schema.mission_state import MissionState
from missionstate.schema.update import VALID_RESULT, Conflict, UpdateRequest, ValidationResult
from missionstate.validation.context import (
    DEFAULT_CONFIG,
    RuleContext,
    ValidationConfig,
    touched_ids,
)
from missionstate.validation.rules import DEFAULT_RULES, Rule


class RuleValidator:
    """A ``Validator`` built from pure rules. Stateless; safe to share."""

    def __init__(
        self, rules: Sequence[Rule] = DEFAULT_RULES, config: ValidationConfig = DEFAULT_CONFIG
    ) -> None:
        self.rules = tuple(rules)
        self.config = config

    def __call__(
        self, before: MissionState, request: UpdateRequest, candidate: MissionState
    ) -> ValidationResult:
        # Resolution-stage verdicts (NEEDS_CLARIFICATION / UNSUPPORTED_REQUEST) and
        # their reference conflicts are forwarded unchanged (DEC-015).
        if request.resolution is not ValidationOutcome.VALID:
            return ValidationResult(
                outcome=request.resolution,
                conflicts=request.conflicts,
                clarification=request.clarification,
            )
        ctx = RuleContext(
            before=before,
            request=request,
            candidate=candidate,
            config=self.config,
            touched=touched_ids(before, request, candidate),
        )
        conflicts: list[Conflict] = []
        for rule in self.rules:
            for conflict in rule(ctx):
                if conflict not in conflicts:
                    conflicts.append(conflict)
        if conflicts:
            return ValidationResult(
                outcome=ValidationOutcome.INVALID_REQUEST, conflicts=tuple(conflicts)
            )
        return VALID_RESULT


DEFAULT_VALIDATOR = RuleValidator()


def validate(
    before: MissionState, request: UpdateRequest, candidate: MissionState
) -> ValidationResult:
    """Validate with the default rule set and configuration."""
    return DEFAULT_VALIDATOR(before, request, candidate)
