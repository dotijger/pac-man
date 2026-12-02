import pygame as pg
from dataclasses import dataclass

@dataclass(frozen=True)
class UIConfig:
    """Specifications for UI layout"""
    display_width: int = 1280
    display_height: int = 720
    margin: int = 48
    top: int = 72
    gap: int = 48
    panel_width: int = 294
    tile: int = 32
    frame: int = 12
    panel_left: bool = True
   

@dataclass(frozen=True)
class UILayout:
   """Display regions calculated from UIConfig.""" 

    screen: pg.Rect
    maze_area: pg.Rect
    game_panel: pg.Rect
    maze_frame: pg.Rect
    menu_panel: pg.Rect
    settings_panel: pg.Rect
    scoreboard_panel: pg.Rect
    animation_panel: pg.Rect
    main_title_pos: tuple[int, int]
    ingame_title_pos: tuple[int, int]
    tile: int

    @property
    def max_maze_cols(self) -> int:
        return self.maze_area.width // self.tile

    @property
    def max_maze_rows(self) -> int:
        return self.maze_area.height // self.tile

    def maze_rect(self, cols: int, rows: int) -> pg.Rect:
        """Builds pg.Rect object for selected maze size from config.
        Centers the maze in the available maze_area."""
        if cols > self.max_maze_cols:
            cols = self.max_maze_cols
            # warn about this, revert to default max
        if rows > self.max_maze_rows:
            rows = self.max_maze_rows
            # warn about this, revert to default max
        maze_rect = pg.Rect(0, 0, cols * self.tile, rows * self.tile)
        maze_rect.center = self.maze_area.center
        return maze_rect


def get_ui_layout(config: UIConfig) -> UILayout:
    """Compute every screen region from the layout config."""
    screen = pg.Rect(0, 0, config.display_width, config.display_height)
    content_height = config.display_height - 2 * config.top
 
    maze_width = (config.display_width - 2 * config.margin
                  - config.gap - config.panel_width)
    if config.panel_left:
        game_panel = pg.Rect(config.margin, config.top,
                             config.panel_width, content_height)
        maze_area = pg.Rect(game_panel.right + config.gap, config.top,
                            maze_width, content_height)
    else:
        maze_area = pg.Rect(config.margin, config.top,
                            maze_width, content_height)
        game_panel = pg.Rect(maze_area.right + config.gap, config.top,
                             config.panel_width, content_height)
    maze_frame = maze_area.inflate(config.frame * 2, config.frame * 2)
 
    usable_width = config.display_width - 2 * config.margin - config.gap
    menu_width = usable_width // 3
    menu_panel = pg.Rect(config.margin, config.top,
                         menu_width, content_height)
    animation_panel = pg.Rect(menu_panel.right + config.gap, config.top,
                              2 * menu_width, content_height)
 
    settings_panel = pg.Rect(0, 0, 2 * config.panel_width, content_height)
    settings_panel.center = screen.center
    scoreboard_panel = settings_panel.copy()
 
    return UILayout(
        screen=screen,
        maze_area=maze_area,
        maze_frame=maze_frame,
        game_panel=game_panel,
        menu_panel=menu_panel,
        animation_panel=animation_panel,
        settings_panel=settings_panel,
        scoreboard_panel=scoreboard_panel,
        main_title_pos=(menu_panel.x, config.top // 2),
        ingame_title_pos=(maze_frame.x, config.top // 2),
        tile=config.tile,
    )

