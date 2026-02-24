from dataclasses import dataclass, field

from pydl3event.core.event_listener_map import (
    EventListenerMap,
)


@dataclass
class EventTargetData:
    event_listener_map: EventListenerMap = (
        field(default_factory=EventListenerMap)
    )
