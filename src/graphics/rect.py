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

    @classmethod
    def union(cls, rects: list[Rect]) -> Self:
        left = min(r.x for r in rects)
        top = min(r.y for r in rects)
        right = max(r.x + r.w for r in rects)
        bottom = max(r.y + r.h for r in rects)
        return cls(left, top, right - left, bottom - top)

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

    def move_to(self, cx: int | None, cy: int | None) -> None:
        if cx:
            self.x = cx - self.w // 2
        if cy:
            self.y = cy - self.h // 2

    def __iter__(self):
        return iter(((self.x, self.y),
                     (self.x,  self.y + self.h),
                     (self.x + self.w,  self.y),
                     (self.x + self.w,  self.y + self.h)))


