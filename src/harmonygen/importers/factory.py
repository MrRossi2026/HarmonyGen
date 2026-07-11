from pathlib import Path

from harmonygen.importers.onsong_importer import OnSongImporter
from harmonygen.importers.chordpro_importer import ChordProImporter
from harmonygen.importers.text_importer import TextImporter


class ImportFactory:
    """Seleciona automaticamente o importador correto."""

    @staticmethod
    def create(filename: str):

        extension = Path(filename).suffix.lower()

        if extension == ".onsong":
            return OnSongImporter()

        if extension in (".pro", ".cho", ".chopro", ".crd"):
            return ChordProImporter()

        if extension == ".txt":
            return TextImporter()

        raise ValueError(
            f"Formato não suportado: {extension}"
        )