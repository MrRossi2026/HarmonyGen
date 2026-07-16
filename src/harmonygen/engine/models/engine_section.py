from dataclasses import dataclass, field

from harmonygen.models.section_type import SectionType

from .engine_event import EngineEvent
from .section_harmony_analysis import SectionHarmonyAnalysis


@dataclass(slots=True)
class EngineSection:
    """Representação intermediária de uma seção da música."""

    name: SectionType
    events: list[EngineEvent]
    harmony: SectionHarmonyAnalysis = field(
        default_factory=SectionHarmonyAnalysis
    )
