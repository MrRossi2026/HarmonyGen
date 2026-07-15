from harmonygen.models import Song

from .metadata_directives import METADATA_DIRECTIVES


class MetadataUpdater:
    """Atualiza os metadados de uma música."""

    @staticmethod
    def update(
        song: Song,
        directive: str,
        value: str | None,
    ) -> None:
        if (
            directive in METADATA_DIRECTIVES
            and hasattr(song.metadata, directive)
        ):
            setattr(song.metadata, directive, value)