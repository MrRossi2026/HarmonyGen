from collections.abc import Iterable

from harmonygen.engine.models import EngineChord, EngineEvent, EngineLyric
from harmonygen.events import BaseEvent, ChordEvent, TextEvent
from harmonygen.music import ChordSymbolParser


class EngineEventConverter:
    """Converte eventos do domínio atual para eventos da Engine."""

    def __init__(self) -> None:
        self._chord_parser = ChordSymbolParser()

    def convert_many(
        self,
        events: Iterable[BaseEvent],
    ) -> list[EngineEvent]:

        engine_events: list[EngineEvent] = []

        for event in events:
            engine_events.extend(self.convert(event))

        return engine_events

    def convert(
        self,
        event: BaseEvent,
    ) -> list[EngineEvent]:

        if isinstance(event, ChordEvent):
            return [
                EngineChord(
                    source_line=event.source_line,
                    source_column=event.source_column,
                    symbol=event.symbol,
                    chord=self._chord_parser.parse(event.symbol),
                )
            ]

        if isinstance(event, TextEvent):
            return [
                EngineLyric(
                    source_line=event.source_line,
                    source_column=event.source_column,
                    text=event.text,
                )
            ]

        raise TypeError(
            f"Unsupported event type for Engine conversion: "
            f"{type(event).__name__}"
        )
