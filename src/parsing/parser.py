from pathlib import Path
from pydantic import ValidationError

from .config import GameConfig
from src.error import ParsingError


def parse_config(path: str) -> GameConfig:
    try:
        return GameConfig.validate_json(Path(path).read_bytes())
    except OSError as e:
        raise ParsingError(f"Could not read from {path}: {e}") from e
    except ValidationError as e:
        raise ParsingError(f"Config file {path} is not valid JSON or"
                           f"does not match GameConfig schema: {e}.") from e
