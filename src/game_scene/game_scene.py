import pygame
from enum import Enum
from pygame import Event, Surface
# from src.enitities.Entity import Entity, Moveable_Entity
from src.object.game_object import Game_Object, Moveable, Game_Layer
from src.scene.base import Scene
from src.scene.manager import SceneManager
from mazegen import MazeGenerator
from src.parsing.config import GameConfig, LevelConfig

class Direction(Enum):
    NEUTRAL = 0
    NORTH = 1
    EAST = 2
    SOUTH = 3
    WEST = 4

config = GameConfig()


class Group():
    entities: list[Game_Object] = []

    def add_to_group(self, entity: Game_Object):
        self.entities.append(entity)
        entity.groups.add(self)

    def remove_from_group(self, entity: Game_Object):
        self.entities.remove(entity)
        entity.groups.remove(self)

    def __iter__(self):
        return iter(self.entities)

class Game_Scene(Scene):

    def __init__(self, manager: SceneManager) -> None:
        super().__init__(manager)
        self.level_gen: MazeGenerator = MazeGenerator(
            width=self.manager.config.width,
            height=self.manager.config.height,
            entry_cell=(0,0),
            exit_cell=(0,1),
            perfect=False,
            seed=self.manager.config.seed)
        self.score: int = 0
        self.level: int = 0
        self.levels: int | list[LevelConfig] = self.manager.config.level
        self.lives: int  = config.lives
        self.groups: dict[str, list[Game_Object]] = {
            "player": [],
            "ghosts": [],
            "pac_gum": [],
        }
        self.entities: list[Game_Object] = []
        self.player_direction: Direction = Direction.NEUTRAL
        self.move_events: dict[int, Direction] = {
            pygame.K_w: Direction.NORTH,
            pygame.K_a: Direction.WEST,
            pygame.K_s: Direction.SOUTH,
            pygame.K_d: Direction.EAST,
        }

    def gen_new_level(self):
        if not isinstance(self.levels, list):
            self.level_gen._seed = self.manager.config.seed + self.level
        else:
            level_data = self.levels[self.level]
            self.level_gen._width = level_data.width
            self.level_gen._height = level_data.height
            self.level_gen._seed = level_data.seed
        self.level_gen.generate()

    def update(self, dt: float) -> None:
        player = self.groups["player"][0]
        for group in self.groups.values():
            for entity in group:
                if entity != player:
                    if entity.pos.distance_to_other(player.pos) < 1:
                        #check for collision
                        pass
                entity.update()

    def handle_event(self, event: Event) -> None:
        if event.key in self.move_events.keys():
            self.player_direction = self.move_events[event.key]

    def draw(self, screen: Surface) -> None:
        pass
