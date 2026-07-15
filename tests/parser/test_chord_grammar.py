import pytest

from harmonygen.parser import ChordGrammar


@pytest.mark.parametrize(
    "chord",
    [
        "C",
        "Cm",
        "C#",
        "Db",
        "F#m",
        "Bbmaj7",
        "Am7",
        "D/F#",
        "Gsus4",
        "Eadd9",
        "A7",
        "Cdim",
        "Eaug",
    ],
)
def test_valid_chords(chord):
    assert ChordGrammar.is_chord(chord)


@pytest.mark.parametrize(
    "text",
    [
        "",
        "Hello",
        "Verse",
        "Amor",
        "C major",
        "123",
        "C,,",
        "/G",
    ],
)
def test_invalid_chords(text):
    assert not ChordGrammar.is_chord(text)


@pytest.mark.parametrize(
    "line",
    [
        "C G Am F",
        "C",
        "Dm G C",
        "F#m Bm E A",
        "Bbmaj7 Ebmaj7 F7",
    ],
)
def test_valid_chord_lines(line):
    assert ChordGrammar.is_chord_line(line)


@pytest.mark.parametrize(
    "line",
    [
        "",
        "Amazing grace",
        "C G Amazing",
        "Verse 1",
        "[C]Amazing",
    ],
)
def test_invalid_chord_lines(line):
    assert not ChordGrammar.is_chord_line(line)