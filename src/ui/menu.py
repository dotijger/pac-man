from src.ui.button import ButtonObject
from src.ui.text import TextObject
from src.graphics.display import Display
from src.graphics.theme import MenuTheme
from src.graphics.rect import Rect
from src.base.object import BaseObject, BaseInteractable
import src.graphics.keys as keys

SPACING = 8

class ButtonRow:
    """A class for a row of buttons.
    Can also just hold one button."""

    def __init__(self, buttons: list[ButtonObject],
                 label: str | None = None, cx: int = 0,
                 cy: int = 0) -> None:
        self.buttons = buttons
        self.label = label
        self.move_to(cx, cy)

    def move_to(self, cx: int, cy: int) -> None:
        total = sum(b.rect.w for b in self.buttons) + SPACING * (len(self.buttons) - 1)
        x = cx - total // 2
        for b in self.buttons:
            b.move_to(x + b.rect.w // 2, cy)
            x += b.rect.w + SPACING
        self.rect: Rect = Rect.union([b.rect for b in self.buttons])

    def draw(self, screen: Display) -> None:
        for button in self.buttons:
            button.draw(screen)

class Panel(BaseObject):

    def __init__(self,
                 rect: Rect,
                 theme: MenuTheme) -> None:
        """Panel object init. A filled box with a border."""
        super().__init__(rect)
        self.theme = theme
        self._box: Surface | None = None

    def draw(self, screen: Display) -> None:
        """Mandatory draw method, draws the panel box."""
        if self._box is None:
            self._box = screen.make_box(
                    self.rect.w, self.rect.h, self.theme.FILL,
                    self.theme.BORDER, self.theme.BORDER_WIDTH)
        screen.draw(self._box, self.rect.x, self.rect.y)


class Menu(BaseInteractable):
    """A class that holds a panel. A menu has authority over user input.
    It owns the focus (which button is focused on) and the input (changes made
    by the selecting of buttons)."""

    def __init__(self, screen: Display, cx: int, cy: int, items: list[ButtonRow | TextObject],
                 theme: MenuTheme, back: str | None = None) -> None:
        self.items = items
        self.rows = [i for i in items if isinstance(i, ButtonRow)]
        self._place_items(cx, cy, theme.ROW_GAP)
        edge = 2 * (theme.PADDING + theme.BORDER_WIDTH)
        rect = Rect.union([i.rect for i in items]).inflate(edge, edge)
        super().__init__(rect)
        self.panel = Panel(rect, theme)
        self._row = -1
        self._col = -1
        self._action: str | None = None
        self._back = back
        self._hovered = False
        self._sync_focus()

    def _place_items(self, cx: int, cy: int, gap: int) -> None:
        total = sum(i.rect.h for i in self.items) + gap * (len(self.items) - 1)
        y = cy - total // 2
        for item in self.items:
            item.move_to(cx, y + item.rect.h // 2)
            y += item.rect.h + gap


    def _sync_focus(self) -> None:
        for r, row in enumerate(self.rows):
            for c, button in enumerate(row.buttons):
                button.focused = ((r, c) == (self._row, self._col))


    def _move(self, r: int, c: int) -> None:
        if not self.rows:
            return
        self._hovered = False
        self._row = (self._row + r) % len(self.rows)
        row_len = len(self.rows[self._row].buttons)
        self._col = min(self._col, row_len - 1)
        self._col = (self._col + c) % row_len
        self._sync_focus()

    def _focused(self) -> ButtonObject:
        return self.rows[self._row].buttons[self._col]

    def take_action(self) -> str | None:
        action, self._action = self._action, None
        return action

    def draw(self, screen: Display) -> None:
        self.panel.draw(screen)
        for item in self.items:
            item.draw(screen)

    def handle_key(self, key: int) -> None:
        if key in keys.UP:
            self._move(-1, 0)
        elif key in keys.DOWN:
            self._move(1, 0)
        elif key in keys.LEFT:
            self._move(0, -1)
        elif key in keys.RIGHT:
            self._move(0, 1)
        elif key in keys.CONFIRM:
            self._action = self._focused().activate()
        elif key in keys.BACK:
            if self._back:
                self._action = self._back

    def handle_mouse(self, pos: tuple[int, int]) -> None:
        for r, row in enumerate(self.rows):
            for c, button in enumerate(row.buttons):
                if button.hits(pos):
                    self._row, self._col = r, c
                    self._hovered = True
                    self._sync_focus()
                    return
        if self._hovered:
            self._row, self._col = -1, -1
            self._hovered = False
            self._sync_focus()


    def handle_click(self, pos: tuple[int, int]) -> None:
        if self._focused().hits(pos):
            self._action = self._focused().activate()
            
