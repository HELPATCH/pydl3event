from pydl3event.core.custom_event_init import (
    CustomEventInit,
)
from pydl3event.core.event import Event


class CustomEvent(Event):
    def __init__(
        self,
        type: str,
        initializer: CustomEventInit | None = None,
    ) -> None:
        Event.__init__(
            self,
            type=type,
            initializer=initializer,
        )
        if initializer:
            self._detail: object | None = initializer.detail
        else:
            self._detail = None

    @property
    def detail(self) -> object | None:
        return self._detail
