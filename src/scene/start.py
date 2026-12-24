from src.graphics.display import Display, Surface
from src.graphics.theme import Theme
from src.scene.menu import MenuScene
from src.base.object import BaseObject
from src.ui.text import TextObject
from src.scene.base import Scene
from src.scene.manager import SceneManager
from src.graphics.text import TextSize
from src.utils.context import Context

class StartScene(Scene):

    def __init__(self, manager: SceneManager) -> None:
        super().__init__(manager)
        self._objects: list[BaseObject] = []

    def build(self, context: Context) -> None:
        s, v, t = context.screen, context.vocab, context.theme
        cx, cy = s.center
        title = TextObject(s, v.get('main_title'),
                           TextSize.HUGE, t.TITLE, t.TITLE)
        title.move_to(cx, cy - 30)
        sub = TextObject(s, v.get('subtitle'),
                         TextSize.SMALL, t.HUD_TEXT, t.TEXT)
        sub.move_to(cx, cy)
        action = TextObject(s, v.get('common_press_key'),
                            TextSize.BIG, t.TEXT, t.TEXT, blink=0.5)
        action.move_to(cx, cy + 40)
        self._objects = [title, sub, action]


    def handle_mouse(self, pos: tuple[int, int]) -> None:
        return

    def handle_click(self, pos: tuple[int, int]) -> None:
        self.manager.replace('menu')

    def handle_key(self, key: int) -> None:
        self.manager.replace('menu')

    def update(self, dt: float) -> None:
        for obj in self._objects:
            obj.update(dt)

    def draw(self, screen: Surface) -> None:
        for obj in self._objects:
            obj.draw(screen)
