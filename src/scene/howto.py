from src.graphics.display import Display
from src.base.object import BaseObject
from src.utils.context import Context
from src.ui.menu import Menu
from src.ui.text import TextObject
from src.scene.menu import MenuAnimation
from src.scene.manager import SceneManager
from src.ui.utils import scene_row
from src.graphics.text import TextSize
from src.base.scene import Scene

class HowToScene(Scene):

    def __init__(self, manager: SceneManager) -> None:
        super().__init__(manager)
        self._objects: list[BaseObject] = []
        self.menu: Menu

    def build(self, context: Context) -> None:
        s, v, t = context.screen, context.vocab, context.theme
        howto_title = TextObject(s, (v.get('howto_title') + '\n'),
                                 TextSize.BIG, t.BUTTON.TEXT_FOCUS,
                                 t.BUTTON.TEXT_FOCUS)
        howto_move = TextObject(s, (v.get('howto_move') + '\n'),
                                TextSize.SMALL, t.BUTTON.TEXT,
                                t.BUTTON.TEXT)
        howto_eat = TextObject(s, v.get('howto_eat'),
                                TextSize.SMALL, t.BUTTON.TEXT,
                                t.BUTTON.TEXT)
        howto_power = TextObject(s, v.get('howto_power'),
                                TextSize.SMALL, t.BUTTON.TEXT,
                                t.BUTTON.TEXT)
        howto_lives = TextObject(s, v.get('howto_lives').format(
                                lives=context.config.lives),
                                TextSize.SMALL, t.BUTTON.TEXT,
                                t.BUTTON.TEXT)
        howto_win = TextObject(s, v.get('howto_win'),
                                TextSize.SMALL, t.BUTTON.TEXT,
                                t.BUTTON.TEXT)
        howto_pause = TextObject(s, v.get('howto_pause'),
                                TextSize.SMALL, t.BUTTON.TEXT,
                                t.BUTTON.TEXT)
        back_to_menu = scene_row(s, v.get('common_back'),
                                 'back', t.BUTTON)
        items = [howto_title, howto_move, howto_eat, howto_power,
                      howto_lives, howto_win, howto_pause, back_to_menu]
        cx, cy = s.center
        self.menu = Menu(s, cx, cy, items, t.MENU, 'quit')
        self._objects.append(MenuAnimation(self.menu.rect))
        self._objects[0].build(context)

    def handle_action(self, action: str | None) -> None:
        if action == 'quit':
            self.manager.pop()
        elif action == 'back':
            self.manager.pop()
        else:
            return

    def handle_mouse(self, pos: tuple[int, int]) -> None:
        self.menu.handle_mouse(pos)

    def handle_click(self, pos: tuple[int, int]) -> None:
        self.menu.handle_click(pos)
        self.handle_action(self.menu.take_action())

    def handle_key(self, key: int) -> None:
        self.menu.handle_key(key)
        self.handle_action(self.menu.take_action())

    def update(self, dt: float) -> None:
        for obj in self._objects:
            obj.update(dt)

    def draw(self, screen: Display) -> None:
        self.menu.draw(screen)
        for obj in self._objects:
            obj.draw(screen)
    
