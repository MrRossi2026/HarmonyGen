from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class EmptyPayload:
    pass


@dataclass(frozen=True, slots=True)
class DirectivePayload:
    directive: str
    value: str | None = None