import pygame as pg
from abc import ABC, abstractmethod


from src.scene.base import Scene


class Button(ABC):
    """Abstract base class for a UI button."""

    def __init__(self,
                 label: str,
                 button_theme: ButtonTheme,
                 ) -> None:
        self.label = label  
        self.theme = button_theme
        self.center = (0, 0)
        self.image = self.theme.font.render(label, True, theme.text)
        self.rect = self.image.get_rect(center=center).inflate(
                self.theme.padding * 2, self.theme.padding * 2)
        self.focused = False

    def hits(self, pos: tuple[int, int]) -> bool:
        return self.rect.collidepoint(pos)

    def draw(self, screen: pg.Surface) -> None:
        t = self.theme
        pg.draw.rect(screen, t.fill_focus if self.focused else t.fill, self.rect)
        pg.draw.rect(screen, t.active_border if self.active else t.border,
                     self.rect, t.border_width)
        text = t.font.render(self.label, True, s.text_focus if self.focused else s.text)
        screen.blit(text, text.get_rect(center=self.rect.center))

    @property
    def active(self) -> bool:
        """Default for Scene Buttons so they just return False"""
        return False

    @abstractmethod
    def activate(self) -> str | None:
        """Activates either scene transition or setting;
        whatever button is meant to do."""
        pass


class SceneButton(Button):
   """Child class of button, for buttons that lead
   to a transition of scenes."""

    def __init__(self,
                 label: str,
                 button_theme: ButtonTheme,
                 target: str,
                 ) -> None:
        super().__init__(label, button_theme)
        self.target = target

    def activate(self) -> str | None:
        return self.target


class ToggleButton(Button):
    """Child class of button, for buttons that are either
    on or off. For languages, value = str ('en', 'nl', etc),
    for on/off settings, value = bool (True / False)"""

    def __init__(self,
                 label: str,
                 button_theme: ButtonTheme,
                 settings: dict[str, str | bool],
                 key: str,
                 value: str | bool,
                 ) -> None:
        super().__init__(label, button_theme)
        self.settings = settings
        self.key = key
        self.value = value

    @property
    def active(self) -> bool:
        return self.settings[self.key] == self.value

    def activate(self) -> str | None:
        self.settings[self.key] = self.value
        return None

class ButtonRow:

    def __init__(self, buttons: list[Button], label: str | None = None) -> None:
        self.buttons = buttons
        self.label = label

    def draw(self, screen: pg.Surface) -> None:
        ...


class Menu:

    def __init__(self,
                 label: str,
                 rows: list[ButtonRow],
                 theme: MenuTheme,
                 rect: pg.Rect,
                 ui_layout: UILayout,
                 scene: Scene,
                 ) -> None:
        self.label = label
        self.rows = rows
        self.theme = theme
        self.rect = rect
        self.ui_layout = ui_layout
        self.scene = scene
        self.audio = self.scene.audio
        self.col = 0
        self.row: int | None = None
        self._set_layout()

    @property
    def _scene_button(self, ButtonRow) -> bool:
        for b in ButtonRow.buttons:
            if isinstance(b, SceneButton):
                continue
            else:
                return False
        return True


    def _set_layout(self) -> None:
        """Changes the buttons positions in Button.center
        In order for the buttons to be able to line up / drawn
        correctly."""
        inner = self.rect.inflate(-20, -20)
        y = self.rect.top
        if self.label == 'LANG':
            # the only one where a buttonrow.buttons exists out of NON on/off togglebuttons
            # this one does not align the buttons left to right but down
            # with the self.rows containing 2 rows, one [ToggleButton, ...] and one [SceneButton]
            # to go back to the settings scene (BACK always leads to a pop of the scene stack)
            # the other buttonrow.buttons are either [SceneButton] or [ToggleButton, ToggleButton]
            # where the ON/OFF buttons need another 'button' / label drawn on the left of them
            ...
        else:
            for row in self.rows:
                if self._scenebutton(row):
                    button = row.buttons[0]
                    button.center = (inner.centerx, y)
                else:
                    label_text = row.label
                    




    @property
    def focused(self) -> Button | None:
        if self.row is None:
            return None
        return self.rows[self.row].buttons[self.col]

    def _activate(self) -> str | None:
        return self.focused.activate()

    def _set_focus(self, row: int, col: int) -> None:
        if (row, col) != (self.row, self.col):
            self.audio.play('ui_select')
        if self.focused: # if any other button was selected
            self.focused.focused = False
        self.row, self.col = row, col
        self.focused.focused = True
    
    def _move_row_focus(self, step: int) -> None:
        row_amount = len(self.rows)
        nxt = (self.row + step) % row_amount
        col = min(self.col, len(self.rows[nxt].buttons) - 1)
        self._set_focus(nxt, col)

    def _move_col_focus(self, step: int) -> None:
        col_amount = len(self.rows[self.row].buttons)
        nxt = (self.col + step) % col_amount
        self._set_focus(self.row, nxt)

    def handle_event(self, e: pg.event.Event) -> str | None:
        if e.type == pg.KEYDOWN:
            if not self.row:
                self._set_focus(0, 0)
                return None
            if e.key in (pg.K_UP, pg.K_w):
                self._move_row_focus(-1)
            elif e.key in (pg.K_DOWN, pg.K_s):
                self._move_row_focus(1)
            elif e.key in (pg.K_LEFT, pg.K_a):
                self._move_col_focus(-1)
            elif e.key in (pg.K_RIGHT, pg.K_d):
                self._move_col_focus(1)
            elif e.key == pg.K_RETURN:
                return self._activate() # need to make sure that all the buttons have the same reference to settings dict
        elif e.type in (pg.MOUSEMOTION, pg.MOUSEBUTTONDOWN):
            for row_idx, row in enumerate(self.rows):
                for col_idx, button in enumerate(row.buttons):
                    if button.hits(e.pos):
                        self._set_focus(row_idx, col_idx)
                        if e.type == pg.MOUSEBUTTONDOWN:
                            return self._activate()
                        return None
        return None

    def draw(self, screen: pg.Surface) -> None:
        t = self.theme
        pg.draw.rect(screen, t.fill, self.rect)
        pg.draw.rect(screen, t.border, self.rect, t.border_width)
        for row in self.rows:
            for button in row:
                button.draw(screen)
    

# need to use the language csv for all these labels instead of hardcoding but it is a start !

def on_off(label: str,
           theme: ButtonTheme,
           settings: dict[str, str | bool],
           key: str,
           ) -> ButtonRow:
    return ButtonRow(buttons=[
        ToggleButton('ON', theme, settings, key, True),
        ToggleButton('OFF', theme, settings, key, False),
        ], label=label)

def settings_rows(theme, settings) -> list[ButtonRow]:
    return [
            on_off('SOUND', theme, settings, 'sound'),
            ButtonRow(buttons=[SceneButton('CHEATS', theme, 'cheats')]),
            ButtonRow(buttons=[SceneButton('LANGUAGES', theme, 'languages')]),
            ButtonRow(buttons=[SceneButton('BACK', theme, 'main_menu')]),
            ]

def cheats_rows(theme, settings) -> list[ButtonRow]:
    return [
            on_off('FROZEN GHOSTS', theme, settings, 'frozen_ghost'),
            on_off('INVINCIBLE', theme, settings, 'invincibility'),
            on_off('INCREASED SPEED', theme, settings, 'fast_mode'),
            ]

def language_rows(theme, settings) -> list[ButtonRow]:
    languages = [('ENGLISH', 'en'), ('NEDERLANDS', 'nl')]
    rows = []
    for name, key in languages:
        row = ButtonRow([ToggleButton(name, theme, settings, 'language', key)])
    rows.append(ButtonRow([SceneButton('BACK', theme, 'main_menu')]))
    return rows

class ButtonGroup:

    def __init__(self,
                 buttons: list[Button],
                 audio: ...,
                 scene: Scene,
                 ) -> None:
        self.buttons: list[tuple[str, Button]] = [(b.label, b) for b in buttons]
        self.audio: ... = audio
        self.scene: Scene = scene
        self.index: int = 0
        self.mouse: bool = True
        self.selected: str | None = None
        self.focus: bool = False

    def handle_event(self, event: pg.event.Event) -> None:
        if e.type == pg.KEYDOWN:
            if self.mouse:
                if not self.selected:
                    self.buttons[self.index][1].focused = True
                    self.selected = self.buttons[self.index][0]
                    self.audio.play('ui_select')
                if self.selected:
                    if e.type == pg.K_RETURN:
                        transition = self.scene.buttons[self.selected]
                        


