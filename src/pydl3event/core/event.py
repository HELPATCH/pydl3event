from __future__ import annotations

import time
from typing import TYPE_CHECKING

from pydl3event.core.event_init import EventInit
from pydl3event.core.event_options import EventIsTrusted
from pydl3event.core.event_path import EventPath
from pydl3event.core.phase_type import PhaseType

if TYPE_CHECKING:
    from pydl3event.core.event_target import (
        EventTarget,
    )


class Event:
    IsTrusted = EventIsTrusted

    def __init__(
        self,
        type: str,
        initializer: EventInit | None = None,
        is_trusted: IsTrusted | None = None,
        create_time: float | None = None,
    ) -> None:
        self._type = type

        if initializer is None:
            initializer = EventInit()

        self._event_phase: PhaseType = PhaseType.NONE

        self._bubbles = initializer.bubbles
        self._cancelable = initializer.cancelable

        self._current_target: EventTarget | None = None
        self._event_path: EventPath
        self._target: EventTarget | None = None

        self._propagation_stopped = False
        self._immediate_propagation_stopped = False

        self._was_canceled: bool = False
        self._default_handled: bool = False

        if is_trusted:
            self._is_trusted = is_trusted == self.IsTrusted
        else:
            self._is_trusted = bool(self.IsTrusted.YES)

        if create_time is None:
            create_time = time.monotonic()

        self._timestamp: float = create_time

    @property
    def type(self) -> str:
        return self._type

    def set_type(self, type: str) -> None:
        self._type = type

    @property
    def target(self) -> EventTarget | None:
        return self._target

    def set_target(self, target: EventTarget | None) -> None:
        if self._target is target:
            return

        self._target = target

    @property
    def current_target(self) -> EventTarget | None:
        return self._current_target

    def set_current_target(
        self,
        current_target: EventTarget | None,
    ) -> None:
        self._current_target = current_target

    @property
    def event_phase(self) -> PhaseType:
        return self._event_phase

    def set_event_phase(self, phase: PhaseType) -> None:
        self._event_phase = phase

    @property
    def bubbles(self) -> bool:
        return self._bubbles

    @property
    def cancelable(self) -> bool:
        return self._cancelable

    @property
    def timestamp(self) -> float:
        return self._timestamp

    def set_event_path(self, path: EventPath) -> None:
        self._event_path = path

    def stop_propagation(self) -> None:
        self._propagation_stopped = True

    def stop_immediate_propagation_stopped(self) -> None:
        self._immediate_propagation_stopped = True

    @property
    def is_trusted(self) -> bool:
        return self._is_trusted

    def set_untrusted(self) -> None:
        self._is_trusted = False

    @property
    def propagation_stopped(self) -> bool:
        return (
            self._propagation_stopped or
            self._immediate_propagation_stopped
        )

    @property
    def immediate_propagation_stopped(self) -> bool:
        return self._immediate_propagation_stopped

    def reset_before_dispatch(self) -> None:
        self._default_handled = False

    def reset_after_dispatch(self) -> None:
        self.set_current_target(current_target=None)

    @property
    def default_prevented(self) -> bool:
        return self._was_canceled

    def prevent_default(self) -> None:
        self.set_canceled_flag_if_possible()

    @property
    def default_handled(self) -> bool:
        return self._default_handled

    def set_default_handled(self) -> None:
        self._default_handled = True

    def set_canceled_flag_if_possible(self) -> None:
        if self.cancelable:
            self._was_canceled = True
