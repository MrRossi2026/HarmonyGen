from pathlib import Path

from harmonygen.parser.models import Song


class OnSongParser:

    HEADER_MAP = {
        "Title": "title",
        "Artist": "artist",
        "Key": "key",
        "Tempo": "tempo",
        "MIDI": "midi",
    }

    def parse(self, filename: str | Path) -> Song:

        song = Song()

        lyrics = []

        with open(filename, "r", encoding="utf-8") as file:

            in_header = True

            for raw_line in file:

                line = raw_line.rstrip()

                if in_header:

                    if line == "":
                        in_header = False
                        continue

                    if ":" in line:

                        key, value = line.split(":", 1)

                        key = key.strip()
                        value = value.strip()

                        if key in self.HEADER_MAP:

                            field = self.HEADER_MAP[key]

                            if field == "tempo":

                                try:
                                    value = int(value)
                                except ValueError:
                                    value = 0

                            setattr(song, field, value)

                        continue

                lyrics.append(line)

        song.lyrics = "\n".join(lyrics)

        return song