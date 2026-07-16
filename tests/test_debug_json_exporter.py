import json
from pathlib import Path

from harmonygen.engine.engine_result import EngineResult
from harmonygen.engine.models import (
    EngineExportPayload,
    EngineHarmonySummary,
    EngineSong,
    HarmonicTimelineEvent,
    HarmonizerConfig,
    HarmonyVoiceNote,
)
from harmonygen.exporters import DebugJsonExporter
from harmonygen.models.metadata import Metadata
from harmonygen.music import ChordSymbol, TonalCenter


def test_serializes_engine_result_to_debug_dict():
    config = HarmonizerConfig(
        voice_count=1,
        midi_channel=4,
        velocity=70,
    )
    tonal_center = TonalCenter(original="C", root="C")
    timeline = (
        HarmonicTimelineEvent(
            source_line=1,
            source_column=1,
            symbol="C",
            chord=ChordSymbol(original="C", root="C"),
            tonal_center=tonal_center,
            root_interval=0,
            harmonic_degree="I",
            voice_notes=(
                HarmonyVoiceNote(
                    voice_index=1,
                    midi_note=60,
                    velocity=70,
                    channel=4,
                ),
            ),
        ),
    )
    summary = EngineHarmonySummary(
        tonal_center=tonal_center,
        section_count=0,
        chord_count=1,
        timeline_event_count=1,
        timeline=timeline,
    )
    result = EngineResult(
        song=EngineSong(
            metadata=Metadata(title="Song", key="C"),
            harmonizer_config=config,
            harmony_summary=summary,
        ),
        audio=Path("song.mp3"),
        export_payload=EngineExportPayload(
            audio=Path("song.mp3"),
            harmonizer_config=config,
            harmony_summary=summary,
        ),
    )

    data = DebugJsonExporter().to_dict(result)

    assert data["audio"] == "song.mp3"
    assert data["metadata"]["title"] == "Song"
    assert data["harmonizer_config"]["midi_channel"] == 4
    assert data["harmony_summary"]["tonal_center"]["root_name"] == "C"
    assert data["harmony_summary"]["timeline"][0]["voice_notes"] == [
        {
            "voice_index": 1,
            "midi_note": 60,
            "velocity": 70,
            "channel": 4,
        }
    ]
    assert data["export_payload"]["midi_event_count"] == 0


def test_writes_debug_json_file(tmp_path):
    result = EngineResult(
        song=EngineSong(metadata=Metadata(title="Song")),
        audio=Path("song.mp3"),
    )
    output_file = tmp_path / "debug.json"

    path = DebugJsonExporter().export(result, output_file)

    assert path == output_file
    assert json.loads(output_file.read_text(encoding="utf-8"))["metadata"][
        "title"
    ] == "Song"
