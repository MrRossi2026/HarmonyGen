from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class EngineEvent:
    """Evento base consumido pela Engine."""

    source_line: int
    source_column: int
