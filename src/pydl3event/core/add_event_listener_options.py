from dataclasses import dataclass

from pydl3event.core.event_listener_options import (
    EventListenerOptions,
)


@dataclass
class AddEventListenerOptions(EventListenerOptions):
    once: bool = False
