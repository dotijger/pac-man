import pygame as pg

from src.graphics import Display
from src.parsing.parser import GameConfig
from src.scene.manager import SceneManager
from src.scene.start import StartScene

class GameEngine():

    def __init__(self, config: GameConfig) -> None:
        pg.init()
        self.config = config
        self.screen = Display("Pac-Man")
        self.manager: SceneManager = SceneManager()
        self.clock: pg.time.Clock = pg.time.Clock()

    def run(self) -> None:
        self.manager._push(StartScene(self.manager))
        self.manager.current.draw(self.screen)
        while not self.manager.is_empty:
            dt = self.clock.tick(60)
            self.screen.get_events()
            self.manager.current.handle_mouse(self.screen.mouse_pos())
            for event in self.screen.key_events():
                self.manager.current.handle_key(event)
            for click in self.screen.click_events():
                self.manager.current.handle_click(click)
            self.manager.current.update(dt)
            self.manager.current.draw(self.screen)
            pg.display.flip()
            self.manager.apply_pending()
