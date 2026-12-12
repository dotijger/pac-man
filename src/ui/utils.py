from src.utils.vocab import Vocab
from src.graphics.display import Display
from src.graphics.theme import ButtonTheme
from src.ui.button import SceneButton, ToggleButton
from src.ui.menu import ButtonRow

Settings = dict[str, str | bool]

CHEATS = ['ceats_frozen_ghosts', 'cheats_invincibility', 'cheats_speed']
LANG = ['lang_en', 'lang_nl', 'lang_fr', 'lang_es', 'lang_de']


def button_width(screen: Display, labels: list[str], theme: ButtonTheme, small: bool = True) -> int:
    """Width that fits the widest label in labels, padding and border added."""
    edge = 2 * (theme.PADDING + theme.BORDER_WIDTH)
    return max(screen.render_text.width(label, small) for label in labels) + edge


def scene_row(screen: Display, cx: int, cy: int, label: str, target: str,
              theme: ButtonTheme, w: int) -> ButtonRow:
    """A row with one button that switches to a different scene."""
    button = SceneButton(screen, cx, cy, label, True, theme, target=target, w=w)
    return ButtonRow([button])


def on_off(screen: Display, cx: int, cy: int, label: str, key: str,
           theme: ButtonTheme, settings: Settings,
           vocab: Vocab) -> ButtonRow:
    """A labelled row with ON and OFF buttons for one setting."""
    on = vocab.get("common_on")
    off = vocab.get("common_off")
    w = button_width(screen, [on, off], theme)
    return ButtonRow([
        ToggleButton(screen, cx, cy, on, True, theme,
                     settings=settings, key=key, value=True, w=w),
        ToggleButton(screen, cx, cy, off, True, theme,
                     settings=settings, key=key, value=False, w=w),
    ], label=label)


def settings_rows(screen: Display, cx: int, cy: int, gap: int,
                  theme: ButtonTheme, settings: Settings,
                  vocab: Vocab) -> list[ButtonRow]:
    """Audio toggle, then buttons to cheats, language and back."""
    cheats = vocab.get('settings_cheats')
    lang = vocab.get('settings_lang')
    back = vocab.get('common_back')
    w = button_width(screen, [cheats, lang, back], theme)
    return [
        on_off(screen, cx, cy, vocab.get('settings_audio'),
               'settings_audio', theme, settings, vocab),
        scene_row(screen, cx, cy + gap, cheats, 'settings_cheats', theme, w),
        scene_row(screen, cx, cy + gap * 2, lang, 'settings_language',
                  theme, w),
        scene_row(screen, cx, cy + gap * 3, back, 'main_menu', theme, w),
    ]
 
 
def cheats_rows(screen: Display, cx: int, cy: int, gap: int,
                theme: ButtonTheme, settings: Settings,
                vocab: Vocab) -> list[ButtonRow]:
    """One ON/OFF row per cheat."""
    return [
        on_off(screen, cx, cy + gap * i, vocab.get(key), key,
               theme, settings, vocab)
        for i, key in enumerate(CHEATS)
    ]
 
 
def language_rows(screen: Display, cx: int, cy: int, gap: int,
                  theme: ButtonTheme, settings: Settings,
                  vocab: Vocab) -> list[ButtonRow]:
    """One button per language, then back."""
    names = [vocab.get(key) for key in LANGUAGES]
    back = vocab.get('common_back')
    w = button_width(screen, names + [back], theme)
    rows = [
        ButtonRow([ToggleButton(screen, cx, cy + gap * i, name, True, theme,
                                settings=settings, key='language',
                                value=key, w=w)])
        for i, (key, name) in enumerate(zip(LANGUAGES, names))
    ]
    rows.append(scene_row(screen, cx, cy + gap * len(LANGUAGES), back,
                          'main_menu', theme, w))
    return rows

