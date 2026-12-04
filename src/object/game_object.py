from abc import ABC, abstractmethod
from typing import Any
from pydantic import BaseModel
from src.graphics.rect import Rect
import pygame as pg
from pygame import surfarray
import numpy as np
from enum import Enum


class Game_Layer(Enum):
    UI = 0
    PLAYER = 1
    INTERACTABLE = 2
    GHOSTS = 3

class Game_Object(ABC):
    layer: Game_Layer = Game_Layer.UI

    def __init__(self, img: pg.Surface, pos: tuple[int, int]) -> None:
        self.image = img
        self.pos = pos
        self.array:np.ndarray = np.where(
            surfarray.array2d(self.image) > 0, 0, self.layer.value)
        rect = img.get_rect()
        self.rect = Rect(rect.left, rect.top, rect.width, rect.height)
        

    def draw(self) -> None:
        # draw based on pos
        pass

    @abstractmethod
    def handle_event(self, event: pg.Event):
        # input event resolution ie movement and clicking. plus potential hit_reg
        pass


class Ui_Object(Game_Object):
    layer = Game_Layer.UI

    def handle_event(self, event: pg.Event):
        return super().handle_event(event)