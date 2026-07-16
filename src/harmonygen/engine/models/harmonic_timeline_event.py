from dataclasses import dataclass

from harmonygen.music import ChordSymbol, TonalCenter

from .harmony_voice_note import HarmonyVoiceNote


@dataclass(frozen=True, slots=True)
class HarmonicTimelineEvent:
    """Evento harmônico ordenado para uma seção da Engine."""

    source_line: int
    source_column: int
    symbol: str
    chord: ChordSymbol
    tonal_center: TonalCenter | None = None
    root_interval: int | None = None
    harmonic_degree: str | None = None
    voice_notes: tuple[HarmonyVoiceNote, ...] = ()
