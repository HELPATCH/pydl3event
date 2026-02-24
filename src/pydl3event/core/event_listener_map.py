from dataclasses import dataclass, field

from pydl3event.core.event_listener import (
    EventListener,
)
from pydl3event.core.registered_event_listener import (
    RegisteredEventListener,
)


@dataclass
class EventListenerMap:
    _entries: dict[str, list[RegisteredEventListener]] = (
        field(
            default_factory=dict[str, list[RegisteredEventListener]],
        )
    )

    def add(
        self,
        type: str,
        listener: EventListener,
        capture: bool = False,
        once: bool = False,
    ) -> bool:
        registered_listeners: list[RegisteredEventListener] | None = (
            self.find(type=type)
        )
        if registered_listeners:
            if self.find_listener(
                listeners=registered_listeners,
                listener=listener,
                use_capture=capture,
            ) is not None:
                return False

            registered_listeners.append(
                RegisteredEventListener.create(
                    callback=listener,
                    use_capture=capture,
                    once=once,
                )
            )
            return True

        listeners: list[RegisteredEventListener] = (
            self._entries.setdefault(type, [])
        )

        new_listener: RegisteredEventListener = (
            RegisteredEventListener.create(
                callback=listener,
                use_capture=capture,
                once=once,
            )
        )

        listeners.append(new_listener)

        return True

    def remove(
        self,
        type: str,
        listener: EventListener,
        use_capture: bool,
    ) -> bool:
        for entry_type in self._entries:
            if entry_type == type:
                registered_listeners: list[RegisteredEventListener] = (
                    self._entries[entry_type]
                )
                index: int | None = self.find_listener(
                    listeners=registered_listeners,
                    listener=listener,
                    use_capture=use_capture,
                )
                if index is not None:
                    registered_listeners.pop(index)

                    if not registered_listeners:
                        self._entries.pop(type)

                    return True

        return False

    def find_listener(
        self,
        listeners: list[RegisteredEventListener],
        listener: EventListener,
        use_capture: bool,
    ) -> int | None:
        for index, registered_listener in enumerate(listeners):
            if (
                registered_listener.callback == listener and
                registered_listener.use_capture == use_capture
            ):
                return index
        return None

    def find(
        self,
        type: str,
    ) -> list[RegisteredEventListener] | None:
        return self._entries.get(type)
