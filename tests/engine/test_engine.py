from pathlib import Path

from harmonygen.engine.engine import HarmonyEngine
from harmonygen.engine.engine_result import EngineResult
from harmonygen.engine.models import EngineChord, EngineSong
from harmonygen.events import ChordEvent
from harmonygen.music import ChordSymbol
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
