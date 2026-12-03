import pygame as pg

from parsing.parser import GameConfig

from clock import Clock # need to make a clock class that will tick 1 / fps (sleep)
from graphics import Display

from scene.manager import SceneManager
from scene.menu import MenuScene


# not sure if we need a gameengine class even ?
# design choice now is that scenes have a def handle_event(pg.event.Event | tuple[int, int], str)
# also all need to have a def check_mouse_pos(tuple[int, int])
# then also a def update(dt: float)
# and of course def draw(display: Display) (instead of draw(screen: pg.Surface))

class GameEngine:

    def __init__(self, display: Display, config: GameConfig) -> None:
        pg.init()
        self.config = config
        self.display: Display = Display('Pac-Man')
        if self.config.resolution != 'auto':
            self.display.set_scale(self.config.resolution)
        self.manager: SceneManager = SceneManager()
        self.clock: Clock = Clock()

    def run(self, fps: int = 60) -> None:
        self.manager._push(MenuScene(self.manager))
        self.manager.current.draw(self.display)
        while not self.manager.is_empty:
            dt = self.clock.tick(fps)
            self.display.get_events()
            if self.display.key_events:
                for e in self.display.key_events:
                    self.manager.current.handle_event(e, 'key')
            if self.display.click_events:
                for e in self.display.click_events:
                    self.manager.current.handle_event(e, 'click')
            self.manager.current.check_mouse_pos(self.display.mouse_pos)
            self.manager.current.update(dt)
            self.manager.current.draw(self.screen)
            self.display.flip()
            self.manager.apply_pending()
