from dataclasses import dataclass

from .engine_event import EngineEvent


@dataclass(frozen=True, slots=True)
class EngineLyric(EngineEvent):
    text: str
