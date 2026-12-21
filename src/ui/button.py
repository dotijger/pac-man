from src.base.object import BaseObject
from src.graphics.rect import Rect
from src.graphics.display import Display, Surface
from src.graphics.theme import ButtonTheme
from src.graphics.text import TextSize
from src.ui.text import TextObject

from abc import abstractmethod


class ButtonObject(BaseObject):
 
    def __init__(self,
                 screen: Display,
                 label: str,
                 size: TextSize,
                 theme: type[ButtonTheme],
                 w: int | None = None,
                 h: int | None = None,
                 ) -> None:

        """Button object init. Initializes with cx and cx positions of the button."""

        edge = 2 * (theme.PADDING + theme.BORDER_WIDTH)
        if w is None:
            w = screen.text_render.width(label, size) + edge
        if h is None:
            h = screen.text_render.height(size) + edge
        super().__init__(Rect.from_center(0, 0, w, h))
        self.text = TextObject(screen, label, 0, 0, size,
                               theme.TEXT, theme.TEXT_FOCUS)
        self.theme = theme
        self.focused = False
 
        self._boxes: dict[tuple[bool, bool], Image] = {}
        for focused in (False, True):
            for active in (False, True):
                self._boxes[(focused, active)] = screen.make_box(
                    w, h,
                    theme.FILL_FOCUS if focused else theme.FILL,
                    theme.BORDER_FOCUS if active else theme.BORDER,
                    theme.BORDER_WIDTH)
 
    def hits(self, pos: tuple[int, int]) -> bool:
        return self.rect.contains(pos)
 
    def draw(self, screen: Display) -> None:
        box = self._boxes[(self.focused, self.active)]
        screen.draw(box, self.rect.x, self.rect.y)
        self.text.focused = self.focused
        self.text.draw(screen)

    def move_to(self, cx: int, cy: int) -> None:
        """Moves the button and its text"""
        self.rect.move_to(cx, cy)
        self.text.rect.move_to(cx, cy)
 
    @property
    def active(self) -> bool:
        """Default for Scene Buttons so they just return False"""
        return False
 
    @abstractmethod
    def activate(self) -> str | None:
        """Activates either scene transition or setting;
        whatever button is meant to do."""
 
class SceneButton(ButtonObject):
    """Child class of buttonobject, for buttons that lead
    to a transition of scenes."""

    def __init__(self,
                 screen: Display,
                 label: str,
                 size: TextSize,
                 theme: type[ButtonTheme],
                 target: str,
                 w: int | None = None,
                 h: int | None = None,
                 ) -> None:
        super().__init__(screen, label, size, theme, w=w, h=h)
        self.target = target

    def activate(self) -> str | None:
        return self.target


class ToggleButton(ButtonObject):
    """Child class of buttonobject, for buttons that are either
    on or off. For languages, value = str ('en', 'nl', etc),
    for on/off settings, value = bool (True / False)"""

    def __init__(self,
                 screen: Display,
                 label: str,
                 size: TextSize,
                 theme: type[ButtonTheme],
                 settings: dict[str, str | bool],
                 key: str,
                 value: str | bool,
                 w: int | None = None,
                 h: int | None = None,
                 ) -> None:
        super().__init__(screen, label, size, theme, w=w, h=h)
        self.settings = settings
        self.key = key
        self.value = value

    @property
    def active(self) -> bool:
        return self.settings.get(self.key) == self.value

    def activate(self) -> str | None:
        self.settings[self.key] = self.value
        return None
