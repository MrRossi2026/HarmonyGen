from pathlib import Path

from harmonygen.engine.models import EngineSection, EngineSong
from harmonygen.importers.factory import ImportFactory

from .event_converter import EngineEventConverter
from .engine_result import EngineResult


class HarmonyEngine:

    def __init__(self) -> None:
        self._event_converter = EngineEventConverter()

    def process(
        self,
        audio_file: str,
        chord_file: str,
    ) -> EngineResult:

        importer = ImportFactory.create(chord_file)
        song = importer.load(chord_file)

        engine_song = EngineSong(
            metadata=song.metadata,
            sections=[
                EngineSection(
                    name=section.name,
                    events=self._event_converter.convert_many(
                        section.events
                    ),
                )
                for section in song.sections
            ],
        )

        return EngineResult(
            song=engine_song,
            audio=Path(audio_file),
        )
