from dataclasses import dataclass, field

from harmonygen.music import ChordSymbol, TonalCenter

from .harmony_diagnostic import HarmonyDiagnostic
from .harmonic_timeline_event import HarmonicTimelineEvent


@dataclass(frozen=True, slots=True)
class SectionHarmonyAnalysis:
    """Dados harmônicos derivados dos acordes de uma seção."""

    chords: tuple[ChordSymbol, ...] = field(default_factory=tuple)
    tonal_center: TonalCenter | None = None
    root_pitch_classes: tuple[int, ...] = field(default_factory=tuple)
    bass_pitch_classes: tuple[int | None, ...] = field(default_factory=tuple)
    unique_root_pitch_classes: tuple[int, ...] = field(default_factory=tuple)
    relative_root_intervals: tuple[int, ...] = field(default_factory=tuple)
    harmonic_degrees: tuple[str, ...] = field(default_factory=tuple)
    timeline: tuple[HarmonicTimelineEvent, ...] = field(default_factory=tuple)
    diagnostics: tuple[HarmonyDiagnostic, ...] = field(default_factory=tuple)

    @property
    def chord_count(self) -> int:
        return len(self.chords)
