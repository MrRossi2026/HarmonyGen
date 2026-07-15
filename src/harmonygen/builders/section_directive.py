from dataclasses import dataclass

from harmonygen.models.section_type import SectionType

from .section_action import SectionAction


@dataclass(frozen=True, slots=True)
class SectionDirective:
    action: SectionAction
    section: SectionType | None