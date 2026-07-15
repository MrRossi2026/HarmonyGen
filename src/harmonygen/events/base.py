from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class BaseEvent:
    source_line: int
    source_column: int