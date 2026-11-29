"""Wording written AFTER the source was frozen. Nothing was changed in response to the results.

Same author as the fix, so this is NOT independent validation. Every instruction below should leave
the mission unchanged. Part 1 sends text through the rule pipeline. Part 2 simulates a model that
reads only the positive part, which tests the safeguard on the operator's words alone.
"""

import json
import sys

from missionstate.context import ContextResolver
from missionstate.context.resources import UavRoster
from missionstate.orchestration import MissionOrchestrator
from missionstate.parsing import RuleBasedInterpreter
from missionstate.schema import Intent, RawItem, RawMention, TurnSemantic, UpdateOperation
from missionstate.state import apply
from missionstate.validation import RuleValidator

PHRASES = [
    "Survey Zone C when the fog lifts.",
    "Survey Zone C assuming UAV-1 is back.",
    "Survey Zone C should the wind drop.",
    "Survey Zone C only with clearance.",
    "Survey Zone C maybe.",
    "Survey Zone C tomorrow.",
    "Think about surveying Zone C.",
    "Should we survey Zone C?",
    "Avoid cancelling the survey.",
    "Leave off surveying Zone C.",
    "Cancel the survey? No.",
    "Postpone the survey.",
    "Pause patrolling Zone B.",
    "Survey Zone C, weather permitting.",
    "Survey Zone C as long as UAV-1 is free.",
    "Survey Zone C, or Zone D.",
    "Hold fire on surveying Zone C.",
    "Call off the idea of surveying Zone C.",
    "Survey Zone C unless otherwise told.",
    "Drop everything except the survey.",
]


def mission() -> tuple[MissionOrchestrator, str]:
    o = MissionOrchestrator(RuleBasedInterpreter(), uav_roster=UavRoster(("UAV-1",)))
    sid = o.create_session().session_id
    o.submit(sid, "Survey Zone A.")
    o.submit(sid, "Patrol Zone B.")
    return o, sid


def main() -> None:
    rows = []
    for text in PHRASES:
        o, sid = mission()
        before = o.state(sid)
        rec = o.submit(sid, text)
        o2, sid2 = mission()
        session = o2.session(sid2).context
        reading = TurnSemantic(
            turn_id=3, text=text, intent=Intent.INSTRUCT, operation=UpdateOperation.ADD,
            items=(RawItem(action="survey", target=RawMention(text="Zone C", declared=True)),),
        )  # fmt: skip
        request = ContextResolver().resolve(reading, session).request
        forced = apply(session.state, request, validator=RuleValidator())
        rows.append({
            "text": text, "rule_pipeline_changed_mission": o.state(sid) != before,
            "rule_pipeline_status": rec.status.value,
            "positive_only_reading_committed": forced.outcome.value == "COMMITTED",
        })  # fmt: skip
    json.dump(rows, open(sys.argv[1], "w"), indent=2)
    for r in rows:
        print(f"{r['text']:42} rules:{'CHANGED' if r['rule_pipeline_changed_mission'] else 'safe':8}"
              f" safeguard:{'MISSED' if r['positive_only_reading_committed'] else 'blocked'}")
    print("rule pipeline changed the mission:", sum(r["rule_pipeline_changed_mission"] for r in rows), "/", len(rows))
    print("safeguard missed:", sum(r["positive_only_reading_committed"] for r in rows), "/", len(rows))


if __name__ == "__main__":
    main()
