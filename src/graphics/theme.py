RGB = tuple[int, int, int]


class Palette:
    """Color class for the Pac-Man visualization."""
    BLACK: RGB = (0, 0, 0)
    ALMOST_BLACK: RGB = (12, 8, 4)
    DARKER_BROWN: RGB = (25, 15, 8)
    DARK_BROWN: RGB = (42, 26, 12)
    BROWN: RGB = (60, 30, 10)
    DARK_ORANGE: RGB = (180, 100, 30)
    ORANGE: RGB = (230, 140, 40)
    LIGHT_YELLOW: RGB = (255, 200, 90)


class Theme:
    """Each color assigned to its use case."""
    BACKGROUND: RGB = Palette.BLACK
    PANEL: RGB = Palette.DARKER_BROWN
    BUTTON: RGB = Palette.DARK_BROWN
    BUTTON_HOVER: RGB = Palette.BROWN
    BORDER: RGB = Palette.DARK_ORANGE
    TEXT: RGB = Palette.ORANGE
    TEXT_HOVER: RGB = Palette.LIGHT_YELLOW
    TITLE: RGB = Palette.LIGHT_YELLOW
    HUD_TEXT: RGB = Palette.LIGHT_YELLOW
