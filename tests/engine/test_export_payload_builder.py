from pathlib import Path

from harmonygen.engine.export_payload_builder import ExportPayloadBuilder
from harmonygen.engine.models import (
    EngineHarmonySummary,
    EngineMidiEvent,
    HarmonicTimelineEvent,
    HarmonizerConfig,
    HarmonyVoiceNote,
)
from harmonygen.music import ChordSymbol


def test_builds_export_payload_with_midi_events():
    config = HarmonizerConfig(
        voice_count=2,
        midi_channel=3,
        velocity=72,
    )
    summary = EngineHarmonySummary(
        timeline=(
            HarmonicTimelineEvent(
                source_line=4,
                source_column=2,
                symbol="C",
                chord=ChordSymbol(original="C", root="C"),
                voice_notes=(
                    HarmonyVoiceNote(
                        voice_index=1,
                        midi_note=60,
                        velocity=72,
                        channel=3,
                    ),
                    HarmonyVoiceNote(
                        voice_index=2,
                        midi_note=64,
                        velocity=72,
                        channel=3,
                    ),
                ),
            ),
        )
    )

    result = ExportPayloadBuilder().build(
        audio=Path("audio.mp3"),
        harmonizer_config=config,
        harmony_summary=summary,
    )

    assert result.audio == Path("audio.mp3")
    assert result.harmonizer_config == config
    assert result.harmony_summary is summary
    assert result.midi_event_count == 2
    assert result.midi_events == (
        EngineMidiEvent(
            event_type="note_on",
            channel=3,
            note=60,
            velocity=72,
            source_line=4,
            source_column=2,
            symbol="C",
            voice_index=1,
        ),
        EngineMidiEvent(
            event_type="note_on",
            channel=3,
            note=64,
            velocity=72,
            source_line=4,
            source_column=2,
            symbol="C",
            voice_index=2,
        ),
    )
