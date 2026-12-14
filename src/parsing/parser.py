from pathlib import Path
from pydantic import ValidationError

from .config import GameConfig
from src.error import ParsingError

# functionality of config file:
# lines starting with '#' must be ignored
# missing values -> resort to defaults
# unknown keys -> IGNORED (inside GameConfig ConfigDict(extra='ignore'))


def parse_config(path: str) -> GameConfig:
    try:
        raw = Path(path).read_text()
    except OSError as e:
        raise ParsingError(f"Could not read from {path}: {e}") from e
    return validate_config(clean_config(raw))


def clean_config(text: str) -> str:
    clean = ""
    in_comment = False
    for c in text:
        if c == '#':
            in_comment = not in_comment
            continue
        if c == '\n':
            if in_comment:
                in_comment = not in_comment
                continue
        if not in_comment:
            clean += c
    return clean


def validate_config(clean: str) -> GameConfig:
    try:
        return GameConfig.model_validate_json(clean)
    except ValidationError as e:
        raise ParsingError(f"Config file {path} is not valid JSON or"
                           f"does not match GameConfig schema: {e}.") from e


if __name__ == "__main__":
    path = 'config.json'
    gc = parse_config(path)
    print(gc)
