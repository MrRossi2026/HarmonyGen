import argparse

from harmonygen.importers.factory import ImportFactory


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--song",
        required=True
    )

    args = parser.parse_args()

    importer = ImportFactory.create(args.song)

    importer.load(args.song)