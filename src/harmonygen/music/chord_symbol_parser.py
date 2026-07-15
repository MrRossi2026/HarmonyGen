import re

from .chord_symbol import ChordSymbol


class ChordSymbolParser:
    """Converte texto de acorde em uma representação musical inicial."""

    _CHORD_RE = re.compile(
        r"""
        ^
        (?P<root>[A-G])
        (?P<accidental>[#b]?)
        (?P<quality>maj|min|m|dim|aug|sus|add)?
        (?P<extension>2|4|5|6|7|9|11|13)?
        (?P<alterations>(?:[#b](?:5|9|11|13))*)
        (?:/
            (?P<bass_root>[A-G])
            (?P<bass_accidental>[#b]?)
        )?
        $
        """,
        re.VERBOSE,
    )
    _ALTERATION_RE = re.compile(r"[#b](?:5|9|11|13)")

    def parse(self, text: str) -> ChordSymbol:
        symbol = text.strip()
        match = self._CHORD_RE.fullmatch(symbol)

        if match is None:
            raise ValueError(f"Invalid chord symbol: {text!r}")

        bass = self._build_bass(match)

        return ChordSymbol(
            original=symbol,
            root=match.group("root"),
            accidental=match.group("accidental") or None,
            quality=match.group("quality") or None,
            extension=match.group("extension") or None,
            alterations=tuple(
                self._ALTERATION_RE.findall(
                    match.group("alterations") or ""
                )
            ),
            bass=bass,
        )

    def _build_bass(
        self,
        match: re.Match[str],
    ) -> str | None:

        bass_root = match.group("bass_root")

        if bass_root is None:
            return None

        return f"{bass_root}{match.group('bass_accidental') or ''}"
