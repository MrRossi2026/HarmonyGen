from dataclasses import dataclass


@dataclass
class Song:
    title: str = ""
    artist: str = ""
    key: str = ""
    tempo: int = 0
    midi: str = ""
    lyrics: str = ""