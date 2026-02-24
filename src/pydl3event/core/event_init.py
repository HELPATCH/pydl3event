from dataclasses import dataclass


@dataclass(frozen=True)
class EventInit:
    bubbles: bool = False
    cancelable: bool = False
