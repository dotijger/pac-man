from src.scene.base import Scene
from src.scene.game import GameScene
from src.base.object import BaseObject, BaseMovable
from src.scene.manager import SceneManager
from src.graphics.display import Display, Surface
from src.graphics.rect import Rect
from src.graphics.utils import load_image
from src.graphics.theme import Theme
from src.ui.menu import Menu, ButtonRow
from src.ui.utils import scene_row
from src.utils.context import Context
from src.utils.math import Vector2
from src.base.direction import Direction

FRAME_TIME = 0.07
BITE = (0, 1, 2, 3, 3)

class Player(BaseMovable):

    def __init__(self, assets: dict[str, list[Surface]],
                 course: Rect, pos: Vector2 = Vector2(x=0,y=0),
                 speed: float = 60.0) -> None:
        super().__init__(Rect.from_center(course.x, course.y, 16, 16), pos, speed)
        self.course: Rect = course
        self.assets = assets
        self.moving: bool = False
        self.anim_time: float = 0.0
        self.x: float = self.course.x
        self.y: float = self.course.y

    def _get_direction(self) -> None:
        w = self.course.w
        h = self.course.h
        if self.rect.x != 0 and self.rect.x < w:
            if self.rect.y == h:
                self.direction = Direction.LEFT
            if self.rect.y == 0:
                self.direction = Direction.RIGHT
        if self.rect.y != 0 and self.rect.y < h:
            if self.rect.x == w:
                self.direction = Direction.DOWN
            if self.rect.x == 0:
                self.direction = Direction.UP
    
    def _get_key(self) -> str:
        if self.direction == Direction.UP:
            return 'north' 
        elif self.direction == Direction.RIGHT:
            return 'east'
        elif self.direction == Direction.DOWN:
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

        if self.direction == Direction.UP:
            self.y -= step
            if self.y <= top:
                self.y, self.direction = top, Direction.RIGHT
        elif self.direction == Direction.RIGHT:
            self.x += step
            if self.x >= right:
                self.x, self.direction = right, Direction.DOWN
        elif self.direction == Direction.DOWN:
            self.y += step
            if self.y >= bottom:
                self.y, self.direction = bottom, Direction.LEFT
        else:
            self.x -= step
            if self.x <= left:
                self.x, self.direction = left, Direction.UP

        self.rect.x = round(self.x)
        self.rect.y = round(self.y)

    def draw(self, screen: Display) -> None:
        self.rect.move_to(self.rect.x, self.rect.y)
        screen.draw(self.current_sprite(), self.rect.x, self.rect.y)

class Ghost(BaseMovable):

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

class MenuAnimation(BaseObject):

    def __init__(self, menu_rect: Rect) -> None:
        super().__init__(menu_rect.inflate(20, 20))
        self._objects: list[BaseObject] = []

    def build(self, context: Context) -> None:
        self._objects.append(Player(context.assets.player, self.rect))

    def update(self, dt: float) -> None:
        for o in self._objects:
            o.update(dt)

    def draw(self, screen: Display) -> None:
        for o in self._objects:
            o.draw(screen)

class MenuScene(Scene):

    def __init__(self, manager: SceneManager) -> None:
        super().__init__(manager)
        self._objects: list[BaseObject] = []
        self.menu: Menu

    def build(self, context: Context) -> None:
        s, v, t = context.screen, context.vocab, context.theme
        start = scene_row(s, v.get('menu_start'),
                          'game', t.BUTTON)
        how_to = scene_row(s, v.get('menu_how_to'),
                           'how to', t.BUTTON)
        settings = scene_row(s, v.get('menu_settings'),
                             'main_settings', t.BUTTON)
        score = scene_row(s, v.get('menu_scoreboard'),
                          'score', t.BUTTON)
        quit_game = scene_row(s, v.get('menu_quit'),
                              'quit', t.BUTTON)
        rows = [start, how_to, settings, score, quit_game]
        cx, cy = s.center
        self.menu = Menu(s, cx, cy, rows, t.MENU, 'quit')
        self._objects.append(MenuAnimation(self.menu.rect))
        self._objects[0].build(context)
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


    def handle_key(self, key: int) -> None:
        self.menu.handle_key(key)
        self.handle_action(self.menu.take_action())

    def update(self, dt: float) -> None:
        for o in self._objects:
            o.update(dt)

    def draw(self, screen: Surface) -> None:
        for o in self._objects:
            o.draw(screen)
        self.menu.draw(screen)
