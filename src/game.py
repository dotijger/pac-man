import pygame as pg
from pathlib import Path

from src.graphics import Display
from src.parsing.config import GameConfig
from src.scene.manager import SceneManager
from src.scene.start import StartScene
from src.clock.clock import Clock
from src.graphics.theme import Theme
from src.utils.vocab import Vocab
from src.utils.assets import Assets

class GameEngine:

    def __init__(self, config: GameConfig,
                 asset_path: Path = Path('assets'),
                 vocab_path: Path = Path('assets/texts/game_text.csv')) -> None:
        pg.init()
        self.config = config
        self.screen = Display("Pac-Man")
        self.vocab = Vocab(vocab_path, config.language)
        self.manager: SceneManager = SceneManager()
        self.clock: Clock = Clock()
        self.theme = Theme()
        self.assets: Assets = Assets(asset_path, self.screen)

    def run(self) -> None:
        self.manager._push(StartScene(self.manager))
        while not self.manager.is_empty:
            scene = self.manager.current
            if not scene.built:
                scene.build(self.screen, self.theme, self.vocab, self.assets)
                scene.built = True
            dt = self.clock.tick(60)
            self.screen.get_events()
            scene.handle_mouse(self.screen.mouse_pos())
            for event in self.screen.key_events():
                scene.handle_key(event)
            for click in self.screen.click_events():
                scene.handle_click(click)
            scene.update(dt)
            self.screen.clear()
            scene.draw(self.screen)
            pg.display.flip()
            self.manager.apply_pending()
