from abc import ABC, abstractmethod
from src.graphics.display import Display
from src.graphics.rect import Rect

class Object(ABC):
    """Base object where x and y are the pixel coordinates on the
    display window."""
    def __init__(self, screen: Display, rect: Rect) -> None:
        self.screen: Display = screen
        self.rect = rect

    def handle_mouse(self, pos: tuple[int, int]) -> None:
        pass

    def handle_click(self, pos: tuple[int, int]) -> None:
        pass

    def handle_key(self, pos: tuple[int, int]) -> None:
        pass

    def update(self, dt: float) -> None:
        pass

    @abstractmethod
    def draw(self, screen: Surface) -> None:
        pass
