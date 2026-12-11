from src.utils.vocab import Vocab

def on_off(label: str,
           theme: ButtonTheme,
           settings: dict[str, str | bool],
           key: str,
           vocab: Vocab,
           ) -> ButtonRow:
    return ButtonRow(buttons=[
        ToggleButton(vocab.get("common_on"), theme, settings, key, True),
        ToggleButton(vocab.get("common_off"), theme, settings, key, False),
        ], label=label)

def settings_rows(theme: ButtonTheme, settings: dict[str, str | bool], vocab: Vocab) -> list[ButtonRow]:
    return [
            on_off(vocab.get("settings_audio"), theme, settings, 'settings_audio'),
            ButtonRow(buttons=[SceneButton(vocab.get("settings_cheats"), theme, 'settings_cheats')]),
            ButtonRow(buttons=[SceneButton(vocab.get("settings_language"), theme, 'settings_language')]),
            ButtonRow(buttons=[SceneButton(vocab.get("common_back"), theme, 'main_menu')]),
            ]

def cheats_rows(theme: ButtonTheme, settings: dict[str, str | bool], vocab: Vocab) -> list[ButtonRow]:
    return [
            on_off(vocab.get("cheats_frozen_ghosts"), theme, settings, 'cheats_frozen_ghots'),
            on_off(vocab.get("cheats_invincibility"), theme, settings, 'cheats_invincibility'),
            on_off(vocab.get("cheats_speed"), theme, settings, 'cheats_speed'),
            ]

def language_rows(theme: ButtonTheme, settings: dict[str, str | bool], vocab: Vocab) -> list[ButtonRow]:
    languages = [ 'lang_en', 'lang_nl', 'lang_fr', 'lang_es', 'lang_de']
    rows = []
    for lang in languages:
        row = ButtonRow([ToggleButton(vocab.get(lang), theme, settings, 'language', lang)])
    rows.append(ButtonRow([SceneButton(vocab.get('common_back'), theme, 'main_menu')]))
    return rows
