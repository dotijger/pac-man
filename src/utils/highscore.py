from pathlib import Path
import json
import os

from src.error import HighScoreError


class HighScore:

    def __init__(self, file_name: str) -> None:
        self._highscores: dict[str, int] | None = None
        self._path: Path = os.path.expanduser(
                "~/.local/share/" + file_name)
        self._score: int = 0
        self._user_name: str = "Anonymous"
        self._check_for_file()

    def _check_for_file(self) -> None:
        """Checks whether there is a json for the pacman highscore.
        If there is, it loads the saved highscores into self._highscores."""
        try:
            with open(self._path, encoding='utf-8') as f:
                self._highscores = json.load(f)
        except FileNotFoundError:
            return
        except (OSError, UnicodeDecodeError) as e:
            raise HighScoreError(f"Found highscore file {self.path} "
                                 f"cannot be opened: {e}") from e
        except json.JSONDecodeError as e:
            raise HighScoreError(f"Found highscore file {self.path} "
                                 f"is not valid JSON: {e}") from e

    def set_name(self, name: str = "Anonymous") -> None:
        """Username setter. If name is already used,
        appends '_i' to the end, value of i depending on how many with
        that specific name already have scores."""
        if self.used(name):
            i = 0
            while self.used(name + "_" + str(i)):
                i += 1
            name = name + str(i)
        self._user_name = name

    def set_score(self, points: int) -> None:
        """Score setter."""
        self._score += points

    def add_final_score(self) -> None:
        """Adds final user score to the highscores."""
        self._highscores[self._user_name] = self._score

    def used(self, name: str) -> bool:
        """Returns True/False depending on if the name is already used
        in the highscores dictionary"""
        if name in self._highscores:
            return True
        return False

    @property
    def top_10(self) -> list[tuple[str, int]]:
        """Returns sorted top 10 scores from self.highscores."""
        if not self._highscores:
            raise HighScoreError("No highscores available.")
        return sorted(
                self._highscores.items(),
                lambda x: x[1],
                reverse=True,
                )[:10]

    def output_to_file(self) -> None:
        """Outputs the top 10 scores to file_name.json in
        ~/.local/share/"""
        top_10: dict[str, int] = dict[self.top_10]
        with open (self.path, 'w') as f:
            json.dump(top_10, f)

    def reset(self) -> None:
        """Adds latest score to the rank, and resets both
        the user name and score value for next game."""
        self.add_score()
        self.set_score(0)
        self.set_name()
