"""odule that wraps all allowed pygame functions to make 
the use of pygame graphical library transparent and comparison to MLX
easier to evaluate."""


from .theme import RGB, Theme
import pygame as pg

Surface = pg.Surface
LW, LH = 640, 360

from src.graphics.utils import load_image, upscale

class Display:

    def __init__(self, title: str) -> None:
        """Init both intializes pg.display and starts a window.

        1)
        Initializes the only modules of pygame necessary to run the game.
        As MLX is visual only, only display modules are initialized.
        MLX equivalent: mlx_init.

        2)
        Opens the display screen. Computes scale based on desktop size
        and logical w / h (passed as arguments).
        MLX equivalent: mlx_new_window"""
        pg.display.init()
        self._title = title
        self._clicks: list[tuple[int, int]] = []
        self._keys: list[pg.event.Event] = []
        self.quit: bool = False
      
        self._scale = self.get_scale()
        pg.display.set_caption(title)
        self._screen = pg.display.set_mode((LW * self._scale, LH * self._scale), pg.FULLSCREEN)

        from src.graphics.text import TextRenderer
        self.text_render: TextRenderer = TextRenderer(self._scale)

    @property
    def center(self) -> tuple[int, int]:
        return (LW // 2), (LH // 2)

    def make_box(self,
                 lw: int,
                 lh: int,
                 fill: RGB,
                 border: RGB,
                 border_width: int,
                 ) -> Surface:
        """Makes a box (Surface) to use to draw on the screen.
        Equivalent to mlx_set_image and mlx_get_data_addr"""
        width = lw * self._scale
        height = lh * self._scale
        bw = border_width * self._scale
        box = Surface((width, height))
        box.lock()
        for y in range(height):
            for x in range(width):
                edge = x < bw or x >= width - bw or y < bw or y >= height - bw
                box.set_at((x, y), border if edge else fill)
        box.unlock()
        return box

    def load(self, path: str) -> Surface:
        return upscale(load_image(path), self._scale)

    def _convert_scale(self, pos: tuple[int, int]) -> tuple[int, int]:
        """Converts given position to logical scale equivalent"""
        x, y = pos
        return (x // self._scale, y // self._scale)

    def get_scale(self) -> int:
        """Calculates appopriate scale for desktop size of end user."""
        dw, dh = pg.display.get_desktop_sizes()[0]
        margin = 0
        scale = max(1, min((dw - margin) // LW, (dh - margin) // LH))
        return scale

    def get_usable_desktop_size(self) -> tuple[int, int]:
        """Returns the desktop size of the user, used
        if scale is set to auto in config.json.

        MLX equivalent: mlx_get_screen_size"""
        resolutions: list[tuple[int, int]] = [
                (640, 360),
                (1280, 720),
                (1920, 1080),
                (2560, 1440),
                ]
        dx, dy = pg.display.get_desktop_sizes()[0]
        best = resolutions[0]
        for x, y in resolutions:
            if x <= dx and y <= dy:
                best = (x, y)
        return best

    def draw_overlay(self, opacity: int) -> None:
        overlay = pg.Surface((LW * self._scale, LH * self._scale), pg.SRCALPHA)
        overlay.fill((0, 0, 0, opacity))
        self._screen.blit(overlay, (0, 0))

    def draw_centered_text(self,
                           text: str,
                           cx: int,
                           cy: int,
                           small: bool = True,
                           color: RGB = Theme.TEXT,
                           ) -> None:
        """Takes a center x coordinate that text needs to be centered on."""
        width = self.text_render.width(text, small)
        x = cx - (width // 2)
        height = self.text_render.height(text, small)
        y = cy - (height // 2)
        self.draw_text(text, x, y, small, color)

    def draw_text(self,
                  text: str,
                  x: int,
                  y: int,
                  small: bool = True,
                  color: RGB = Theme.TEXT) -> None:
        """Draws text in small/big starting at coord x,y"""
        self.text_render.draw(
                self,
                text,
                x,
                y,
                small,
                color
                )


    def draw(self, image: Surface, x: int, y: int) -> None:
        """MLX equivalent: mlx_put_image_to_window"""
        self._screen.blit(image, (x * self._scale, y * self._scale))


    def clear(self) -> None:
        """MLX equivalent: mlx_clear_window"""
        self._screen.fill(Theme.BACKGROUND)


    def flip(self) -> None:
        """MLX equivalent: mlx_do_sync"""
        pg.display.flip()
    
    
    def get_events(self) -> None:
        """Gets all events once per loop,

        MLX equivalent: mlx_hook, mlx_mouse_hook"""
        self._keys.clear()
        self._clicks.clear()
        for e in pg.event.get():
            if e.type == pg.QUIT:
                self.quit = True
            elif e.type == pg.KEYDOWN:
                self._keys.append(e.key)
            elif e.type == pg.MOUSEBUTTONDOWN and e.button == 1:
                self._clicks.append(self._convert_scale(e.pos))


    def key_events(self) -> list[pg.event.Event]:
        """Returns all key events"""
        return self._keys


    def click_events(self) -> list[tuple[int, int]]:
        """Returns all click events"""
        return self._clicks
    

    def mouse_pos(self) -> tuple[int, int]:
        """Converts mouse position according to selected scale.

        MLX equivalent: mlx_mouse_get_pos"""
        return self._convert_scale(pg.mouse.get_pos())


    def quit(self) -> None:
        """Ends pygame display session.

        MLX equivalent: mlx_release"""
        pg.display.quit()
