from dataclasses import dataclass

from .pitch_class import pitch_class_for


@dataclass(frozen=True, slots=True)
class TonalCenter:
    """Centro tonal declarado ou inferido para análise harmônica."""

    original: str
    root: str
    accidental: str | None = None
    mode: str = "major"

    @property
    def root_name(self) -> str:
        return f"{self.root}{self.accidental or ''}"

    @property
    def pitch_class(self) -> int:
        return pitch_class_for(self.root, self.accidental)
