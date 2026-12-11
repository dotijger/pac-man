from dataclasses import dataclass
from typing import Self

@dataclass
class Rect:
    x: int
    y: int
    w: int
    h: int

    @classmethod
    def from_center(cls, cx: int, cy: int, w: int, h: int) -> Self:
        x = cx - w // 2
        y = cy - h // 2
        return cls(x, y, w, h)

    @property
    def center(self) -> tuple[int, int]:
        return (self.x + self.w // 2, self.y + self.h // 2)


    def contains(self, pos: tuple[int, int]) -> bool:
        px, py = pos
        return (self.x <= px < self.x + self.w
                and self.y <= py < self.y + self.h)

    def move(self, dx: int, dy: int) -> None:
        self.x += dx
        self.y += dy

    def inflate(self, dx: int, dy: int) -> Self:
        w = self.w + dx
        h = self.h + dy
        x = self.x - dx // 2
        y = self.y - dy // 2
        return type(self)(x, y, w, h)


