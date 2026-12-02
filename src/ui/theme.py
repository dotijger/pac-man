import pygame as pg
from enum import Enum


class Fonts(str, Enum):
    TITLE = 'assets/fonts/Silkscreen.ttf'
    BUTTON = 'assets/fonts/Silkscreen.ttf'


class Color(tuple[int, int, int], Enum):
    DARK_GRAY = (12, 8, 4)
    DARK_BROWN = (25, 15, 8)
    BROWN = (42, 26, 12)
    LIGHT_BROWN = (60, 30, 10)
    COPPER = (180, 100, 30)
    ORANGE = (230, 140, 40)
    YELLOW = (255, 200, 90)


@dataclass(frozen=True)
class ButtonTheme:
    font: pg.font.Font
    text: Color
    text_focus: Color
    fill: Color
    fill_focus: Color
    border: Color
    active_border: Color
    padding: int = 12
    border_width: int = 3

@dataclass(frozen=True)
class MenuTheme:
    fill: Color
    border: Color
    border_width: int = 3


@dataclass(frozen=True)
class Theme:
    background: Color
    title_font: pg.font.Font
    title_color: Color
    button: ButtonTheme
    menu: MenuTheme


def steam_theme(assets: Assets) -> Theme:
    return Theme(
            background = Color.DARK_GREY,
            title_font=pg.font.Font(Fonts.TITLE, 64)
            title_color=Color.YELLOW
            button = ButtonTheme(
                font=pg.font.Font(Fonts.BUTTON, 32),
                text=Color.ORANGE, text_focus=Color.YELLOW,
                fill=Color.BROWN, fill_focus=Color.LIGHT_BROWN,
                border=Color.COPPER, active_border=Color.YELLOW,
                ),
            menu=MenuTheme(
                font=pg.font.Font(Fonts.BUTTON, 48),
                border=Color.COPPER, fill=Color.DARK_BROWN,
                ),
            )

