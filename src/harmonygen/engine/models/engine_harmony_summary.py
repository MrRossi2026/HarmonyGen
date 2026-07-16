from dataclasses import dataclass, field

from harmonygen.music import TonalCenter

from .harmony_diagnostic import HarmonyDiagnostic
from .harmonic_timeline_event import HarmonicTimelineEvent


@dataclass(frozen=True, slots=True)
class EngineHarmonySummary:
    """Resumo harmônico agregado da música processada pela Engine."""

    tonal_center: TonalCenter | None = None
    section_count: int = 0
    chord_count: int = 0
    timeline_event_count: int = 0
    diagnostics: tuple[HarmonyDiagnostic, ...] = field(default_factory=tuple)
    timeline: tuple[HarmonicTimelineEvent, ...] = field(default_factory=tuple)

    @property
    def has_diagnostics(self) -> bool:
        return bool(self.diagnostics)

    @property
    def warning_count(self) -> int:
        return sum(
            1
            for diagnostic in self.diagnostics
            if diagnostic.severity == "warning"
        )

    @property
    def error_count(self) -> int:
        return sum(
            1
            for diagnostic in self.diagnostics
            if diagnostic.severity == "error"
        )

    @property
    def has_errors(self) -> bool:
        return self.error_count > 0
