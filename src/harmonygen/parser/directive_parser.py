"""
Parser para diretivas ChordPro/OnSong.
"""

from __future__ import annotations

import re

from harmonygen.parser.payloads import DirectivePayload


class DirectiveParser:
    """Extrai chave e valor de uma diretiva."""

    _DIRECTIVE_RE = re.compile(
        r"^\{\s*([^:}]+?)\s*(?::\s*(.*?))?\s*\}$"
    )

    def parse(
        self,
        text: str,
    ) -> DirectivePayload | None:
        """
        Extrai uma diretiva.

        Retorna None caso o texto não seja uma diretiva válida.
        """

        match = self._DIRECTIVE_RE.match(text.strip())

        if match is None:
            return None

        directive = match.group(1).strip()

        value = match.group(2)

        return DirectivePayload(
            directive=directive,
            value=value.strip() if value is not None else None,
        )