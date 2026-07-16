from dataclasses import replace

from harmonygen.engine.models import (
    EngineSection,
    HarmonicTimelineEvent,
    HarmonizerConfig,
    HarmonyVoiceNote,
)
from harmonygen.music import ChordSymbol


class VoiceLeadingService:
    """Gera vozes MIDI iniciais com movimento melódico simples."""

    _QUALITY_INTERVALS = {
        "m": (0, 3, 7),
        "min": (0, 3, 7),
        "dim": (0, 3, 6),
        "aug": (0, 4, 8),
        "sus": (0, 5, 7),
    }
    _DEFAULT_INTERVALS = (0, 4, 7)

    def apply(
        self,
        sections: list[EngineSection],
        config: HarmonizerConfig,
    ) -> None:

        if not config.enabled:
            return

        previous_notes: tuple[int, ...] = ()

        for section in sections:
            voiced_events: list[HarmonicTimelineEvent] = []

            for event in section.harmony.timeline:
                notes = self._voice_notes_for(
                    event.chord,
                    config,
                    previous_notes,
                )
                previous_notes = tuple(note.midi_note for note in notes)
                voiced_events.append(
                    replace(
                        event,
                        voice_notes=notes,
                    )
                )

            section.harmony = replace(
                section.harmony,
                timeline=tuple(voiced_events),
            )

    def _voice_notes_for(
        self,
        chord: ChordSymbol,
        config: HarmonizerConfig,
        previous_notes: tuple[int, ...],
    ) -> tuple[HarmonyVoiceNote, ...]:

        pitch_classes = self._pitch_classes_for(chord, config.voice_count)
        base_note = (config.base_octave + 1) * 12
        midi_notes: list[int] = []

        for index, pitch_class in enumerate(pitch_classes):
            previous_note = (
                previous_notes[index]
                if index < len(previous_notes)
                else None
            )
            midi_notes.append(
                self._closest_note(
                    pitch_class,
                    base_note + (index * 4),
                    previous_note,
                )
            )

        return tuple(
            HarmonyVoiceNote(
                voice_index=index + 1,
                midi_note=midi_note,
                velocity=config.velocity,
                channel=config.midi_channel,
            )
            for index, midi_note in enumerate(midi_notes)
        )

    def _pitch_classes_for(
        self,
        chord: ChordSymbol,
        voice_count: int,
    ) -> tuple[int, ...]:

        intervals = self._QUALITY_INTERVALS.get(
            chord.quality or "",
            self._DEFAULT_INTERVALS,
        )
        pitch_classes = tuple(
            (chord.root_pitch_class + interval) % 12
            for interval in intervals
        )

        while len(pitch_classes) < voice_count:
            pitch_classes = (*pitch_classes, pitch_classes[0])

        return pitch_classes[:voice_count]

    def _closest_note(
        self,
        pitch_class: int,
        fallback: int,
        previous_note: int | None,
    ) -> int:

        reference = fallback if previous_note is None else previous_note
        candidates = tuple(
            pitch_class + (octave * 12)
            for octave in range(2, 8)
        )

        return min(
            candidates,
            key=lambda candidate: (
                abs(candidate - reference),
                candidate,
            ),
        )
