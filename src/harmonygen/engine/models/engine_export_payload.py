from dataclasses import dataclass, field
from pathlib import Path

from .engine_harmony_summary import EngineHarmonySummary
from .engine_midi_event import EngineMidiEvent
from .harmonizer_config import HarmonizerConfig


@dataclass(frozen=True, slots=True)
class EngineExportPayload:
    """Contrato final da Engine para exportadores."""

    audio: Path
    harmonizer_config: HarmonizerConfig
    harmony_summary: EngineHarmonySummary
    midi_events: tuple[EngineMidiEvent, ...] = field(default_factory=tuple)

    @property
    def midi_event_count(self) -> int:
        return len(self.midi_events)
