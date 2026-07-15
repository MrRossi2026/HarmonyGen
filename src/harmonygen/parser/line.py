from dataclasses import dataclass

from harmonygen.parser.line_type import LineType


@dataclass(slots=True)
class Line:
    number: int
    text: str
    type: LineType | None = None