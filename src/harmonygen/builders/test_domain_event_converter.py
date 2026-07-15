import pytest

from harmonygen.builders.domain_event_converter import DomainEventConverter
from harmonygen.events import ChordEvent, TextEvent
from harmonygen.parser.line import Line
from harmonygen.parser.line_type import LineType
from harmonygen.parser.syntax_event import SyntaxEvent


def make_event(
    line_type: LineType,
    text: str,
) -> SyntaxEvent:
    return SyntaxEvent(
        type=line_type,
        line=Line(
            number=7,
            text=text,
            type=line_type,
        ),
    )


def test_converts_chord_line_to_chord_events():
    converter = DomainEventConverter()

    result = converter.convert(
        make_event(LineType.CHORDS, "C   G/B Am")
    )

    assert result == [
        ChordEvent(source_line=7, source_column=1, symbol="C"),
        ChordEvent(source_line=7, source_column=5, symbol="G/B"),
        ChordEvent(source_line=7, source_column=9, symbol="Am"),
    ]


def test_converts_lyric_line_to_text_event():
    converter = DomainEventConverter()

    result = converter.convert(
        make_event(LineType.LYRICS, "Let it be")
    )

    assert result == [
        TextEvent(
            source_line=7,
            source_column=1,
            text="Let it be",
        )
    ]


def test_converts_inline_chords_to_domain_events():
    converter = DomainEventConverter()

    result = converter.convert(
        make_event(LineType.CHORDS_AND_LYRICS, "[C]Let it [G]be")
    )

    assert result == [
        ChordEvent(source_line=7, source_column=1, symbol="C"),
        TextEvent(source_line=7, source_column=4, text="Let it "),
        ChordEvent(source_line=7, source_column=11, symbol="G"),
        TextEvent(source_line=7, source_column=14, text="be"),
    ]


def test_converts_adjacent_inline_chords_without_empty_text_events():
    converter = DomainEventConverter()

    result = converter.convert(
        make_event(LineType.CHORDS_AND_LYRICS, "[C][G]Aleluia")
    )

    assert result == [
        ChordEvent(source_line=7, source_column=1, symbol="C"),
        ChordEvent(source_line=7, source_column=4, symbol="G"),
        TextEvent(source_line=7, source_column=7, text="Aleluia"),
    ]


@pytest.mark.parametrize(
    "line_type,text",
    [
        (LineType.EMPTY, ""),
        (LineType.COMMENT, "# comentario"),
        (LineType.DIRECTIVE, "{title: Imagine}"),
        (LineType.UNKNOWN, "???"),
    ],
)
def test_ignores_non_musical_events(
    line_type: LineType,
    text: str,
):
    converter = DomainEventConverter()

    assert converter.convert(make_event(line_type, text)) == []
