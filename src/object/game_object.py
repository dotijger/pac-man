from abc import ABC, abstractmethod
from typing import Any, Protocol
from pydantic import BaseModel, model_validator
from src.graphics.rect import Rect
from src.scene.base import Scene

import pygame as pg
import pygame.gfxdraw as draw
from pygame import surfarray
import numpy as np
from enum import Enum


class Game_Layer(Enum):
    EMPTY_SPACE = 0
    UI = 1
    PLAYER = 2
    COLLECTIBLE = 3
    GHOSTS = 4
    WALL = 5


class Map_Scene(Protocol):
    map: list[list[int]]

class Game_Object(ABC):
    layer: Game_Layer = Game_Layer.UI
    position: tuple[int, int] = (0, 0)

    def __init__(self, img: pg.Surface, pos: tuple[int, int]) -> None:
        self.image = img
        self.pos = pos
        self.array:np.ndarray = np.where(
            surfarray.array2d(self.image) > 0, self.layer.value, 0)
        rect = img.get_rect()
        # self.rect = Rect(rect.left, rect.top, rect.width, rect.height)
        

    def draw(self) -> None:
        # draw based on pos
        pass

    @abstractmethod
    def handle_event(self, event: pg.Event):
        # input event resolution ie movement and clicking. plus potential hit_reg
        pass

    def print_array(self):
        print(self.array)


class Ui_Object(Game_Object):
    layer = Game_Layer.PLAYER

    def handle_event(self, event: pg.Event):
        pass


class Collectible_Object(Game_Object):
    layer = Game_Layer.COLLECTIBLE

    def handle_event(self, event: pg.Event):
        pass


class Moveable(ABC):
    _speed: float = 0.1
    _direction: tuple[int, int] = (0, 0)

    def change_direction(self, new_direction: tuple[int, int]):
        self.direction = new_direction

    def move(self, position: tuple[int, int]) -> tuple[float, float]:
        x, y = position
        dx, dy = self.direction
        return(x + (dx * self._speed), y + (dy * self._speed))

    def bounce(self):
        dx, dy = self.direction
        self.direction = (-dx, -dy)


class Navigator(ABC, BaseModel):
    scene: Map_Scene
    cur_pos: tuple[int, int]
    path: list[tuple[int, int]] = []

    def walk_path(self, pos: tuple[int, int], target: tuple[int, int]) -> tuple[int, int]:
        if not target in self.path:
            self.find_path(pos, target)
        x, y = pos
        dx, dy = self.path.pop()
        return (dx - x, dy - y)

    def find_path(self, pos: tuple[int, int], target: tuple[int, int]):        
        value = self.scene.map

    def get_neighbours(self, pos: tuple[int, int]):
        


class Ghost(Game_Object, Moveable):
    layer = Game_Layer.GHOSTS

    def handle_event(self, event: pg.Event):
        pass


class Pac_Man(Game_Object, Moveable):
    layer = Game_Layer.PLAYER

    def handle_event(self, event: pg.Event):
        pass

if __name__ == "__main__":
    test_surface = pg.Surface((20,20))
    pg.draw.circle(test_surface, "green", (10,10), 5)
    test = Ui_Object(test_surface, (0,0))
    test.print_array()