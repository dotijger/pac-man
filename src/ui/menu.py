from src.ui.button import ButtonObject
from src.graphics.display import Display
from src.graphics.theme import MenuTheme
from src.graphics.rect import Rect
from src.ui.base import Object
import src.graphics.keys as keys

import pygame as pg


class ButtonRow:
    """A class for a row of buttons.
    Can also just hold one button."""

    def __init__(self, buttons: list[ButtonObject], label: str | None = None) -> None:
        self.buttons = buttons
        self.label = label
        self.rect: Rect = Rect.union([b.rect for b in buttons])

    def draw(self, screen: Display) -> None:
        for button in self.buttons:
            button.draw(screen)

class Panel(Object):

    def __init__(self,
                 screen: Display,
                 rect: Rect,
                 theme: MenuTheme) -> None:
        """Panel object init. A filled box with a border."""
        super().__init__(screen, rect)
        self.theme = theme
        self._box = screen.make_box(rect.w, rect.h,
                              self.theme.FILL, self.theme.BORDER,
                              self.theme.BORDER_WIDTH)

    def draw(self, screen: Display) -> None:
        """Mandatory draw method, draws the panel box."""

        screen.draw(self._box, self.rect.x, self.rect.y)


class Menu(Panel):
    """A class that holds a panel. A menu has authority over user input.
    It owns the focus (which button is focused on) and the input (changes made
    by the selecting of buttons)."""


    def __init__(self, screen: Display, rows: list[ButtonRow],
                 theme: type[MenuTheme], back: str | None = None) -> None:
        edge = 2 * (theme.PADDING + theme.BORDER_WIDTH)
        rect = Rect.union([r.rect for r in rows]).inflate(edge, edge)
        super().__init__(screen, rect, theme)
        self.rows = rows
        self._row = 0
        self._col = 0
        self._action: str | None = None
        self._back = back
        self._sync_focus()

    def _sync_focus(self) -> None:
        for r, row in enumerate(self.rows):
            for c, button in enumerate(row.buttons):
                button.focused = ((r, c) == (self._row, self._col))

    def _move(self, c: int, r: int) -> None:
        self._row = (self._row + d_row) % len(self.rows)
        row_len = len(self.rows[self._row].buttons)
        self._col = min(self._col, row_len - 1)
        self._col = (self._col + d_col) % row_len
        self._sync_focus()

    def _focused(self) -> ButtonObject:
        return self.rows[self._row][self._col]

    def take_action(self) -> str | None:
        action, self._action = self._action, None
        return action

    def draw(self, screen: Display) -> None:
        super().draw(screen)
        for row in rows:
            row.draw(screen)

    def handle_key(self, e: pg.event.Event) -> None:
        if e in keys.UP:
            self._move(-1, 0)
        elif e in keys.DOWN:
            self._move(1, 0)
        elif e in keys.LEFT:
            self._move(0, -1)
        elif e in keys.RIGHT:
            self._move(0, 1)
        elif e in keys.CONFIRM:
            self._action = self._focused().activate()
        elif e in keys.BACK:
            if self._back:
                self._action = self._back

    def handle_mouse(self, pos: tuple[int, int]) -> None:
        for r, row in enumurate(self.rows):
            for c, button in enumerate(row.buttons):
                if button.hits(pos):
                    self._row, self._col = r, c
                    self._sync_focus()
                    return


    def handle_click(self, pos: tuple[int, int]) -> None:
        if self._focused().hits(pos):
            self._action = self._focused().activate()
            
