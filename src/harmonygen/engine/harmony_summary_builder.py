from harmonygen.engine.models import (
    EngineHarmonySummary,
    EngineSection,
    HarmonyDiagnostic,
    HarmonicTimelineEvent,
)
from harmonygen.music import TonalCenter


class HarmonySummaryBuilder:
    """Agrega análises de seção em um resumo harmônico da música."""

    def build(
        self,
        sections: list[EngineSection],
    ) -> EngineHarmonySummary:

        diagnostics: list[HarmonyDiagnostic] = []
        timeline: list[HarmonicTimelineEvent] = []
        chord_count = 0

        for section in sections:
            chord_count += section.harmony.chord_count
            diagnostics.extend(section.harmony.diagnostics)
            timeline.extend(section.harmony.timeline)

        return EngineHarmonySummary(
            tonal_center=self._first_tonal_center(sections),
            section_count=len(sections),
            chord_count=chord_count,
            timeline_event_count=len(timeline),
            diagnostics=tuple(diagnostics),
            timeline=tuple(timeline),
        )

    def _first_tonal_center(
        self,
        sections: list[EngineSection],
    ) -> TonalCenter | None:

        for section in sections:
            if section.harmony.tonal_center is not None:
                return section.harmony.tonal_center

        return None
