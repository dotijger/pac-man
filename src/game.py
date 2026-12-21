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
from src.scene.registry import SCENES
from src.utils.context import Settings, Context

class GameEngine:

    def __init__(self, config: GameConfig,
                 asset_path: Path = Path('assets'),
                 vocab_path: Path = Path('assets/texts/game_text.csv')) -> None:
        pg.init()
        self.config = config
        self.screen = Display("Pac-Man")
        self.vocab = Vocab(vocab_path, config.language)
        self.clock: Clock = Clock()
        self.theme = Theme()
        self.assets: Assets = Assets(asset_path, self.screen)
        self.settings: Settings = {}
        self.context = Context(
                screen=self.screen,
                theme=self.theme,
                vocab=self.vocab,
                assets=self.assets,
                config=self.config,
                settings=self.settings,
                )
        self.manager: SceneManager = SceneManager(self.context, SCENES)
        self.mouse_visible: bool = False
        self.mouse_pos: tuple[int, int] | None = None

    def run(self) -> None:
        self.manager._push(StartScene(self.manager))
        while not self.manager.is_empty:
            scene = self.manager.current
            if not scene.built:
                scene.build(self.context)
                scene.built = True
            dt = self.clock.tick(60)
            self.screen.get_events()
            scene.handle_mouse(self.screen.mouse_pos())
            if self.mouse_pos is None:
                self.mouse_pos = self.screen.mouse_pos()
            else:
                if self.mouse_pos != self.screen.mouse_pos():
                    self.mouse_visible = True
                    self.mouse_pos = self.screen.mouse_pos()
            for event in self.screen.key_events():
                self.mouse_visible = False
                scene.handle_key(event)
            for click in self.screen.click_events():
                self.mouse_visible = True
                scene.handle_click(click)
            scene.update(dt)
            if self.mouse_visible:
                pg.mouse.set_visible(True)
            else:
                pg.mouse.set_visible(False)
            self.screen.clear()
            scene.draw(self.screen)
            pg.display.flip()
            self.manager.apply_pending()
