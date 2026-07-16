from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class HarmonizerConfig:
    """Configuração inicial para geração de vozes de harmonizer."""

    enabled: bool = True
    voice_count: int = 3
    midi_channel: int = 1
    base_octave: int = 4
    velocity: int = 96
    preset_name: str = "default"

    def __post_init__(self) -> None:
        if self.voice_count < 1:
            raise ValueError("voice_count must be at least 1")

        if self.voice_count > 4:
            raise ValueError("voice_count must be at most 4")

        if self.midi_channel < 1 or self.midi_channel > 16:
            raise ValueError("midi_channel must be between 1 and 16")

        if self.base_octave < 0 or self.base_octave > 8:
            raise ValueError("base_octave must be between 0 and 8")

        if self.velocity < 1 or self.velocity > 127:
            raise ValueError("velocity must be between 1 and 127")
