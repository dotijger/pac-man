import pygame as pg

from src.graphics import Display
from src.parsing.config import GameConfig
from src.scene.manager import SceneManager
from src.scene.start import StartScene
from src.clock.clock import Clock
from src.graphics.theme import Theme

class GameEngine:

    def __init__(self, config: GameConfig) -> None:
        pg.init()
        self.config = config
        self.screen = Display("Pac-Man")
        self.manager: SceneManager = SceneManager()
        self.clock: Clock = Clock()
        self.theme = Theme()

    def run(self) -> None:
        self.manager._push(StartScene(self.manager))
        self.manager.current.draw(self.screen)
        while not self.manager.is_empty:
            scene = self.manager.current
            if not scene.built:
                scene.build(self.screen, self.theme)
                scene.built = True
            dt = self.clock.tick(60)
            self.screen.get_events()
            scene.handle_mouse(self.screen.mouse_pos())
            for event in self.screen.key_events():
                scene.handle_key(event)
            for click in self.screen.click_events():
                scene.current.handle_click(click)
            scene.update(dt)
            self.screen.clear()
            scene.draw(self.screen)
            pg.display.flip()
            self.manager.apply_pending()
