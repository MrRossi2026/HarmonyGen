from dataclasses import dataclass, field

from harmonygen.models.metadata import Metadata

from .engine_harmony_summary import EngineHarmonySummary
from .engine_section import EngineSection
from .harmonizer_config import HarmonizerConfig


@dataclass(slots=True)
class EngineSong:
    """Representação intermediária utilizada pela HarmonyEngine."""

    metadata: Metadata
    sections: list[EngineSection] = field(default_factory=list)
    harmonizer_config: HarmonizerConfig = field(
        default_factory=HarmonizerConfig
    )
    harmony_summary: EngineHarmonySummary = field(
        default_factory=EngineHarmonySummary
    )
