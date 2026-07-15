from harmonygen.importers.base import BaseImporter
from harmonygen.models import Song


class ChordProImporter(BaseImporter):

    def load(self, filename: str) -> Song:
        return Song()