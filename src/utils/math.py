from dataclasses import dataclass


@dataclass
class Vector2():
    x: int
    y: int

    def distance_to_other(self, other: 'Vector2') -> float:
        return (((self.x - other.x) ** 2) + ((self.y - other.y) ** 2)) ** .5

    def __iter__(self):
        return iter((self.x, self.y))

    def __repr__(self) -> str:
        return(f"{tuple((self.x, self.y))}")
