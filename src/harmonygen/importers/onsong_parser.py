from harmonygen.events import TextEvent
from harmonygen.models import Song
from harmonygen.parser import Tokenizer


class OnSongParser:
    """
    Parser de arquivos OnSong.

    Fluxo:

    Texto
        ↓
    Tokenizer
        ↓
    Lista de Line
        ↓
    Parser
        ↓
    Song
    """

    def __init__(self):
        self.tokenizer = Tokenizer()

    def parse(self, text: str) -> Song:

        song = Song()

        lines = self.tokenizer.tokenize(text)

        state = "header"
        header_lines = 0

        for line in lines:

            value = line.text.strip()

            if not value:
                continue

            # ---------- HEADER ----------

            if state == "header":

                if value.startswith("Key:"):
                    song.metadata.key = value[4:].strip()
                    continue

                if value.startswith("Tempo:"):
                    try:
                        song.metadata.tempo = int(
                            value[6:].strip()
                        )
                    except ValueError:
                        pass
                    continue

                if value.startswith("Capo:"):
                    try:
                        song.metadata.capo = int(
                            value[6:].strip()
                        )
                    except ValueError:
                        pass
                    continue

                if ":" in value:
                    continue

                if header_lines == 0:
                    song.metadata.title = value
                    header_lines += 1
                    continue

                if header_lines == 1:
                    song.metadata.artist = value
                    header_lines += 1
                    continue

                state = "body"

            # ---------- BODY ----------

            song.events.append(
                TextEvent(
                    source_line=line.number,
                    source_column=0,
                    text=value,
                )
            )

        return song