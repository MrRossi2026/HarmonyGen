from harmonygen.builders.default_event_handler import (
    DefaultEventHandler,
)
from harmonygen.builders.directive_event_handler import (
    DirectiveEventHandler,
)
from harmonygen.builders.event_handler_registry import (
    EventHandlerRegistry,
)
from harmonygen.parser.payloads import (
    DirectivePayload,
    EmptyPayload,
)


def test_returns_directive_handler():
    registry = EventHandlerRegistry()

    handler = registry.get(
        DirectivePayload("title", "Imagine")
    )

    assert isinstance(handler, DirectiveEventHandler)


def test_returns_default_handler():
    registry = EventHandlerRegistry()

    handler = registry.get(EmptyPayload())

    assert isinstance(handler, DefaultEventHandler)


def test_returns_same_directive_handler_instance():
    registry = EventHandlerRegistry()

    handler1 = registry.get(DirectivePayload("title"))
    handler2 = registry.get(DirectivePayload("artist"))

    assert handler1 is handler2


def test_returns_same_default_handler_instance():
    registry = EventHandlerRegistry()

    handler1 = registry.get(EmptyPayload())
    handler2 = registry.get(object())

    assert handler1 is handler2