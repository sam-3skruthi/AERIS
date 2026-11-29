"""Run the 8 mandatory scenarios through the PRODUCTION MissionOrchestrator and print, per
turn: instruction, interpretation, resolved ids, validation, transition, diff, response.

    .venv/bin/python scripts/demo_scenarios.py [--interpreter rules|ollama] [--md out.md]
"""

import argparse
import json
from pathlib import Path

from missionstate.api.app import build_interpreter
from missionstate.orchestration import MissionOrchestrator

SCENARIOS = {
    "1 ADD": ["Survey Zone A."],
    "2 MODIFY": ["Survey Zone A.", "Patrol Zone B.", "Make that the highest priority."],
    "3 Contextual reference": ["Survey Zone A.", "Patrol Zone B.", "Move that one to Zone A."],
    "4 Ambiguity": ["Survey Zone A and patrol Zone B.", "Move that one to Zone C.", "The patrol."],
    "5 Conflict": ["Do not enter Zone Red.", "Enter Zone Red."],
    "6 REMOVE": ["Survey Zone A.", "Patrol Zone B.", "Cancel the survey."],
    "7 OVERRIDE": ["Do not enter Zone Red.", "Enter Zone Red.", "Override that restriction.",
                   "Enter Zone Red."],
    "8 Unsupported": ["Deploy the ground robots to Zone A."],
}  # fmt: skip


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--interpreter", default="rules")
    ap.add_argument("--md", type=Path)
    a = ap.parse_args()
    interp = build_interpreter(a.interpreter)
    out: list[str] = [f"# Demo scenarios (interpreter: `{interp.name}`)\n"]
    for name, lines in SCENARIOS.items():
        o = MissionOrchestrator(interp)
        sid = o.create_session().session_id
        out.append(f"\n## Scenario {name}\n")
        for line in lines:
            r = o.submit(sid, line)
            items = [i.model_dump(exclude_none=True, exclude_defaults=True)
                     for i in (r.interpretation.items if r.interpretation else ())]  # fmt: skip
            diff = r.diff.model_dump(mode="json", exclude_defaults=True) if r.diff else None
            out += [
                f"**Instruction:** `{line}`  ",
                f"- interpretation: `{json.dumps(items)}`"
                if items
                else f"- interpretation: none ({r.error})",
                f"- resolved ids: `{list(r.resolved_ids)}`",
                f"- operation: `{r.operation and r.operation.value}` · validation: `{r.validation and r.validation.value}` · "
                f"conflicts: `{[c.type.value for c in r.conflicts]}`",
                f"- transition: `{r.transition.value}` · state v{r.version_before} → v{r.version_after} · status `{r.status.value}`",
                f"- diff: `{json.dumps(diff)}`" if diff else "- diff: none",
                f"- **response:** {r.message}\n",
            ]
    text = "\n".join(out)
    print(text)
    if a.md:
        a.md.write_text(text + "\n")


if __name__ == "__main__":
    main()
