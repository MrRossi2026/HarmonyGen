from pathlib import Path

from harmonygen.engine.engine import HarmonyEngine
from harmonygen.engine.engine_result import EngineResult
from harmonygen.engine.models import (
    EngineChord,
    EngineMidiEvent,
    EngineSong,
    HarmonicTimelineEvent,
    HarmonizerConfig,
    HarmonyVoiceNote,
    SectionHarmonyAnalysis,
)
from harmonygen.events import ChordEvent
from harmonygen.music import ChordSymbol, TonalCenter
from harmonygen.models import Song
from harmonygen.models.section import Section
from harmonygen.models.section_type import SectionType


class DummyImporter:

    def __init__(self, song):
        self.song = song
        self.loaded = None

    def load(self, filename):
        self.loaded = filename
        return self.song


def test_process_returns_engine_result(monkeypatch):
    song = Song()
    importer = DummyImporter(song)

    monkeypatch.setattr(
        "harmonygen.engine.engine.ImportFactory.create",
        lambda _: importer,
    )

    result = HarmonyEngine().process(
        "audio.mp3",
        "song.onsong",
    )

    assert isinstance(result, EngineResult)
    assert isinstance(result.song, EngineSong)
    assert result.song.metadata is song.metadata
    assert result.song.sections == []
    assert result.song.sections == []
    assert result.audio == Path("audio.mp3")
    assert result.export_payload is not None
    assert result.export_payload.audio == Path("audio.mp3")
    assert importer.loaded == "song.onsong"


def test_process_uses_import_factory(monkeypatch):
    called = {}

    importer = DummyImporter(Song())

    def fake_create(filename):
        called["filename"] = filename
        return importer

    monkeypatch.setattr(
        "harmonygen.engine.engine.ImportFactory.create",
        fake_create,
    )

    HarmonyEngine().process(
        "audio.mp3",
        "music.pro",
    )

    assert called["filename"] == "music.pro"


def test_process_converts_section_events(monkeypatch):
    song = Song()
    song.sections.append(
        Section(
            name=SectionType.VERSE,
            events=[
                ChordEvent(
                    source_line=3,
                    source_column=1,
                    symbol="C",
                ),
                ChordEvent(
                    source_line=3,
                    source_column=3,
                    symbol="G",
                )
            ],
        )
    )
    importer = DummyImporter(song)

    monkeypatch.setattr(
        "harmonygen.engine.engine.ImportFactory.create",
        lambda _: importer,
    )

    result = HarmonyEngine().process(
        "audio.mp3",
        "song.onsong",
    )

    assert result.song.sections[0].events == [
        EngineChord(
            source_line=3,
            source_column=1,
            symbol="C",
            chord=ChordSymbol(original="C", root="C"),
        ),
        EngineChord(
            source_line=3,
            source_column=3,
            symbol="G",
            chord=ChordSymbol(original="G", root="G"),
        ),
    ]


def test_process_analyzes_section_harmony(monkeypatch):
    song = Song()
    song.metadata.key = "C"
    song.sections.append(
        Section(
            name=SectionType.VERSE,
            events=[
                ChordEvent(
                    source_line=3,
                    source_column=1,
                    symbol="C",
                ),
                ChordEvent(
                    source_line=3,
                    source_column=3,
                    symbol="G/B",
                ),
            ],
        )
    )
    importer = DummyImporter(song)

    monkeypatch.setattr(
        "harmonygen.engine.engine.ImportFactory.create",
        lambda _: importer,
    )

    result = HarmonyEngine().process(
        "audio.mp3",
        "song.onsong",
    )

    assert result.song.sections[0].harmony == SectionHarmonyAnalysis(
        chords=(
            ChordSymbol(original="C", root="C"),
            ChordSymbol(original="G/B", root="G", bass="B"),
        ),
        tonal_center=TonalCenter(original="C", root="C"),
        root_pitch_classes=(0, 7),
        bass_pitch_classes=(None, 11),
        unique_root_pitch_classes=(0, 7),
        relative_root_intervals=(0, 7),
        harmonic_degrees=("I", "V"),
        timeline=(
            HarmonicTimelineEvent(
                source_line=3,
                source_column=1,
                symbol="C",
                chord=ChordSymbol(original="C", root="C"),
                tonal_center=TonalCenter(original="C", root="C"),
                root_interval=0,
                harmonic_degree="I",
                voice_notes=(
                    HarmonyVoiceNote(
                        voice_index=1,
                        midi_note=60,
                        velocity=96,
                        channel=1,
                    ),
                    HarmonyVoiceNote(
                        voice_index=2,
                        midi_note=64,
                        velocity=96,
                        channel=1,
                    ),
                    HarmonyVoiceNote(
                        voice_index=3,
                        midi_note=67,
                        velocity=96,
                        channel=1,
                    ),
                ),
            ),
            HarmonicTimelineEvent(
                source_line=3,
                source_column=3,
                symbol="G/B",
                chord=ChordSymbol(original="G/B", root="G", bass="B"),
                tonal_center=TonalCenter(original="C", root="C"),
                root_interval=7,
                harmonic_degree="V",
                voice_notes=(
                    HarmonyVoiceNote(
                        voice_index=1,
                        midi_note=55,
                        velocity=96,
                        channel=1,
                    ),
                    HarmonyVoiceNote(
                        voice_index=2,
                        midi_note=59,
                        velocity=96,
                        channel=1,
                    ),
                    HarmonyVoiceNote(
                        voice_index=3,
                        midi_note=62,
                        velocity=96,
                        channel=1,
                    ),
                ),
            ),
        ),
    )
    assert result.song.harmonizer_config == HarmonizerConfig()
    assert result.song.harmony_summary.tonal_center == TonalCenter(
        original="C",
        root="C",
    )
    assert result.song.harmony_summary.section_count == 1
    assert result.song.harmony_summary.chord_count == 2
    assert result.song.harmony_summary.timeline_event_count == 2
    assert result.song.harmony_summary.diagnostics == ()
    assert result.song.harmony_summary.timeline == (
        HarmonicTimelineEvent(
            source_line=3,
            source_column=1,
            symbol="C",
            chord=ChordSymbol(original="C", root="C"),
            tonal_center=TonalCenter(original="C", root="C"),
            root_interval=0,
            harmonic_degree="I",
            voice_notes=(
                HarmonyVoiceNote(
                    voice_index=1,
                    midi_note=60,
                    velocity=96,
                    channel=1,
                ),
                HarmonyVoiceNote(
                    voice_index=2,
                    midi_note=64,
                    velocity=96,
                    channel=1,
                ),
                HarmonyVoiceNote(
                    voice_index=3,
                    midi_note=67,
                    velocity=96,
                    channel=1,
                ),
            ),
        ),
        HarmonicTimelineEvent(
            source_line=3,
            source_column=3,
            symbol="G/B",
            chord=ChordSymbol(original="G/B", root="G", bass="B"),
            tonal_center=TonalCenter(original="C", root="C"),
            root_interval=7,
            harmonic_degree="V",
            voice_notes=(
                HarmonyVoiceNote(
                    voice_index=1,
                    midi_note=55,
                    velocity=96,
                    channel=1,
                ),
                HarmonyVoiceNote(
                    voice_index=2,
                    midi_note=59,
                    velocity=96,
                    channel=1,
                ),
                HarmonyVoiceNote(
                    voice_index=3,
                    midi_note=62,
                    velocity=96,
                    channel=1,
                ),
            ),
        ),
    )
    assert result.export_payload is not None
    assert result.export_payload.midi_event_count == 6
    assert result.export_payload.midi_events[:2] == (
        EngineMidiEvent(
            event_type="note_on",
            channel=1,
            note=60,
            velocity=96,
            source_line=3,
            source_column=1,
            symbol="C",
            voice_index=1,
        ),
        EngineMidiEvent(
            event_type="note_on",
            channel=1,
            note=64,
            velocity=96,
            source_line=3,
            source_column=1,
            symbol="C",
            voice_index=2,
        ),
    )


def test_process_accepts_harmonizer_config(monkeypatch):
    song = Song()
    song.metadata.key = "C"
    song.sections.append(
        Section(
            name=SectionType.VERSE,
            events=[
                ChordEvent(
                    source_line=1,
                    source_column=1,
                    symbol="C",
                ),
            ],
        )
    )
    importer = DummyImporter(song)

    monkeypatch.setattr(
        "harmonygen.engine.engine.ImportFactory.create",
        lambda _: importer,
    )

    result = HarmonyEngine().process(
        "audio.mp3",
        "song.onsong",
        harmonizer_config=HarmonizerConfig(
            voice_count=2,
            midi_channel=5,
            velocity=77,
        ),
    )

    assert result.song.harmonizer_config.voice_count == 2
    assert result.song.harmony_summary.timeline[0].voice_notes == (
        HarmonyVoiceNote(
            voice_index=1,
            midi_note=60,
            velocity=77,
            channel=5,
        ),
        HarmonyVoiceNote(
            voice_index=2,
            midi_note=64,
            velocity=77,
            channel=5,
        ),
    )
