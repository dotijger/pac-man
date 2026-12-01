import pygame as pg

from parsing.parser import GameConfig
from scene.manager import SceneManager
from scene.menu import MenuScene

class GameEngine():

    def __init__(self, config: GameConfig) -> None:
        pg.init()
        self.config = config
        self.screen: pg.Surface = pg.display.set_mode(
                self.config.width, self.config.height)
        self.manager: SceneManager = SceneManager()
        self.clock: pg.time.Clock = pg.time.Clock()

    def run(self) -> None:
        self.manager._push(MenuScene(self.manager))
        self.manager.current.draw(self.screen)
        while not self.manager.is_empty:
            dt = self.clock.tick(60)
            for event in pg.event.get():
                if event.type == pg.QUIT:
                    return
                self.manager.current.handle_event(event)
            self.manager.current.update(dt)
            self.manager.current.draw(self.screen)
            pg.display.flip()
            self.manager.apply_pending()
