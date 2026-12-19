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

    def __init__(self, screen: Display, rect: Rect) -> None:
        self.screen: Display = screen
        self.rect = rect

    @abstractmethod
    def update(self, dt: float) -> None:
        pass

    @abstractmethod
    def draw(self, screen: Display) -> None:
        pass


class BaseInteractable(BaseObject):
    """Base object child class with added functionality of 
    interaction / handling user input."""

    @abstractmethod
    def handle_mouse(self, pos: tuple[int, int]) -> None:
        pass

    @abstractmethod
    def handle_click(self, pos: tuple[int, int]) -> None:
        pass

    @abstractmethod
    def handle_key(self, event: pg.event.Event) -> None:
        pass


class BaseMovable(BaseObject):
    """Base object child class with added functionality of
    being a movable object based on direction."""
    
    def __init__(self, screen: Display, rect: Rect,
                 direction: Direction = Direction.UP) -> None:
        super().__init__(screen, rect)
        self.direction: Direction = direction

    def change_direction(self, direction: Direction) -> None:
        self.direction = direction


class BaseCollision(BaseObject):
    """Base object child class with added functionality of
    being a collidable object based on rect position."""

    def __init__(self, screen: Display, rect: Rect, pos: Vector2) -> None:
        super().__init__(screen, rect)
        self.pos = self.pixel_to_vector(self.rect.x, self.rect.y)

    def _update_rect_position(self) -> None:
        """Checks the current self.pos vector2 position and
        makes sure the rect object is updated accordingly so
        drawing is correct."""
    
    def collision(self, pos: tuple[int, int]) -> bool:
        """Checks whether the x and y PIXEL coordinates are within the rect
        of the object."""
        return self.rect.contains(pos)

    def vector_to_pixel(self, pos: Vector2) -> tuple[int, int]:
        """Returns x,y pixel coordinates of the object
        based on the vector2 position of the object."""


    def pixel_to_vector(self, pos: tuple[int, int]) -> Vector2:
        """Returns the vector2 position based on the x,y
        pixel coordinates given."""
