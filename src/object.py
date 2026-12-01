import pygame as pg

class NotImplementedError(Exception):
    pass

class GameObject(pg.sprite.Sprite):

    def __init__(self, img: pg.Surface) -> None:
        super().__init__()
        self.image = img
        self.rect = img.get_rect()

    def update(self, dt: float) -> None:
        raise NotImplementedError(
                f"{type(self).__name__} does not have an update"
                "method implemented."
                )

    def draw(self, screen: pg.Surface) -> None:
        screen.blit(self.image, self.rect)
