from src.base.object import BaseObject
from src.base.data import GameData
from src.graphics.display import Surface, Display
from src.graphics.rect import Rect
from src.ui.layout import Layout, TILE


class Maze(BaseObject):

    def __init__(self, data: GameData) -> None:
        self.grid: list[list[int]] = data.level.maze
        self.tiles: dict[str, Surface] = data.context.assets.tiles
        self.layout: Layout = Layout.for_maze(self.grid)
        super().__init__(self.layout.maze)

    def draw(self, screen: Display) -> None:
        for row, cells in enumerate(self.grid):
            for col, value in enumerate(cells):
                screen.draw(self.tiles[value], self.rect.x + col * TILE,
                            self.rect.y + row * TILE)
