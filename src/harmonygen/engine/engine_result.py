from dataclasses import dataclass
from pathlib import Path

from harmonygen.engine.models import EngineSong


@dataclass(frozen=True, slots=True)
class EngineResult:
    song: EngineSong
    audio: Path