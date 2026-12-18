from src.graphics.display import Display, Surface
from src.graphics.theme import Theme
from src.scene.menu import MenuScene
from src.ui.base import Object
from src.ui.text import TextObject
from src.scene.base import Scene
from src.scene.manager import SceneManager
from src.graphics.text import TextSize

import pygame as pg 

class StartScene(Scene):

    def __init__(self, manager: SceneManager) -> None:
        super().__init__(manager)
        self._objects: list[Object] = []

    def build(self, screen: Display, theme: Theme, vocab: Vocab, assets: Assets) -> None:
        cx, cy = screen.center
        title = TextObject(screen, vocab.get('main_title'), cx, cy - 30,
                           TextSize.HUGE, theme.TITLE, theme.TITLE)
        sub = TextObject(screen, vocab.get('subtitle'), cx, cy,
                         TextSize.SMALL, theme.HUD_TEXT, theme.TEXT)
        action = TextObject(screen, vocab.get('common_press_key'), cx,
                            cy + 40, TextSize.BIG, theme.TEXT, theme.TEXT, blink=0.5)
        self._objects = [title, sub, action]


    def handle_mouse(self, pos: tuple[int, int]) -> None:
        for obj in self._objects:
            obj.handle_mouse(pos)

    def handle_click(self, pos: tuple[int, int]) -> None:
        for obj in self._objects:
            obj.handle_click(pos)
        self.manager.replace(MenuScene(self.manager))

    def handle_key(self, event: pg.event.Event) -> None:
        for obj in self._objects:
            obj.handle_key(event)
        self.manager.replace(MenuScene(self.manager))

    def update(self, dt: float) -> None:
        for obj in self._objects:
            obj.update(dt)

    def draw(self, screen: Surface) -> None:
        for obj in self._objects:
            obj.draw(screen)
