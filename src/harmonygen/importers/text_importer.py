from harmonygen.importers.base import BaseImporter
from harmonygen.models import Song


class TextImporter(BaseImporter):

    def load(self, filename: str) -> Song:
        return Song()