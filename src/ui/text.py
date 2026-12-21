from src.base.object import BaseObject
from src.graphics.rect import Rect
from src.graphics.display import Display, Surface
from src.graphics.theme import Theme, RGB, ButtonTheme
from src.graphics.text import TextSize

class TextObject(BaseObject):

    def __init__(self,
                 screen: Display,
                 text: str,
                 size: TextSize,
                 color: RGB,
                 focus: RGB,
                 centered: bool = True,
                 blink: float | None = None,
                 ) -> None:
        """Text at (x, y): its centre if centered, else its top-left."""
        w = screen.text_render.width(text, size)
        h = screen.text_render.height(size)
        if centered:
            rect = Rect.from_center(0, 0, w, h)
        else:
            rect = Rect(0, 0, w, h)
        super().__init__(rect)
        self.text = text
        self.size = size
        self.color = color
        self.focus = focus
        self.focused = False
        self.blink = blink
        self._timer = 0.0
        self.visible = True

    def move_to(self, cx: int, cy: int) -> None:
        self.rect.move_to(cx, cy)

    def update(self, dt: float) -> None:
        if self.blink is None:
            return
        self._timer += dt
        if self._timer >= self.blink:
            self._timer -= self.blink
            self.visible = not self.visible

    def draw(self, screen: Display) -> None:
        if not self.visible:
            return
        color = self.focus if self.focused else self.color
        screen.draw_text(self.text, self.rect.x, self.rect.y,
                         self.size, color)
