from abc import ABC, abstractmethod

from harmonygen.models import Song


class BaseImporter(ABC):
    """Classe base para todos os importadores."""

    @abstractmethod
    def load(self, filename: str) -> Song:
        """Lê um arquivo e retorna um objeto Song."""
        raise NotImplementedError