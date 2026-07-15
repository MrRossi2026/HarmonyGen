_NATURAL_PITCH_CLASSES = {
    "C": 0,
    "D": 2,
    "E": 4,
    "F": 5,
    "G": 7,
    "A": 9,
    "B": 11,
}


def pitch_class_for(
    root: str,
    accidental: str | None = None,
) -> int:
    value = _NATURAL_PITCH_CLASSES[root]

    if accidental == "#":
        value += 1
    elif accidental == "b":
        value -= 1

    return value % 12


def pitch_class_for_note(note: str) -> int:
    root = note[0]
    accidental = note[1:] or None

    return pitch_class_for(root, accidental)
