from .base import Object
from src.graphics.rect import Rect
from src.graphics.display import Display, Surface
from src.graphics.theme import Theme, RGB, ButtonTheme

class TextObject(Object):

    def __init__(self,
                 screen: Display,
                 text: str,
                 cx: int,
                 cy: int,
                 small: bool,
                 color: RGB,
                 focus: RGB,
                 centered: bool = False
                 ) -> None:
        width = screen.text_render.width(text, small)
        height = screen.text_render.height(text, small)
        self.rect = Rect.from_center(cx, cy, width, height)
        super().__init__(screen, self.rect)
        self.text = text
        self.small: bool = small
        self.color = color
        self.focus = focus
        self.centered = centered
        self.focused: bool = False

    def draw(self,
             screen: Surface) -> None:
        if self.centered:
            if self.focused:
                screen.draw_centered_text(self.text, self.x, self.y, self.small, self.focus)
            else:
                screen.draw_centered_text(self.text, self.x, self.y, self.small, self.color)
        else:
            if self.focused:
                screen.draw_text(self.text, self.x, self.y, self.small, self.focus)
            else:
                screen.draw_text(self.text, self.x, self.y, self.small, self.color)


