import re

from .tonal_center import TonalCenter


class TonalCenterParser:
    """Converte metadados de tom em centro tonal."""

    _KEY_RE = re.compile(
        r"""
        ^
        (?P<root>[A-G])
        (?P<accidental>[#b]?)
        (?:
            (?P<compact_minor>m)
            |
            \s+(?P<mode>major|minor|maj|min)
        )?
        $
        """,
        re.VERBOSE | re.IGNORECASE,
    )

    def parse(
        self,
        text: str | None,
    ) -> TonalCenter | None:

        if text is None:
            return None

        value = text.strip()

        if not value:
            return None

        match = self._KEY_RE.fullmatch(value)

        if match is None:
            raise ValueError(f"Invalid tonal center: {text!r}")

        return TonalCenter(
            original=value,
            root=match.group("root").upper(),
            accidental=match.group("accidental") or None,
            mode=self._mode_for(match),
        )

    def _mode_for(
        self,
        match: re.Match[str],
    ) -> str:

        compact_minor = match.group("compact_minor")
        mode = match.group("mode")

        if compact_minor is not None:
            return "minor"

        if mode is None:
            return "major"

        if mode.lower() in {"minor", "min"}:
            return "minor"

        return "major"
