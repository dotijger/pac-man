from src.graphics.display import Display
from src.scene.start import StartScene, MenuScene
from src.game import GameEngine
from src.parsing.config import GameConfig

def main() -> None:
    ge = GameEngine(GameConfig())
    ge.run()



if __name__ == '__main__':
    main()
