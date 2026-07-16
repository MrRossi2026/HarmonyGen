from harmonygen.engine.harmony_summary_builder import HarmonySummaryBuilder
from harmonygen.engine.models import (
    EngineSection,
    HarmonyDiagnostic,
    HarmonicTimelineEvent,
    SectionHarmonyAnalysis,
)
from harmonygen.music import ChordSymbol, TonalCenter
from harmonygen.models.section_type import SectionType


def test_builds_song_harmony_summary_from_sections():
    tonal_center = TonalCenter(original="C", root="C")
    first_event = HarmonicTimelineEvent(
        source_line=1,
        source_column=1,
        symbol="C",
        chord=ChordSymbol(original="C", root="C"),
        tonal_center=tonal_center,
        root_interval=0,
        harmonic_degree="I",
    )
    second_event = HarmonicTimelineEvent(
        source_line=2,
        source_column=1,
        symbol="G",
        chord=ChordSymbol(original="G", root="G"),
        tonal_center=tonal_center,
        root_interval=7,
        harmonic_degree="V",
    )
    diagnostic = HarmonyDiagnostic(
        severity="warning",
        code="SECTION_WITHOUT_CHORDS",
        message="Section 'Bridge' has no chords.",
        section_name=SectionType.BRIDGE,
    )
    sections = [
        EngineSection(
            name=SectionType.VERSE,
            events=[],
            harmony=SectionHarmonyAnalysis(
                chords=(
                    ChordSymbol(original="C", root="C"),
                    ChordSymbol(original="G", root="G"),
                ),
                tonal_center=tonal_center,
                timeline=(first_event, second_event),
            ),
        ),
        EngineSection(
            name=SectionType.BRIDGE,
            events=[],
            harmony=SectionHarmonyAnalysis(
                diagnostics=(diagnostic,),
            ),
        ),
    ]

    result = HarmonySummaryBuilder().build(sections)

    assert result.tonal_center == tonal_center
    assert result.section_count == 2
    assert result.chord_count == 2
    assert result.timeline_event_count == 2
    assert result.timeline == (first_event, second_event)
    assert result.diagnostics == (diagnostic,)
    assert result.has_diagnostics is True
    assert result.warning_count == 1
    assert result.error_count == 0
    assert result.has_errors is False


def test_builds_empty_summary():
    result = HarmonySummaryBuilder().build([])

    assert result.section_count == 0
    assert result.chord_count == 0
    assert result.timeline_event_count == 0
    assert result.timeline == ()
    assert result.diagnostics == ()
    assert result.has_diagnostics is False
