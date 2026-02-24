from __future__ import annotations

from typing import TYPE_CHECKING

from pydl3event.core.event_context import EventContext

if TYPE_CHECKING:
    from pydl3event.core.event_target import EventTarget
    from pydl3event.core.node import Node


class EventPath:
    def __init__(
        self,
    ) -> None:
        self._path: list[EventContext] = []

    def build_path_from_node(
        self,
        original_target: Node,
    ) -> None:
        node: Node | None = original_target 
        target: EventTarget | None = node 

        while node is not None:
            context: EventContext = EventContext(
                node=node,
                current_target=node,
                origin=target,
            )
            self._path.append(context)

            node = node.parent_node

    def build_path_from_event_target(
        self,
        target: EventTarget,
    ) -> None:
        self._path = [
            EventContext(None, current_target=target, origin=target)
        ]

    @property
    def path(self) -> list[EventContext]:
        return self._path
