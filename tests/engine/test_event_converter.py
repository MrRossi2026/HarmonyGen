import pytest

from harmonygen.engine.event_converter import EngineEventConverter
from harmonygen.engine.models import EngineChord, EngineLyric
from harmonygen.events import BaseEvent, ChordEvent, TextEvent
from harmonygen.music import ChordSymbol


def test_converts_chord_event_to_engine_chord():
    converter = EngineEventConverter()

    result = converter.convert(
        ChordEvent(
            source_line=2,
            source_column=4,
            symbol="Cmaj7",
        )
    )

    assert result == [
        EngineChord(
            source_line=2,
            source_column=4,
            symbol="Cmaj7",
            chord=ChordSymbol(
                original="Cmaj7",
                root="C",
                quality="maj",
                extension="7",
            ),
        )
    ]


def test_converts_text_event_to_engine_lyric():
    converter = EngineEventConverter()

    result = converter.convert(
        TextEvent(
            source_line=3,
            source_column=1,
            text="Imagine all the people",
        )
    )

    assert result == [
        EngineLyric(
            source_line=3,
            source_column=1,
            text="Imagine all the people",
        )
    ]


def test_convert_many_flattens_engine_events_in_order():
    converter = EngineEventConverter()
    events = [
        ChordEvent(
            source_line=7,
            source_column=1,
            symbol="C",
        ),
        TextEvent(
            source_line=7,
            source_column=3,
            text="Let it be",
        ),
    ]

    result = converter.convert_many(events)

    assert result == [
        EngineChord(
            source_line=7,
            source_column=1,
            symbol="C",
            chord=ChordSymbol(original="C", root="C"),
        ),
        EngineLyric(source_line=7, source_column=3, text="Let it be"),
    ]


def test_rejects_invalid_chord_symbols():
    converter = EngineEventConverter()

    with pytest.raises(ValueError):
        converter.convert(
            ChordEvent(
                source_line=1,
                source_column=1,
                symbol="Hello",
            )
        )


def test_rejects_unsupported_base_event():
    converter = EngineEventConverter()

    with pytest.raises(TypeError):
        converter.convert(
            BaseEvent(
                source_line=1,
                source_column=1,
            )
        )
