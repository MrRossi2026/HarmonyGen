from pathlib import Path

from harmonygen.importers.onsong_importer import OnSongImporter
from harmonygen.importers.chordpro_importer import ChordProImporter
from harmonygen.importers.text_importer import TextImporter


class ImportFactory:

    @staticmethod
    def create(filename: str | Path):

        ext = Path(filename).suffix.lower()

        if ext == ".onsong":
            return OnSongImporter()

        if ext in [".pro", ".cho", ".chopro", ".crd"]:
            return ChordProImporter()

        if ext == ".txt":
            return TextImporter()

        raise ValueError(f"Formato não suportado: {ext}")