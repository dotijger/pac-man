from src.scene.base import Scene
from src.scene.game import GameScene
from src.ui.base import Object
from src.scene.manager import SceneManager
from src.graphics.display import Display, Surface
from src.graphics.rect import Rect
from src.graphics.utils import load_image
from src.ui.menu import Menu, ButtonRow
from src.ui.utils import scene_row

FRAME_TIME = 0.07
BITE = (0, 1, 2, 3, 3)

class Player(Object):

    def __init__(self, screen: Display, assets: dict[str, list[Surface]],
                 course: Rect, speed: float = 60.0) -> None:
        super().__init__(screen, Rect.from_center(course.x, course.y, 16, 16))
        self.course: Rect = course
        self.assets = assets
        self.speed = speed
        self.direction: int = 1
        self.moving: bool = False
        self.anim_time: float = 0.0
        self.x: float = self.course.x
        self.y: float = self.course.y

    def _get_direction(self) -> int:
        """N=0 E=1 S=2, W=3
        The player goes clockwise."""
        w = self.course.w
        h = self.course.h
        if self.rect.x != 0 and self.rect.x < w:
            if self.rect.y == h:
                self.direction = 3
            if self.rect.y == 0:
                self.direction = 1
        if self.rect.y != 0 and self.rect.y < h:
            if self.rect.x == w:
                self.direction = 2
            if self.rect.x == 0:
                self.direction = 0
    
    def _get_key(self) -> str:
        """N=0, E=1, S=2, W=3"""
        if self.direction == 0:
            return 'north' 
        elif self.direction == 1:
            return 'east'
        elif self.direction == 2:
            return 'south'
        else:
            return 'west'

    def current_sprite(self) -> Surface:
        frame = int(self.anim_time / FRAME_TIME) % len(BITE)
        key = self._get_key()
        return self.assets[key][BITE[frame]]

    def update(self, dt: float) -> None:
        self.anim_time += dt
        step = self.speed * dt
        left, top = self.course.x, self.course.y
        right, bottom = left + self.course.w, top + self.course.h

        if self.direction == 0:
            self.y -= step
            if self.y <= top:
                self.y, self.direction = top, 1
        elif self.direction == 1:
            self.x += step
            if self.x >= right:
                self.x, self.direction = right, 2
        elif self.direction == 2:
            self.y += step
            if self.y >= bottom:
                self.y, self.direction = bottom, 3
        else:
            self.x -= step
            if self.x <= left:
                self.x, self.direction = left, 0

        self.rect.x = round(self.x)
        self.rect.y = round(self.y)

    def draw(self, screen: Display) -> None:
        x = self.rect.x - self.rect.w // 2
        y = self.rect.y - self.rect.h // 2
        screen.draw(self.current_sprite(), x, y)

class Ghost(Object):

    def __init__(self, screen: Display, assets: dict[str, Surface]) -> None:
        super().__init__(screen, Rect.from_center(0, 0, 16, 16))
        self.assets = assets

    def _get_direction(self) -> int:
        """N=0 E=1 S=2, W=3"""
        pass 

    def update(self, dt: float) -> None:
        pass

    def draw(self, screen: Display) -> None:
        pass

class MenuAnimation(Object):

    def __init__(self, screen: Display, menu_rect: Rect) -> None:
        super().__init__(screen, menu_rect.inflate(20, 20))
        self._objects: list[Object] = []

    def build(self, screen: Display, vocab: Vocab, assets: Assets) -> None:
        self._objects.append(Player(screen, assets.player, self.rect))

    def update(self, dt: float) -> None:
        for o in self._objects:
            o.update(dt)

    def draw(self, screen: Display) -> None:
        for o in self._objects:
            o.draw(screen)

class MenuScene(Scene):

    def __init__(self, manager: SceneManager) -> None:
        super().__init__(manager)
        self._objects: list[Object] = []
        self.menu: Menu

    def build(self, screen: Display, theme: Theme, vocab: Vocab, assets: Assets) -> None:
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
        self._objects.append(MenuAnimation(screen, self.menu.rect))
        self._objects[0].build(screen, vocab, assets)
        self.built = True

    def handle_action(self, action: str | None) -> None:
        if action == 'game':
            self.manager.replace(GameScene(self.manager))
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
        for o in self._objects:
            o.update(dt)

    def draw(self, screen: Surface) -> None:
        for o in self._objects:
            o.draw(screen)
        self.menu.draw(screen)
