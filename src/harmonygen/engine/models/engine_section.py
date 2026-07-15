from dataclasses import dataclass

from harmonygen.models.section_type import SectionType

from .engine_event import EngineEvent


@dataclass(slots=True)
class EngineSection:
    """Representação intermediária de uma seção da música."""

    name: SectionType
    events: list[EngineEvent]
