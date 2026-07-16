from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class EngineMidiEvent:
    """Evento MIDI inicial gerado pela Engine para exportadores."""

    event_type: str
    channel: int
    note: int
    velocity: int
    source_line: int
    source_column: int
    symbol: str
    voice_index: int
