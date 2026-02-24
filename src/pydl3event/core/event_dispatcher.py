from __future__ import annotations

from typing import TYPE_CHECKING

from pydl3event.core.event_invoke_phase import EventInvokePhase
from pydl3event.core.event_path import EventPath
from pydl3event.core.phase_type import PhaseType

if TYPE_CHECKING:
    from pydl3event.core.event import Event
    from pydl3event.core.node import Node


class EventDispatcher:
    async def dispatch_event_in_dom(
        self,
        event: Event,
        path: EventPath,
    ) -> None:
        for event_context in reversed(path.path):
            if event_context.current_target == event_context.target:
                event.set_event_phase(PhaseType.AT_TARGET)
            else:
                event.set_event_phase(PhaseType.CAPTURING_PHASE)

            await event_context.handle_local_events(
                event=event,
                phase=EventInvokePhase.CAPTURING,
            )
            if event.propagation_stopped:
                return

        for event_context in path.path:
            if event_context.current_target == event_context.target:
                event.set_event_phase(PhaseType.AT_TARGET)
            elif event.bubbles:
                event.set_event_phase(PhaseType.BUBBLING_PHASE)
            else:
                continue

            await event_context.handle_local_events(
                event,
                EventInvokePhase.BUBBLING,
            )
            if event.propagation_stopped:
                return

    async def dispatch_event(
        self,
        node: Node,
        event: Event,
    ) -> None:
        if event.target is None:
            event.set_target(node)

        event.set_current_target(node)

        event_path: EventPath = EventPath()
        event_path.build_path_from_node(original_target=node)

        if not (
            event.propagation_stopped and
            event_path.path is None
        ):
            event.set_event_path(event_path)
            await self.dispatch_event_in_dom(
                event=event,
                path=event_path,
            )
