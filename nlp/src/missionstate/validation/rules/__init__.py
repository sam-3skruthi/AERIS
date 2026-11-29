"""Pure, deterministic conflict rules. Each rule: ``RuleContext -> Iterable[Conflict]``."""

from collections.abc import Callable, Iterable

from missionstate.schema.update import Conflict
from missionstate.validation.context import RuleContext
from missionstate.validation.rules.constraints import (
    avoid_zone_rule,
    contradictory_constraints_rule,
    duplicate_constraint_rule,
)
from missionstate.validation.rules.dependency import (
    dependency_cycle_rule,
    dependency_on_inactive_task_rule,
)
from missionstate.validation.rules.override import override_guard_rule
from missionstate.validation.rules.resource import (
    assignment_to_inactive_task_rule,
    capability_rule,
    double_booking_rule,
)
from missionstate.validation.rules.spatial import (
    containment_cycle_rule,
    contradictory_relations_rule,
)
from missionstate.validation.rules.tasks import duplicate_task_rule, priority_policy_rule
from missionstate.validation.rules.temporal import (
    dependency_order_vs_windows_rule,
    max_duration_rule,
    no_fly_window_rule,
    overlapping_windows_rule,
)

Rule = Callable[[RuleContext], Iterable[Conflict]]

# Fixed order => deterministic conflict ordering in every verdict.
DEFAULT_RULES: tuple[Rule, ...] = (
    override_guard_rule,
    avoid_zone_rule,
    contradictory_constraints_rule,
    duplicate_constraint_rule,
    duplicate_task_rule,
    priority_policy_rule,
    overlapping_windows_rule,
    no_fly_window_rule,
    dependency_order_vs_windows_rule,
    max_duration_rule,
    dependency_cycle_rule,
    dependency_on_inactive_task_rule,
    capability_rule,
    assignment_to_inactive_task_rule,
    double_booking_rule,
    contradictory_relations_rule,
    containment_cycle_rule,
)

__all__ = ["DEFAULT_RULES", "Rule"]
