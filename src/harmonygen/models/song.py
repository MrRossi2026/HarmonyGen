"""
Modelos de dados do HarmonyGen.

Todo importador (OnSong, ChordPro, TXT...)
deve produzir um objeto Song.
"""

from dataclasses import dataclass, field


@dataclass(slots=True)
class Metadata:
    title: str = ""
    artist: str = ""
    album: str = ""
    key: str = ""
    tempo: int = 0
    capo: int = 0
    time_signature: str = "4/4"


@dataclass(slots=True)
class Song:
    metadata: Metadata = field(default_factory=Metadata)
    lyrics: str = ""