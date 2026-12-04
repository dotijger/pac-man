import pygame as pg
from pathlib import Path

from src.error import AssetError
from .display import Image

def load_image(file: Path) -> Image:
    """MLX equivalent: mlx_png_file_to_image"""
    try:
        return pg.image.load(path).convert_alpha()
    except (FileNotFoundError, pg.error) as e:
        raise AssetError(f"Cannot load {path}: {e}") from e
