"""``InterpretationContext`` - what a semantic interpreter is allowed to see.

Plain data, deliberately *not* the session or the mission state: the
interpreter needs surface knowledge (known names, recent utterances, an open
question) to segment and label a turn, never ids or state. ``context/``
builds it from the session; ``parsing/`` consumes it.
"""

from pydantic import BaseModel, ConfigDict, Field


class KnownEntity(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")

    name: str = Field(min_length=1)
    kind: str = Field(min_length=1, description="canonical SpatialKind value")
    aliases: tuple[str, ...] = ()


class InterpretationContext(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")

    known_entities: tuple[KnownEntity, ...] = ()
    recent_utterances: tuple[str, ...] = Field(default=(), description="oldest first")
    pending_question: str | None = None

    @classmethod
    def empty(cls) -> "InterpretationContext":
        return cls()
