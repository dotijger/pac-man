from src.graphics.display import LH, LW, Display, Surface
from src.utils.context import Context
from src.ui.text import Text

TOP_H: int = 24
BOTTOM_H: int = 24
BORDER: int = 4
MAZE_Y: int = TOP_H + BORDER
MAZE_H: int = LH - TOP_H - BOTTOM_H - 2 * BORDER

class Hud(BaseObject):

    def __init__(self, game_data: GameData, maze_rect: Rect) -> None:
        self.data = game_data
        self.maze_rect = maze_rect
        self.maze_border_rect = maze_rect.inflate(BORDER * 2, BORDER * 2)
        self.maze_border: Surface
        self.hud_objects: list[TextObject]

    def build(self, context: Context) -> None:
        s, v, t = context.screen, context.vocab, context.theme
        lives = self.data.lives
        score = self.data.score.points
        time = self.data.level.time
        level = self.data.level_index + 1
        hud_score = TextObject(s, (v.get('hud_score') + f" {score}"),
                               TextSize.SMALL, t.HUD_TEXT, t.HUD_TEXT)
        hud_level = TextObject(s, (v.get('hud_level') + f" {level}"),
                               TextSize.SMALL, t.HUD_TEXT, t.HUD_TEXT)
        hud_time = TextObject(s, (v.get('hud_time') + f" {time}"),
                               TextSize.SMALL, t.HUD_TEXT, t.HUD_TEXT)
        self.maze_border = s.make_box(self.maze_border_rect.w, self.maze_border_rect.h,
                                      t.HUD_TEXT)

    def draw(self, screen: Display) -> None:
        screen.draw(self.)
