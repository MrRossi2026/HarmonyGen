from dataclasses import dataclass

from harmonygen.parser.line import Line
from harmonygen.parser.line_type import LineType
from harmonygen.parser.payloads import (
    DirectivePayload,
    EmptyPayload,
)


@dataclass(slots=True)
class SyntaxEvent:
    type: LineType
    line: Line
    payload: DirectivePayload | EmptyPayload = EmptyPayload()