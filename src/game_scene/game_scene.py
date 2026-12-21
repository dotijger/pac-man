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
    groups: dict[str, Group] = {
        "all": Group(),
        "player": Group(),
        "enemy": Group(),
        "collectible": Group()
    }
    move_events: dict[int, Direction] = {
        pygame.K_w: Direction.NORTH,
        pygame.K_a: Direction.WEST,
        pygame.K_s: Direction.SOUTH,
        pygame.K_d: Direction.EAST,
        }

    def __init__(self, manager: SceneManager) -> None:
        super().__init__(manager)
        self.config: GameConfig = self.manager.config
        self.level_gen: MazeGenerator = MazeGenerator(
            width=self.config.width,
            height=self.config.height,
            entry_cell=(0,0),
            exit_cell=(0,1),
            perfect=False,
            seed=self.config.seed)
        self.score: int = 0
        self.level: int = 0
        self.levels: int | list[LevelConfig] = self.config.level
        self.set_level_data()
        self.lives: int  = config.lives
        self.entities: list[Game_Object] = []
        self.player_direction: Direction = Direction.NEUTRAL

    def set_level_data(self):
        if isinstance(self.level, int):
            self.level_data = LevelConfig(
                width=self.config.width,
                height=self.config.height,
                seed=self.config.seed,
                pacgum=self.config.pacgum,
                level_max_time=self.config.level_max_time
            )

    def gen_new_level(self):
        if not isinstance(self.levels, list):
            self.level_data.seed += 1
            self.level_gen._seed = self.level_data.seed
        else:
            self.level_data = self.levels[self.level]
            self.level_gen._width = self.level_data.width
            self.level_gen._height = self.level_data.height
            self.level_gen._seed = self.level_data.seed
        self.level_gen.generate()

    def initiate_entities(self):
        width = self.level_data.width
        height = self.level_data.height
        corners = {
            "NW": (0,0),
            "NE": (width, 0),
            "SW": (0, height),
            "SE": (width, height)
        }
        tile_count = width * height - len(self.level_gen.pattern_cells)
        if self.level_data.pacgum > tile_count:
            # maybe raise error // print error to log or sth
            self.level_data.pacgum = tile_count
            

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
