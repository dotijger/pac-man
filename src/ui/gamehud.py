from src.base.object import BaseObject
from src.base.data import GameData
from src.graphics.display import LH, LW, Display, Surface
from src.graphics.text import TextSize
from src.utils.context import Context
from src.ui.layout import Layout, TILE, CHAR, MARGIN, BORDER


class Hud(BaseObject):

    def __init__(self, game_data: GameData, context: Context) -> None:
        self.data = game_data
        self.current: int = self.data.level_index
        self.context: Context = context
        self.layout: Layout = Layout.for_maze(self.data.level.maze)
        self.life_icon = context.assets.items['heart']
        super().__init__(self.layout.hud)
        self.border = self._make_border()

    def _make_border(self) -> None:
        t = self.context.theme
        frame = self.layout.frame
        return self.context.screen.make_box(
                frame.w, frame.h, t.BACKGROUND, t.HUD_TEXT, BORDER)

    def update(self, dt: float) -> None:
        if self.current == self.data.level_index:
            return
        self.current = self.data.level_index
        self.layout = Layout.for_maze(self.data.level.maze)
        self.rect = self.layout.hud
        self.border = self._make_border()

    def draw(self, screen: Display) -> None:
        v, c = self.context.vocab, self.context.theme.HUD_TEXT
        small = TextSize.SMALL
        left, right = self.rect.x, self.rect.x + self.rect.w
        bottom = self.rect.y + self.rect.h
        top_y = self.rect.y + MARGIN
        bottom_y = bottom - MARGIN - CHAR
        lives_y = bottom - 4 - TILE

        level = f"{v.get('hud_level')} {self.data.level_index + 1}"
        time = f"{v.get('hud_time')} {int(self.data.time):>3}"
        score = f"{v.get('hud_score')} {self.data.score.points}"

        screen.draw(self.border, self.layout.frame.x, self.layout.frame.y)
        screen.draw_text(level, left, top_y, small, c)
        screen.draw_text(time, right - len(time) * CHAR, top_y, small, c)
        screen.draw_text(score, left, bottom_y, small, c)

        lives_x = right - self.data.lives * TILE
        for i in range(self.data.lives):
            screen.draw(self.life_icon, lives_x + i * TILE, lives_y)
