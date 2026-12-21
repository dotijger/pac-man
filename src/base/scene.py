from __future__ import annotations
from typing import TYPE_CHECKING
from abc import ABC, abstractmethod

if TYPE_CHECKING:
    from src.utils.context import Context
    from src.graphics.display import Display
    from src.scene.manager import SceneManager
    from src.base.object import BaseObject, BaseInteractable


class Scene(ABC):
    """Refined base scene class, parent class of
    all the scenes in the pac-man game."""

    def __init__(self, manager: SceneManager) -> None:
        self.manager = manager
        self.context = manager.context
        self.objects: list[BaseObject] = []
        self.focus: BaseInteractable | None = None

    @abstractmethod
    def build(self, context: Context) -> None:
        """Every scene needs a build method as it gets
        built for the first time, or when it gets
        reloaded for a language change."""
        pass

    def to_action(self, action: str) -> None:
        self.manager.goto(action)

    def handle_key(self, key: int) -> None:
        if self.focus:
            self.focus.handle_key(key)
            self._poll()

    def handle_click(self, pos: tuple[int, int]) -> None:
        if self.focus:
            self.focus.handle_click(pos)
            self._poll()

    def handle_mouse(self, pos: tuple[int, int]) -> None:
        if self.focus:
            self.focus.handle_mouse(pos)

    def update(self, dt: float) -> None:
        for o in self.objects:
            o.update(dt)

    def draw(self, screen: Display) -> None:
        for o in self.objects:
            o.draw(screen)

    def _poll(self) -> None:
        action = self.focus.take_action()
        if action:
            self.to_action(action)
