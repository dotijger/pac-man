from abc import ABC, abstractmethod
from src.graphics.display import Display
from src.graphics.rect import Rect
from src.base.direction import Direction
from src.utils.math import Vector2

import pygame as pg


class BaseObject(ABC):
    """Base object class for the pac-man project.
    Has an update() and draw method as every frame this method gets
    called on every object of the game. Every object needs to be
    able to be drawn and updated based on time since start of the game."""

    def __init__(self, rect: Rect) -> None:
        self.rect = rect

    def update(self, dt: float) -> None:
        """Updates based on frame, default = nothing"""

    @abstractmethod
    def draw(self, screen: Display) -> None:
        """Draws to the screen, mandatory for every object in game."""
        pass


class BaseInteractable(BaseObject):
    """Base object child class with added functionality of 
    interaction / handling user input."""

    def handle_mouse(self, pos: tuple[int, int]) -> None:
        pass

    def handle_click(self, pos: tuple[int, int]) -> None:
        pass

    def handle_key(self, event: pg.event.Event) -> None:
        pass


class BaseMovable(BaseObject):
    """Base object child class with added functionality of
    being a movable object based on direction."""
    
    def __init__(self, rect: Rect, pos: Vector2, speed: float,
                 direction: Direction = Direction.UP) -> None:
        super().__init__(rect)
        self.pos = pos
        self.speed = speed
        self.direction: Direction = direction

    def change_direction(self, direction: Direction) -> None:
        self.direction = direction

    def step(self, dt: float) -> None:
        """Advance pos along the current set direction."""
        d = self.speed * dt
        self.pos.x += self.direction.dx * d
        self.pos.y += self.direction.dy * d

    def sync_rect(self, x: int, y: int) -> None:
        """Place the rect's centre at pixel (x, y).
        Necessary that if pos x,y are used, they are first converted
        to x,y in pixels, not cells.
        Only maze/board knows origin / tile size."""
        self.rect.move_to(x, y)

class Collidable:
    """MIX IN -- not a baseobject child class.

    It only adds behavior to an object class and expects the class
    it is mixed into to set self.pos (vector2/maze cells)"""
    pos: Vector2
    radius: float = 0.4 # in cells; override per class if needed
    
    def collides(self, other: "Collidable") -> bool:
        """Checks whether this collidable object collides
        with another collidable object."""
        dx = self.pos.x - other.pos.x
        dy = self.pos.y - other.pos.y
        r = self.radius + other.radius
        return dx * dx + dy * dy < r * r

    def cell(self) -> tuple[int, int]:
        """The maze cell this object is mainly in"""
        return round(self.pos.x), round(self.pos.y)
       
