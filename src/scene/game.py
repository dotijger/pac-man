from src.scene.base import Scene
from src.scene.manager import SceneManager
from src.ui.menu import Menu
from src.base.object import BaseObject
from src.utils.context import Context
from src.utils.vocab import Vocab
from src.utils.assets import Assets
from src.utils.highscore import HighScore
from src.graphics.display import Display, Surface
from src.graphics.rect import Rect
from src.graphics import keys
from src.graphics.theme import Theme
from src.parsing.config import LevelConfig, GameConfig
from src.ui.utils import scene_row


from mazegen import MazeGenerator 

# use Vector2 for game positions -> x and y are cells in the maze
# use Map_Scene list[int[int]] for the map coordinates
# use Game_Object (or GameObject2 with my additions) for the game objects)

def get_maze(w: int, h: int, seed: int) -> list[list[int]]:
    middle = (w // 2, h // 2)
    mg = MazeGenerator(w, h, middle, middle, seed=seed)
    mg.generate()
    return mg.maze

class Hud(BaseObject):


class GameHud(BaseObject):

    def __init__(self, screen: Display, rect: Rect,
                 config: GameConfig,
                 vocab: Vocab, assets: Assets, level_no: int) -> None:
        super().__init__(screen, rect)
        self.maze: list[list[int]] = get_maze(config.width, config.height, config.seed)
        self.game: Game = Game()
        self.hud: Hud = Hud()
        self.assets: Assets = assets
        self.maze_w: int = config.width
        self.maze_h: int = config.height
        self.over: bool = False

    
    def _draw_maze(self, screen: Display) -> None:
        pixel_w = self.maze_w * 16
        pixel_h = self.maze_h * 16
        cx, cy = screen.center
        maze_rect = Rect.from_center(cx, cy, pixel_w, pixel_h)
        ox, oy = maze_rect.x, maze_rect.y
        for gy, row in enumerate(self.maze):
            for gx, cell in enumerate(row):
                screen.draw(self.assets.tiles[cell], ox + gx * 16, oy + gy * 16)

    def draw(self, screen: Display) -> None:
        self._draw_maze(screen)
        self.game.draw(screen)
        self.hud.draw(screen)

    def update(self, dt: float) -> None:
        self.game.update(dt)
        self.hud.update(dt)


class GameScene(Scene):

    def __init__(self, manager: SceneManager) -> None:
        super().__init__(manager) # super already assigns built = False and manager
        self._objects: list[BaseObject] = []
        self.config: GameConfig = manager.context.config
        self.game_hud: GameHud
        self.menu: Menu
        self.lives: int = self.config.lives
        self.level: int = 1
        self.final_level: int = self.config.level
        self.score: HighScore = HighScore(self.config.highscore_filename)
        self.paused: bool = False
        self.time: float = self.config.level_max_time
        self.clock: float = self.time

    def out_of_time(self) -> None:
        pass

    def win(self) -> None:
        winscene = WinScene(self.manager)
        self.manager.push(winscene)
        while True:
            if winscene.set == True:
                break
        self.score.set_name(winscene.name)
        self.score.add_score()

    def rebuild(self) -> None:
        self.game.next_level(self.level)
        self.clock = self.time

    def next_level(self) -> None:
        if self.level == self.final_level:
            self.win()
        else:
            self.level += 1
            self.rebuild()

    def build(self, context: Context) -> None:
        s, v, t, a = context.screen, context.vocab, context.theme, context.assets
        self.game = Game(s, Rect.from_center(), self.config,
                         v, a, self.level)
        # this is where i left off -- in gamescene figuring out both how to give game a rect / thinking of how to do layout - think logical W and H!)
        resume = scene_row(s, v.get('pause_resume'),
                           'play', t.BUTTON)
        settings = scene_row(s, v.get('menu_settings'),
                             'settings', t.BUTTON)
        quit_menu = scene_row(s, v.get('pause_quit_menu'),
                              'quit_menu', t.BUTTON)
        quit_desktop = scene_row(s, v.get('pause_quit_desktop'),
                                 'quit_full', t.BUTTON)
        rows = [resume, settings, quit_menu, quit_desktop]
        cx, cy = screen.center
        self.menu = Menu(screen, cx, cy, rows, t.MENU)

    def handle_action(self, action: str | None) -> None:
        if action == 'pause':
            self.paused = True
        elif action == 'play':
            self.paused = False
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
            self.menu.handle_mouse(pos)
            self.handle_action(self.menu.take_action())

    def handle_key(self, key: int) -> None:
        if self.paused:
            # do we want to be able to esc in pause menu and then go back to main menu?
            self.menu.handle_key(key)
        else:
            if key in keys.BACK:
                if not self.paused:
                    self.handle_action('pause')
                else:
                    self.handle_action('play')
            self.game.handle_key(key)

    def update(self, dt: float) -> None:
        self.clock -= dt
        if self.clock <= 0.0:
            self.out_of_time()
        if self.game.over:
            if self.game.won:
                self.win()
            else:
                self.lose()
        if self.paused:
            self.gamehud.game.pause()
            return
        self.gamehud.update(dt)
        self.menu_title.update(dt)

    def draw(self, screen: Display) -> None:
        self.game.draw(screen)
        if self.paused:
            screen.draw_overlay(140)
            self.menu_title.draw(screen)
            self.menu.draw(screen)
