import pytest

from harmonygen.engine.models import HarmonizerConfig


def test_harmonizer_config_defaults():
    config = HarmonizerConfig()

    assert config.enabled is True
    assert config.voice_count == 3
    assert config.midi_channel == 1
    assert config.base_octave == 4
    assert config.velocity == 96
    assert config.preset_name == "default"


@pytest.mark.parametrize(
    "kwargs",
    [
        {"voice_count": 0},
        {"voice_count": 5},
        {"midi_channel": 0},
        {"midi_channel": 17},
        {"base_octave": -1},
        {"base_octave": 9},
        {"velocity": 0},
        {"velocity": 128},
    ],
)
def test_rejects_invalid_harmonizer_config(kwargs):
    with pytest.raises(ValueError):
        HarmonizerConfig(**kwargs)
