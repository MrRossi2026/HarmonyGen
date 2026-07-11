import argparse

from harmonygen.parser.onsong import OnSongParser


def main() -> None:

    parser = argparse.ArgumentParser(
        prog="HarmonyGen"
    )

    parser.add_argument(
        "--song",
        required=True,
        help="Arquivo .onsong"
    )

    args = parser.parse_args()

    song = OnSongParser().parse(args.song)

    print()
    print("=" * 50)
    print("HarmonyGen")
    print("=" * 50)
    print(f"Título : {song.title}")
    print(f"Artista: {song.artist}")
    print(f"Tom    : {song.key}")
    print(f"BPM    : {song.tempo}")
    print("=" * 50)