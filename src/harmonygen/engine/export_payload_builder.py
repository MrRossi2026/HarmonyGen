from pathlib import Path

from harmonygen.engine.models import (
    EngineExportPayload,
    EngineHarmonySummary,
    EngineMidiEvent,
    HarmonizerConfig,
)


class ExportPayloadBuilder:
    """Monta o contrato consumido por exportadores."""

    def build(
        self,
        audio: Path,
        harmonizer_config: HarmonizerConfig,
        harmony_summary: EngineHarmonySummary,
    ) -> EngineExportPayload:

        midi_events: list[EngineMidiEvent] = []

        for timeline_event in harmony_summary.timeline:
            for voice_note in timeline_event.voice_notes:
                midi_events.append(
                    EngineMidiEvent(
                        event_type="note_on",
                        channel=voice_note.channel,
                        note=voice_note.midi_note,
                        velocity=voice_note.velocity,
                        source_line=timeline_event.source_line,
                        source_column=timeline_event.source_column,
                        symbol=timeline_event.symbol,
                        voice_index=voice_note.voice_index,
                    )
                )

        return EngineExportPayload(
            audio=audio,
            harmonizer_config=harmonizer_config,
            harmony_summary=harmony_summary,
            midi_events=tuple(midi_events),
        )
