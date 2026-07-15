from harmonygen.models import Song
from harmonygen.models.section import Section
from harmonygen.parser.syntax_event import SyntaxEvent

from .metadata_updater import MetadataUpdater
from .section_transition_service import SectionTransitionService
from .song_event_handler import SongEventHandler


class DirectiveEventHandler(SongEventHandler):

    def handle(
        self,
        song: Song,
        section: Section,
        event: SyntaxEvent,
    ) -> Section:

        payload = event.payload

        MetadataUpdater.update(
            song,
            payload.directive,
            payload.value,
        )

        section = SectionTransitionService.transition(
            song,
            section,
            payload.directive,
        )

        return section
