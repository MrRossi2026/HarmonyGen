from harmonygen.builders.metadata_updater import MetadataUpdater
from harmonygen.models import Song


def test_update_sets_metadata_value() -> None:
    song = Song()

    MetadataUpdater.update(song, "title", "Amazing Grace")

    assert song.metadata.title == "Amazing Grace"


def test_update_accepts_none_value() -> None:
    song = Song()
    song.metadata.title = "Old Title"

    MetadataUpdater.update(song, "title", None)

    assert song.metadata.title is None


def test_update_ignores_unknown_directive() -> None:
    song = Song()

    MetadataUpdater.update(song, "unknown", "value")

    assert not hasattr(song.metadata, "unknown")


def test_update_ignores_non_metadata_attribute() -> None:
    song = Song()

    MetadataUpdater.update(song, "__dict__", "value")

    assert getattr(song.metadata, "__dict__", None) is None