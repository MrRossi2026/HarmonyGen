"""
Converte SyntaxEvents produzidos pelo parser
em objetos do domínio.
"""

from collections.abc import Iterable

from harmonygen.models import Song
from harmonygen.models.section_type import SectionType
from harmonygen.parser.syntax_event import SyntaxEvent

from .event_handler_registry import EventHandlerRegistry
from .section_factory import SectionFactory


class SongBuilder:
    """Constrói um Song a partir de SyntaxEvents."""

    def __init__(self) -> None:
        self._registry = EventHandlerRegistry()

    def build(self, events: Iterable[SyntaxEvent]) -> Song:
        song = Song()

        current_section = SectionFactory.create(SectionType.ROOT)
        song.sections.append(current_section)

        for event in events:
            handler = self._registry.get(event.payload)

            current_section = handler.handle(
                song,
                current_section,
                event,
            )

        return song