from __future__ import annotations
from typing import TYPE_CHECKING
from collections.abc import Callable

if TYPE_CHECKING:
    from src.base.scene import Scene
    from src.utils.context import Context

SceneFactory = Callable[..., "Scene"]

class ManagerError(Exception):
    pass


class SceneManager:
    """Owns:
        - the scene stack and every transition between scenes
        - the context necessary for scenes to build (and thus calls .build())
        
        Scenes never import each other, they ask for another scene by name (see registry.py)
        so they call manager.goto('name') and manager looks up the class in the registry.

        Transitions are queued and applied at the end of a game loop (one frame).

        A scene is built through manager once it becomes active, so scene.built is unnecessary
        and removed."""


    def __init__(self, ctx: Context, scenes: dict[str, SceneFactory]) -> None:
        self.context = ctx
        self._scenes = scenes
        self.stack: list[Scene] = []
        self.pending: list[Callable[[], None]] = []

    # property methods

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
    
    # public methods used by scenes and gameengine

    def goto(self, name: str, **kwargs: Any) -> None:
        """Replace current scene with new scene"""
        scene = self._make(name, kwargs)
        self._pending.append(lambda: self._replace(scene))

    def push(self, name: str, **kwargs: Any) -> None:
        scene = self._make(name, kwargs)
        self.pending.append(lambda: self._push(scene))

    def pop(self, name: str, **kwargs: Any) -> None:
        scene = self._make(name, kwargs)
        self.pending.append(lambda: self._pop())

    def replace(self, name: str, **kwargs: Any) -> None:
        scene = self._make(name, kwargs)
        self.pending.append(lambda: self._replace(scene))

    def quit(self) -> None:
        """Empty the stack"""
        self._pending.append(self.stack.clear)

    def rebuild_all(self) -> None:
        """Rebuilds all scenes following a language change."""
        self._pending.append(self._rebuild_all)

    def apply_pending(self) -> None:
        """Applies pending Scene transitions in
        FIFO ordering."""
        pending, self.pending = self.pending, []
        for action in pending:
            action()

    # private internal methods

    def _make(self, name: str, kwargs: dict[str, Any]) -> Scene:
        try:
            factory = self._scenes[name]
        except KeyError:
            known = ",".join(self._scenes)
            raise ManagerError("Unknown scene {name}. Known scenes: {known}.")
        return factory(self, **kwargs)

    def _push(self, s: Scene) -> None:
        """Builds the scene."""
        s.build(self.context)
        self.stack.append(s)

    def _pop(self) -> None:
        if self.is_empty:
            raise ManagerError("Pop on empty scene stack.")
        self.stack.pop()

    def _replace(self, s: Scene) -> None:
        self._pop()
        self._push(s)

    def _rebuild_all(self) -> None:
        for s in self.stack:
            s.build(self.context)
    

