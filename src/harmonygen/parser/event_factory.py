from harmonygen.parser.directive_parser import DirectiveParser
from harmonygen.parser.line import Line
from harmonygen.parser.line_type import LineType
from harmonygen.parser.metadata_normalizer import MetadataNormalizer
from harmonygen.parser.payloads import (
    DirectivePayload,
    EmptyPayload,
)
from harmonygen.parser.syntax_event import SyntaxEvent


class EventFactory:

    def __init__(self) -> None:
        self._directive_parser = DirectiveParser()
        self._metadata_normalizer = MetadataNormalizer()

    def create(self, line: Line) -> SyntaxEvent:
        if line.type is None:
            raise ValueError(
                "Line must be classified before creating an event."
            )

        payload: DirectivePayload | EmptyPayload = EmptyPayload()

        if line.type is LineType.DIRECTIVE:
            directive = self._directive_parser.parse(line.text)

            if directive is not None:
                payload = self._metadata_normalizer.normalize(
                    directive
                )

        return SyntaxEvent(
            type=line.type,
            line=line,
            payload=payload,
        )