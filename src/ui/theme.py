import pygame as pg
from enum import Enum


class Fonts(str, Enum):
    TITLE = 'assets/fonts/Silkscreen.ttf'
    BUTTON = 'assets/fonts/Silkscreen.ttf'


class Color(tuple[int, int, int], Enum):
    DARK_GRAY = (12, 8, 4)
    DARK_BROWN = (25, 15, 8)
    BROWN = (60, 30, 10)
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
    padding: int = 12
    border_width: int = 3


@dataclass(frozen=True)
class Theme:
    background: Color
    title_font: pg.font.Font
    button: ButtonTheme


def steam_theme(assets: Assets) -> Theme:
    return Theme(
            background = Color.DARK_GREY,
            title_font=pg.font.Font(Fonts.TITLE, 64)
            button = ButtonTheme(
                font=pg.font.Font(Fonts.BUTTON, 32),
                text = Color.ORANGE, text_focus = Color.YELLOW,
                fill = Color.DARK_BROWN, fill_focus = Color.BROWN,
                border = Color.COPPER,
                ),
            )

