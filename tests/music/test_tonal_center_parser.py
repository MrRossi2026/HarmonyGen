import pytest

from harmonygen.music import TonalCenter, TonalCenterParser


@pytest.mark.parametrize(
    "text,expected",
    [
        ("C", TonalCenter(original="C", root="C")),
        ("Bb", TonalCenter(original="Bb", root="B", accidental="b")),
        ("F#", TonalCenter(original="F#", root="F", accidental="#")),
        ("Am", TonalCenter(original="Am", root="A", mode="minor")),
        ("A minor", TonalCenter(original="A minor", root="A", mode="minor")),
        ("D min", TonalCenter(original="D min", root="D", mode="minor")),
        ("E major", TonalCenter(original="E major", root="E")),
        ("G maj", TonalCenter(original="G maj", root="G")),
    ],
)
def test_parses_tonal_centers(
    text: str,
    expected: TonalCenter,
):
    assert TonalCenterParser().parse(text) == expected


def test_returns_none_for_empty_tonal_center():
    parser = TonalCenterParser()

    assert parser.parse(None) is None
    assert parser.parse("") is None
    assert parser.parse("   ") is None


def test_exposes_pitch_class():
    result = TonalCenterParser().parse("Bb")

    assert result is not None
    assert result.root_name == "Bb"
    assert result.pitch_class == 10


@pytest.mark.parametrize(
    "text",
    [
        "H",
        "C major minor",
        "Do",
        "123",
    ],
)
def test_rejects_invalid_tonal_centers(text: str):
    with pytest.raises(ValueError):
        TonalCenterParser().parse(text)
