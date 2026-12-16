import pygame as pg
from pathlib import Path

from src.error import AssetError
from .display import Surface

def load_image(file: Path) -> Surface:
    """MLX equivalent: mlx_png_file_to_image"""
    try:
        return pg.image.load(file).convert_alpha()
    except (FileNotFoundError, pg.error) as e:
        raise AssetError(f"Cannot load {path}: {e}") from e

def upscale(img: Surface, scale: int) -> Surface:
    return pg.transform.scale_by(img, scale)

