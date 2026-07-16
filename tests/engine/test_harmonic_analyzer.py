from harmonygen.engine.harmonic_analyzer import HarmonicAnalyzer
from harmonygen.engine.models import (
    EngineChord,
    EngineLyric,
    EngineSection,
    HarmonyDiagnostic,
    HarmonicTimelineEvent,
    SectionHarmonyAnalysis,
)
from harmonygen.music import ChordSymbol, TonalCenter
from harmonygen.models.section_type import SectionType


def test_analyzes_chords_from_section_events():
    section = EngineSection(
        name=SectionType.VERSE,
        events=[
            EngineChord(
                source_line=1,
                source_column=1,
                symbol="C",
                chord=ChordSymbol(original="C", root="C"),
            ),
            EngineLyric(
                source_line=1,
                source_column=3,
                text="Hello",
            ),
            EngineChord(
                source_line=1,
                source_column=8,
                symbol="G/B",
                chord=ChordSymbol(original="G/B", root="G", bass="B"),
            ),
            EngineChord(
                source_line=2,
                source_column=1,
                symbol="C/E",
                chord=ChordSymbol(original="C/E", root="C", bass="E"),
            ),
        ],
    )

    result = HarmonicAnalyzer().analyze_section(section)

    assert result == SectionHarmonyAnalysis(
        chords=(
            ChordSymbol(original="C", root="C"),
            ChordSymbol(original="G/B", root="G", bass="B"),
            ChordSymbol(original="C/E", root="C", bass="E"),
        ),
        root_pitch_classes=(0, 7, 0),
        bass_pitch_classes=(None, 11, 4),
        unique_root_pitch_classes=(0, 7),
        diagnostics=(
            HarmonyDiagnostic(
                severity="warning",
                code="MISSING_TONAL_CENTER",
                message=(
                    "Section has chords but no tonal center was declared."
                ),
                section_name=SectionType.VERSE,
            ),
        ),
        timeline=(
            HarmonicTimelineEvent(
                source_line=1,
                source_column=1,
                symbol="C",
                chord=ChordSymbol(original="C", root="C"),
            ),
            HarmonicTimelineEvent(
                source_line=1,
                source_column=8,
                symbol="G/B",
                chord=ChordSymbol(original="G/B", root="G", bass="B"),
            ),
            HarmonicTimelineEvent(
                source_line=2,
                source_column=1,
                symbol="C/E",
                chord=ChordSymbol(original="C/E", root="C", bass="E"),
            ),
        ),
    )
    assert result.chord_count == 3


def test_reports_missing_key_for_chord_sections():
    section = EngineSection(
        name=SectionType.VERSE,
        events=[
            EngineChord(
                source_line=1,
                source_column=1,
                symbol="C",
                chord=ChordSymbol(original="C", root="C"),
            ),
        ],
    )

    result = HarmonicAnalyzer().analyze_section(section)

    assert result.diagnostics == (
        HarmonyDiagnostic(
            severity="warning",
            code="MISSING_TONAL_CENTER",
            message="Section has chords but no tonal center was declared.",
            section_name=SectionType.VERSE,
        ),
    )


def test_analyzes_sections_without_chords():
    section = EngineSection(
        name=SectionType.CHORUS,
        events=[
            EngineLyric(
                source_line=1,
                source_column=1,
                text="Only words",
            ),
        ],
    )

    result = HarmonicAnalyzer().analyze_section(section)

    assert result == SectionHarmonyAnalysis(
        diagnostics=(
            HarmonyDiagnostic(
                severity="warning",
                code="SECTION_WITHOUT_CHORDS",
                message="Section 'Chorus' has no chords.",
                section_name=SectionType.CHORUS,
            ),
        )
    )
    assert result.chord_count == 0


def test_analyzes_relative_intervals_and_degrees_from_key():
    section = EngineSection(
        name=SectionType.VERSE,
        events=[
            EngineChord(
                source_line=1,
                source_column=1,
                symbol="C",
                chord=ChordSymbol(original="C", root="C"),
            ),
            EngineChord(
                source_line=1,
                source_column=5,
                symbol="F",
                chord=ChordSymbol(original="F", root="F"),
            ),
            EngineChord(
                source_line=1,
                source_column=9,
                symbol="G",
                chord=ChordSymbol(original="G", root="G"),
            ),
            EngineChord(
                source_line=1,
                source_column=13,
                symbol="Bb",
                chord=ChordSymbol(
                    original="Bb",
                    root="B",
                    accidental="b",
                ),
            ),
        ],
    )

    result = HarmonicAnalyzer().analyze_section(section, key="C")

    assert result.tonal_center == TonalCenter(original="C", root="C")
    assert result.relative_root_intervals == (0, 5, 7, 10)
    assert result.harmonic_degrees == ("I", "IV", "V", "bVII")
    assert result.diagnostics == (
        HarmonyDiagnostic(
            severity="warning",
            code="UNEXPECTED_HARMONIC_DEGREE",
            message=(
                "Chord 'Bb' maps to unexpected degree 'bVII' "
                "in C major."
            ),
            section_name=SectionType.VERSE,
            source_line=1,
            source_column=13,
        ),
    )


def test_builds_harmonic_timeline_with_key_context():
    tonal_center = TonalCenter(original="D", root="D")
    section = EngineSection(
        name=SectionType.CHORUS,
        events=[
            EngineChord(
                source_line=4,
                source_column=1,
                symbol="D",
                chord=ChordSymbol(original="D", root="D"),
            ),
            EngineChord(
                source_line=4,
                source_column=4,
                symbol="A/C#",
                chord=ChordSymbol(
                    original="A/C#",
                    root="A",
                    bass="C#",
                ),
            ),
        ],
    )

    result = HarmonicAnalyzer().analyze_section(section, key="D")

    assert result.timeline == (
        HarmonicTimelineEvent(
            source_line=4,
            source_column=1,
            symbol="D",
            chord=ChordSymbol(original="D", root="D"),
            tonal_center=tonal_center,
            root_interval=0,
            harmonic_degree="I",
        ),
        HarmonicTimelineEvent(
            source_line=4,
            source_column=4,
            symbol="A/C#",
            chord=ChordSymbol(original="A/C#", root="A", bass="C#"),
            tonal_center=tonal_center,
            root_interval=7,
            harmonic_degree="V",
        ),
    )


def test_reports_invalid_key_without_raising():
    section = EngineSection(
        name=SectionType.VERSE,
        events=[
            EngineChord(
                source_line=1,
                source_column=1,
                symbol="C",
                chord=ChordSymbol(original="C", root="C"),
            ),
        ],
    )

    result = HarmonicAnalyzer().analyze_section(section, key="Do maior")

    assert result.tonal_center is None
    assert result.relative_root_intervals == ()
    assert result.harmonic_degrees == ()
    assert result.diagnostics == (
        HarmonyDiagnostic(
            severity="error",
            code="INVALID_TONAL_CENTER",
            message="Invalid tonal center: 'Do maior'",
            section_name=SectionType.VERSE,
        ),
    )


def test_minor_key_uses_minor_harmonic_vocabulary():
    section = EngineSection(
        name=SectionType.VERSE,
        events=[
            EngineChord(
                source_line=1,
                source_column=1,
                symbol="Am",
                chord=ChordSymbol(original="Am", root="A", quality="m"),
            ),
            EngineChord(
                source_line=1,
                source_column=4,
                symbol="F",
                chord=ChordSymbol(original="F", root="F"),
            ),
            EngineChord(
                source_line=1,
                source_column=7,
                symbol="G",
                chord=ChordSymbol(original="G", root="G"),
            ),
            EngineChord(
                source_line=1,
                source_column=10,
                symbol="C#",
                chord=ChordSymbol(
                    original="C#",
                    root="C",
                    accidental="#",
                ),
            ),
        ],
    )

    result = HarmonicAnalyzer().analyze_section(section, key="Am")

    assert result.harmonic_degrees == ("I", "bVI", "bVII", "III")
    assert result.diagnostics == (
        HarmonyDiagnostic(
            severity="warning",
            code="UNEXPECTED_HARMONIC_DEGREE",
            message=(
                "Chord 'C#' maps to unexpected degree 'III' "
                "in A minor."
            ),
            section_name=SectionType.VERSE,
            source_line=1,
            source_column=10,
        ),
    )
