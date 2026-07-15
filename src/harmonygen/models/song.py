"""
Modelo principal de música do HarmonyGen.

Todo importador (OnSong, ChordPro, TXT, etc.)
deve produzir um objeto Song.
"""

from dataclasses import dataclass, field

from harmonygen.events import BaseEvent
from harmonygen.models.metadata import Metadata
from harmonygen.models.section import Section


@dataclass(slots=True)
class Song:
    """Representação interna de uma música."""

    metadata: Metadata = field(default_factory=Metadata)
    sections: list[Section] = field(default_factory=list)

    @property
    def events(self) -> list[BaseEvent]:
        """Compatibilidade temporária com o modelo antigo."""

        events: list[BaseEvent] = []

        for section in self.sections:
            events.extend(section.events)

        return events