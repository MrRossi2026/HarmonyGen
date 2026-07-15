from dataclasses import dataclass

from harmonygen.music import ChordSymbol

from .engine_event import EngineEvent


@dataclass(frozen=True, slots=True)
class EngineChord(EngineEvent):
    symbol: str
    chord: ChordSymbol
