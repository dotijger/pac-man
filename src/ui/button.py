import pygame as pg

from src.scene.base import Scene


class Button:

    def __init__(self,
                 label: str,
                 center: tuple[int, int],
                 button_theme: ButtonTheme,
                 ) -> None:
        self.label = label  
        self.theme = button_theme
        self.image = self.theme.font.render(label, True, theme.text)
        self.rect = self.image.get_rect(center=center).inflate(
                self.theme.padding * 2, self.theme.padding * 2)
        self.focused = False

    def hits(self, pos: tuple[int, int]) -> bool:
        return self.rect.collidepoint(pos)

    def draw(self, screen: pg.Surface) -> None:
        t = self.theme
        pg.draw.rect(screen, t.focus if self.focused else t.unfocus, self.rect)
        pg.draw.rect(screen, t.border, self.rect, t.border_width)
        text = t.font.render(self.label, True, s.text_focus if self.focused else s.text)
        surf.blit(text, text.get_rect(center=self.rect.center))


class ButtonGroup:

    def __init__(self,
                 buttons: list[Button],
                 audio: ...,
                 ) -> None:
