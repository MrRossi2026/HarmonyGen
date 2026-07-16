from collections.abc import Iterable

from harmonygen.engine.models import (
    EngineChord,
    EngineSection,
    HarmonyDiagnostic,
    HarmonicTimelineEvent,
    SectionHarmonyAnalysis,
)
from harmonygen.music import TonalCenter, TonalCenterParser


class HarmonicAnalyzer:
    """Calcula dados harmônicos iniciais para modelos da Engine."""

    _CHROMATIC_DEGREES = {
        0: "I",
        1: "bII",
        2: "II",
        3: "bIII",
        4: "III",
        5: "IV",
        6: "bV",
        7: "V",
        8: "bVI",
        9: "VI",
        10: "bVII",
        11: "VII",
    }
    _EXPECTED_DEGREES_BY_MODE = {
        "major": {"I", "II", "III", "IV", "V", "VI", "VII"},
        "minor": {"I", "II", "bIII", "IV", "V", "bVI", "bVII"},
    }

    def __init__(self) -> None:
        self._tonal_center_parser = TonalCenterParser()

    def analyze_section(
        self,
        section: EngineSection,
        key: str | None = None,
    ) -> SectionHarmonyAnalysis:

        chord_events = tuple(
            event
            for event in section.events
            if isinstance(event, EngineChord)
        )
        chords = tuple(event.chord for event in chord_events)
        tonal_center, diagnostics = self._tonal_center_for(
            section,
            key,
        )
        root_pitch_classes = tuple(
            chord.root_pitch_class
            for chord in chords
        )
        relative_root_intervals = self._relative_intervals(
            root_pitch_classes,
            tonal_center,
        )
        harmonic_degrees = tuple(
            self._degree_for(interval)
            for interval in relative_root_intervals
        )
        diagnostics = (
            *diagnostics,
            *self._section_diagnostics(section, chord_events),
            *self._tonality_diagnostics(
                section,
                chord_events,
                tonal_center,
                key,
            ),
            *self._degree_diagnostics(
                section,
                chord_events,
                tonal_center,
                harmonic_degrees,
            ),
        )

        return SectionHarmonyAnalysis(
            chords=chords,
            tonal_center=tonal_center,
            root_pitch_classes=root_pitch_classes,
            bass_pitch_classes=tuple(
                chord.bass_pitch_class
                for chord in chords
            ),
            unique_root_pitch_classes=self._unique_in_order(
                root_pitch_classes
            ),
            relative_root_intervals=relative_root_intervals,
            harmonic_degrees=harmonic_degrees,
            timeline=self._timeline_for(
                chord_events,
                tonal_center,
                relative_root_intervals,
                harmonic_degrees,
            ),
            diagnostics=diagnostics,
        )

    def _tonal_center_for(
        self,
        section: EngineSection,
        key: str | None,
    ) -> tuple[TonalCenter | None, tuple[HarmonyDiagnostic, ...]]:

        try:
            return self._tonal_center_parser.parse(key), ()
        except ValueError:
            return None, (
                HarmonyDiagnostic(
                    severity="error",
                    code="INVALID_TONAL_CENTER",
                    message=f"Invalid tonal center: {key!r}",
                    section_name=section.name,
                ),
            )

    def _relative_intervals(
        self,
        root_pitch_classes: tuple[int, ...],
        tonal_center: TonalCenter | None,
    ) -> tuple[int, ...]:

        if tonal_center is None:
            return ()

        return tuple(
            (pitch_class - tonal_center.pitch_class) % 12
            for pitch_class in root_pitch_classes
        )

    def _degree_for(
        self,
        interval: int,
    ) -> str:

        return self._CHROMATIC_DEGREES[interval]

    def _section_diagnostics(
        self,
        section: EngineSection,
        chord_events: tuple[EngineChord, ...],
    ) -> tuple[HarmonyDiagnostic, ...]:

        if chord_events:
            return ()

        return (
            HarmonyDiagnostic(
                severity="warning",
                code="SECTION_WITHOUT_CHORDS",
                message=f"Section {section.name.value!r} has no chords.",
                section_name=section.name,
            ),
        )

    def _tonality_diagnostics(
        self,
        section: EngineSection,
        chord_events: tuple[EngineChord, ...],
        tonal_center: TonalCenter | None,
        key: str | None,
    ) -> tuple[HarmonyDiagnostic, ...]:

        if not chord_events:
            return ()

        if tonal_center is not None:
            return ()

        if key is not None and key.strip():
            return ()

        return (
            HarmonyDiagnostic(
                severity="warning",
                code="MISSING_TONAL_CENTER",
                message=(
                    "Section has chords but no tonal center was declared."
                ),
                section_name=section.name,
            ),
        )

    def _degree_diagnostics(
        self,
        section: EngineSection,
        chord_events: tuple[EngineChord, ...],
        tonal_center: TonalCenter | None,
        harmonic_degrees: tuple[str, ...],
    ) -> tuple[HarmonyDiagnostic, ...]:

        if tonal_center is None:
            return ()

        expected_degrees = self._EXPECTED_DEGREES_BY_MODE[
            tonal_center.mode
        ]
        diagnostics: list[HarmonyDiagnostic] = []

        for event, degree in zip(chord_events, harmonic_degrees):
            if degree in expected_degrees:
                continue

            diagnostics.append(
                HarmonyDiagnostic(
                    severity="warning",
                    code="UNEXPECTED_HARMONIC_DEGREE",
                    message=(
                        f"Chord {event.symbol!r} maps to unexpected "
                        f"degree {degree!r} in {tonal_center.root_name} "
                        f"{tonal_center.mode}."
                    ),
                    section_name=section.name,
                    source_line=event.source_line,
                    source_column=event.source_column,
                )
            )

        return tuple(diagnostics)

    def _timeline_for(
        self,
        chord_events: tuple[EngineChord, ...],
        tonal_center: TonalCenter | None,
        relative_root_intervals: tuple[int, ...],
        harmonic_degrees: tuple[str, ...],
    ) -> tuple[HarmonicTimelineEvent, ...]:

        timeline: list[HarmonicTimelineEvent] = []

        for index, event in enumerate(chord_events):
            root_interval = None
            harmonic_degree = None

            if tonal_center is not None:
                root_interval = relative_root_intervals[index]
                harmonic_degree = harmonic_degrees[index]

            timeline.append(
                HarmonicTimelineEvent(
                    source_line=event.source_line,
                    source_column=event.source_column,
                    symbol=event.symbol,
                    chord=event.chord,
                    tonal_center=tonal_center,
                    root_interval=root_interval,
                    harmonic_degree=harmonic_degree,
                )
            )

        return tuple(timeline)

    def _unique_in_order(
        self,
        values: Iterable[int],
    ) -> tuple[int, ...]:

        seen: set[int] = set()
        unique: list[int] = []

        for value in values:
            if value in seen:
                continue

            seen.add(value)
            unique.append(value)

        return tuple(unique)
