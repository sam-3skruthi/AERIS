"""Regenerate spec/schemas/mission_state_v1.schema.json from the Pydantic contract.

Run after any change to ``missionstate.schema.mission_state``; the contract
drift test fails until this is done.
"""

import json
from pathlib import Path

from missionstate.schema import mission_state_json_schema

OUT = Path(__file__).resolve().parents[1] / "spec" / "schemas" / "mission_state_v1.schema.json"


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(
        json.dumps(mission_state_json_schema(), indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
