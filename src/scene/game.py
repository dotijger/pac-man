from src.base.data import GameData
from src.base.scene import Scene
from src.scene.manager import SceneManager
from src.ui.menu import Menu
from src.base.object import BaseObject
from src.utils.context import Context
from src.utils.vocab import Vocab
from src.utils.highscore import HighScore
from src.graphics.display import Display, Surface
from src.graphics.rect import Rect
from src.graphics import keys
from src.graphics.theme import Theme
from src.parsing.config import LevelConfig, GameConfig
from src.ui.utils import scene_row
from src.ui.gamehud import Hud
from src.ui.maze import Maze


class GameHud:

    def __init__(self, config: GameConfig, context: Context) -> None:
        self.game_data: GameData = GameData(config, context)
        # self.game: Game_Object = Game_Object(self.game_data)
        self.hud: Hud = Hud(self.game_data, context)
        self.maze: Maze = Maze(self.game_data)
        self.over: bool = False
        self.current: int = self.game_data.level_index

    def handle_key(self, key: int) -> None:
        pass
        # self.game.handle_key(key)

    def draw(self, screen: Display) -> None:
        self.hud.draw(screen)
        self.maze.draw(screen)
        # self.game.draw(screen)

    def update(self, dt: float) -> None:
        """Updates the game data (timer), game itself (positions etc),
        and the hud information."""
        self.game_data.update(dt)
        if self.current != self.game_data.level_index:
            self.current = self.game_data.level_index
            self.maze = Maze(self.game_data)
        # self.game.update(dt)
        self.hud.update(dt)


class GameScene(Scene):

    def __init__(self, manager: SceneManager) -> None:
        super().__init__(manager)
        self.config: GameConfig = manager.context.config
        self.game_hud: GameHud
        self.menu: Menu

    @property
    def paused(self) -> bool:
        return self.game_hud.game_data.paused

    def pause(self) -> None:
        self.game_hud.game_data.paused = not self.game_hud.game_data.paused

    def build(self, context: Context) -> None:
        self.game_hud = GameHud(self.config, context)
        s, v, t, a = context.screen, context.vocab, context.theme, context.assets
        resume = scene_row(s, v.get('pause_resume'),
                           'play', t.BUTTON)
        settings = scene_row(s, v.get('menu_settings'),
                             'settings', t.BUTTON)
        quit_menu = scene_row(s, v.get('pause_quit_menu'),
                              'quit_menu', t.BUTTON)
        quit_desktop = scene_row(s, v.get('pause_quit_desktop'),
                                 'quit_full', t.BUTTON)
        rows = [resume, settings, quit_menu, quit_desktop]
        cx, cy = s.center
        self.menu = Menu(s, cx, cy, rows, t.MENU)

    def update(self, dt: float) -> None:
        self.game_hud.update(dt)
        self.menu.update(dt)
    #def win(self) -> None:
    #    winscene = WinScene(self.manager)
    #    self.manager.push(winscene)
    #   while True:
     #       if winscene.set == True:
     #           break
      #  self.score.set_name(winscene.name)
       # self.score.add_score()

    def handle_action(self, action: str | None) -> None:
        if action == 'pause':
            self.pause()
        elif action == 'play':
            self.pause()
        elif action == 'settings':
            self.manager.push('settings')
        elif action == 'quit_menu':
            self.manager.replace('menu')
        elif action == 'quit_full':
            self.manager.pop()

    def handle_mouse(self, pos: tuple[int, int]) -> None:
        if self.paused:
            self.menu.handle_mouse(pos)
            self.handle_action(self.menu.take_action())

    def handle_click(self, pos: tuple[int, int]) -> None:
        if self.paused:
            self.menu.handle_click(pos)
            self.handle_action(self.menu.take_action())

    def handle_key(self, key: int) -> None:
        if self.paused:
            if key in keys.BACK:
                self.handle_action('play')
            else:
                self.menu.handle_key(key)
                self.handle_action(self.menu.take_action())
        else:
            if key in keys.BACK:
                self.handle_action('pause')
            else:
                self.game_hud.handle_key(key)

    def draw(self, screen: Display) -> None:
        self.game_hud.draw(screen)
        if self.paused:
            screen.draw_overlay(140)
            #self.menu_title.draw(screen)
            self.menu.draw(screen)
