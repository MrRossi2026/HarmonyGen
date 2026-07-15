import pytest

from harmonygen.music import pitch_class_for, pitch_class_for_note


@pytest.mark.parametrize(
    "root,accidental,expected",
    [
        ("C", None, 0),
        ("C", "#", 1),
        ("D", "b", 1),
        ("F", "#", 6),
        ("B", "b", 10),
        ("B", "#", 0),
        ("C", "b", 11),
    ],
)
def test_pitch_class_for(
    root: str,
    accidental: str | None,
    expected: int,
):
    assert pitch_class_for(root, accidental) == expected


@pytest.mark.parametrize(
    "note,expected",
    [
        ("C", 0),
        ("F#", 6),
        ("Bb", 10),
    ],
)
def test_pitch_class_for_note(
    note: str,
    expected: int,
):
    assert pitch_class_for_note(note) == expected
