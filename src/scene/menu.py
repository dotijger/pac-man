from src.scene.base import Scene
from src.scene.manager import SceneManager
from src.graphics.display import Display, Surface
from src.ui.menu import Menu, ButtonRow
from src.ui.utils import scene_row

class MenuScene(Scene):

    def __init__(self, manager: SceneManager) -> None:
        super().__init__(manager)
        self._objects: list[Object] = []
        self.menu: Menu

    def build(self, screen: Display, theme: Theme, vocab: Vocab) -> None:
        start = scene_row(screen, vocab.get('menu_start'),
                          'game', theme.BUTTON)
        how_to = scene_row(screen, vocab.get('menu_how_to'),
                           'how to', theme.BUTTON)
        settings = scene_row(screen, vocab.get('menu_settings'),
                             'main_settings', theme.BUTTON)
        score = scene_row(screen, vocab.get('menu_scoreboard'),
                          'score', theme.BUTTON)
        quit_game = scene_row(screen, vocab.get('menu_quit'),
                              'quit', theme.BUTTON)
        rows = [start, how_to, settings, score, quit_game]
        cx, cy = screen.center
        self.menu = Menu(screen, cx, cy, rows, theme.MENU, 'quit')
        self.built = True

    def handle_action(self, action: str | None) -> None:
        if action == 'game':
            self.manager.replace(GameScene)
        elif action == 'how to':
            self.manager.replace(InstructionScene)
        elif action == 'main_settings':
            self.manager.replace(SettingsScene)
        elif action == 'score':
            self.manager.replace(ScoreScene)
        elif action == 'quit':
            self.manager.pop()
        else:
            return

    def handle_mouse(self, pos: tuple[int, int]) -> None:
        self.menu.handle_mouse(pos)

    def handle_click(self, pos: tuple[int, int]) -> None:
        self.menu.handle_click(pos)
        self.handle_action(self.menu.take_action())


    def handle_key(self, event: pg.event.Event) -> None:
        self.menu.handle_key(event)
        self.handle_action(self.menu.take_action())

    def update(self, dt: float) -> None:
        pass

    def draw(self, screen: Surface) -> None:
        self.menu.draw(screen)
