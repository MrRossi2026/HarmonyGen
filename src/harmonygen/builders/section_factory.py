from harmonygen.models.section import Section
from harmonygen.models.section_type import SectionType


class SectionFactory:
    """Cria instâncias de Section."""

    @staticmethod
    def create(section_type: SectionType) -> Section:
        return Section(name=section_type)