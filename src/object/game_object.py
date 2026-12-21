from abc import ABC, abstractmethod
from typing import Any, Protocol
from pydantic import BaseModel, model_validator
from src.base.object import BaseMovable, BaseObject, Collidable, BaseInteractable
from src.base.direction import Direction
from src.graphics.rect import Rect
from src.scene.base import Scene
from src.game_scene.game_scene import Group
from src.utils.math import Vector2

import pygame as pg
import pygame.gfxdraw as draw
from pygame import surfarray
import numpy as np
from enum import Enum

from dataclasses import dataclass

class Game_Layer(Enum):
    EMPTY_SPACE = 0
    UI = 1
    PLAYER = 2
    COLLECTIBLE = 3
    GHOSTS = 4
    WALL = 5


class Map_Scene(Protocol):
    map: list[list[int]]

class Pac_Man(BaseMovable, BaseInteractable, Collidable):
    layer = Game_Layer.PLAYER
    move_keys: dict[int, Direction] = {
        pg.K_w : Direction.UP,
        pg.K_a : Direction.LEFT,
        pg.K_s : Direction.DOWN,
        pg.K_d : Direction.RIGHT
    }

    def handle_key(self, event: pg.Event) -> None:
        if event.type in self.move_keys.keys():
            self.direction = self.move_keys[event.type]
        


class Ghost(BaseMovable, Collidable):
    pass


class Collectible(BaseObject, Collidable):
    layer = Game_Layer.COLLECTIBLE

    def handle_event(self, event: pg.Event):
        pass

class Game_Object(ABC):
    layer: Game_Layer = Game_Layer.UI
    position: Vector2
    groups: set[Group] = set()

    def __init__(self, img: pg.Surface, pos: Vector2) -> None:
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
    def update(self) -> None:
        pass

    @abstractmethod
    def handle_event(self, event: pg.Event):
        # input event resolution ie movement and clicking. plus potential hit_reg
        pass

    def kill(self):
        for group in self.groups:
            group.remove_from_group(self)
        self.groups.clear()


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
    _direction: Vector2

    def change_direction(self, new_direction: Vector2):
        self.direction = new_direction

    def move(self, position: Vector2) -> tuple[float, float]:
        x, y = position
        dx, dy = self.direction
        return(x + (dx * self._speed), y + (dy * self._speed))

    def bounce(self):
        dx, dy = self.direction
        self.direction = (-dx, -dy)


@dataclass
class Cell():
    pos: Vector2
    distance: float
    steps: int
    parent: Cell | None = None

    def get_weight(self):
        return int(self.distance + self.steps)

class Navigator(ABC, BaseModel):
    scene: Map_Scene
    cur_pos: Vector2
    path: list[Vector2] = []
    weigthed_cells: dict[Vector2, Cell] = {}
    travelled_cells: list[Vector2] = []

    def walk_path(self, pos: Vector2, target: Vector2) -> Vector2:
        if not target in self.path:
            self.find_path(pos, target)
        x, y = pos
        dx, dy = self.path.pop()
        return Vector2(dx - x, dy - y)

    def find_path(self, pos: Vector2, dest: Vector2):
        if pos == dest:
            return
        cell = Cell(pos, pos.distance_to_other(dest), 0)
        while not dest in self.weigthed_cells:
            self.travelled_cells.append(cell.pos)
            self.add_neighbours(cell, dest)
            cell = sorted(self.weigthed_cells.values(),
                            key=lambda cell: cell.get_weight())[0]
            self.weigthed_cells.pop(cell.pos)
        self.build_path(self.weigthed_cells[dest])

    def build_path(self, dest: Cell):
        self.path.clear()
        cell: Cell | None = dest
        while cell:
            self.path.append(cell.pos)
            cell = cell.parent
        self.path.reverse()

    def check_and_store_cell(self, cell: Cell | None, dest: Vector2, new_coords: Vector2):
        if new_coords in self.travelled_cells:
            return
        distance = new_coords.distance_to_other(dest)
        if cell:
            steps = cell.steps + 1
            parent = cell
        else:
            steps = 0
            parent = None
        if new_coords in self.weigthed_cells.keys():
            new_cell = self.weigthed_cells[new_coords]
            if new_cell.get_weight() > (distance + steps):
                new_cell.distance = distance
                new_cell.steps = steps
                new_cell.parent = parent
        else:
            self.weigthed_cells[new_coords] = Cell(new_coords, distance, steps, parent)

    def add_neighbours(self, cell: Cell, dest: Vector2):
        x, y = dest
        cell_value = self.scene.map[y][x]
        if not cell_value >> 0 & 1:
            new_coords = Vector2(x, y - 1)
            self.check_and_store_cell(cell, dest, new_coords)
        if not cell_value >> 1 & 1:
            new_coords = Vector2(x + 1, y)
            self.check_and_store_cell(cell, dest, new_coords)
        if not cell_value >> 2 & 1:
            new_coords = Vector2(x, y + 1)
            self.check_and_store_cell(cell, dest, new_coords)
        if not cell_value >> 3 & 1:
            new_coords = Vector2(x - 1, y)
            self.check_and_store_cell(cell, dest, new_coords)
