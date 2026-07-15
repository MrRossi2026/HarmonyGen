from pathlib import Path


class FileDetector:

    AUDIO_EXTENSIONS = {
        ".mp3",
        ".wav",
        ".m4a",
        ".flac",
        ".aiff",
        ".aac",
        ".ogg",
    }

    CHORD_EXTENSIONS = {
        ".onsong",
        ".pro",
        ".cho",
        ".chopro",
        ".crd",
        ".txt",
    }

    @classmethod
    def detect(cls, files):

        result = {
            "audio": None,
            "chords": None,
            "unknown": [],
        }

        for file in files:

            suffix = Path(file).suffix.lower()

            if suffix in cls.AUDIO_EXTENSIONS:
                result["audio"] = file

            elif suffix in cls.CHORD_EXTENSIONS:
                result["chords"] = file

            else:
                result["unknown"].append(file)

        return result