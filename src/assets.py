from .graphics import Image, load_image
from .error import AssetError

from pathlib import Path


TILES = [f"maze_{i}.png" for i in range(16)]
PACMAN_N = [f'pac_{i}_n.png' for i in range(4)]
PACMAN_E = [f'pac_{i}_e.png' for i in range(4)]
PACMAN_S = [f'pac_{i}_s.png' for i in range(4)]
PACMAN_W = [f'pac_{i}_w.png' for i in range(4)]
PACMAN_DEATH = [f"death_{i}.png" for i in range(7)]
PACMAN = PACMAN_N + PACMAN_E + PACMAN_S + PACMAN_W + PACMAN_DEATH
GHOST = ['ghost_n.png', 'ghost_e.png', 'ghost_s.png', 'assets/ghost_w.png',
        'ghost_scared0.png', 'ghost_scared1.png']
EYES = ['eyes_n.png', 'eyes_e.png', 'eyes_s.png', 'eyes_w.png']
ITEMS = ['heart.png', 'pellet.png', 'power_pellet.png']
ALL = TILES + PACMAN + GHOST + EYES + ITEMS

class Assets:
    tiles: list[Image] = []
    pacman: dict[str, list[Image]] = {}
    ghost: dict[str, Image] = {}
    items: dict[str, Image] = {}

    def __init__(self, p: Path) -> None:
        self.folder = p
        self._check_assets()
        self.tiles: list[Image] = [self._load(n) for n in TILES]
        self.ghost: dict[str, Image] = {
                Path(n).stem: self._load(n) for n in GHOST + EYES
                }
        self.items: dict[str, Image] = {
                Path(n).stem: self._load(n) for n in ITEMS
                }
        self.player: dict[str, list[Image]] = self._load_player(
                PACMAN_N, PACMAN_E, PACMAN_S, PACMAN_W, PACMAN_DEATH)

    def _check_assets(self) -> None: 
        if not self.folder.is_dir():
            raise AssetError(f"Asset folder not found: {self.folder}")
        missing = [n for n in ALL if not (self.folder / n).is_file()]
        if missing:
            raise AssetError(
                    f"Missing in {self.folder}: {', '.join(missing)}")

    def _load(self, file: str) -> Image:
        return load_image(str(self.folder / file))

    def _load_player(self,
                     n: list[str],
                     e: list[str],
                     s: list[str],
                     w: list[str],
                     d: list[str],
                     ) -> dict[str, list[Image]]:
        north: list[Image] = [self._load(img) for img in n]
        east: list[Image] = [self._load(img) for img in e]
        south: list[Image] = [self._load(img) for img in s]
        west: list[Image] = [self._load(img) for img in w]
        death: list[Image] = [self._load(img) for img in d]
        return {
                'north': north,
                'east': east,
                'south': south,
                'west': west,
                'death': death,
                }

        

