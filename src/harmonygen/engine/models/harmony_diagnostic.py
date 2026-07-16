from dataclasses import dataclass

from harmonygen.models.section_type import SectionType


@dataclass(frozen=True, slots=True)
class HarmonyDiagnostic:
    """Aviso ou erro encontrado durante a análise harmônica."""

    severity: str
    code: str
    message: str
    section_name: SectionType | None = None
    source_line: int | None = None
    source_column: int | None = None
