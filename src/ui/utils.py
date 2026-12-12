from src.utils.vocab import Vocab
from src.graphics.display import Display
from src.graphics.theme import ButtonTheme
from src.ui.button import SceneButton, ToggleButton
from src.ui.menu import ButtonRow
from src.graphics.text import TextSize

Settings = dict[str, str | bool]

CHEATS = ['ceats_frozen_ghosts', 'cheats_invincibility', 'cheats_speed']
LANG = ['lang_en', 'lang_nl', 'lang_fr', 'lang_es', 'lang_de']
MENU_SIZE = TextSize.SMALL
 
 
def button_width(screen: Display, labels: list[str],
                 theme: type[ButtonTheme],
                 size: TextSize = MENU_SIZE) -> int:
    """Width that fits the widest label, padding and border included."""
    edge = 2 * (theme.PADDING + theme.BORDER_WIDTH)
    widest = max(screen.text_render.width(label, size) for label in labels)
    return widest + edge
 
 
def scene_row(screen: Display, cx: int, cy: int, label: str, target: str,
              theme: type[ButtonTheme], w: int) -> ButtonRow:
    """A row with one button that switches to another scene."""
    button = SceneButton(screen, cx, cy, label, MENU_SIZE, theme,
                         target=target, w=w)
    return ButtonRow([button])
 
 
def on_off(screen: Display, cx: int, cy: int, label: str, key: str,
           theme: type[ButtonTheme], settings: Settings,
           vocab: Vocab) -> ButtonRow:
    """A labelled row with ON and OFF buttons for one setting."""
    on = vocab.get('common_on')
    off = vocab.get('common_off')
    w = button_width(screen, [on, off], theme)
    return ButtonRow([
        ToggleButton(screen, cx, cy, on, MENU_SIZE, theme,
                     settings=settings, key=key, value=True, w=w),
        ToggleButton(screen, cx, cy, off, MENU_SIZE, theme,
                     settings=settings, key=key, value=False, w=w),
    ], label=label)
 
 
def settings_rows(screen: Display, cx: int, cy: int, gap: int,
                  theme: type[ButtonTheme], settings: Settings,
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
                theme: type[ButtonTheme], settings: Settings,
                vocab: Vocab) -> list[ButtonRow]:
    """One ON/OFF row per cheat."""
    return [
        on_off(screen, cx, cy + gap * i, vocab.get(key), key,
               theme, settings, vocab)
        for i, key in enumerate(CHEATS)
    ]
 
 
def language_rows(screen: Display, cx: int, cy: int, gap: int,
                  theme: type[ButtonTheme], settings: Settings,
                  vocab: Vocab) -> list[ButtonRow]:
    """One button per language, then back."""
    names = [vocab.get(key) for key in LANGUAGES]
    back = vocab.get('common_back')
    w = button_width(screen, names + [back], theme)
    rows = [
        ButtonRow([ToggleButton(screen, cx, cy + gap * i, name, MENU_SIZE,
                                theme, settings=settings, key='language',
                                value=key, w=w)])
        for i, (key, name) in enumerate(zip(LANGUAGES, names))
    ]
    rows.append(scene_row(screen, cx, cy + gap * len(LANGUAGES), back,
                          'main_menu', theme, w))
    return rows
