import pytest

from harmonygen.parser import (
    EventFactory,
    Line,
    LineType,
)
from harmonygen.parser.payloads import (
    DirectivePayload,
    EmptyPayload,
)


factory = EventFactory()


@pytest.mark.parametrize(
    "line_type",
    [
        LineType.EMPTY,
        LineType.COMMENT,
        LineType.DIRECTIVE,
        LineType.CHORDS,
        LineType.LYRICS,
        LineType.CHORDS_AND_LYRICS,
    ],
)
def test_create_event(line_type):
    line = Line(
        number=1,
        text="test",
        type=line_type,
    )

    event = factory.create(line)

    assert event.type is line_type
    assert event.line is line

    if line_type is LineType.DIRECTIVE:
        assert isinstance(
            event.payload,
            (DirectivePayload, EmptyPayload),
        )
    else:
        assert event.payload == EmptyPayload()


def test_payload_is_empty():
    line = Line(
        number=1,
        text="test",
        type=LineType.LYRICS,
    )

    event = factory.create(line)

    assert event.payload == EmptyPayload()


def test_create_without_classification_raises_error():
    line = Line(
        number=1,
        text="test",
    )

    with pytest.raises(
        ValueError,
        match="Line must be classified before creating an event.",
    ):
        factory.create(line)