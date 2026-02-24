from dataclasses import dataclass

from pydl3event.core.event_init import EventInit


@dataclass(frozen=True)
class CustomEventInit(EventInit):
    detail: object | None = None
