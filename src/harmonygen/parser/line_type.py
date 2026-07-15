from enum import Enum, auto


class LineType(Enum):
    EMPTY = auto()
    COMMENT = auto()
    DIRECTIVE = auto()
    CHORDS = auto()
    LYRICS = auto()
    CHORDS_AND_LYRICS = auto()
    UNKNOWN = auto()