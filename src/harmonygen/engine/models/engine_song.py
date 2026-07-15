from dataclasses import dataclass, field

from harmonygen.models.metadata import Metadata

from .engine_section import EngineSection


@dataclass(slots=True)
class EngineSong:
    """Representação intermediária utilizada pela HarmonyEngine."""

    metadata: Metadata
    sections: list[EngineSection] = field(default_factory=list)