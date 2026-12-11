from .display import Display
from .theme import Theme


def main() -> None:
    screen = Display('This is a test window.')
    while not screen.quit:
        screen.clear()
        screen.draw_centered_text('hahaha am i centered?', 500, 500, False)
        screen.draw_text('SCORE 01230', 8, 8, color=Theme.HUD_TEXT)
        screen.flip()


if __name__ == "__main__":
    main()
