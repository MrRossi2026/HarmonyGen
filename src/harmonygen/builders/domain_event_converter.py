import re
from collections.abc import Callable

from harmonygen.events import BaseEvent, ChordEvent, TextEvent
from harmonygen.parser.line_type import LineType
from harmonygen.parser.syntax_event import SyntaxEvent

SyntaxEventConverter = Callable[[SyntaxEvent], list[BaseEvent]]


class DomainEventConverter:
    """Converte SyntaxEvents musicais para eventos do domínio."""

    _CHORD_TOKEN_RE = re.compile(r"\S+")
    _INLINE_CHORD_RE = re.compile(r"\[([^\]]+)\]")
    _IGNORED_LINE_TYPES = frozenset(
        {
            LineType.EMPTY,
            LineType.COMMENT,
            LineType.DIRECTIVE,
            LineType.UNKNOWN,
        }
    )

    def convert(
        self,
        event: SyntaxEvent,
    ) -> list[BaseEvent]:

        converters: dict[LineType, SyntaxEventConverter] = {
            LineType.CHORDS: self._convert_chord_line,
            LineType.LYRICS: self._convert_lyric_line,
            LineType.CHORDS_AND_LYRICS: self._convert_inline_chords,
        }

        if event.type in self._IGNORED_LINE_TYPES:
            return []

        converter = converters.get(event.type)

        if converter is None:
            raise TypeError(
                f"Unsupported syntax event type for domain conversion: "
                f"{event.type}"
            )

        return converter(event)

    def _convert_chord_line(
        self,
        event: SyntaxEvent,
    ) -> list[BaseEvent]:

        events: list[BaseEvent] = []

        for match in self._CHORD_TOKEN_RE.finditer(event.line.text):
            events.append(
                ChordEvent(
                    source_line=event.line.number,
                    source_column=match.start() + 1,
                    symbol=match.group(),
                )
            )

        return events

    def _convert_lyric_line(
        self,
        event: SyntaxEvent,
    ) -> list[BaseEvent]:

        if not event.line.text:
            return []

        return [
            TextEvent(
                source_line=event.line.number,
                source_column=1,
                text=event.line.text,
            )
        ]

    def _convert_inline_chords(
        self,
        event: SyntaxEvent,
    ) -> list[BaseEvent]:

        events: list[BaseEvent] = []
        text = event.line.text
        last_end = 0

        for match in self._INLINE_CHORD_RE.finditer(text):
            if match.start() > last_end:
                self._append_lyric(
                    events,
                    event,
                    last_end + 1,
                    text[last_end:match.start()],
                )

            events.append(
                ChordEvent(
                    source_line=event.line.number,
                    source_column=match.start() + 1,
                    symbol=match.group(1),
                )
            )

            last_end = match.end()

        if last_end < len(text):
            self._append_lyric(
                events,
                event,
                last_end + 1,
                text[last_end:],
            )

        return events

    def _append_lyric(
        self,
        events: list[BaseEvent],
        event: SyntaxEvent,
        source_column: int,
        text: str,
    ) -> None:

        if not text:
            return

        events.append(
            TextEvent(
                source_line=event.line.number,
                source_column=source_column,
                text=text,
            )
        )
