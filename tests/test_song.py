from harmonygen.models import Song


def test_create_song():

    song = Song()

    assert song.metadata.title == ""
    assert song.metadata.artist == ""
    assert song.lyrics == ""