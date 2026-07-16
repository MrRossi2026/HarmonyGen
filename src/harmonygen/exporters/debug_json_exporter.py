import json
from pathlib import Path
from typing import Any

from harmonygen.engine.engine_result import EngineResult
from harmonygen.engine.models import (
    EngineChord,
    EngineLyric,
    EngineMidiEvent,
    HarmonicTimelineEvent,
    HarmonyDiagnostic,
    HarmonizerConfig,
    HarmonyVoiceNote,
)
from harmonygen.music import ChordSymbol, TonalCenter


class DebugJsonExporter:
    """Serializa o resultado da Engine para inspeção humana e testes."""

    def export(
        self,
        result: EngineResult,
        output_file: str | Path,
    ) -> Path:

        path = Path(output_file)
        path.write_text(
            self.dumps(result),
            encoding="utf-8",
        )
        return path

    def dumps(
        self,
        result: EngineResult,
    ) -> str:

        return json.dumps(
            self.to_dict(result),
            ensure_ascii=False,
            indent=2,
            sort_keys=True,
        )

    def to_dict(
        self,
        result: EngineResult,
    ) -> dict[str, Any]:

        return {
            "audio": str(result.audio),
            "metadata": self._metadata_to_dict(result.song.metadata),
            "harmonizer_config": self._config_to_dict(
                result.song.harmonizer_config
            ),
            "harmony_summary": {
                "tonal_center": self._tonal_center_to_dict(
                    result.song.harmony_summary.tonal_center
                ),
                "section_count": result.song.harmony_summary.section_count,
                "chord_count": result.song.harmony_summary.chord_count,
                "timeline_event_count": (
                    result.song.harmony_summary.timeline_event_count
                ),
                "has_diagnostics": (
                    result.song.harmony_summary.has_diagnostics
                ),
                "warning_count": result.song.harmony_summary.warning_count,
                "error_count": result.song.harmony_summary.error_count,
                "has_errors": result.song.harmony_summary.has_errors,
                "diagnostics": [
                    self._diagnostic_to_dict(diagnostic)
                    for diagnostic in result.song.harmony_summary.diagnostics
                ],
                "timeline": [
                    self._timeline_event_to_dict(event)
                    for event in result.song.harmony_summary.timeline
                ],
            },
            "sections": [
                {
                    "name": section.name.value,
                    "events": [
                        self._engine_event_to_dict(event)
                        for event in section.events
                    ],
                    "harmony": {
                        "chord_count": section.harmony.chord_count,
                        "tonal_center": self._tonal_center_to_dict(
                            section.harmony.tonal_center
                        ),
                        "root_pitch_classes": list(
                            section.harmony.root_pitch_classes
                        ),
                        "bass_pitch_classes": list(
                            section.harmony.bass_pitch_classes
                        ),
                        "unique_root_pitch_classes": list(
                            section.harmony.unique_root_pitch_classes
                        ),
                        "relative_root_intervals": list(
                            section.harmony.relative_root_intervals
                        ),
                        "harmonic_degrees": list(
                            section.harmony.harmonic_degrees
                        ),
                        "diagnostics": [
                            self._diagnostic_to_dict(diagnostic)
                            for diagnostic in section.harmony.diagnostics
                        ],
                        "timeline": [
                            self._timeline_event_to_dict(event)
                            for event in section.harmony.timeline
                        ],
                    },
                }
                for section in result.song.sections
            ],
            "export_payload": (
                {
                    "audio": str(result.export_payload.audio),
                    "midi_event_count": (
                        result.export_payload.midi_event_count
                    ),
                    "midi_events": [
                        self._midi_event_to_dict(event)
                        for event in result.export_payload.midi_events
                    ],
                }
                if result.export_payload is not None
                else None
            ),
        }

    def _metadata_to_dict(self, metadata) -> dict[str, Any]:
        return {
            "title": metadata.title,
            "artist": metadata.artist,
            "album": metadata.album,
            "key": metadata.key,
            "tempo": metadata.tempo,
            "capo": metadata.capo,
            "time_signature": metadata.time_signature,
        }

    def _engine_event_to_dict(self, event) -> dict[str, Any]:
        if isinstance(event, EngineChord):
            return {
                "type": "chord",
                "source_line": event.source_line,
                "source_column": event.source_column,
                "symbol": event.symbol,
                "chord": self._chord_to_dict(event.chord),
            }

        if isinstance(event, EngineLyric):
            return {
                "type": "lyric",
                "source_line": event.source_line,
                "source_column": event.source_column,
                "text": event.text,
            }

        raise TypeError(f"Unsupported engine event: {type(event).__name__}")

    def _timeline_event_to_dict(
        self,
        event: HarmonicTimelineEvent,
    ) -> dict[str, Any]:

        return {
            "source_line": event.source_line,
            "source_column": event.source_column,
            "symbol": event.symbol,
            "chord": self._chord_to_dict(event.chord),
            "tonal_center": self._tonal_center_to_dict(event.tonal_center),
            "root_interval": event.root_interval,
            "harmonic_degree": event.harmonic_degree,
            "voice_notes": [
                self._voice_note_to_dict(note)
                for note in event.voice_notes
            ],
        }

    def _voice_note_to_dict(
        self,
        note: HarmonyVoiceNote,
    ) -> dict[str, Any]:

        return {
            "voice_index": note.voice_index,
            "midi_note": note.midi_note,
            "velocity": note.velocity,
            "channel": note.channel,
        }

    def _midi_event_to_dict(
        self,
        event: EngineMidiEvent,
    ) -> dict[str, Any]:

        return {
            "event_type": event.event_type,
            "channel": event.channel,
            "note": event.note,
            "velocity": event.velocity,
            "source_line": event.source_line,
            "source_column": event.source_column,
            "symbol": event.symbol,
            "voice_index": event.voice_index,
        }

    def _diagnostic_to_dict(
        self,
        diagnostic: HarmonyDiagnostic,
    ) -> dict[str, Any]:

        return {
            "severity": diagnostic.severity,
            "code": diagnostic.code,
            "message": diagnostic.message,
            "section_name": (
                diagnostic.section_name.value
                if diagnostic.section_name is not None
                else None
            ),
            "source_line": diagnostic.source_line,
            "source_column": diagnostic.source_column,
        }

    def _chord_to_dict(
        self,
        chord: ChordSymbol,
    ) -> dict[str, Any]:

        return {
            "original": chord.original,
            "root": chord.root,
            "accidental": chord.accidental,
            "root_name": chord.root_name,
            "quality": chord.quality,
            "extension": chord.extension,
            "alterations": list(chord.alterations),
            "bass": chord.bass,
            "root_pitch_class": chord.root_pitch_class,
            "bass_pitch_class": chord.bass_pitch_class,
        }

    def _config_to_dict(
        self,
        config: HarmonizerConfig,
    ) -> dict[str, Any]:

        return {
            "enabled": config.enabled,
            "voice_count": config.voice_count,
            "midi_channel": config.midi_channel,
            "base_octave": config.base_octave,
            "velocity": config.velocity,
            "preset_name": config.preset_name,
        }

    def _tonal_center_to_dict(
        self,
        tonal_center: TonalCenter | None,
    ) -> dict[str, Any] | None:

        if tonal_center is None:
            return None

        return {
            "original": tonal_center.original,
            "root": tonal_center.root,
            "accidental": tonal_center.accidental,
            "root_name": tonal_center.root_name,
            "mode": tonal_center.mode,
            "pitch_class": tonal_center.pitch_class,
        }
