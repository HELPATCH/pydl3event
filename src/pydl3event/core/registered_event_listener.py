from dataclasses import dataclass
from typing import Self

from pydl3event.core.event_listener import (
    EventListener,
)


@dataclass
class RegisteredEventListener:
    _callback: EventListener
    _use_capture: bool = False
    _once: bool = False

    @classmethod
    def create(
        cls,
        callback: EventListener,
        use_capture: bool,
        once: bool,
    ) -> Self:
        return cls(
            _callback=callback,
            _use_capture=use_capture,
            _once=once,
        )

    @property
    def callback(self) -> EventListener:
        return self._callback

    @property
    def use_capture(self) -> bool:
        return self._use_capture

    @property
    def is_once(self) -> bool:
        return self._once
