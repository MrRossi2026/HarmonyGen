from harmonygen.engine.models import (
    EngineSection,
    HarmonicTimelineEvent,
    HarmonizerConfig,
    HarmonyVoiceNote,
    SectionHarmonyAnalysis,
)
from harmonygen.engine.voice_leading_service import VoiceLeadingService
from harmonygen.music import ChordSymbol
from harmonygen.models.section_type import SectionType


def test_generates_voice_notes_for_timeline_events():
    section = EngineSection(
        name=SectionType.VERSE,
        events=[],
        harmony=SectionHarmonyAnalysis(
            timeline=(
                HarmonicTimelineEvent(
                    source_line=1,
                    source_column=1,
                    symbol="C",
                    chord=ChordSymbol(original="C", root="C"),
                ),
            )
        ),
    )

    VoiceLeadingService().apply(
        [section],
        HarmonizerConfig(
            voice_count=3,
            midi_channel=2,
            base_octave=4,
            velocity=80,
        ),
    )

    assert section.harmony.timeline[0].voice_notes == (
        HarmonyVoiceNote(
            voice_index=1,
            midi_note=60,
            velocity=80,
            channel=2,
        ),
        HarmonyVoiceNote(
            voice_index=2,
            midi_note=64,
            velocity=80,
            channel=2,
        ),
        HarmonyVoiceNote(
            voice_index=3,
            midi_note=67,
            velocity=80,
            channel=2,
        ),
    )


def test_keeps_voice_leading_close_to_previous_notes():
    section = EngineSection(
        name=SectionType.VERSE,
        events=[],
        harmony=SectionHarmonyAnalysis(
            timeline=(
                HarmonicTimelineEvent(
                    source_line=1,
                    source_column=1,
                    symbol="C",
                    chord=ChordSymbol(original="C", root="C"),
                ),
                HarmonicTimelineEvent(
                    source_line=1,
                    source_column=5,
                    symbol="G",
                    chord=ChordSymbol(original="G", root="G"),
                ),
            )
        ),
    )

    VoiceLeadingService().apply(
        [section],
        HarmonizerConfig(voice_count=3),
    )

    first_notes = tuple(
        note.midi_note
        for note in section.harmony.timeline[0].voice_notes
    )
    second_notes = tuple(
        note.midi_note
        for note in section.harmony.timeline[1].voice_notes
    )

    assert first_notes == (60, 64, 67)
    assert second_notes == (55, 59, 62)


def test_does_not_generate_voice_notes_when_disabled():
    section = EngineSection(
        name=SectionType.VERSE,
        events=[],
        harmony=SectionHarmonyAnalysis(
            timeline=(
                HarmonicTimelineEvent(
                    source_line=1,
                    source_column=1,
                    symbol="C",
                    chord=ChordSymbol(original="C", root="C"),
                ),
            )
        ),
    )

    VoiceLeadingService().apply(
        [section],
        HarmonizerConfig(enabled=False),
    )

    assert section.harmony.timeline[0].voice_notes == ()
