from .base import Object
from src.graphics.rect import Rect
from src.graphics.display import Display, Surface
from src.graphics.theme import ButtonTheme


class ButtonObject(Object):

    def __init__(self,
                 screen: Display,
                 cx: int,
                 cy: int,
                 label: str,
                 small: bool,
                 theme: ButtonTheme,
                 w: int | None = None,
                 h: int | None = None,
                 ) -> None:
        """Button object init. Initializes with cx and cx positions of the button."""
        edge = 2 * theme.PADDING + theme.BORDER_WIDTH
        if w is None:
            w = screen.text_render.width(label, small) + edge
        if h is None:
            h = screen.text_render.width(label, small) + edge
        super().__init__(screen, Rect.from_center(cx, cy, w, h))
        self.text: TextObject = TextObject(
                screen,
                label,
                cx,
                cy,
                small,
                theme.TEXT,
                theme.TEXT_FOCUS)
        self.theme: ButtonTheme = theme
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


class SceneButton(ButtonObject):
   """Child class of buttonobject, for buttons that lead
   to a transition of scenes."""

    def __init__(self,
                 screen: Display,
                 cx: int,
                 cy: int,
                 label: str,
                 small: bool,
                 theme: ButtonTheme,
                 w: int | None = None,
                 h: int | None = None,
                 target: str,
                 ) -> None:
        super().__init__(screen, cx, cy, label, small, w, h, theme)
        self.target = target

    def activate(self) -> str | None:
        return self.target


class ToggleButton(ButtonObject):
    """Child class of buttonobject, for buttons that are either
    on or off. For languages, value = str ('en', 'nl', etc),
    for on/off settings, value = bool (True / False)"""

    def __init__(self,
                 screen: Display,
                 cx: int,
                 cy: int,
                 label: str,
                 small: bool,
                 theme: ButtonTheme,
                 w: int | None = None,
                 h: int | None = None,
                 settings: dict[str, str | bool],
                 key: str,
                 value: str | bool,
                 ) -> None:
        super().__init__(screen, cx, cy, label, small, w, h, theme)
        self.settings = settings
        self.key = key
        self.value = value

    @property
    def active(self) -> bool:
        return self.settings[self.key] == self.value

    def activate(self) -> str | None:
        self.settings[self.key] = self.value
        return None
