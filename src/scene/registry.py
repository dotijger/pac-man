from src.scene.manager import SceneFactory
from src.scene.start import StartScene
from src.scene.menu import MenuScene
from src.scene.game import GameScene
# from src.scene.settings import SettingsScene
# from src.scene.howto import HowToScene
# from src.scene.score import ScoreScene
# from src.scene.end import WinScene, LoseScene

SCENES: dict[str, SceneFactory] = {
        'start': StartScene,
        'menu': MenuScene,
        'game': GameScene,
        # 'settings': SettingsScene,
        # 'howto': HowToScene,
        # 'scores': ScoreScene,
        # 'win': WinScene,
        # 'lose': LoseScene,
        }
