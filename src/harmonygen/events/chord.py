from dataclasses import dataclass

from harmonygen.events.base import BaseEvent


@dataclass(frozen=True, slots=True)
class ChordEvent(BaseEvent):
    symbol: str