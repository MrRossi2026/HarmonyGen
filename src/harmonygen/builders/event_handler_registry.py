from harmonygen.parser.payloads import DirectivePayload

from .default_event_handler import DefaultEventHandler
from .directive_event_handler import DirectiveEventHandler


class EventHandlerRegistry:

    def __init__(self) -> None:
        self._handlers = {
            DirectivePayload: DirectiveEventHandler(),
        }
        self._default_handler = DefaultEventHandler()

    def get(self, payload: object):
        return self._handlers.get(
            type(payload),
            self._default_handler,
        )