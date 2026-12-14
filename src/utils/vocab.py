import csv
from pathlib import Path

from src.error import AssetError, ParsingError

USED_KEYS = [
        "menu_start", "menu_settings", "menu_how_to", "menu_scoreboard",
        "menu_quit", "settings_audio", "settings_cheats", "settings_language",
        "cheats_frozen_ghosts", "cheats_invincibility", "cheats_speed",
        "lang_en", "lang_nl", "lang_fr", "lang_es", "lang_de",
        "pause_resume", "pause_quit_menu", "pause_quit_desktop",
        "scoreboard_title", "gameover_title", "win_title", "enter_name",
        "common_on", "common_off", "common_back",
        ]
DEFAULT = 'en'


class Vocab:

    def __init__(self, path: Path, language: str = DEFAULT) -> None:
        self._strings: dict[str, dict[str, str]] = {}
        self.languages: list[str] = []
        self.language = DEFAULT
        self.set_language(language)
        self._load(path)

    def _read_csv(self, path: Path) -> list[list[str]]:
        with open(path, newline="", encoding="utf-8") as f:
            return [row for row in csv.reader(f) if row]

    def _load(self, path: Path) -> None:
        try:
            rows = self._read_csv(path)
        except (OSError, csv.Error) as e:
            raise ParsingError(f"Error while reading {path}: {e}") from e
        header = rows[0]
        if header[0] != 'key':
            raise AssetError(f"{path}: first row must start with 'key'")
        self.languages = header[1:]
        for row in rows[1:]:
            if len(row) != len(header) or not all(row):
                raise AssetError(f"{path}: incomplete row for '{row[0]}'.")
            self._strings[row[0]] = dict(zip(self.languages, row[1:]))
        missing: list[str] = [n for n in USED_KEYS if n not in self._strings]
        if missing:
            raise AssetError(f"Missing the following keys from text csv: "
                             f"\n{(', ').join(missing)}")

    def set_language(self, language: str) -> None:
        if language not in self.languages:
            raise AssetError(f"No setting available for {language}.")
        self.language = language

    def get(self, key: str) -> str:
        key_entries = self._strings.get(key)
        if key_entries is None:
            raise AssetError(f"{key} is an unknown key, no text available.")
        text = key_entries.get(self.language)
        if text is None:
            raise AssetError(f"{key} does not have text available in"
                             f" {self.language}. Update the text csv.")
        return text
