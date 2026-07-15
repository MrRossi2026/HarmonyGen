from harmonygen.models import Song
from harmonygen.models.section import Section
from harmonygen.parser.syntax_event import SyntaxEvent

from .domain_event_converter import DomainEventConverter
from .song_event_handler import SongEventHandler


class DefaultEventHandler(SongEventHandler):

    def __init__(self) -> None:
        self._converter = DomainEventConverter()

    def handle(
        self,
        song: Song,
        section: Section,
        event: SyntaxEvent,
    ) -> Section:

        section.events.extend(
            self._converter.convert(event)
        )

        return section
