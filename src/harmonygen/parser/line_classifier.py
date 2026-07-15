import re

from harmonygen.parser.chord_grammar import ChordGrammar
from harmonygen.parser.line import Line
from harmonygen.parser.line_type import LineType


class LineClassifier:
    _DIRECTIVE_RE = re.compile(r"^\{.*\}$")
    _INLINE_CHORD_RE = re.compile(r"\[[^\]]+\]")

    def classify(self, line: Line) -> Line:
        text = line.text.strip()

        if not text:
            line.type = LineType.EMPTY
            return line

        if text.startswith("#"):
            line.type = LineType.COMMENT
            return line

        if self._DIRECTIVE_RE.fullmatch(text):
            line.type = LineType.DIRECTIVE
            return line

        if ChordGrammar.is_chord_line(text):
            line.type = LineType.CHORDS
            return line

        if self._INLINE_CHORD_RE.search(text):
            line.type = LineType.CHORDS_AND_LYRICS
            return line

        line.type = LineType.LYRICS
        return line