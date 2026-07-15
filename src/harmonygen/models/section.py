"""
Modelo de uma seção da música.

Uma seção representa um trecho lógico da música
(Verse, Chorus, Bridge, Intro, etc.).

Inicialmente ela apenas encapsula uma sequência de eventos.
No futuro poderá conter informações adicionais como tipo,
repetições, marcações e propriedades específicas.
"""

from dataclasses import dataclass, field

from harmonygen.events import BaseEvent

from .section_type import SectionType


@dataclass(slots=True)
class Section:
    """Representa uma seção da música."""

    name: SectionType = SectionType.ROOT
    events: list[BaseEvent] = field(default_factory=list)