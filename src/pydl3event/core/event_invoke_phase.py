from enum import Enum, auto


class EventInvokePhase(Enum):
    CAPTURING = auto()
    BUBBLING = auto()
