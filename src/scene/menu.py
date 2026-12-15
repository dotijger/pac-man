from src.scene.base import Scene
from src.scene.manager import SceneManager
from src.graphics.display import Display, Surface
from src.ui.menu import Menu, ButtonRow


class MenuScene(Scene):

    def __init__(self, manager: SceneManager) -> None:
        super().__init__(manager)
        self._objects: list[Object] = []

        # add row for 'start'
        # add row for 'how to'
        # add row for 'settings'
        # add row for 'score'
        # add row for 'quit'
        self.menu: Menu

    def build(self, screen: Display, theme: Theme) -> None:
        # build the panel

    def handle_mouse(self, pos: tuple[int, int]) -> None:
        for obj in self._objects:
            obj.handle_mouse(pos)

    def handle_click(self, pos: tuple[int, int]) -> None:
        for obj in self._objects:
            obj.handle_click(pos)
        self.manager.replace(MenuScene)

    def handle_key(self, event: pg.event.Event) -> None:
        for obj in self._objects:
            obj.handle_key(event)
        self.manager.replace(MenuScene)

    def update(self, dt: float) -> None:
        for obj in self._objects:
            obj.update(dt)

    def draw(self, screen: Surface) -> None:
        for obj in self._
            obj.draw(screen)
