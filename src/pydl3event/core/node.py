from __future__ import annotations

from typing import TYPE_CHECKING

from pydl3event.core.event_dispatcher import EventDispatcher
from pydl3event.core.event_target import EventTarget

if TYPE_CHECKING:
    from pydl3event.core.event import Event


class Node(EventTarget):
    def __init__(self) -> None:
        EventTarget.__init__(self)
        self._event_dispatcher: EventDispatcher = (
            EventDispatcher()
        )
        self._parent_node: Node | None = None

    @property
    def parent_node(self) -> Node | None:
        return self._parent_node

    async def dispatch_event(
        self,
        event: Event,
    ) -> None:
        await self._event_dispatcher.dispatch_event(
            self,
            event,
        )

    def set_parent_node(self, parent: Node) -> None:
        self._parent_node = parent

    async def default_event_handler(self, event: Event) -> None:
        if (event.target != self):
            return

        event_type: str = event.type  # noqa: F841
