from src.utils.score import HighScore
from src.parsing.config import LevelConfig

class GameData:
    levels: list[LevelConfig]
    score: HighScore
    lives: int
