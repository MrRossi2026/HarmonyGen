import pytest

from harmonygen.importers.factory import ImportFactory
from harmonygen.importers.onsong_importer import OnSongImporter
from harmonygen.importers.chordpro_importer import ChordProImporter
from harmonygen.importers.text_importer import TextImporter


def test_onsong():

    assert isinstance(
        ImportFactory.create("song.onsong"),
        OnSongImporter
    )


def test_chordpro():

    assert isinstance(
        ImportFactory.create("song.pro"),
        ChordProImporter
    )


def test_txt():

    assert isinstance(
        ImportFactory.create("song.txt"),
        TextImporter
    )


def test_invalid_extension():

    with pytest.raises(ValueError):

        ImportFactory.create("song.pdf")