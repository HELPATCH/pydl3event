from __future__ import annotations

from typing import TYPE_CHECKING

from pydl3event.core.event_invoke_phase import EventInvokePhase
from pydl3event.core.event_path import EventPath
from pydl3event.core.phase_type import PhaseType
from pydl3event.core.event_target import EventTarget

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

        event.reset_before_dispatch()

        if not event.propagation_stopped and event_path.path:
            event.set_event_path(event_path)
            await self.dispatch_event_in_dom(event, event_path)

        event.reset_after_dispatch()

        if (
            not event.default_prevented and
            not event.default_handled
        ):
            final_target: EventTarget | None = event.target
            event.set_target(node)
            await self.call_default_event_handlers_in_bubbling_order(
                event,
                event_path,
            )
            event.set_target(final_target)

    async def call_default_event_handlers_in_bubbling_order(
        self,
        event: Event,
        path: EventPath,
    ) -> None:
        if not path.path:
            return

        root_node: Node | None = path.path[0].node
        if root_node is None:
            return

        await root_node.default_event_handler(event)
        if (
            event.default_handled or not event.bubbles or
            event.default_prevented
        ):
            return

        for item in path.path[1:]:
            current_node: Node | None = item.node
            if current_node:
                await current_node.default_event_handler(event)
                if (event.default_prevented or event.default_handled):
                    return
