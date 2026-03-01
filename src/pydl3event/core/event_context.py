from __future__ import annotations

from typing import TYPE_CHECKING

from pydl3event.core.event_invoke_phase import (
    EventInvokePhase,
)

if TYPE_CHECKING:
    from pydl3event.core.event import Event
    from pydl3event.core.event_target import EventTarget
    from pydl3event.core.node import Node


class EventContext:
    def __init__(
        self,
        node: Node | None,
        current_target: EventTarget,
        origin: EventTarget | None,
    ) -> None:
        self._node = node
        self._current_target = current_target
        self._target = origin

    @property
    def node(self) -> Node | None:
        return self._node

    @property
    def current_target(self) -> EventTarget:
        return self._current_target

    @property
    def target(self) -> EventTarget | None:
        return self._target

    async def handle_local_events(
        self,
        event: Event,
        phase: EventInvokePhase
    ) -> None:
        event.set_target(self._target)
        event.set_current_target(self._current_target)

        if self._node is None:
            await self._current_target.fire_event_listeners(
                event=event,
                phase=phase,
            )
            return

        await self._node.fire_event_listeners(
            event=event,
            phase=phase,
        )
