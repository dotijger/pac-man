from src.graphics import Surface, load_image
from src.graphics.display import Display
from src.error import AssetError
from src.utils.vocab import Vocab

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
ASSETS = ROOT / "assets"
IMAGES = ASSETS / "images"

TILES = [f"images/maze_{i}.png" for i in range(16)]
PACMAN_N = [f'images/pac_{i}_n.png' for i in range(4)]
PACMAN_E = [f'images/pac_{i}_e.png' for i in range(4)]
PACMAN_S = [f'images/pac_{i}_s.png' for i in range(4)]
PACMAN_W = [f'images/pac_{i}_w.png' for i in range(4)]
PACMAN_DEATH = [f"images/death_{i}.png" for i in range(7)]
PACMAN = PACMAN_N + PACMAN_E + PACMAN_S + PACMAN_W + PACMAN_DEATH
GHOST = ['images/ghost_n.png', 'images/ghost_e.png', 'images/ghost_s.png',
         'images/ghost_w.png', 'images/ghost_scared0.png',
         'images/ghost_scared1.png']
EYES = ['images/eyes_n.png', 'images/eyes_e.png',
        'images/eyes_s.png', 'images/eyes_w.png']
ITEMS = ['images/heart.png', 'images/pellet.png', 'images/power_pellet.png']
ALL = TILES + PACMAN + GHOST + EYES + ITEMS

ABS_FONT_PATH = ASSETS / 'fonts' / 'PressStart2P.ttf'
FONT_PATH = 'fonts/PressStart2P.ttf'
TEXT_PATH = 'texts/game_text.csv'


class Assets:
    def __init__(self, p: Path, display: Display) -> None:
        self.folder = p
        self._display = display
        self._check_assets()
        self.tiles: list[Surface] = [self._load(n) for n in TILES]
        self.ghost: dict[str, Surface] = {
                Path(n).stem: self._load(n) for n in GHOST + EYES
                }
        self.items: dict[str, Surface] = {
                Path(n).stem: self._load(n) for n in ITEMS
                }
        self.player: dict[str, list[Surface]] = self._load_player(
                PACMAN_N, PACMAN_E, PACMAN_S, PACMAN_W, PACMAN_DEATH)
        self.font: str = FONT_PATH
        self.vocab: Vocab = Vocab(self.folder / TEXT_PATH)  # raises AssetError if incorrect

    def _check_assets(self) -> None:
        if not self.folder.is_dir():
            raise AssetError(f"Asset folder not found: {self.folder}")
        missing = [n for n in ALL if not (self.folder / n).is_file()]
        if missing:
            raise AssetError(
                    f"Missing in {self.folder}: {', '.join(missing)}")
        if (
            not (self.folder / FONT_PATH).is_file()
            or (self.folder / FONT_PATH).suffix != '.ttf'
        ):
            raise AssetError(f"{FONT_PATH} is not a valid font path.")

    def _load(self, file: str) -> Surface:
        return self._display.load(self.folder / file)

    def _load_player(self,
                     n: list[str],
                     e: list[str],
                     s: list[str],
                     w: list[str],
                     d: list[str],
                     ) -> dict[str, list[Surface]]:
        north: list[Surface] = [self._load(img) for img in n]
        east: list[Surface] = [self._load(img) for img in e]
        south: list[Surface] = [self._load(img) for img in s]
        west: list[Surface] = [self._load(img) for img in w]
        death: list[Surface] = [self._load(img) for img in d]
        return {
                'north': north,
                'east': east,
                'south': south,
                'west': west,
                'death': death,
                }
