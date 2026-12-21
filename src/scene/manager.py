from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .base import Scene


class ManagerError(Exception):
    pass


class SceneManager():

    def __init__(self, config: GameConfig) -> None:
        self.config: GameConfig = config
        self.stack: list[Scene] = []
        self.pending: list[Callable[[], None]] = []

    @property
    def is_empty(self) -> bool:
        return not self.stack

    @property
    def current(self) -> Scene:
        if self.is_empty:
            raise ManagerError(
                    "Scene stack is empty, no current scene available."
                    )
        return self.stack[-1]

    def push(self, s: Scene) -> None:
        self.pending.append(lambda: self._push(s))

    def pop(self) -> None:
        self.pending.append(lambda: self._pop())

    def replace(self, s: Scene) -> None:
        self.pending.append(lambda: self._replace(s))

    def _push(self, s: Scene) -> None:
        self.stack.append(s)

    def _pop(self) -> None:
        if self.is_empty:
            raise ManagerError("Pop on empty scene stack.")
        self.stack.pop()

    def _replace(self, s: Scene) -> None:
        self._pop()
        self._push(s)
    
    def apply_pending(self) -> None:
        """Applies pending Scene transitions in
        FIFO ordering."""
        pending, self.pending = self.pending, []
        for action in pending:
            action()


