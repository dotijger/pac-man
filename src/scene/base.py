from __future__ import annotations
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING
import pygame as pg

from src.graphics.display import Display
from src.utils.vocab import Vocab
from src.utils.assets import Assets


if TYPE_CHECKING:
    from .manager import SceneManager


class Scene(ABC):

    def __init__(self, manager: SceneManager) -> None:
        self.manager: SceneManager = manager
        self.built: bool = False

    def build(self, screen: Display, vocab: Vocab, assets: Assets) -> None:
        pass

    @abstractmethod
    def handle_mouse(self, pos: tuple[int, int]) -> None:
        pass


    @abstractmethod
    def handle_click(self, pos: tuple[int, int]) -> None:
        pass


    @abstractmethod
    def handle_key(self, event: pg.event.Event) -> None:
        pass

    @abstractmethod
    def update(self, dt: float) -> None:
        pass

    @abstractmethod
    def draw(self, screen: pg.Surface) -> None:
        pas
