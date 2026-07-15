import re


class ChordGrammar:
    _CHORD_RE = re.compile(
        r"""
        ^
        [A-G]                  # root
        [#b]?                  # accidental

        (?:maj|min|m|dim|aug|sus|add)?   # quality

        (?:2|4|5|6|7|9|11|13)?           # extension

        (?:[#b](?:5|9|11|13))*           # alterations

        (?:/[A-G][#b]?)?                 # slash chord

        $
        """,
        re.VERBOSE,
    )

    @classmethod
    def is_chord(cls, text: str) -> bool:
        return bool(cls._CHORD_RE.fullmatch(text.strip()))

    @classmethod
    def is_chord_line(cls, text: str) -> bool:
        tokens = text.split()

        if not tokens:
            return False

        return all(cls.is_chord(token) for token in tokens)