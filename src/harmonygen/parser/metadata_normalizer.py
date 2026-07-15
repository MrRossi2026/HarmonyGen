import json
from importlib.resources import files


class MetadataNormalizer:

    def __init__(self):

        aliases_file = (
            files("harmonygen.resources")
            / "header_aliases.json"
        )

        with aliases_file.open(
            "r",
            encoding="utf-8"
        ) as f:

            aliases = json.load(f)

        self.alias_map = {}

        for canonical, values in aliases.items():

            for value in values:

                self.alias_map[
                    value.casefold()
                ] = canonical

    def normalize(self, metadata: dict) -> dict:

        normalized = {}

        for key, value in metadata.items():

            canonical = self.alias_map.get(
                key.casefold(),
                key.casefold()
            )

            normalized[canonical] = value

        return normalized