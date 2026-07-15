from dataclasses import dataclass, field

from .pitch_class import pitch_class_for, pitch_class_for_note


@dataclass(frozen=True, slots=True)
class ChordSymbol:
    """Representa um acorde analisado a partir de texto."""

    original: str
    root: str
    accidental: str | None = None
    quality: str | None = None
    extension: str | None = None
    alterations: tuple[str, ...] = field(default_factory=tuple)
    bass: str | None = None

    @property
    def root_name(self) -> str:
        return f"{self.root}{self.accidental or ''}"

    @property
    def root_pitch_class(self) -> int:
        return pitch_class_for(self.root, self.accidental)

    @property
    def bass_pitch_class(self) -> int | None:
        if self.bass is None:
            return None

        return pitch_class_for_note(self.bass)
