from harmonygen.models import Song
from harmonygen.models.section import Section
from harmonygen.models.section_type import SectionType

from .section_action import SectionAction
from .section_directives import SECTION_DIRECTIVES
from .section_factory import SectionFactory


class SectionTransitionService:
    """Gerencia transições entre seções."""

    @staticmethod
    def transition(
        song: Song,
        section: Section,
        directive: str,
    ) -> Section:

        transition = SECTION_DIRECTIVES.get(directive)

        if transition is None:
            return section

        if transition.action is SectionAction.START:
            section = SectionFactory.create(transition.section)
            song.sections.append(section)

        elif transition.action is SectionAction.END:
            section = SectionFactory.create(SectionType.ROOT)
            song.sections.append(section)

        return section