from .base import Object
from src.graphics.rect import Rect
from src.graphics.display import Surface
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


class ButtonObject(Object):

    def __init__(self,
                 screen: Display,
                 cx: int,
                 cy: int,
                 label: str,
                 small: bool,
                 w: int,
                 h: int,
                 theme: ButtonTheme
                 ) -> None:
        """Button object init. Initializaing pos at 0,0 in self.rect"""
        x = cx - w // 2 # top left x and y
        y = cy - h // 2
        self.rect: Rect = Rect.from_center(cx, cy, w, h)
        super().__init__(screen, self.rect)
        self.rect: Rect = Rect(x, y, w, h)
        self.text: TextObject = TextObject(
                screen,
                label,
                cx,
                cy,
                small,
                theme.TEXT,
                theme.TEXT_FOCUS)
        self.theme: ButtonTheme = theme
        self.center: tuple[int, int] = (cx, cy)
        self.focused: bool = False

        self._boxes: dict[tuple[bool, bool], Surface] = {}
        for focused in (False, True):
            for active in (False, True):
                self._boxes[(focused, active)] = screen.make_box(
                w, h,
                theme.FILL_FOCUS if focused else theme.FILL,
                theme.BORDER_FOCUS if active else theme.BORDER,
                theme.BORDER_WIDTH)

    def hits(self, pos: tuple[int, int]) -> bool:
        return self.rect.contains(pos)

    def draw(self, screen: Surface) -> None:
        box = self._boxes[(self.focused, self.active)]
        screen.draw(box, self.rect.x, self.rect.y)
        self.text.draw(screen)

    def set_focus(self, activate: bool) -> None:
        if activate:
            self.focused = True
            self.text.focused = True
        else:
            self.focused = False
            self.text.focused = False

    @property
    def active(self) -> bool:
        """Default for Scene Buttons so they just return False"""
        return False

    @abstractmethod
    def activate(self) -> str | None:
        """Activates either scene transition or setting;
        whatever button is meant to do."""
        pass


