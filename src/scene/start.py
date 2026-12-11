from src.graphics.display import Surface
from src.graphics.theme import Theme
from src.scene.menu import MenuScene

import pygame as pg

class Object:
    x: int
    y: int

    def handle_mouse(self, pos: tuple[int, int]) -> None:
        pass

    def handle_click(self, pos: tuple[int, int]) -> None:
        pass

    def handle_key(self, pos: tuple[int, int]) -> None:
        pass

    def update(self, dt: float) -> None:
        pass

    def draw(self, screen: Surface) -> None:
        pass


class StartScene(Scene):
    self.objects: list[Object] = [
            TextObject("PAC - MAN"),
            TextObject('PRESS ANY BUTTON TO PROCEED'),
            ]

    def handle_mouse(self, pos: tuple[int, int]) -> None:
        for obj in self.objects:
            obj.handle_mouse(pos)

    def handle_click(self, pos: tuple[int, int]) -> None:
        for obj in self.objects:
            obj.handle_click(pos)
        self.manager.replace(MenuScene)

    def handle_key(self, event: pg.event.Event) -> None:
        for obj in self.objects:
            obj.handle_key(event)
        self.manager.replace(MenuScene)

    def update(self, dt: float) -> None:
        for obj in self.objects:
            obj.update(dt)

    def draw(self, screen: Surface) -> None:
        for obj in self.objects:
            obj.draw(screen)
