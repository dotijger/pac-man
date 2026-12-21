from dataclasses import dataclass

from src.graphics.display import Display
from src.graphics.theme import Theme
from src.utils.vocab import Vocab
from src.utils.assets import Assets
from src.parsing.config import GameConfig

Settings = dict[str, str | bool]

@dataclass
class Context:
    """Everything a scene might need,
    all in one place, held by SceneManager."""
    screen: Display
    theme: type[Theme]
    vocab: Vocab
    assets: Assets
    config: GameConfig
    settings: Settings
