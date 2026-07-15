from harmonygen.builders.song_builder import SongBuilder
from harmonygen.events import ChordEvent, TextEvent
from harmonygen.models.section_type import SectionType
from harmonygen.parser.line import Line
from harmonygen.parser.line_type import LineType
from harmonygen.parser.payloads import (
    DirectivePayload,
    EmptyPayload,
)
from harmonygen.parser.syntax_event import SyntaxEvent


def make_event(
    payload,
    line_type: LineType = LineType.DIRECTIVE,
    text: str = "",
) -> SyntaxEvent:
    return SyntaxEvent(
        type=line_type,
        line=Line(
            number=1,
            text=text,
            type=line_type,
        ),
        payload=payload,
    )


def test_build_creates_root_section():
    builder = SongBuilder()

    song = builder.build([])

    assert len(song.sections) == 1
    assert song.sections[0].name is SectionType.ROOT
    assert song.events == []


def test_build_updates_metadata():
    builder = SongBuilder()

    events = [
        make_event(
            DirectivePayload("title", "Imagine")
        ),
        make_event(
            DirectivePayload("artist", "John Lennon")
        ),
    ]

    song = builder.build(events)

    assert song.metadata.title == "Imagine"
    assert song.metadata.artist == "John Lennon"


def test_build_adds_default_events_to_current_section():
    builder = SongBuilder()

    event = make_event(
        EmptyPayload(),
        LineType.LYRICS,
        "Let it be",
    )

    song = builder.build([event])

    assert song.sections[0].events == [
        TextEvent(
            source_line=1,
            source_column=1,
            text="Let it be",
        )
    ]


def test_build_converts_chord_line_to_chord_events():
    builder = SongBuilder()

    event = make_event(
        EmptyPayload(),
        LineType.CHORDS,
        "C   G/B Am",
    )

    song = builder.build([event])

    assert song.sections[0].events == [
        ChordEvent(source_line=1, source_column=1, symbol="C"),
        ChordEvent(source_line=1, source_column=5, symbol="G/B"),
        ChordEvent(source_line=1, source_column=9, symbol="Am"),
    ]


def test_build_converts_inline_chords_to_domain_events():
    builder = SongBuilder()

    event = make_event(
        EmptyPayload(),
        LineType.CHORDS_AND_LYRICS,
        "[C][G]Aleluia",
    )

    song = builder.build([event])

    assert song.sections[0].events == [
        ChordEvent(source_line=1, source_column=1, symbol="C"),
        ChordEvent(source_line=1, source_column=4, symbol="G"),
        TextEvent(source_line=1, source_column=7, text="Aleluia"),
    ]


def test_build_creates_new_section_on_transition():
    builder = SongBuilder()

    start = make_event(
        DirectivePayload("start_of_chorus")
    )

    lyric = make_event(
        EmptyPayload(),
        LineType.LYRICS,
        "Let it be",
    )

    song = builder.build([start, lyric])

    assert len(song.sections) == 2
    assert song.sections[0].name is SectionType.ROOT
    assert song.sections[1].name is SectionType.CHORUS
    assert song.sections[1].events == [
        TextEvent(
            source_line=1,
            source_column=1,
            text="Let it be",
        )
    ]
