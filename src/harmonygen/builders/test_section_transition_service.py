from harmonygen.builders.section_transition_service import (
    SectionTransitionService,
)
from harmonygen.models import Song
from harmonygen.models.section import Section
from harmonygen.models.section_type import SectionType


def test_unknown_directive_returns_same_section():
    song = Song()
    section = Section(name=SectionType.ROOT)

    result = SectionTransitionService.transition(
        song,
        section,
        "unknown",
    )

    assert result is section
    assert song.sections == []


def test_start_directive_creates_new_section():
    song = Song()
    section = Section(name=SectionType.ROOT)

    result = SectionTransitionService.transition(
        song,
        section,
        "start_of_chorus",
    )

    assert result is song.sections[-1]
    assert result.name is SectionType.CHORUS
    assert len(song.sections) == 1


def test_end_directive_returns_root_section():
    song = Song()
    section = Section(name=SectionType.CHORUS)

    result = SectionTransitionService.transition(
        song,
        section,
        "end_of_chorus",
    )

    assert result is song.sections[-1]
    assert result.name is SectionType.ROOT
    assert len(song.sections) == 1