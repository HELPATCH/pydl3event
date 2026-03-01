from __future__ import annotations

from dataclasses import dataclass

from pydl3event.core.event_listener import (
    EventListener,
)


class RegisteredEventListener:
    @dataclass
    class Options:
        capture: bool = False
        once: bool = False
        trusted_only: bool = False

    def __init__(
        self,
        listener: EventListener,
        options: Options | None = None,
    ) -> None:
        if options is None:
            options = self.Options()

        self._use_capture = options.capture
        self._is_once = options.once
        self._trusted_only = options.trusted_only
        self._callback = listener

    @classmethod
    def create(
        cls,
        listener: EventListener,
        options: Options | None = None,
    ) -> RegisteredEventListener:
        return RegisteredEventListener(listener, options)

    @property
    def callback(self) -> EventListener:
        return self._callback

    @property
    def use_capture(self) -> bool:
        return self._use_capture

    @property
    def is_once(self) -> bool:
        return self._is_once

    @property
    def trusted_only(self) -> bool:
        return self._trusted_only
