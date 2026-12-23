from dataclasses import dataclass
from src.graphics.display import LH, LW
from src.graphics.rect import Rect

TILE: int = 16
CHAR: int = 8
GAP: int = 8
MAX_LIVES: int = 5
MIN_HUD_W: int = len("PUNTOS 123456") * CHAR + GAP + MAX_LIVES * TILE
BAR_H: int = 24 # one upper one lower: 8 gap 8 text 8 margin
BORDER: int = 4
MARGIN: int = 8

@dataclass(frozen=True)
class Layout:
    frame: Rect
    maze: Rect
    hud: Rect

    @classmethod
    def for_maze(cls, maze: list[list[int]]) -> "Layout":
        tiles_h = len(maze)
        tiles_w = len(maze[0])
        frame = Rect.from_center(LW // 2, LH // 2,
                                 tiles_w * TILE + 2 * BORDER,
                                 tiles_h * TILE + 2 * BORDER)
        maze = frame.inflate(-2 * BORDER, -2 * BORDER)
        hud = Rect.from_center(LW // 2, LH // 2,
                               max(frame.w, MIN_HUD_W), frame.h + 2 * BAR_H)
        return cls(frame, maze, hud)
