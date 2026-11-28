import json
from pydantic import BaseModel

class GameConfig(BaseModel):
    highscore_filename: str = Field()
    level: list[int] = []
    width: int = 800
    height: int = 600
    lives: int = 3
    pacgum: int = 42
    points_per_pacgum: int = 10
    points_per_super_pacgum: int = 50
    points_per_ghost: int = 200
    seed: int = 42
    level_max_time: int = 90

class Parser():

    def __init__(self, path: str) -> None:
        self.path: str = path

    def _read_path(self) -> GameConfig:


    def parse(self) -> GameConfig:
        return self._read_path()
