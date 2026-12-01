from __future__ import annotations
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING
import pygame as pg

if TYPE_CHECKING:
    from .manager import SceneManager


class Scene(ABC):

    def __init__(self, manager: SceneManager) -> None:
        self.manager = manager

    @abstractmethod
    def handle_event(self, event: pg.event.Event) -> None:
        pass

    @abstractmethod
    def update(self, dt: float) -> None:
        pass

    @abstractmethod
    def draw(self, screen: pg.Surface) -> None:
        pass
