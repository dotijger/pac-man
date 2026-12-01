class Text:

    def __init__(self, path: str, language: str = 'en') -> None:
        self._strings: dict[str, dict[str, str]] = {}
        self.languages: list[str] = []
        self.language = language
        self._load(path)

    def _read_csv(self, path: str) -> list[list[str]]:
        rows: list[list[str]] = []
        with open(path, encoding="utf-8") as f:
            for line in f:
                if not line:
                    continue
                line = line.rstrip('\n')
                rows.append(line.split(','))
        return rows

    def _load(self, path: str) -> None:
        rows = self._read_csv(f)
        for row in rows:
            if row[0] == 'key':
                self.languages = row[1:]
                break
        for row in rows:
            self._strings[row[0]] = dict(zip(self.languages, row[1:]))

    def set_language(self, language: str) -> None:
        if language not in self.languages:
            raise UIError(f"No setting available for {language}.")
        self.language = language

    def get(self, key: str) -> str:
        key_entries = self._strings.get(key)
        if key_entries is None:
            raise UIError(f"{key} is an unknown key, no text available.")
        return key_entries.get(self.language)






