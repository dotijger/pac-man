from pathlib import Path
import json
from pydantic import TypeAdapter, ValidationError

from src.error import HighScoreError

_SCORE_TYPE = TypeAdapter(dict[str, int])


class HighScore:

    def __init__(self, file_name: str) -> None:
        self._highscores: dict[str, int] = {}
        self._path: Path = Path("~/.local/share/").expanduser() / file_name
        self._score: int = 0
        self._user_name: str = "Anonymous"
        self._check_for_file()
        self.set_name()

    def _check_for_file(self) -> None:
        """Checks whether there is a json for the pacman highscore.
        If there is, it loads the saved highscores into self._highscores."""
        try:
            with open(self._path, encoding='utf-8') as f:
                data = json.load(f)
        except FileNotFoundError:
            return
        except (OSError, UnicodeDecodeError) as e:
            raise HighScoreError(f"Found highscore file {self._path} "
                                 f"cannot be opened: {e}") from e
        except json.JSONDecodeError as e:
            raise HighScoreError(f"Found highscore file {self._path} "
                                 f"is not valid JSON: {e}") from e
        try:
            self._highscores = _SCORE_TYPE.validate_python(data, strict=True)
        except ValidationError as e:
            raise HighScoreError(f"Highscore file {self._path} "
                                 f"has an invalid format: {e}") from e
    
    @property
    def points(self) -> int:
        return self._score

    def used(self, name: str) -> bool:
        """Returns True/False depending on if the name is already used
        in the highscores dictionary"""
        if name in self._highscores:
            return True
        return False

    def set_name(self, name: str = "Anonymous") -> None:
        """Username setter. If name is already used,
        appends '_i' to the end, value of i depending on how many with
        that specific name already have scores."""
        if self.used(name):
            i = 0
            while self.used(name + "_" + str(i)):
                i += 1
            name = name + "_" + str(i)
        self._user_name = name

    def set_score(self, points: int = 0) -> None:
        """Score setter."""
        self._score = points

    def add_to_score(self, points: int) -> None:
        """Adds points to score."""
        self._score += points

    def add_score(self) -> None:
        """Adds user score to the highscores."""
        self._highscores[self._user_name] = self._score

    @property
    def top_10(self) -> list[tuple[str, int]]:
        """Returns sorted top 10 scores from self.highscores."""
        return sorted(
                self._highscores.items(),
                key=lambda x: x[1],
                reverse=True,
                )[:10]

    def output_to_file(self) -> None:
        """Outputs the top 10 scores to file_name.json in
        ~/.local/share/"""
        try:
            self._path.parent.mkdir(parents=True, exist_ok=True)
            with open(self._path, 'w', encoding='utf-8') as f:
                json.dump(dict(self.top_10), f, indent=2)
        except OSError as e:
            raise HighScoreError(f"Cannot write highscore file "
                                 f"{self._path}: {e}") from e

    def reset(self) -> None:
        """Resets both the user name and score value for next game."""
        self.set_score()
        self.set_name()
