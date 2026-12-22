from src.utils.score import HighScore
from src.parsing.config import LevelConfig, GameConfig
from src.utils.assets import Assets
from mazegen import MazeGenerator
from src.error import PacManError

class LevelData:

    def __init__(self, config: LevelConfig) -> None:
        self.config = config
        self.maze: list[list[int]]
        self._generate_maze()
        # maybe also add amount of pacgums eaten here ?
        # and then maybe a small function that checks whether amount pacgums eaten == amount of pacgums

    def _generate_maze(self) -> None:
        w = self.config.width
        h = self.config.height
        entry = (w // 2, h // 2)
        try:
            mg = MazeGenerator(w, h, entry, entry, False, self.config.seed)
            mg.generate()
            self.maze = mg.maze
        except Exception as e:
            raise PacManError(f"Maze generation failed: {e}") from e


class GameData:

    def __init__(self, config: GameConfig, assets: Assets) -> None:
        self.config = config
        self.lives = config.lives
        self.score = HighScore()
        self.level_index = 0
        self.level = LevelData(config.levels[0])
        self.assets: Assets = assets
        self.timer = 0.0

    def next_level(self) -> bool:
        if self.level_index + 1 >= self.config.level_count:
            return False
        self.level_index += 1
        self.level = LevelData(self.config.levels[self.level_index])
        self.timer = 0.0
        return True

    def update(self, dt: float) -> None:
        self.timer += dt

        
