"""MissionState-NLP — Phase 1 (NLP) module of the UAV swarm research project.

Pipeline: natural language → semantic interpretation → context resolution →
typed mission update → deterministic state transition → conflict/ambiguity
validation → updated ``MissionState`` or clarification request.

The language model never mutates mission state; see ``CLAUDE.md``.
"""

from missionstate.schema import MISSION_STATE_SCHEMA_VERSION, MissionState

__all__ = ["MISSION_STATE_SCHEMA_VERSION", "MissionState"]
__version__ = "0.0.1"
