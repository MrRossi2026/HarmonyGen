from pathlib import Path

from harmonygen.engine.models import (
    EngineSection,
    EngineSong,
    HarmonizerConfig,
)
from harmonygen.importers.factory import ImportFactory

from .event_converter import EngineEventConverter
from .engine_result import EngineResult
from .export_payload_builder import ExportPayloadBuilder
from .harmonic_analyzer import HarmonicAnalyzer
from .harmony_summary_builder import HarmonySummaryBuilder
from .voice_leading_service import VoiceLeadingService


class HarmonyEngine:

    def __init__(self) -> None:
        self._event_converter = EngineEventConverter()
        self._harmonic_analyzer = HarmonicAnalyzer()
        self._summary_builder = HarmonySummaryBuilder()
        self._voice_leading_service = VoiceLeadingService()
        self._export_payload_builder = ExportPayloadBuilder()

    def process(
        self,
        audio_file: str,
        chord_file: str,
        harmonizer_config: HarmonizerConfig | None = None,
    ) -> EngineResult:

        config = harmonizer_config or HarmonizerConfig()
        importer = ImportFactory.create(chord_file)
        song = importer.load(chord_file)

        sections = [
            EngineSection(
                name=section.name,
                events=self._event_converter.convert_many(
                    section.events
                ),
            )
            for section in song.sections
        ]

        for section in sections:
            section.harmony = self._harmonic_analyzer.analyze_section(
                section,
                key=song.metadata.key,
            )

        self._voice_leading_service.apply(sections, config)

        harmony_summary = self._summary_builder.build(sections)

        engine_song = EngineSong(
            metadata=song.metadata,
            sections=sections,
            harmonizer_config=config,
            harmony_summary=harmony_summary,
        )
        audio_path = Path(audio_file)

        return EngineResult(
            song=engine_song,
            audio=audio_path,
            export_payload=self._export_payload_builder.build(
                audio=audio_path,
                harmonizer_config=config,
                harmony_summary=harmony_summary,
            ),
        )
