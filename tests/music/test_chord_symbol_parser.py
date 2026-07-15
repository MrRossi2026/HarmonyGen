import pytest

from harmonygen.music import ChordSymbol, ChordSymbolParser


def test_parses_major_triads():
    parser = ChordSymbolParser()

    result = parser.parse("C")

    assert result == ChordSymbol(
        original="C",
        root="C",
    )


def test_parses_minor_chords():
    parser = ChordSymbolParser()

    result = parser.parse("Am")

    assert result == ChordSymbol(
        original="Am",
        root="A",
        quality="m",
    )


@pytest.mark.parametrize(
    "symbol,root,accidental",
    [
        ("F#", "F", "#"),
        ("Bb", "B", "b"),
    ],
)
def test_parses_accidentals(
    symbol: str,
    root: str,
    accidental: str,
):
    parser = ChordSymbolParser()

    result = parser.parse(symbol)

    assert result.root == root
    assert result.accidental == accidental
    assert result.root_name == symbol


def test_parses_quality_and_extension():
    parser = ChordSymbolParser()

    result = parser.parse("Cmaj7")

    assert result == ChordSymbol(
        original="Cmaj7",
        root="C",
        quality="maj",
        extension="7",
    )


def test_parses_slash_chords():
    parser = ChordSymbolParser()

    result = parser.parse("G/B")

    assert result == ChordSymbol(
        original="G/B",
        root="G",
        bass="B",
    )


def test_parses_slash_chords_with_accidental_bass():
    parser = ChordSymbolParser()

    result = parser.parse("D/F#")

    assert result == ChordSymbol(
        original="D/F#",
        root="D",
        bass="F#",
    )
    assert result.bass_pitch_class == 6


def test_parses_alterations():
    parser = ChordSymbolParser()

    result = parser.parse("C7#9b13")

    assert result == ChordSymbol(
        original="C7#9b13",
        root="C",
        extension="7",
        alterations=("#9", "b13"),
    )


def test_exposes_root_pitch_class():
    parser = ChordSymbolParser()

    result = parser.parse("Bbmaj7")

    assert result.root_name == "Bb"
    assert result.root_pitch_class == 10
    assert result.bass_pitch_class is None


def test_strips_whitespace_but_preserves_clean_original():
    parser = ChordSymbolParser()

    result = parser.parse("  Cmaj7  ")

    assert result.original == "Cmaj7"


@pytest.mark.parametrize(
    "symbol",
    [
        "",
        "Hello",
        "C major",
        "123",
        "C,,",
        "/G",
        "H",
    ],
)
def test_rejects_invalid_chords(symbol: str):
    parser = ChordSymbolParser()

    with pytest.raises(ValueError):
        parser.parse(symbol)
