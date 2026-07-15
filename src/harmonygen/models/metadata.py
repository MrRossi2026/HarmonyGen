"""
Metadados de uma música.
"""

from dataclasses import dataclass


@dataclass(slots=True)
class Metadata:
    """Metadados de uma música."""

    title: str = ""
    artist: str = ""
    album: str = ""
    key: str = ""
    tempo: int = 0
    capo: int = 0
    time_signature: str = "4/4"