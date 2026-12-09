from dataclasses import dataclass

@dataclass
class Rect:
    x: int
    y: int
    w: int
    h: int

    def contains(self, px: int, py: int) -> bool:
        return self.x <= px < self.x + self.w and self.y <= py < self.y + self.h

    def move(self, dx: int, dy: int):
        self.x += dx
        self.y += dy

    def __iter__(self):
        return iter(((self.x, self.y),
                     (self.x,  self.y + self.h),
                     (self.x + self.w,  self.y),
                     (self.x + self.w,  self.y + self.h)))
