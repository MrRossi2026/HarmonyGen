from dataclasses import dataclass

from harmonygen.events.base import BaseEvent


@dataclass(frozen=True, slots=True)
class SectionEvent(BaseEvent):
    name: str