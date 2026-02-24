from dataclasses import dataclass


@dataclass
class EventListenerOptions:
    capture: bool = False
