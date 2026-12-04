from abc import ABC, abstractmethod
from pydantic import BaseModel
from src.graphics.rect import Rect
import pygame as pg
from pygame import surfarray
import numpy as np


class Game_Object(ABC):

    def __init__(self, img: pg.Surface, pos: tuple[int, int]) -> None:
        self.image = img
        self.pos = pos
        self.array:np.ndarray = surfarray.array2d(self.image)
        rect = img.get_rect()
        self.rect = Rect(rect.left, rect.top, rect.width, rect.height)
        

    @abstractmethod
    def draw(self) -> np.ndarray:  # for insertion maybe?
        pass

    @abstractmethod
    def handle_event(self, event: pg.Event):
        pass
