from enum import StrEnum


class SectionType(StrEnum):
    ROOT = "Song"
    INTRO = "Intro"
    VERSE = "Verse"
    PRE_CHORUS = "Pre-Chorus"
    CHORUS = "Chorus"
    BRIDGE = "Bridge"
    SOLO = "Solo"
    OUTRO = "Outro"
    TAG = "Tag"
    ENDING = "Ending"