from harmonygen.importers.base import BaseImporter
from harmonygen.importers.onsong_parser import OnSongParser
from harmonygen.models import Song


class OnSongImporter(BaseImporter):

    def __init__(self):
        self.parser = OnSongParser()

    def load(self, filename: str) -> Song:

        with open(filename, "r", encoding="utf-8") as f:
            text = f.read()

        return self.parser.parse(text)