RGB = tuple[int, int, int]

class Palette:
    """Color palette for pac man"""
    BLACK: RGB = (0, 0, 0)
    ALMOST_BLACK: RGB = (12, 8, 4)
    DARKER_BROWN: RGB = (25, 15, 8)
    DARK_BROWN: RGB = (42, 26, 12)
    BROWN: RGB = (60, 30, 10)
    DARK_ORANGE: RGB = (180, 100, 30)
    ORANGE: RGB = (230, 140, 40)
    LIGHT_YELLOW: RGB = (255, 200, 90)


class ButtonTheme:
    """Color palette for buttons. Sizes in logical pixels."""
    TEXT: RGB = Palette.ORANGE
    TEXT_FOCUS: RGB = Palette.LIGHT_YELLOW
    FILL: RGB = Palette.DARK_BROWN
    FILL_FOCUS: RGB = Palette.BROWN
    BORDER: RGB = Palette.DARK_ORANGE
    BORDER_FOCUS: RGB = Palette.LIGHT_YELLOW
    PADDING: int = 6
    BORDER_WIDTH: int = 2


class MenuTheme:
    """Color palette for menu panels behind buttons. Size in logical pixels"""
    FILL: RGB = Palette.DARKER_BROWN
    BORDER: RGB = Palette.DARK_ORANGE
    BORDER_WIDTH: int = 2
    PADDING: int = 8
    ROW_GAP: int = 8


class Theme:
    """Main theme class to use for coloring."""
    BACKGROUND: RGB = Palette.BLACK
    TITLE: RGB = Palette.LIGHT_YELLOW
    TEXT: RGB = Palette.ORANGE
    HUD_TEXT: RGB = Palette.LIGHT_YELLOW
    BUTTON = ButtonTheme
    MENU = MenuTheme
