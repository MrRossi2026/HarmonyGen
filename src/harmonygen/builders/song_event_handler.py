from abc import ABC, abstractmethod

from harmonygen.models import Song
from harmonygen.models.section import Section
from harmonygen.parser.syntax_event import SyntaxEvent


class SongEventHandler(ABC):

    @abstractmethod
    def handle(
        self,
        song: Song,
        section: Section,
        event: SyntaxEvent,
    ) -> Section:
        ...