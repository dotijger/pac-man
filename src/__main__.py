from .game import GameEngine

class GameConfig(BaseModel):
    highscore_filename: str = Field(default="highscores")
    level: int = Field(default=5, ge=1, le=10)
    width: int = Field(default=20, ge=1)
    height: int = Field(default=20, ge=1)
    lives: int = Field(default=3, ge=1, le=5)
    pacgum: int = Field(default=42, ge=0)
    points_per_pacgum: int = Field(default=10, ge=0)
    points_per_super_pacgum: int = Field(default=50, ge=0)
    points_per_ghost: int = Field(default=200, ge=0)
    seed: int = Field(default=42)
    level_max_time: int = Field(default=90, ge=0)

config = GameConfig()

def main():
    game = GameEngine(config)
    game.run()

if __name__ == "__main__":
    try:

