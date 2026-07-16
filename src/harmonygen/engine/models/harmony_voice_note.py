from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class HarmonyVoiceNote:
    """Nota MIDI gerada para uma voz de harmonizer."""

    voice_index: int
    midi_note: int
    velocity: int
    channel: int
