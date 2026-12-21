from src.utils.assets import ABS_FONT_PATH
from src.graphics.display import Display, Surface
from src.error import AssetError
from src.graphics.theme import Theme, RGB

import pygame as pg
from pathlib import Path
from enum import IntEnum

class TextSize(IntEnum):
    """Font sizes in logical pixels."""
    SMALL = 8
    BIG = 16
    HUGE = 32


class TextRenderer:

    def __init__(self, scale: int = 1, path: Path = ABS_FONT_PATH) -> None:
        self._scale = scale
        self._font_path = Path(path)
        self._check_path()
        pg.font.init()
        try:
            self._fonts = {size: pg.font.Font(self._font_path, size * scale)
                           for size in TextSize}
        except pg.error as e:
            raise AssetError(f"Cannot create font: {e}") from e
        except OSError as e:
            raise AssetError(f"File error, cannot create font: {e}") from e

    def _check_path(self) -> None:
        if (
            not self._font_path.is_file()
            or self._font_path.suffix != '.ttf'
        ):
            raise AssetError(f"{self._font_path} is not a valid font path.")

    def width(self, text: str, size: TextSize = TextSize.SMALL) -> int:
        """Width of text in logical pixels."""
        return self._fonts[size].size(text)[0] // self._scale

    def height(self, size: TextSize = TextSize.SMALL) -> int:
        """Height of one line in logical pixels."""
        return self._fonts[size].get_height() // self._scale

    def draw(self,
             screen: Display,
             text: str,
             x: int,
             y: int,
             size: TextSize = TextSize.SMALL,
             color: RGB = Theme.TEXT,
             ) -> None:
        """Draws text with its top-left corner at logical (x, y)."""
        image = self._fonts[size].render(text, False, color)
        screen.draw(image, x, y)
