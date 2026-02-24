from abc import ABC, abstractmethod

from pydl3event.core.event import Event


class EventListener(ABC):
    @abstractmethod
    async def handle_event(
        self,
        event: Event,
    ) -> None:
        ...
