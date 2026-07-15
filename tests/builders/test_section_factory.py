from harmonygen.builders.section_factory import SectionFactory
from harmonygen.models.section import Section
from harmonygen.models.section_type import SectionType


def test_create_returns_section() -> None:
    section = SectionFactory.create(SectionType.CHORUS)

    assert isinstance(section, Section)


def test_create_sets_section_type() -> None:
    section = SectionFactory.create(SectionType.CHORUS)

    assert section.name is SectionType.CHORUS


def test_create_starts_with_empty_events() -> None:
    section = SectionFactory.create(SectionType.CHORUS)

    assert section.events == []