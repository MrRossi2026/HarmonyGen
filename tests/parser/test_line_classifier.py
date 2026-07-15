from harmonygen.parser import Line
from harmonygen.parser import LineClassifier
from harmonygen.parser import LineType


classifier = LineClassifier()


def classify(text: str):
    return classifier.classify(Line(number=1, text=text))


def test_empty():
    assert classify("").type is LineType.EMPTY


def test_spaces():
    assert classify("    ").type is LineType.EMPTY


def test_comment():
    assert classify("# comment").type is LineType.COMMENT


def test_directive():
    assert classify("{title: Imagine}").type is LineType.DIRECTIVE


def test_chords():
    assert classify("C G Am F").type is LineType.CHORDS


def test_inline_chords():
    assert classify("[C]Imagine [G]all").type is LineType.CHORDS_AND_LYRICS


def test_lyrics():
    assert classify("Imagine all the people").type is LineType.LYRICS