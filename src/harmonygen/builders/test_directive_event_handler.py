from harmonygen.builders.directive_event_handler import (
    DirectiveEventHandler,
)
from harmonygen.models import Song
from harmonygen.models.section import Section
from harmonygen.models.section_type import SectionType
from harmonygen.parser.line import Line
from harmonygen.parser.line_type import LineType
from harmonygen.parser.payloads import DirectivePayload
from harmonygen.parser.syntax_event import SyntaxEvent


def make_event(
    directive: str,
    value: str | None = None,
) -> SyntaxEvent:
    return SyntaxEvent(
        type=LineType.DIRECTIVE,
        line=Line(number=1, text=""),
        payload=DirectivePayload(
            directive=directive,
            value=value,
        ),
    )


def test_updates_metadata():
    song = Song()
    section = Section(name=SectionType.ROOT)
    handler = DirectiveEventHandler()

    event = make_event("title", "Imagine")

    result = handler.handle(song, section, event)

    assert result is section
    assert song.metadata.title == "Imagine"
    assert section.events == []


def test_start_directive_creates_new_section():
    song = Song()
    section = Section(name=SectionType.ROOT)
    handler = DirectiveEventHandler()

    event = make_event("start_of_chorus")

    result = handler.handle(song, section, event)

    assert result is song.sections[-1]
    assert result.name is SectionType.CHORUS
    assert result.events == []


def test_end_directive_returns_root_section():
    song = Song()
    section = Section(name=SectionType.CHORUS)
    handler = DirectiveEventHandler()

    event = make_event("end_of_chorus")

    result = handler.handle(song, section, event)

    assert result is song.sections[-1]
    assert result.name is SectionType.ROOT
    assert result.events == []


def test_unknown_directive_keeps_same_section():
    song = Song()
    section = Section(name=SectionType.ROOT)
    handler = DirectiveEventHandler()

    event = make_event("unknown")

    result = handler.handle(song, section, event)

    assert result is section
    assert song.sections == []
    assert section.events == []
