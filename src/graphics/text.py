from src.utils.assets import ABS_FONT_PATH
from .display import Surface
from src.error import AssetError

import pygame as pg
from pathlib import Path


class TextRenderer:

    def __init__(self, scale: int = 1, path: Path = ABS_FONT_PATH) -> None:
        self._scale: int = scale
        self._font_path: Path = Path(path)
        self._check_path()
        pg.font.init()
        try:
            self._small: pg.font.Font = pg.font.Font(
                    self._font_path, 8 * scale)
            self._big: pg.font.Font = pg.font.Font(
                    self._font_path, 16 * scale)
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

    def width(self, text: str, small: bool = True) -> int:
        if small:
            return self._small.size(text)[0] // self._scale
        return self._big.size(text)[0] // self._scale

    def height(self, text: str, small: bool = True) -> int:
         if small:
            return self._small.size(text)[1] // self._scale
        return self._big.size(text)[1] // self._scale

    def draw(self,
             screen: Display,
             text: str,
             x: int,
             y: int,
             small: bool = True,
             color: tuple[int, int, int] = (0, 0, 0),
             ) -> None:
        if small:
            screen.blit(self._small.render(text, False, color), (x, y))
        else:
            screen.blit(self._big.render(text, False, color), (x, y))
        
