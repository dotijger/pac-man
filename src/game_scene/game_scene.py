import pygame
from enum import Enum
from pygame import Event, Surface
# from src.enitities.Entity import Entity, Moveable_Entity
from src.object.game_object import Game_Object, Moveable
from src.scene.base import Scene
from src.scene.manager import SceneManager

class Direction(Enum):
    NEUTRAL = 0
    NORTH = 1
    EAST = 2
    SOUTH = 3
    WEST = 4

class Game_Scene(Scene):
    score: int = 0
    lives: int  = 3
    entities: list[tuple[Game_Object, str]] = []
    player_direction: Direction = Direction.NEUTRAL
    move_events: dict[int, Direction] = {
        pygame.K_w: Direction.NORTH,
        pygame.K_a: Direction.WEST,
        pygame.K_s: Direction.SOUTH,
        pygame.K_d: Direction.EAST,
    }

    def __init__(self, manager: SceneManager) -> None:
        super().__init__(manager)

    def update(self, dt: float) -> None:
        for entity, type in self.entities:
            if isinstance(entity, Moveable):
                if type == "player":
                    entity.update()
                else:
                    entity.move()
            entity.draw()

    def handle_event(self, event: Event) -> None:
        if event.key in self.move_events.keys():
            self.player_direction = self.move_events[event.key]
        return super().handle_event(event)

    def draw(self, screen: Surface) -> None:
        return super().draw(screen)