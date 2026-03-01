from __future__ import annotations

from typing import TYPE_CHECKING

from pydl3event.core.add_event_listener_options import (
    AddEventListenerOptions,
)
from pydl3event.core.event_invoke_phase import EventInvokePhase
from pydl3event.core.event_listener import EventListener
from pydl3event.core.event_listener_options import (
    EventListenerOptions,
)
from pydl3event.core.event_path import EventPath
from pydl3event.core.event_target_data import EventTargetData
from pydl3event.core.phase_type import PhaseType
from pydl3event.core.registered_event_listener import (
    RegisteredEventListener,
)

if TYPE_CHECKING:
    from pydl3event.core.event import Event


class EventTarget:
    def __init__(self) -> None:
        self._event_target_data: EventTargetData | None = None

    def _ensure_event_target_data(self) -> EventTargetData:
        if self._event_target_data is not None:
            return self._event_target_data

        self._event_target_data = EventTargetData()
        return self._event_target_data

    @property
    def event_target_data(self) -> EventTargetData | None:
        return self._event_target_data

    async def dispatch_event(
        self,
        event: Event,
    ) -> None:
        event_path: EventPath = EventPath()
        event_path.build_path_from_event_target(target=self)
        event.set_target(self)
        event.set_current_target(self)
        event.set_event_phase(PhaseType.AT_TARGET)
        await self.fire_event_listeners(
            event=event,
            phase=EventInvokePhase.CAPTURING,
        )
        await self.fire_event_listeners(
            event=event,
            phase=EventInvokePhase.BUBBLING,
        )
        event.reset_after_dispatch()

    def add_event_listener(
        self,
        type: str,
        listener: EventListener,
        variant: AddEventListenerOptions | bool | None = None,
    ) -> bool:
        if isinstance(variant, bool):
            options = AddEventListenerOptions(
                capture=variant,
            )
        elif isinstance(variant, AddEventListenerOptions):
            options = variant
        else:
            options = AddEventListenerOptions()

        trusted_only: bool = False

        if (
            not self._ensure_event_target_data().event_listener_map.add(
                type=type,
                listener=listener,
                options=RegisteredEventListener.Options(
                    capture=options.capture,
                    once=options.once,
                    trusted_only=trusted_only,
                ),
            )
        ):
            return False

        return True

    def remove_event_listener(
        self,
        type: str,
        listener: EventListener,
        event_listener_options: EventListenerOptions,
    ) -> bool:
        data: EventTargetData | None = (
            self.event_target_data
        )
        if data is None:
            return False

        if data.event_listener_map.remove(
            type=type,
            listener=listener,
            use_capture=event_listener_options.capture,
        ):
            return True

        return False

    async def dispatch_event_for_bindings(
        self,
        event: Event,
    ) -> bool:
        await self.dispatch_event(
            event=event,
        )

        event.set_untrusted()

        return True

    async def fire_event_listeners(
        self,
        event: Event,
        phase: EventInvokePhase,
    ) -> None:
        data: EventTargetData | None = self.event_target_data
        if data is None:
            return

        listeners_vector: list[RegisteredEventListener] | None = (
            data.event_listener_map.find(
                type=event.type,
            )
        )

        if listeners_vector:
            await self.inner_invoke_event_listeners(
                event,
                listeners_vector,
                phase,
            )

    async def inner_invoke_event_listeners(
        self,
        event: Event,
        listeners: list[RegisteredEventListener],
        phase: EventInvokePhase,
    ) -> None:
        for registered_listener in list(listeners):
            if (
                phase == EventInvokePhase.CAPTURING and
                not registered_listener.use_capture
            ):
                continue

            if (
                phase == EventInvokePhase.BUBBLING and
                registered_listener.use_capture
            ):
                continue

            if (
                not event.is_trusted and
                registered_listener.trusted_only
            ):
                continue

            if event.immediate_propagation_stopped:
                break

            if registered_listener.is_once:
                self.remove_event_listener(
                    event.type,
                    registered_listener.callback,
                    EventListenerOptions(
                        capture=registered_listener.use_capture,
                    ),
                )

            await registered_listener.callback.handle_event(
                event,
            )
